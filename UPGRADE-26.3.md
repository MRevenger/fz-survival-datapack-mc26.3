# v3.5.0 — 从 Minecraft 26.2 升级到 26.3

本版本把数据包数据格式从 26.2（`pack_version` data `107.1`）迁移到 26.3（data `121.0`）。
26.3 的 `world_version` 为 5023、协议 777、要求 Java 25。

## 一、包元数据

`pack.mcmeta` 的 `min_format` / `max_format` 改为 `[121, 0]`，`description` 升为 `3.5.0`。
`boot.mcfunction` 内的版本串同步为 `3.5.0`：旧存档执行 `reload` 时 `fzsd.need_update` 命中，自动走
`system/update` → 卸载 → 重装模块，已有的模块安装配置保留，不需要手动 uninstall。

## 二、数据格式破坏性变更（26.2 → 26.3）

1. **条件类型键名**：`"condition": "<type>"` → `"type": "<type>"`。旧写法报 `No key type in MapLike[...]`。
2. **条件字段不再是数组**：`conditions.player`、`conditions.entity`、`conditions.location` 等 predicate 型字段
   在 26.3 只接受**单个对象**，列表写法报 `Not a JSON object: [{...}]`。
   多个条件用 `{"type": "minecraft:all_of", "terms": [...]}`（或 `any_of`）包裹；`terms` / `predicates` 仍是数组。
   裸 EntityPredicate 需包成 `{"type": "minecraft:entity_properties", "entity": "this", "predicate": {...}}`。
3. **`minecraft:reference` 条件类型被移除**：26.3 的 `loot_condition_type` 注册表里已经没有该条目，旧写法报
   `Unknown registry key ... minecraft:reference`。替代写法是**直接写谓词 id 字符串**，与原版
   `data/minecraft/loot_table/blocks/glass.json` 的 `"condition": "minecraft:tool/can_silk_touch"`、
   `"terms": ["minecraft:tool/can_shear", "minecraft:tool/can_silk_touch"]` 一致：
   `{"type": "minecraft:any_of", "terms": ["fzsd:is_fake_player", "fzsd:is_shadow_player"]}`。
4. **登记表项改名**（本包未使用，供扩展包参考）：`block_state_property` → `match_block`；
   `value_check` 拆分为 `int_value_check` / `float_value_check`；新增 `enchantment_active_check`、
   `environment_attribute_check`。
5. 26.3 的 `loot_condition_type` 全量：`inverted`、`any_of`、`all_of`、`random_chance`、
   `random_chance_with_enchanted_bonus`、`entity_properties`、`killed_by_player`、`entity_scores`、
   `match_block`、`match_tool`、`table_bonus`、`survives_explosion`、`damage_source_properties`、
   `location_check`、`weather_check`、`time_check`、`int_value_check`、`float_value_check`、
   `enchantment_active_check`、`environment_attribute_check`。

以上 1–3 项由 `tools/fix_predicates.py`、`tools/fix_reference.py` 批量完成，共重写 30 个
advancement / predicate 文件。

## 三、命令变更核查（26.3 Command format）

26.3 调整了 `/item`、`execute if|unless items|slots`、`/give` 上限、`/spreadplayers` 安全落点、
`/swing`、`/publish` 等命令，其中 `/item` 与 `if items` 的槽位参数全面改为 **slot source**。
本包的 mcfunction 未使用上述受影响命令，因此无需改写；槽位字符串写法（`armor.chest`、`hotbar.4`、
`container.*`）在 26.3 仍然合法，等价于 `{"type": "minecraft:slot_range", "slots": "..."}`。

## 四、验证

在真实 26.3 服务端（Temurin JDK 25.0.5.1，`server-26.3.jar`，超平坦测试世界）实测：

| 项目 | 结果 |
| --- | --- |
| 全新世界加载发布包 | 数据包自动启用；仅 2 条 ERROR，均为 Carpet Mod 专用函数（`try_load_fzsd_score`、`settings_preset`），26.2 基线跑 3.4.0 时完全相同 |
| 注册表加载 | 无 `Registry loading errors`，686 个 mcfunction 无解析错误 |
| 模块装载 | `scoreboard objectives list` 共 60 个目标；`storage fzsd:install` 中 10 个模块 + `extra.bbl` 均为 `1b` |
| 版本迁移 | `3.4.0` → `3.5.0` 时 `need_update` 由 `1b` 自动归 `0b`，走 update 路径 |
| 谓词求值 | 主世界盔甲架命中 `fzsd:in_dimension_overworld`、不命中 `fzsd:in_dimension_the_nether`；矿车掉落物命中 `fzsd:sweeper/whitelist`、石头不命中（覆盖字符串引用、`nbt`、`minecraft:entity_type`、`any_of`） |
| 反向对照 | 同一份包放回 26.2 立刻出现 `No key condition` / `Not a json array` / `Unknown registry key ... minecraft:scores`，确认为 26.3 专用写法 |

## 五、已知问题（既有，非本次升级引入）

1. `data/admin.fzsd/` 同时存在 `function/` 与 `functions/` 两套目录，26.x 只读取 `function/`；
   `functions/` 那份为死代码，且内容与 `function/` 已分叉（`module/fake_player_prefix/on.mcfunction`
   前缀为「假的/挂机」而 `function/` 版为空串，config 值 true/false 相反）。本版本未改动，保留原样。
2. `data/fzsd/function/system/carpet/*` 依赖 Carpet Mod 的 `/carpet`、`/script` 命令，在纯原版服务端
   加载时会报 `Unknown or incomplete command`。26.2 版本行为一致。
