# 与原版逐方法对照

> ⚠️ **说明**：这张表是按「函数名 → 对应实现」拉出来的清单，只能证明「有对应物」，
> **不能证明行为一致**。真正的数值/条件核对见 `docs/behavior-audit.md`（读代码取数）。（原版 220 个方法，一行不落）

统计：**已实现 124**，部分实现 3，未实现 0，不适用 88（另有 4 个方法名与移植版同名，也已实现）。

状态说明：M=已实现（移植版里能一一对应到函数）；S=部分实现；G=未实现/本版无此机制；N/A=平台或工程样板层面的东西（注册表、DirectShow、WinForms、自动更新、注册码、数字发音拆包等）。

| 原版文件 | 方法 | 行 | 移植对应 | 状态 |
| --- | --- | --- | --- | --- |
| `th/Addendums.vb` | `WriteToClipboard` | 10 | N/A（产品 ID 复制） | N/A |
| `th/chall.vb` | `Activate` | 10 | guards_tick | M |
| `th/chall.vb` | `ChallDied` | 70 | guard_dies | M |
| `th/chall.vb` | `ChallHit` | 206 | guard_hurt | M |
| `th/chall.vb` | `ControlChall` | 222 | handle_control_input | M |
| `th/chall.vb` | `DetectCharForHit` | 278 | guard_shoot | M |
| `th/chall.vb` | `DoDoor` | 284 | guard_open_door | M |
| `th/chall.vb` | `DoIfBomb` | 389 | guard_bomb | M |
| `th/chall.vb` | `DoIfClosedDoor` | 407 | guard_open_door | M |
| `th/chall.vb` | `DoIfGLMissile` | 416 | missile_tick | M |
| `th/chall.vb` | `DoIfGRMissile` | 437 | missile_tick | M |
| `th/chall.vb` | `DoIfPoisoned` | 446 | g_gpoison 中毒结算 | M |
| `th/chall.vb` | `GetBlock` | 456 | blocked_cell() | M |
| `th/chall.vb` | `GetDoor` | 468 | cell() | M |
| `th/chall.vb` | `GetReadyForControl` | 482 | mcb_cast | M |
| `th/chall.vb` | `GetWhere` | 494 | audio.nvgt（sound_pool） | N/A |
| `th/chall.vb` | `hit` | 515 | guard_shoot / guard_spots_player | M |
| `th/chall.vb` | `init` | 654 | N/A（THF 单例） | N/A |
| `th/chall.vb` | `LoadSounds` | 670 | audio_init（音效池） | N/A |
| `th/chall.vb` | `method_0` | 680 | GTYPE_BRUTUS | M |
| `th/chall.vb` | `Move` | 694 | guard_patrol | M |
| `th/chall.vb` | `MoveWhileFight` | 787 | guard_chase | M |
| `th/chall.vb` | `ReturnToGame` | 829 | N/A（Brutus 换阶段） | N/A |
| `th/chall.vb` | `ScanForChar` | 850 | guards_tick 的 aware 判定 | M |
| `th/chall.vb` | `SetSoundPosition` | 858 | guard_sound_at / guard_beeps | M |
| `th/chall.vb` | `ShowChall` | 935 | N/A（守卫用数组、不写网格） | N/A |
| `th/chall.vb` | `ThrowBomb` | 951 | guard_bomb | M |
| `th/chall.vb` | `TurnIntoMaster` | 985 | guards_brutus_spawn | M |
| `th/chall.vb` | `UnloadSound` | 1034 | 音效池自动回收 | N/A |
| `th/chall.vb` | `UnloadSounds` | 1040 | 音效池自动回收 | N/A |
| `th/DXSound.vb` | `GetWhere` | 11 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `InitDX` | 41 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `LoadSound` | 50 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `LocaleNotify` | 58 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `PlayAroundCenter` | 95 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `PlaySound` | 126 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `ResetSoundCard` | 162 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `SetCoordinates` | 172 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `SetSoundPosition1` | 176 | audio.nvgt（sound_pool） | N/A |
| `th/DXSound.vb` | `smethod_0` | 257 | N/A（常量） | N/A |
| `th/DXSound.vb` | `smethod_1` | 275 | audio.nvgt（sound_pool） | N/A |
| `th/EllReg.vb` | `DeleteSubkey` | 10 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `DeleteValue` | 67 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `ReadRegistry` | 123 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `ReadRegistryGetAll` | 296 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `ReadRegistryGetSubkey` | 424 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegCloseKey` | 518 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegCreateKeyA` | 522 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegDeleteKeyA` | 526 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegDeleteValueA` | 530 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegEnumKeyA` | 534 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegEnumValueA` | 538 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegFlushKey` | 542 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegOpenKeyA` | 546 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegOpenKeyExA` | 550 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegQueryValueExA` | 554 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegSetValueExA` | 558 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `RegSetValueExA_1` | 562 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/EllReg.vb` | `WriteRegistry` | 565 | N/A（Windows 注册表，改用 preferences 目录） | N/A |
| `th/mainFRM.vb` | `New` | 25 | main() | M |
| `th/mainFRM.vb` | `disableGameLoop` | 41 | 主循环 wait() | M |
| `th/mainFRM.vb` | `enableGameLoop` | 45 | 主循环 | M |
| `th/mainFRM.vb` | `Timer1_Tick` | 49 | play_game() 循环 | M |
| `th/mainFRM.vb` | `waitForSpaceOrEnter` | 54 | wait_confirm() | M |
| `th/mainFRM.vb` | `sayDepth` | 60 | D 键 / 信息面板 | M |
| `th/mainFRM.vb` | `sayNumAlert` | 78 | report_alerts() | M |
| `th/mainFRM.vb` | `sayHealth` | 88 | report_health() | M |
| `th/mainFRM.vb` | `pauseOrUnpauseGame` | 103 | g_paused / 设置面板 | M |
| `th/mainFRM.vb` | `changeMusicVolume` | 116 | music_volume() | M |
| `th/mainFRM.vb` | `canTakeStep` | 147 | blocked_cell() / try_move() | M |
| `th/mainFRM.vb` | `canSwim` | 157 | handle_water_input() | M |
| `th/mainFRM.vb` | `AllThingReplace` | 168 | N/A（守卫不写网格） | N/A |
| `th/mainFRM.vb` | `Bomb` | 173 | use_weapon() 炸弹槽 | M |
| `th/mainFRM.vb` | `BThingReplace` | 193 | N/A（守卫不写网格） | N/A |
| `th/mainFRM.vb` | `BuildWalls` | 197 | mapdata（原版代码直接跑出） | M |
| `th/mainFRM.vb` | `BuyAmunition` | 565 | buy_ammo() / buy_panel() | M |
| `th/mainFRM.vb` | `ChangeSpeechRate` | 643 | 设置面板说明（由读屏控制） | S |
| `th/mainFRM.vb` | `CharDied` | 677 | die() | M |
| `th/mainFRM.vb` | `ControlPanelWork` | 754 | use_panel() / password_pad() / cheat_panel() | M |
| `th/mainFRM.vb` | `CountdownMachine` | 978 | tick_machine() | M |
| `th/mainFRM.vb` | `DepthDecrease` | 1021 | handle_water_input() 上浮 | M |
| `th/mainFRM.vb` | `DepthIncrease` | 1040 | handle_water_input() 下潜 | M |
| `th/mainFRM.vb` | `Determine` | 1061 | enter_cell() / try_move() | M |
| `th/mainFRM.vb` | `DisableInDemo` | 1419 | N/A（无演示版） | N/A |
| `th/mainFRM.vb` | `DoIfDemo` | 1430 | N/A（无演示版） | N/A |
| `th/mainFRM.vb` | `DoIfEscapingFromBomb` | 1442 | tick_escape()：炸机器后 90 秒内回起点 | M |
| `th/mainFRM.vb` | `DoIfInWater` | 1483 | tick_breath() | M |
| `th/mainFRM.vb` | `EMove_Tick` | 1506 | guards_tick() | M |
| `th/mainFRM.vb` | `EnableInFull` | 1518 | N/A（无演示版） | N/A |
| `th/mainFRM.vb` | `EndControl` | 1523 | release_control() | M |
| `th/mainFRM.vb` | `EndReflector` | 1549 | g_reflector_timer 到期 | M |
| `th/mainFRM.vb` | `ExitGame` | 1560 | 主菜单退出确认 | M |
| `th/mainFRM.vb` | `file_load_click` | 1571 | load_game() / 存档面板 | M |
| `th/mainFRM.vb` | `file_save_click` | 1825 | save_game() / 存档面板 | M |
| `th/mainFRM.vb` | `FindPassage` | 1938 | look_from() 报暗道 + 风声 | S |
| `th/mainFRM.vb` | `FireRemoteControlMissile` | 2043 | missile_launch() | M |
| `th/mainFRM.vb` | `GChangeSpeed` | 2069 | handle_missile_input() | M |
| `th/mainFRM.vb` | `GenerateMenu` | 2090 | menu_choose() / touch_select() | M |
| `th/mainFRM.vb` | `GenHealth` | 2132 | tick_supply() 刷回血包 | M |
| `th/mainFRM.vb` | `GetBGrid` | 2156 | orig_cell() | M |
| `th/mainFRM.vb` | `GetBlock` | 2160 | blocked_cell() | M |
| `th/mainFRM.vb` | `GetChall` | 2172 | guards_at() | M |
| `th/mainFRM.vb` | `GetChallBlock` | 2176 | guard_walkable() | M |
| `th/mainFRM.vb` | `GetChallID` | 2188 | guards_at() 返回索引 | M |
| `th/mainFRM.vb` | `GetDoor` | 2201 | cell() | M |
| `th/mainFRM.vb` | `GetDoorBlock` | 2209 | cell() | M |
| `th/mainFRM.vb` | `IsDoorInRange` | 2217 | adjacent_door_dir() | M |
| `th/mainFRM.vb` | `GetGrid` | 2255 | cell() | M |
| `th/mainFRM.vb` | `GetPassage` | 2259 | C_PASSAGE 判定 | M |
| `th/mainFRM.vb` | `GetPassageCurrent` | 2267 | C_PASSAGE 判定 | M |
| `th/mainFRM.vb` | `GetPassageEast` | 2274 | look_from() | M |
| `th/mainFRM.vb` | `GetPassageNorth` | 2304 | look_from() | M |
| `th/mainFRM.vb` | `GetPassageSouth` | 2334 | look_from() | M |
| `th/mainFRM.vb` | `GetPassageWest` | 2364 | look_from() | M |
| `th/mainFRM.vb` | `GExplodeMissile` | 2394 | missile_explode() | M |
| `th/mainFRM.vb` | `GoFight` | 2558 | guards_call_help() | M |
| `th/mainFRM.vb` | `HarmChall` | 2606 | guards_hurt_at()/guards_hurt_radius() | M |
| `th/mainFRM.vb` | `InitGame` | 2624 | new_game_state() + mapdata | M |
| `th/mainFRM.vb` | `InitializeComponent` | 2716 | show_window() | N/A |
| `th/mainFRM.vb` | `InitVars` | 2751 | new_game_state() | M |
| `th/mainFRM.vb` | `IsChall` | 2802 | guards_at() | M |
| `th/mainFRM.vb` | `LoadAllSounds` | 2811 | audio_init() | M |
| `th/mainFRM.vb` | `LockUnlockDoor` | 2876 | lock_door() | M |
| `th/mainFRM.vb` | `LookInDir` | 2899 | look_from() | M |
| `th/mainFRM.vb` | `LOUD` | 3111 | N/A（音量由音效池控制） | N/A |
| `th/mainFRM.vb` | `mainFRM_Closed` | 3131 | N/A | N/A |
| `th/mainFRM.vb` | `performActions` | 3135 | handle_discrete_keys() 等 | M |
| `th/mainFRM.vb` | `mainFRM_Load` | 3323 | main() + audio_init() + touch_init() | M |
| `th/mainFRM.vb` | `learnGameSounds` | 3455 | learn_sounds() | M |
| `th/mainFRM.vb` | `method_0` | 3683 | GTYPE_BRUTUS | M |
| `th/mainFRM.vb` | `isBlocked` | 3694 | blocked_cell() | M |
| `th/mainFRM.vb` | `missileCommand` | 3707 | handle_missile_input() | M |
| `th/mainFRM.vb` | `swim` | 3750 | handle_water_input() | M |
| `th/mainFRM.vb` | `MovePlayer` | 3801 | try_move() | M |
| `th/mainFRM.vb` | `MuteSounds` | 3858 | music_mute() | M |
| `th/mainFRM.vb` | `NLS` | 3874 | say() | M |
| `th/mainFRM.vb` | `NumWait` | 3888 | speech_tick() | M |
| `th/mainFRM.vb` | `OMove_Tick` | 3902 | guards_tick() | M |
| `th/mainFRM.vb` | `OOCD` | 3920 | N/A（原版内部状态检测） | N/A |
| `th/mainFRM.vb` | `OpenOrCloseDoor` | 3938 | toggle_door() | M |
| `th/mainFRM.vb` | `position` | 3966 | report_bearings() / nav_panel() | M |
| `th/mainFRM.vb` | `ProjectControl` | 4141 | mcb_cast() | M |
| `th/mainFRM.vb` | `ProjectNeedle` | 4187 | use_weapon() 毒针 | M |
| `th/mainFRM.vb` | `ReflectHit` | 4237 | player_hurt() | M |
| `th/mainFRM.vb` | `reg` | 4258 | N/A（无注册） | N/A |
| `th/mainFRM.vb` | `RemoteControlMissile` | 4262 | missile_tick() | M |
| `th/mainFRM.vb` | `ReportAmunition` | 4336 | report_ammo() | M |
| `th/mainFRM.vb` | `ReturnToStartingPoint` | 4376 | R 键 / 动作面板 | M |
| `th/mainFRM.vb` | `SayHasVisited` | 4399 | V 键 / 信息面板 | M |
| `th/mainFRM.vb` | `SayInventory` | 4414 | report_inventory() | M |
| `th/mainFRM.vb` | `SayLocation` | 4451 | report_coords() | M |
| `th/mainFRM.vb` | `ScanForItem` | 4472 | look_from() | M |
| `th/mainFRM.vb` | `SetC` | 4513 | sync_pos() | M |
| `th/mainFRM.vb` | `SetChalls` | 4525 | guards_spawn() | M |
| `th/mainFRM.vb` | `SetWeapon` | 4555 | give_weapon() | M |
| `th/mainFRM.vb` | `shoot` | 4570 | use_weapon() 枪 | M |
| `th/mainFRM.vb` | `ShootLaser` | 4606 | use_weapon() 激光 | M |
| `th/mainFRM.vb` | `ShutDown` | 4642 | N/A | N/A |
| `th/mainFRM.vb` | `snake` | 4659 | use_weapon() 剑（原版其实就是挥剑逻辑） | M |
| `th/mainFRM.vb` | `StartMusic` | 4675 | music_play() | M |
| `th/mainFRM.vb` | `updateFrame` | 4746 | play_game() | M |
| `th/mainFRM.vb` | `Stats` | 4788 | report_status() | M |
| `th/mainFRM.vb` | `StopMusic` | 4863 | music_stop() | M |
| `th/mainFRM.vb` | `StopTimer` | 4872 | N/A | N/A |
| `th/mainFRM.vb` | `SubHealth` | 4875 | player_hurt() | M |
| `th/mainFRM.vb` | `SwingSword` | 4881 | use_weapon() 剑 | M |
| `th/mainFRM.vb` | `keyDownDisabled` | 4907 | N/A（菜单阻塞主循环） | N/A |
| `th/mainFRM.vb` | `inMindOfGuard` | 4911 | g_control 判定 | M |
| `th/mainFRM.vb` | `SwitchToWeapon` | 4915 | select_weapon() | M |
| `th/mainFRM.vb` | `Sword` | 4959 | use_weapon() 剑 | M |
| `th/mainFRM.vb` | `TargetBeep` | 4977 | tick_target_beep() | M |
| `th/mainFRM.vb` | `ThingReplace` | 4998 | N/A（守卫不写网格） | N/A |
| `th/mainFRM.vb` | `TooCloseToMachine` | 5002 | enter_cell() 机器提示 | M |
| `th/mainFRM.vb` | `TSSRooms` | 5033 | radio() 剧情线 | S |
| `th/mainFRM.vb` | `TurnGMissile` | 5068 | handle_missile_input() | M |
| `th/mainFRM.vb` | `UnmuteSounds` | 5105 | music_full() | M |
| `th/mainFRM.vb` | `UseControler` | 5155 | 控制器件（原版主要为演示版判定） | S |
| `th/mainFRM.vb` | `UseReflector` | 5194 | use_weapon() 反射罩 | M |
| `th/mainFRM.vb` | `v1` | 5255 | N/A（VoiceNumber 拆出的数字发音，本版读数字） | N/A |
| `th/mainFRM.vb` | `v2` | 5266 | 同上 | N/A |
| `th/mainFRM.vb` | `v3` | 5303 | 同上 | N/A |
| `th/mainFRM.vb` | `v4` | 5327 | 同上 | N/A |
| `th/mainFRM.vb` | `v5` | 5351 | 同上 | N/A |
| `th/mainFRM.vb` | `v6` | 5366 | 同上 | N/A |
| `th/mainFRM.vb` | `v7` | 5388 | 同上 | N/A |
| `th/mainFRM.vb` | `v8` | 5416 | 同上 | N/A |
| `th/mainFRM.vb` | `v9` | 5435 | 同上 | N/A |
| `th/mainFRM.vb` | `VoiceNumber` | 5454 | say() 直接读数字 | N/A |
| `th/mainFRM.vb` | `Won` | 5489 | win_game() | M |
| `th/mainFRM.vb` | `getPageContent` | 5517 | N/A（自动更新已移除） | N/A |
| `th/mainFRM.vb` | `updateTo` | 5533 | N/A（自动更新已移除） | N/A |
| `th/mainFRM.vb` | `downloadUpdate` | 5545 | N/A | N/A |
| `th/mainFRM.vb` | `progressUpdated` | 5555 | N/A | N/A |
| `th/mainFRM.vb` | `downloadComplete` | 5564 | N/A | N/A |
| `th/mainFRM.vb` | `isUpdating` | 5581 | N/A | N/A |
| `th/modDirectShow.vb` | `LoadMP3` | 9 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `PauseMP3` | 29 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `PlayMP3` | 38 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `SetPlayBackBalance` | 47 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `SetPlayBackSpeed` | 56 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `SetPlayBackVolume` | 65 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `StopMP3` | 74 | audio.nvgt（音效池/音乐） | N/A |
| `th/modDirectShow.vb` | `TerminateEngine` | 84 | audio.nvgt（音效池/音乐） | N/A |
| `th/THConstVars.vb` | `GetTickCount` | 12 | N/A（常量） | N/A |
| `th/THConstVars.vb` | `handleException` | 15 | N/A（常量） | N/A |
| `th/THConstVars.vb` | `MWait` | 27 | N/A（常量） | N/A |
| `th/THConstVars.vb` | `smethod_0` | 34 | N/A（常量） | N/A |
| `th/THF.vb` | `init` | 7 | N/A（THF 单例） | N/A |
| `th/THReg.vb` | `GetProductID` | 11 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/THReg.vb` | `GetProductReg` | 33 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/THReg.vb` | `GetRegChar` | 61 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/THReg.vb` | `IsDiv` | 215 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/THReg.vb` | `RegGetAlpha` | 223 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/THReg.vb` | `ValRegString` | 251 | N/A（原版注册/产品 ID 机制，最新版已移除） | N/A |
| `th/My/MyProject.vb` | `Create__Instance__` | 60 | N/A（自动生成的工程样板） | N/A |
| `th/My/MyProject.vb` | `Dispose__Instance__` | 68 | N/A（自动生成的工程样板） | N/A |