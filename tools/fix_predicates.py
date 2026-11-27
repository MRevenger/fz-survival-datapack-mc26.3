import os, json, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'fzsd-work/data'
SKIP_LIST_KEYS = {'terms', 'predicates', 'requirements', 'items', 'blocks', 'ingredients', 'recipes', 'loot_tables', 'victims', 'slots'}

def is_cond(x):
    return isinstance(x, dict) and ('condition' in x or 'type' in x)

def conv(o, key=None):
    if isinstance(o, dict):
        new = {}
        for k, v in o.items():
            nk = 'type' if k == 'condition' else k
            new[nk] = conv(v, nk)
        return new
    if isinstance(o, list):
        if key not in SKIP_LIST_KEYS and o and all(is_cond(x) for x in o):
            items = [conv(x, None) for x in o]
            if len(items) == 1:
                return items[0]
            return {'type': 'minecraft:all_of', 'terms': items}
        return [conv(x, key) for x in o]
    return o

changed = []
for dp, dn, fn in os.walk(ROOT):
    for f in sorted(fn):
        if not f.endswith('.json'):
            continue
        p = os.path.join(dp, f)
        raw = open(p, encoding='utf-8').read()
        if '"condition"' not in raw and '"terms"' not in raw:
            continue
        try:
            d = json.loads(raw)
        except Exception as e:
            print('SKIP bad json', p, e); continue
        nd = conv(d)
        if nd != d:
            open(p, 'w', encoding='utf-8', newline='\n').write(json.dumps(nd, indent=4, ensure_ascii=False) + '\n')
            changed.append(p)
print('rewritten %d files' % len(changed))
for p in changed: print(' ', p)
