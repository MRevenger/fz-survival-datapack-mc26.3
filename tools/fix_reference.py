# -*- coding: utf-8 -*-
"""26.3 升级：把已删除的 minecraft:reference 条件改成字符串谓词引用，并修正裸 EntityPredicate。"""
import json, io, os, sys

ROOT = r"C:/Users/Mechrevo/Desktop/Work/temp/fzsd-work/data"
changed = []


def fix(node):
    """递归替换 {"type":"minecraft:reference","name":X} -> "X"。返回 (newnode, n)"""
    n = 0
    if isinstance(node, dict):
        if node.get("type") == "minecraft:reference" and "name" in node:
            return node["name"], 1
        out = {}
        for k, v in node.items():
            nv, c = fix(v)
            out[k] = nv
            n += c
        return out, n
    if isinstance(node, list):
        out = []
        for v in node:
            nv, c = fix(v)
            out.append(nv)
            n += c
        return out, n
    return node, 0


# 裸 EntityPredicate 修补：{"conditions":{"entity":{...无 type...}}}
BARE_ENTITY = {
    "on_piglin_trade.json": (
        {"minecraft:entity_type": "minecraft:piglin", "flags": {"is_baby": False}},
        {"type": "minecraft:entity_properties", "entity": "this",
         "predicate": {"minecraft:entity_type": "minecraft:piglin", "flags": {"is_baby": False}}},
    ),
    "on_shears_used_on_entity.json": (
        {"minecraft:entity_type": "#fzsd:shearable"},
        {"type": "minecraft:entity_properties", "entity": "this",
         "predicate": {"minecraft:entity_type": "#fzsd:shearable"}},
    ),
}

for dirpath, _dirs, files in os.walk(ROOT):
    for f in files:
        if not f.endswith(".json"):
            continue
        p = os.path.join(dirpath, f)
        raw = io.open(p, encoding="utf-8").read()
        if "minecraft:reference" not in raw and f not in BARE_ENTITY:
            continue
        data = json.loads(raw)
        data, n = fix(data)

        # 裸 entity 修补：仅处理 conditions.<key>.entity
        def walk(o):
            if isinstance(o, dict):
                conds = o.get("conditions")
                if isinstance(conds, dict) and isinstance(conds.get("entity"), dict):
                    ent = conds["entity"]
                    if "type" not in ent:
                        for fname, (old, new) in BARE_ENTITY.items():
                            if json.dumps(ent, sort_keys=True) == json.dumps(old, sort_keys=True):
                                conds["entity"] = new
                                global_cnt[0] += 1
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        global_cnt = [0]
        walk(data)
        n += global_cnt[0]
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            json.dumps(data, ensure_ascii=False, indent=4) + "\n")
        changed.append((os.path.relpath(p, ROOT), n))

for p, n in changed:
    print(f"{n:3d}  {p}")
print("files:", len(changed), "refs:", sum(n for _, n in changed))
