# 启动到主菜单的流程（与原版逐条对照）

原版在 `mainFRM_Load` 里做完整套启动，然后调 `MainMenu`。逐条对照如下：

| 步骤 | 原版（mainFRM_Load / MainMenu） | 本版 |
| --- | --- | --- |
| 1 | 显示窗口、初始化输入与音效 | `show_window` + `init_paths/lang_init/audio_init/touch_init/world_load` |
| 2 | 加载全部音效（`LoadAllSounds`） | `audio_init`，音效按需播放 |
| 3 | 播放 **BPCLogoSound**（`logo.wav`，10.75 秒），等它播完 | `narrate_start("sounds/logo.wav")` + 等播完（可按空格跳过） |
| 4 | 播放 **IntroSound**（`intro.wav` 合成语音），等它播完 | 原版的合成语音已按你的要求移除，改由读屏念同一段欢迎语与版权 |
| 5 | `waitForSpaceOrEnter()` 等玩家确认 | `wait_confirm()`（键盘或点屏） |
| 6 | **MainMenu**：`menu.wav` 报菜单名 + 5 个选项 | `music_play("sounds/menus.wav")` + 5 个选项（见下） |
| 7 | 选「开始」→ **难度菜单**（`menu_d1..d4`，4 档） | `choose_difficulty()` 4 档 |
| 8 | 难度选完 → `InitGame()` → 回到 mainFRM_Load 尾部：**播 `storyline.mp3`**，`waitForSpaceOrEnter()` 再进游戏 | `play_storyline()`：选完难度后播 8 分钟剧情（中文模式带时间轴字幕），按空格跳过 |
| 9 | 进入游戏：`StartMusic()` + `UnmuteSounds()` + `HasDoneInit = true` | `new_game_state()` + `play_game()`（背景音乐开、计时器复位） |

## 主菜单的项目（与原版一致）

原版 `menu_a1a|menu_a2|menu_a6|menu_a3|menu_a4` 共 5 项：

1. **Start new game**（游戏进行中则是 Resume game）
2. **Load game**
3. **Save game**（还没开局时按原版是「什么都不做」，本版同样静默忽略）
4. **Learn game sounds**
5. **Exit game**（原版退出前有确认，本版 `Are you sure you want to exit Treasure Hunt?`）

**注意**：之前我自作主张加进主菜单的「Instructions / Language / About」三项，按原版拿掉了，
现在只在**游戏内菜单（Esc）**里，不影响启动流程。

## 这一轮改掉的两个流程错误

1. **剧情放错了位置**：原来在启动时就播 8 分钟剧情（还没进菜单），原版是**选完难度、开始新游戏时**才播。
2. **主菜单项目与原版不符**：原来是 7 项（多了说明/语言/关于），现在是原版的 5 项。
