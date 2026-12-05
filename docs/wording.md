# 用词对齐原版（英文不改，中文跟风格）

原则：**英文尽量用原版原话**，能不改就不改；中文按原版的语体翻（短句、第二人称、少形容词）。

## 一、直接取自原版源码的字符串（原样使用）

| 场景 | 英文（原版原话） | 中文 |
| --- | --- | --- |
| 胜利 | `Congratulations, you win!`（原版 `Won()` 的 MsgBox） | 恭喜，你赢了！ |
| 退出确认 | `Are you sure you want to exit Treasure Hunt?`（原版 `ExitGame`） | 确定要退出寻宝行动吗？ |
| 控制面板提示 | `You may begin typing into the panel. Press Escape if you wish not to enter any sequences into the panel.`（原版 InputBox 提示；本版改成密码盘，语气保留） | 可以开始在面板上输入；不想输入就按 Esc 退开。 |
| 面板标题 | `Control Panel Keypad`（原版 InputBox 标题） | 控制面板键盘 |
| 作弊说明 | `All cheats must be entered by pressing P at the control panel.`（原版 `cheats.txt`） | 作弊码必须在控制面板上按 P 输入。 |
| 版本行 | `Treasure Hunt version 4`（开场录音） | 寻宝行动 第四版 |

## 二、按原版朗读文件名还原的名词（扫描/撞墙时的播报）

原版这些提示都是录音，文件名就是语义，本版用同样的词、不加句号：

| 原版录音 | 英文 | 中文 |
| --- | --- | --- |
| `nwall.wav` | `wall` | 墙 |
| `ncdoor.wav` | `closed door` | 关着的门 |
| `nodoor.wav` | `open door` | 开着的门 |
| `ncldoor.wav` | `locked door` | 锁着的门 |
| `nnothing.wav` | `nothing` | 没有 |
| `nchest.wav` | `chest` | 箱子 |
| `nvault.wav` | `vault` | 金库 |
| `npanel1.wav` | `control panel` | 控制面板 |
| `nmachine.wav` | `cloning machine` | 克隆机器 |
| `nmine.wav` / `ncmine.wav` / `ngmine.wav` | `mine` / `mine control` / `mine guard` | 地雷 / 雷区控制 / 雷区守卫 |
| `nlaser.wav` | `laser` | 激光 |
| `nreflector.wav` | `reflector` | 反射罩 |
| `nmissile.wav` / `nrmissile.wav` / `nglmissile.wav` | `missile` / `remote missile` / `guided missile` | 导弹 / 遥控导弹 / 制导导弹 |
| `nguard.wav` / `ngkey.wav` | `guard` / `key guard` | 守卫 / 带钥匙的守卫 |
| `nbrutus.wav` / `nmouse.wav` | `Brutus` / `mouse` | 布鲁图斯 / 老鼠 |
| `nbomb.wav` / `nwater.wav` / `nsnake.wav` | `bomb` / `water` / `snake` | 炸弹 / 水 / 蛇 |
| `ntfeet.wav` | `feet` | 英尺 |
| `nno.wav` / `nyes.wav` | `no` / `yes` | 否 / 是 |
| `neast/north/south/west.wav` | `east` / `north` / `south` / `west` | 东 / 北 / 南 / 西 |

## 三、武器名照说明书（含原版拼写）

| 槽 | 英文（原版说明书） | 中文 |
| --- | --- | --- |
| 1 | `Gun` | 手枪 |
| 2 | `Sword` | 剑 |
| 3 | `Poisoned Needles` | 毒针 |
| 4 | `Laser Gun` | 激光枪 |
| 5 | `Remote Controled Missile Launcher`（原版把 controlled 拼成 controled） | 遥控导弹发射器 |
| 6 | `Bullet Reflector` | 子弹反射罩 |
| 7 | `Mental Capacity Breacher` | 心灵突破器 |
| 8 | `Bombs` | 炸弹 |
| 买弹药菜单 | `Buy Amunition`（原版说明书的拼写） | 买弹药 |

## 四、原版没有、本版新增的界面文字

菜单、面板、设置、密码盘这些是重写时新增的（原版靠键盘 + 录音，没有这些界面），
英文用**最短的祈使/名词式**（`Actions`、`Navigation`、`Buy Amunition`、`Back`、`Confirm`、`Cancel`），
中文对应两到四个字，不加“请”“您”。

## 五、剧情台词

`r1..r17.wav` 与 `intro.wav` 的英文是**按录音逐字校对**的（见 `docs/narration-audio-check.md`），
中文按录音内容翻，保留原话的口语感（例如 r6「Holy hell, Munawar! Take cover!」→「我的天，穆纳瓦！找掩体！」）。

## 六、按音频实际朗读对齐的第二批（2026-12-05）

### 已按音频改写的播报

| 场景 | 原版音频 | 现在说的英文 |
| --- | --- | --- |
| 导航 T | `npos*.wav`（ASR 得到 “the mind control center is to the …”） | `The vault is to the northeast, 120 feet away.`（The X is to the Y 句式） |
| 物品 I | `i.wav` = “inventory listing.” | 先念 `inventory listing.`，再逐项报 |
| 是否来过 V | `nyes.wav` / `nno.wav` | 只念 `yes` / `no` |
| 血量/弹药/警戒/深度 | 原版只念数字（`VoiceNumber`）+ `ntfeet` | 保留极短标签 + 数字（纯数字离开上下文没意义，这是必要的补充） |
| 主菜单 | `menu_a1/a2/a4`（真人录音） | `Start new game` / `Load saved game` / `Exit game` |
| 游戏内菜单 | `menu_a1a` = “resume game” | `Resume game` |
| 难度 | `menu_d1..d4` | `Easy` / `Moderate` / `Moderately Impossible` / `Impossible` |

### 关于合成语音那批（说明）

`npos*`、`nstatus*`、`nbuyamunition*` 这批是 2004 年的**合成语音**，用 faster-whisper 的 tiny/base/small 三种模型转录，
只有个别能听清（例如 `i.wav` = “inventory listing.”、`npos1.wav` = “the mind control center is to the …”），
其余出来是乱码（TTS 在 2004 年的采样与韵律对 ASR 很不友好）。
所以这几处采用「**能听清的部分照抄，听不清的按同一句式重建**」的办法，并在上表标明。
如果你手上有这几句的原文（或能听一遍），发我，我逐条替换成逐字一致。
