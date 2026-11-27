# FZ生存数据包 v3.5.0

为FZ服务器写的Minecraft生存辅助数据包。

> [下载 v3.5.0](https://github.com/mcxiaochenn/fz-survival-datapack-maintained/releases/tag/v3.5.0)

## 维护与授权

本仓库是经原作者 Harvey_Husky（延皓）明确授权的二次维护与发布版本，非原作者官方仓库。

- 上游项目：[harvey-husky/fz-survival-datapack](https://gitee.com/harvey-husky/fz-survival-datapack)
- 原始许可证：[FZSD许可协议](LICENSE)，其中的作者署名和开源要求均完整保留
- 当前维护版本：v3.5.0，支持 Minecraft Java Edition 26.3

## 安装教程

1. 兼容性
     - `数据包 v3.5.0` 支持 `Minecraft Java Edition 26.3`
     - 本版本不兼容 26.2 及更早版本（需要 26.2 请使用 [v3.4.0](https://github.com/mcxiaochenn/fz-survival-datapack-maintained/releases/tag/v3.4.0)）
2. **从 v3.4.0（26.2）升级**：直接替换 `world/datapacks` 中的数据包并执行 `reload`，数据包会检测到版本变化并自动重装各模块，已有的模块安装配置会保留
3. **升级已有存档前请先完整备份。** Minecraft 26.1 起会升级世界存储格式，数据包会保留既有的 FZ 计分板、配置和玩家统计。
4. 前往[发行页面](https://github.com/mcxiaochenn/fz-survival-datapack-maintained/releases)下载对应 MC 版本的数据包
5. 将数据包 `zip` 文件放入 `world/datapacks` 中（在客户端位于 `.minecraft/saves/<存档名>/datapacks`）
6. （可选）下载并安装 Carpet Mod
7. （可选）从数据包 `zip` 文件的 `scripts` 目录中解压 `.sc` 文件，将其放入 `world/scripts` 中（在客户端位于 `.minecraft/saves/<存档名>/scripts` ）
    - **注意：如果未正确安装该脚本，数据包会强制禁用 carpet mod 的 `player` 命令以避免假人污染记分板，需要在安装好脚本后手动启用 `player` 命令**
8. 执行 `reload` 指令（或重新打开存档；在一些第三方服务端中可能需要改为`/minecraft:reload`）
## 功能

### 交互器

- 抬头90°并蹲起，或执行 `/trigger fzsd.module.interactor.trigger` 指令唤出交互器

### 计分板

- 提供下列计分板：

  | 默认名称 |                     计分板 ID                     |
  | :------: | :----------------------------------------------: |
  |   总览   |      fzsd.module.scoreboard.display.general      |
  |  活跃度  |    fzsd.module.scoreboard.display.activation     |
  | 飞行距离 | fzsd.module.scoreboard.display.aviating_distance |
  |  抖M榜   |   fzsd.module.scoreboard.display.damage_taken    |
  |  死亡榜  |    fzsd.module.scoreboard.display.death_count    |
  |  挖掘榜  |     fzsd.module.scoreboard.display.dig_count     |
  |  钓鱼榜  |   fzsd.module.scoreboard.display.fishing_count   |
  |  击杀榜  |    fzsd.module.scoreboard.display.kill_count     |
  |  放置榜  |  fzsd.module.scoreboard.display.placement_count  |
  |  交易榜  |    fzsd.module.scoreboard.display.trade_count    |

- 兼容[破基岩榜Mod](https://gitee.com/harvey-husky/yh-bbl)
  - 安装该Mod后，使用连点器破基岩，破基岩榜将自动显示在交互器页面

  | 默认名称 |                     计分板 ID                     |
  | :------: | :----------------------------------------------: |
  | 破基岩榜 |fzsd.module.scoreboard.display.bedrock_broken_count|

- 系统总览计分板：`fzsd.module.scoreboard.assign.general`
  - 可以在在此记分板修改总分数据，下次加分时会刷新显示分数
  - 总计分项名称对照表：

  |   默认名称   |                    player ID                    |
  |  :------:  | :----------------------------------------------: |
  |  总活跃时间  |    fzsd.module.scoreboard.total.activation     |
  |  总飞行距离  | fzsd.module.scoreboard.total.aviating_distance |
  |  总受伤害数  |   fzsd.module.scoreboard.total.damage_taken    |
  |   总死亡数   |    fzsd.module.scoreboard.total.death_count    |
  |   总挖掘数   |     fzsd.module.scoreboard.total.dig_count     |
  |   总钓鱼数   |   fzsd.module.scoreboard.total.fishing_count   |
  |   总击杀数   |    fzsd.module.scoreboard.total.kill_count     |
  |   总建造数   |  fzsd.module.scoreboard.total.placement_count  |
  |   总交易数   |    fzsd.module.scoreboard.total.trade_count    |

### 地毯脚本

- 如果你不知道 Carpet Mod 或 Carpet 脚本，请忽略本节
- 需要安装 Carpet Mod
- 从数据包 `zip` 文件的 `scripts` 目录中解压 `.sc` 文件，将其放入 `world/scripts` 中（在客户端位于 `.minecraft/saves/<存档名>/scripts` ）
- **注意：如果未正确安装该脚本，数据包会强制禁用 carpet mod 的 `player` 命令以避免假人污染记分板，需要在安装好脚本后手动启用 `player` 命令**
- 脚本：
  - `fzsd_score.sc`：
    - 可避免Carpet假人污染计分板
    - 可以标记哪些玩家是假人
    - 子命令（ `/fzsd_score <子命令>` ）：
      - ***使用前请务必备份存档！请报告不符预期的结果***
      - ***使用前请务必备份存档！请报告不符预期的结果***
      - ***使用前请务必备份存档！请报告不符预期的结果***
      - `recalculate`：重新计算所有计分板总分
      - `recalculate <scoreboardID>`：重新计算该计分板总分
      - `set <player> <scoreboardID> <score>`：设置该玩家该计分板的分数
      - `reset <player>`：重置该玩家的所有分数
      - `reset <player> <scoreboardID>`：重置该玩家该计分板的分数
      - `restore player <玩家名> <计分板ID>`：恢复该玩家的该计分板分数
      - `restore player <玩家名>`：恢复该玩家的所有计分板分数
      - `restore whitelist <计分板ID>`：恢复所有白名单玩家的该计分板分数
      - `restore whitelist`：恢复所有白名单玩家的所有计分板分数
        - *副作用：恢复完成后玩家会被放置在出生点，请确保出生点完全安全*
      - `commandPlayer <permissionType>`：设置player命令权限类型

### 幻翼预警

- 首次使用需要先睡一觉

### 管理员

- 使用`/function admin.fzsd:admin`命令管理（安装、卸载等）各模块
- 开启权限限制后，权限tag为``

### 其他

- 扫地机
- 获取当前维度和坐标（以及对应的主世界、下界坐标）（私信/广播）
- 获取上次死亡维度和坐标（私信）
- 获取上次穿出的下界传送门坐标（私信/广播）
- 获取上个重生点维度和坐标（私信）

## 开发者相关

- 见[开发文档](/DEVDOC.md)
