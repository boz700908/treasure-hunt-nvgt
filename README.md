# Treasure Hunt — NVGT 重写版

原版 *Treasure Hunt*（C) 2002–2004 Munawar Bijani / BPCPrograms，GPL-3.0，
是 2004 年用 VB.NET 写的**俯视射击音频游戏**（无图形，全靠声音）。
本工程用 [NVGT](https://github.com/samtupy/nvgt)（AngelScript 引擎）把它重写一遍。

> **最重要的一条改动**：原版**所有提示语都是录音**（`sounds/narratives/*.wav`、`r1..r18.wav`、`nums/*.wav`，共 139+18 个文件）。
> 本版把每一句朗读都换成**文本 + 屏幕阅读器**（`speak()` 优先走当前屏幕阅读器，没有就退回 TTS），
> 只保留非语音的音效与音乐 wav。

## 目录结构

| 文件 | 作用 |
| --- | --- |
| `main.nvgt` | 入口、菜单、游戏主循环、移动、望远镜、门、任务链、武器、存档 |
| `world.nvgt` | 格子编码常量、地图加载、格子查询（原版编码，一格一码） |
| `strings.nvgt` | **全部朗读文本**：物件名、方位、状态、买卖弹药、剧情无线电 r1–r18 |
| `guards.nvgt` | **守卫 AI**（原版 `chall.vb` 的移植）：巡逻、发现、召唤、开枪、丢雷、带钥匙、前后提示音 |
| `audio.nvgt` | 音效池（sound_pool）与背景音乐，无音频设备时自动降级不崩 |
| `selftest.nvgt` | 无音频环境下验证地图/名称/方位/门/雷区（25 项检查） |
| `selftest_guards.nvgt` | 无头验证守卫 AI（16 项检查：生成/巡逻/发现/交火/死亡/钥匙/武器伤害） |
| `map.txt` | 400×400 地图，**由原版 VB 源码直接跑出来**（见下） |
| `lang.nvgt` | 中英双语词条表（163 条）与模板替换，英文始终保留 |
| `selftest_lang.nvgt` | 无头验证双语切换（17 项） |
| `sounds/` | 原版音效与音乐（已裁剪到实际用到的 46 个，不含被替换掉的朗读语音） |
| `.nvgtrc` | 打包配置：应用名、包名 `io.github.boz700908.treasurehuntnvgt`、版本 |

## 地图怎么来的（关键）

原版地图不是资源文件，而是 `mainFRM.vb` 里 `InitGame()` + `BuildWalls()` 用几百行硬编码坐标画出来的。
本工程没有手工重画，而是把这两段代码抽出来单独跑：

```
/root/th-mapgen/gen.py      # 从反编译的 mainFRM.vb 抽出 InitGame/BuildWalls → mapgen.vb
                            #   去掉 DXSound/DoEvents/StartMusic 调用，把 VBMath/Conversion 换成 System.Math
mono mapgen.exe             # 在 Linux 上跑出 map.txt + points.txt
```

跑出来的关键坐标（与原版完全一致）：

| 物件 | 坐标 |
| --- | --- |
| 克隆机器 | 2, 2 |
| 雷区控制中心 | 140, 70 |
| 金库（vault） | 200, 70 |
| 装钥匙的箱子 | 133, 20 |
| 控制面板 | 399, 399 |
| 玩家起点 | 3, 103 |
| 最后一战传送点 | 10, 110 |

地图统计：墙 5386、雷 23478、门 23（含锁门），另有暗道、水、激光枪、反射器、导弹等格子。

格子编码沿用原版（`IStuff = 5`）：6 金库、7 墙、8 箱子、9 面板、10 守卫、12 水、13 激光枪、
17 雷、18 雷区控制、19 雷区守卫、20 反射器、21 机器、23 暗道、24 关着的门、25 开着的门、26 锁着的门…

## 玩法（与原版一致）

- **方向键**走四个方向；**Shift+方向键**用 Audient 望远镜扫 20 英尺，报出“墙，3 英尺”这种句子。
- **Enter** 开关身边的门；**Shift+Enter** 用万能钥匙上/解锁。
- **空格**使用当前武器，**数字键 1–7** 换武器，**A** 报弹药，**B** 买弹药。
- **T** 报金库/面板/机器/雷区控制的距离与方位，**L** 报坐标，**I** 报物品，**H** 报血，
  **P** 报分数（站在面板上则改为使用面板），**S** 全状态，**C** 守卫警戒数，**V** 是否来过，**Z** 难度。
- **R** 回到起点，**F** 暂停，**Esc** 菜单，**Ctrl+S / Ctrl+L** 存/读档。

任务链：密码 `kill all! die!` 通过面板验证 → 到 133,20 的箱子拿钥匙 → 到 200,70 的金库取关机卡 →
回面板插卡（同时被传送到最后一战位置）→ 机器 180 秒关机 → 用炸弹炸掉机器（距离 ≤3）。
雷区挡路时，先炸掉 140,70 的雷区控制中心。

## 汉化（中英双语）

`lang.nvgt` 里放着一张 163 条的词条表：所有朗读都先经过 `say()`/`say_seq()` 查表，
由数字拼出来的句子（“生命值 350 点”“墙，7 英尺”）用 `T(英文, 中文)` 在拼句处选择。
主菜单里新增 **Language / 语言** 一项，选完立刻生效并写入偏好目录的 `lang.txt`，下次启动保持。
默认仍是英文（原版语言），随时可以切回来——**英文一个字都没删**。

自检：`SDL_VIDEODRIVER=dummy nvgt selftest_lang.nvgt` → 17 项全 PASS。

## 编译与运行

NVGT 官方提供由最新源码构建的发行版（GitHub Releases `latest` 标签）：

```
# Linux
curl -L -o nvgt.tar.gz https://github.com/samtupy/nvgt/releases/download/latest/nvgt_0.90.0_dev.tar.gz
tar xzf nvgt.tar.gz && ./nvgt -c -p linux main.nvgt      # 产出 main.tar.gz（可执行包）
./nvgt main.nvgt                                        # 直接跑脚本（需要 NVGT 的 include 目录）
```

Windows 上装 NVGT 后双击 `main.nvgt` 即可运行，或用“compile script”生成 exe。
`mapdata` 与 `sounds/` 通过 `#pragma asset` 打进产物，桌面上会解包到可执行文件旁边。

### Android

```
export ANDROID_HOME=/path/to/Android/Sdk
export PATH=/path/to/build-tools/XX:$PATH        # 需要 aapt2 / zipalign / apksigner
nvgt -c -p android main.nvgt                      # 产出 main.apk（arm64-v8a，自动自签名）
adb install main.apk
```

**踩坑**：NVGT 0.90.0-dev 在 `aapt2 link` 参数里塞了一个空参数，新版 aapt2（2.20）会把它当成
“打不开的输入文件”而报 `failed parsing input`。解决办法是放一个包装脚本到 PATH 最前面，
把空参数过滤掉再调用真正的 aapt2（见本仓库 `tools/aapt2`，同样适用于 CI）。

## 目录之外：地图数据怎么来的

无音频设备的环境（服务器/CI）可以跑自检：

```
SDL_VIDEODRIVER=dummy nvgt selftest.nvgt && cat selftest.txt   # 应为 25 PASS / 0 FAIL
```

## 守卫 AI（移植自 chall.vb）

- 120 名守卫随机分布在全图可走格子上；**第 5 名（索引 4）钉在 40,178 并带万能钥匙**，杀掉他得到万能钥匙。
- 发现玩家 = `|dx| <= DetectRange` 且 `|dy| <= DetectRange`（方形范围）；难度 1 用 1 格，难度 2 以上用 2 格。
- 发现后一半概率只响**红色警戒**，一半概率直接**“抓住你了”**（随机 caught1–5），进入战斗、警戒数 +1，
  并按难度（`2×难度`，难度 3 以上 `3×难度`）把其他守卫瞬移到玩家四邻（原版 GoFight）。
- 战斗中每 0.5–1.5 秒开一枪：普通守卫 1–50 伤害、Brutus 1–150；有八分之一概率改扔炸弹（30–50）。
  追丢玩家 20+10×难度 拍后冷静下来，警戒数 -1。
- 玩家必须站在**同一格**才能命中：枪 11–15、激光 11–110、剑 5–10（一半概率挥空）、炸弹半径 2 造成 60。
- 反射罩（槽位 6）开启后 30 秒内免疫子弹。
- 声音定位全部走 `sound_pool` 2D；另外每 0.9 秒给最近的战斗守卫发一次前后提示音
  （敌人在北边用高音 `beep.wav`，南边用低音 `fbeep.wav`，同一行用 `lastbeep.wav`），对应原版 SetSoundPosition 的设计。

## 目前完成度

已完成：地图、移动与碰撞、望远镜扫描（含“守卫，N 英尺”）、门开关/上锁、任务链
（面板密码/箱子/金库/插卡/机器倒计时/炸机器）、雷区与雷区控制中心、**守卫 AI 与战斗**、
反射罩、武器与弹药、基础音效与音乐、存读档、主菜单与游戏内菜单、全量朗读替换。
自检：`selftest.nvgt` 25 项 + `selftest_guards.nvgt` 16 项全 PASS。

**尚未移植**（下一阶段）：
1. 心灵控制（MCB，槽位 7）：控制守卫、按 R 让他站到你身边、Enter 让他开门。
2. 遥控导弹（槽位 5）的操控与引导音。
3. 游泳（水深、憋气掉血、上浮休息；深度 ≥10 时守卫看不见你）。
4. Brutus 的最终战三段（HasKilledBrutus / Brutus2 / Mouse → Won）。
5. 毒针（槽位 3 原本是毒针，本版槽位 3 直接给了激光；毒针的持续掉血未做）。
6. 买弹药的定价与补给室（原版 `BuyAmunition` / `SupplyRoomX/Y`）、`V` 已访问记录、分数细节。

## 已知限制

- 安卓版本只做了「能编译出可安装的 APK」的验证（服务器无安卓设备/屏幕阅读器实测）：
  资源（`mapdata`、`sounds/`）已打进 APK 的 `assets/`，路径走 NVGT 的 SDL 虚拟文件系统，
  但**实机首次运行需要你自己确认**。
- 心灵控制（MCB）、遥控导弹操控、毒针持续掉血、买弹药定价与补给室、`V` 已访问记录仍未做。

## 许可证

原版 GPL-3.0，本重写沿用 GPL-3.0。原版代码与素材版权归 Munawar Bijani / BPCPrograms；
NVGT 引擎与标准 include 版权归 Sam Tupy，按 NVGT 的 zlib 风格许可使用。
