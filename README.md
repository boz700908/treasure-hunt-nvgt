# Treasure Hunt — NVGT 重写版

把 2004 年的盲人音频游戏 **Treasure Hunt**（VB.NET，俯视射击，无图形）用
[NVGT](https://github.com/samtupy/nvgt)（AngelScript 音频游戏引擎）重写一遍。

- 原版：Treasure Hunt (C) 2002–2004 Munawar Bijani / BPCPrograms，GPL-3.0
- 引擎：NVGT (C) Sam Tupy
- 本版：GPL-3.0，见 `LICENSE`

## 三个核心改动

1. **朗读全部换成屏幕阅读器**：原版每一句提示都是录音；本版用 `speak()`（有屏幕阅读器走屏幕阅读器，没有则用 TTS）。
2. **真人录音保留**：原版剧情/无线电（`r1..r17.wav`）是真人配音，本版**照旧播放音频**；
   其余（开场版权、菜单、物品与状态提示）都是 2004 年的**合成语音**，全部删掉换成屏幕阅读器。
   中文模式下播放真人录音后会再朗读一遍**中文字幕**。逐条对照见 [`docs/narration-audio-check.md`](docs/narration-audio-check.md)。
3. **中英双语**：英文为原版语言且默认开启，可在主菜单 **Language / 语言** 切换，选择会记住。

## 启动流程（与原版一致）

1. 屏幕阅读器朗读开场版权信息 + 「按空格或回车继续」（触屏点一下也行）
2. 等你确认后才进主菜单 —— 中间不会有别的播报打断它
3. 主菜单：`menus.wav` 循环播放，方向键/滑动选项，回车/抬手确认

> 音频实现：**全工程不使用 NVGT 的 `sound` 对象**，音效、背景音乐、真人录音全部走 `sound_pool` 的槽位。
> 之前用 `sound` 对象播开场与循环音乐，播完/循环一次后游戏会卡死；换成槽位后播完自动回收。

## 地图与原版一致

地图不是重画的：原版把整张 400×400 基地写死在 `InitGame()` / `BuildWalls()` 里，
本项目用脚本把那两段代码抽出来单独运行，导出 `mapdata`（墙 5386、雷 23478、门 23）。
所以房间、走廊、门、雷区、金库/箱子/面板/机器的位置与原版**逐格相同**：

| 物件 | 坐标 |
| --- | --- |
| 克隆机器 | 2, 2 |
| 雷区控制中心 | 140, 70 |
| 金库 | 200, 70 |
| 箱子（钥匙） | 133, 20 |
| 控制面板 | 399, 399 |
| 起点 | 3, 103 |

## 玩法

| 按键 | 作用 |
| --- | --- |
| 方向键 | 走四个方向 |
| Shift + 方向键 | 用望远镜扫描 20 英尺（报“墙，3 英尺”这类） |
| 空格 | 使用当前武器 |
| 数字键 1–8 | 切换武器（枪 / 剑 / 毒针 / 激光 / 遥控导弹 / 反射罩 / 心灵控制 / 炸弹） |
| 回车 | 开关门 |
| Shift + 回车 | 用万能钥匙上锁 / 解锁 |
| T / L / I / H / P / S / A / B / C / V / Z / D | 方位 / 坐标 / 物品 / 生命 / 分数 / 状态 / 弹药 / 买弹药 / 警戒 / 是否来过 / 难度 / 深度 |
| R / F / Esc | 回起点 / 暂停 / 菜单 |
| 面板上再按 P | 输入作弊码（4 条原版作弊） |
| Ctrl+S / Ctrl+L | 存档 / 读档（3 个槽位） |

任务链：面板输入密码 `kill all! die!` → 箱子拿钥匙 → 金库取关机卡 → 回面板插卡（会被传送到最后一战）
→ 机器 180 秒关机 → 用炸弹炸掉；挡路的雷区要先炸掉控制中心（原版设定：雷区下面其实是水，
炸掉控制中心后整片雷区变成**深水**，要潜过去，深度 10 英尺以下守卫看不见你）。
最终战是 Brutus 三阶段（7000 / 7000 / 7500 血，第三阶段是一只老鼠），打完才能炸机器。

## 目录

| 文件 | 作用 |
| --- | --- |
| `main.nvgt` | 主流程、菜单、移动、望远镜、门、任务链、武器、导弹、心灵控制、存读档 |
| `world.nvgt` | 格子编码与地图加载 |
| `guards.nvgt` | 守卫 AI（巡逻 / 发现 / 召唤 / 开枪 / 丢雷 / 中毒 / 带钥匙） |
| `strings.nvgt` | 物件名、方位、剧情台词（含中文对照） |
| `lang.nvgt` | 中英词条表与模板 |
| `audio.nvgt` | 音效池、背景音乐、真人录音播放 + 字幕排队 |
| `mapdata` | 导出的 400×400 地图 |
| `sounds/` | 用到的音效 + 真人录音（`r1..r17.wav`、`intro.wav`） |
| `selftest*.nvgt` | 三个无头自检（地图 25 项 / 守卫 16 项 / 双语 17 项） |
| `docs/narration-audio-check.md` | 朗读音频与文本的逐条核对表 |
| `tools/` | Android 打包用的 aapt2 包装脚本、音频转录脚本 |

## 编译与运行

需要 NVGT（<https://nvgt.dev>，官方发行版见 GitHub Releases 的 `latest` 标签）。

```bash
# 直接运行脚本
nvgt main.nvgt

# 打成桌面发行包（资源会一起打包）
nvgt -c -p linux  main.nvgt     # → main.tar.gz
nvgt -c -p windows main.nvgt    # → main.exe（在 Windows 上）

# 安卓 APK
export ANDROID_HOME=/path/to/Android/Sdk
export PATH=/path/to/build-tools/<版本>:$PATH     # 需要 aapt2、zipalign、apksigner
nvgt -c -p android main.nvgt                    # → main.apk（arm64-v8a，自动自签名）
adb install main.apk
```

> 如果你用的 aapt2 版本较新，可能遇到 NVGT `aapt2 link` 传了空参数导致 `failed parsing input`。
> 把 `tools/aapt2` 放到 PATH 最前面（它过滤空参数后再调用真正的 aapt2）即可。

无头自检（服务器 / CI 没有声卡也能跑）：

```bash
SDL_VIDEODRIVER=dummy nvgt selftest.nvgt          # 地图与名称 25 项
SDL_VIDEODRIVER=dummy nvgt selftest_guards.nvgt   # 守卫与战斗 16 项
SDL_VIDEODRIVER=dummy nvgt selftest_lang.nvgt     # 中英双语 17 项
```

## 安卓触屏

手机上不用键盘也能玩：单指滑动走路、快速滑动词扫描、单击用武器、双击开关门、长按上锁，
双指左右滑换武器、双指点击开菜单、三指点击开信息面板；屏幕最下方 18% 是动作条（动作 / 扫描 / 门 / 更多），
不记手势也能玩完整局——菜单、存档位（1/2/3）、语言、买弹药、密码盘、作弊码全在里面。
面板密码与作弊码做成了**选项式**，安卓上不会弹系统键盘。
电脑上没有触屏也能用同一批面板：**F1 动作 / F2 信息 / F3 导航 / F4 武器 / F5 买弹药 / F6 设置**（面板同样支持方向键 + 回车）。详见 [`docs/gesture-design.md`](docs/gesture-design.md) 与 [`docs/touch-coverage.md`](docs/touch-coverage.md)。

## 输入诊断

如果手机上手势/点击没反应：进游戏菜单 → 设置 → **输入诊断**，它会播报
「触摸设备数 / 是否收到过原始触摸 / 鼠标是否可用 / 兜底是否在工作」。
触屏输入有两条路（原始触摸事件 + SDL 触摸转鼠标），两条互为兜底；面板 8 秒无输入也会提示一次。

## 其它细节

- **字幕与录音同时播放**：中文模式下，真人录音一开始就同步朗读中文字幕（不等录音播完，否则来不及听）。
- 主菜单还有 **Learn game sounds**（用原版真人录音讲解 + 逐个播放音效）和 **About**（重播开场版权录音）。
- 面板验证后按 P 可以输入原版 4 条作弊码。
- 不可能难度下守卫会记住你最后出现的位置并主动搜索走廊。
- 被心灵控制的守卫可以按空格开火，打到其他守卫。

原版的注册/演示版限制没有移植——原版最新版本本身已经移除了注册码，本版也不需要。

## 致谢

原版 Treasure Hunt 由 Munawar Bijani 编写，剧情配音 Philip Bennefall，音乐 Kelly Sapergia；
NVGT 引擎由 Sam Tupy 等人开发。音效与真人录音沿用原版素材（GPL-3.0）。
