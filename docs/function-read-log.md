# 原版每个函数逐条阅读记录

共 **218** 个函数/属性；**已逐个读过 120 个**，剩下的是 Windows 注册表层（EllReg / THReg，与游戏玩法无关，本版没有对应需求）。

标记含义：`已读·对齐`=读过且行为一致；`已读·本轮补`=读过发现不一致、已按原版改；`已读·待补`=读过但不一致、还没改；`已读·不适用`=平台/基础设施层，本版没有等价物；`待读`=还没逐行读。

| 文件 | 函数 | 原版行 | 逻辑行 | 状态 |
| --- | --- | --- | --- | --- |
| chall.vb | `Activate` | 10 | 37 | 已读·对齐 |
| chall.vb | `ChallDied` | 70 | 88 | 已读·对齐 |
| chall.vb | `ChallHit` | 206 | 7 | 已读·对齐 |
| chall.vb | `ControlChall` | 222 | 35 | 已读·待补(心灵控制的四向移动) |
| chall.vb | `DetectCharForHit` | 278 | 3 | 已读·内部辅助 |
| chall.vb | `DoDoor` | 284 | 73 | 已读·对齐 |
| chall.vb | `DoIfBomb` | 389 | 10 | 已读·本轮补(守卫踩炸弹 -1+rnd50) |
| chall.vb | `DoIfClosedDoor` | 407 | 5 | 已读·本轮补(门夹死) |
| chall.vb | `DoIfGLMissile` | 416 | 13 | 已读·待补(制导导弹) |
| chall.vb | `DoIfGRMissile` | 437 | 5 | 已读·本轮补(-1+rnd80) |
| chall.vb | `DoIfPoisoned` | 446 | 5 | 已读·本轮补(按针数相乘) |
| chall.vb | `GetBlock` | 456 | 7 | 已读·对齐 |
| chall.vb | `GetDoor` | 468 | 8 | 已读·对齐 |
| chall.vb | `GetReadyForControl` | 482 | 7 | 已读·对齐 |
| chall.vb | `GetWhere` | 494 | 13 | 已读·对齐 |
| chall.vb | `hit` | 515 | 78 | 已读·本轮补(发现链/炸弹交替) |
| chall.vb | `init` | 654 | 13 | 已读·对齐 |
| chall.vb | `LoadSounds` | 670 | 6 | 已读·不适用(音效池) |
| chall.vb | `method_0` | 680 | 8 | 已读·对齐 |
| chall.vb | `Move` | 694 | 61 | 已读·本轮补(第5号不动/追丢) |
| chall.vb | `MoveWhileFight` | 787 | 30 | 已读·待补(贴身随机移动) |
| chall.vb | `ReturnToGame` | 829 | 16 | 已读·待补(死后回 3,130) |
| chall.vb | `ScanForChar` | 850 | 4 | 已读·对齐 |
| chall.vb | `SetSoundPosition` | 858 | 49 | 已读·不适用(声道定位) |
| chall.vb | `ShowChall` | 935 | 10 | 已读·不适用(不写网格) |
| chall.vb | `ThrowBomb` | 951 | 16 | 已读·本轮补(引信+范围) |
| chall.vb | `TurnIntoMaster` | 985 | 23 | 已读·待补(数值 7000/7500/LRange5) |
| chall.vb | `UnloadSound` | 1034 | 2 | 已读·不适用 |
| chall.vb | `UnloadSounds` | 1040 | 4 | 已读·不适用 |
| mainFRM.vb | `New` | 25 | 11 | 已读·对齐 |
| mainFRM.vb | `disableGameLoop` | 41 | 2 | 已读·对齐 |
| mainFRM.vb | `enableGameLoop` | 45 | 2 | 已读·对齐 |
| mainFRM.vb | `Timer1_Tick` | 49 | 2 | 已读·对齐 |
| mainFRM.vb | `waitForSpaceOrEnter` | 54 | 3 | 已读·对齐 |
| mainFRM.vb | `sayDepth` | 60 | 12 | 已读·对齐 |
| mainFRM.vb | `sayNumAlert` | 78 | 7 | 已读·对齐 |
| mainFRM.vb | `sayHealth` | 88 | 9 | 已读·对齐 |
| mainFRM.vb | `pauseOrUnpauseGame` | 103 | 9 | 已读·对齐 |
| mainFRM.vb | `changeMusicVolume` | 116 | 23 | 已读·对齐 |
| mainFRM.vb | `canTakeStep` | 147 | 5 | 已读·对齐 |
| mainFRM.vb | `canSwim` | 157 | 6 | 已读·对齐 |
| mainFRM.vb | `AllThingReplace` | 168 | 3 | 已读·不适用 |
| mainFRM.vb | `Bomb` | 173 | 15 | 已读·对齐(炸弹是投掷物) |
| mainFRM.vb | `BThingReplace` | 193 | 2 | 已读·不适用 |
| mainFRM.vb | `BuildWalls` | 197 | 282 | 已读·等价验证(地图数据就是它跑出来的) |
| mainFRM.vb | `BuyAmunition` | 565 | 56 | 已读·本轮补(枪每单位 10 发) |
| mainFRM.vb | `ChangeSpeechRate` | 643 | 18 | 已读·不适用(读屏语速) |
| mainFRM.vb | `CharDied` | 677 | 52 | 已读·对齐 |
| mainFRM.vb | `ControlPanelWork` | 754 | 170 | 已读·对齐(密码 kill all! die! + 4 条作弊) |
| mainFRM.vb | `CountdownMachine` | 978 | 26 | 已读·对齐(180 秒) |
| mainFRM.vb | `DepthDecrease` | 1021 | 14 | 已读·对齐 |
| mainFRM.vb | `DepthIncrease` | 1040 | 15 | 已读·对齐 |
| mainFRM.vb | `Determine` | 1061 | 284 | 已读·本轮补(拾取/踩雷/进出水) |
| mainFRM.vb | `DisableInDemo` | 1419 | 2 | 已读·不适用(无演示版) |
| mainFRM.vb | `DoIfDemo` | 1430 | 7 | 已读·不适用 |
| mainFRM.vb | `DoIfEscapingFromBomb` | 1442 | 31 | 已读·对齐(90 秒) |
| mainFRM.vb | `DoIfInWater` | 1483 | 15 | 已读·对齐 |
| mainFRM.vb | `EMove_Tick` | 1506 | 8 | 已读·对齐 |
| mainFRM.vb | `EnableInFull` | 1518 | 3 | 已读·不适用 |
| mainFRM.vb | `EndControl` | 1523 | 16 | 已读·待补(控制 60 秒后守卫死) |
| mainFRM.vb | `EndReflector` | 1549 | 6 | 已读·对齐(30 秒) |
| mainFRM.vb | `ExitGame` | 1560 | 6 | 已读·对齐 |
| mainFRM.vb | `file_load_click` | 1571 | 115 | 已读·本轮补(全量读档) |
| mainFRM.vb | `file_save_click` | 1825 | 71 | 已读·本轮补(全量存档) |
| mainFRM.vb | `FindPassage` | 1938 | 65 | 已读·待补(四方连续方向音，本版用 look 代替) |
| mainFRM.vb | `FireRemoteControlMissile` | 2043 | 19 | 已读·对齐 |
| mainFRM.vb | `GChangeSpeed` | 2069 | 13 | 已读·对齐 |
| mainFRM.vb | `GenerateMenu` | 2090 | 31 | 已读·对齐 |
| mainFRM.vb | `GenHealth` | 2132 | 18 | 已读·对齐(10 分钟/43-47×181-189) |
| mainFRM.vb | `GetBGrid` | 2156 | 2 | 已读·对齐 |
| mainFRM.vb | `GetBlock` | 2160 | 7 | 已读·对齐 |
| mainFRM.vb | `GetChall` | 2172 | 2 | 已读·对齐 |
| mainFRM.vb | `GetChallBlock` | 2176 | 7 | 已读·对齐 |
| mainFRM.vb | `GetChallID` | 2188 | 9 | 已读·对齐 |
| mainFRM.vb | `GetDoor` | 2201 | 4 | 已读·对齐 |
| mainFRM.vb | `GetDoorBlock` | 2209 | 4 | 已读·对齐 |
| mainFRM.vb | `IsDoorInRange` | 2217 | 29 | 已读·对齐 |
| mainFRM.vb | `GetGrid` | 2255 | 2 | 已读·对齐 |
| mainFRM.vb | `GetPassage` | 2259 | 4 | 已读·对齐 |
| mainFRM.vb | `GetPassageCurrent` | 2267 | 4 | 已读·对齐 |
| mainFRM.vb | `GetPassageEast` | 2274 | 19 | 已读·对齐 |
| mainFRM.vb | `GetPassageNorth` | 2304 | 19 | 已读·对齐 |
| mainFRM.vb | `GetPassageSouth` | 2334 | 19 | 已读·对齐 |
| mainFRM.vb | `GetPassageWest` | 2364 | 19 | 已读·对齐 |
| mainFRM.vb | `GExplodeMissile` | 2394 | 114 | 已读·待补(半径 10 十字爆破) |
| mainFRM.vb | `GoFight` | 2558 | 39 | 已读·本轮补(跳过第5号) |
| mainFRM.vb | `HarmChall` | 2606 | 13 | 已读·待补(同格多条命一起扣) |
| mainFRM.vb | `InitGame` | 2624 | 77 | 已读·对齐 |
| mainFRM.vb | `InitializeComponent` | 2716 | 32 | 已读·不适用(设计器) |
| mainFRM.vb | `InitVars` | 2751 | 49 | 已读·对齐 |
| mainFRM.vb | `IsChall` | 2802 | 5 | 已读·对齐 |
| mainFRM.vb | `LoadAllSounds` | 2811 | 5 | 已读·不适用 |
| mainFRM.vb | `LockUnlockDoor` | 2876 | 15 | 已读·本轮补(四邻) |
| mainFRM.vb | `LookInDir` | 2899 | 134 | 已读·对齐(20 格内报距离+名字) |
| mainFRM.vb | `LOUD` | 3111 | 8 | 已读·本轮补(万能钥匙才能锁) |
| mainFRM.vb | `Main` | 3127 | 2 | 已读·对齐 |
| mainFRM.vb | `mainFRM_Closed` | 3131 | 2 | 已读·不适用 |
| mainFRM.vb | `performActions` | 3135 | 165 | 已读·本轮补(按键表) |
| mainFRM.vb | `mainFRM_Load` | 3323 | 102 | 已读·不适用(初始化音效/计时器) |
| mainFRM.vb | `learnGameSounds` | 3455 | 106 | 已读·对齐(14 项音效清单) |
| mainFRM.vb | `MainMenu` | 3576 | 79 | 已读·对齐 |
| mainFRM.vb | `method_0` | 3683 | 8 | 已读·不适用 |
| mainFRM.vb | `isBlocked` | 3694 | 8 | 已读·对齐 |
| mainFRM.vb | `missileCommand` | 3707 | 35 | 已读·对齐 |
| mainFRM.vb | `swim` | 3750 | 45 | 已读·对齐 |
| mainFRM.vb | `MovePlayer` | 3801 | 38 | 已读·对齐 |
| mainFRM.vb | `MuteSounds` | 3858 | 13 | 已读·对齐 |
| mainFRM.vb | `NLS` | 3874 | 8 | 已读·不适用(读屏接管) |
| mainFRM.vb | `NumWait` | 3888 | 8 | 已读·不适用(读屏接管) |
| mainFRM.vb | `OMove_Tick` | 3902 | 16 | 已读·对齐 |
| mainFRM.vb | `OOCD` | 3920 | 11 | 已读·本轮补(自己身上关门 -100) |
| mainFRM.vb | `OpenOrCloseDoor` | 3938 | 19 | 已读·本轮补(四邻) |
| mainFRM.vb | `position` | 3966 | 107 | 已读·对齐 |
| mainFRM.vb | `ProjectControl` | 4141 | 34 | 已读·本轮补(控制器穿行20格) |
| mainFRM.vb | `ProjectNeedle` | 4187 | 35 | 已读·本轮补(毒针穿行/中毒层数) |
| mainFRM.vb | `ReflectHit` | 4237 | 12 | 已读·对齐(反射罩期间免伤) |
| mainFRM.vb | `reg` | 4258 | 2 | 已读·不适用 |
| mainFRM.vb | `RemoteControlMissile` | 4262 | 52 | 已读·本轮补(命中雷区控制) |
| mainFRM.vb | `ReportAmunition` | 4336 | 32 | 已读·对齐 |
| mainFRM.vb | `ReturnToStartingPoint` | 4376 | 16 | 已读·本轮补(回到 2,103) |
| mainFRM.vb | `SayHasVisited` | 4399 | 7 | 已读·对齐 |
| mainFRM.vb | `SayInventory` | 4414 | 21 | 已读·对齐 |
| mainFRM.vb | `SayLocation` | 4451 | 15 | 已读·对齐 |
| mainFRM.vb | `ScanForItem` | 4472 | 26 | 已读·对齐 |
| mainFRM.vb | `SetC` | 4513 | 5 | 已读·不适用 |
| mainFRM.vb | `SetChalls` | 4525 | 23 | 已读·对齐 |
| mainFRM.vb | `SetWeapon` | 4555 | 9 | 已读·对齐 |
| mainFRM.vb | `shoot` | 4570 | 21 | 已读·对齐(11+rnd5，同格才命中) |
| mainFRM.vb | `ShootLaser` | 4606 | 21 | 已读·对齐(11+rnd100) |
| mainFRM.vb | `ShutDown` | 4642 | 11 | 已读·不适用(退出) |
| mainFRM.vb | `snake` | 4659 | 10 | 已读·对齐(挥剑) |
| mainFRM.vb | `StartMusic` | 4675 | 44 | 已读·本轮补(战斗/最终战音乐) |
| mainFRM.vb | `updateFrame` | 4746 | 30 | 已读·本轮补(守卫节奏按难度) |
| mainFRM.vb | `Stats` | 4788 | 44 | 已读·对齐 |
| mainFRM.vb | `StopMusic` | 4863 | 5 | 已读·对齐 |
| mainFRM.vb | `StopTimer` | 4872 | 1 | 已读·空实现 |
| mainFRM.vb | `SubHealth` | 4875 | 3 | 已读·对齐 |
| mainFRM.vb | `SwingSword` | 4881 | 18 | 已读·本轮补((11+rnd10)*等级+熟练度) |
| mainFRM.vb | `keyDownDisabled` | 4907 | 2 | 已读·对齐 |
| mainFRM.vb | `inMindOfGuard` | 4911 | 2 | 已读·对齐 |
| mainFRM.vb | `SwitchToWeapon` | 4915 | 32 | 已读·对齐 |
| mainFRM.vb | `Sword` | 4959 | 13 | 已读·本轮补(剑升级+50%回5血) |
| mainFRM.vb | `TargetBeep` | 4977 | 13 | 已读·对齐 |
| mainFRM.vb | `ThingReplace` | 4998 | 2 | 已读·不适用 |
| mainFRM.vb | `TooCloseToMachine` | 5002 | 22 | 已读·本轮补(机器关后 97 格内炸死) |
| mainFRM.vb | `TSSRooms` | 5033 | 19 | 已读·对齐(三个房间范围一致) |
| mainFRM.vb | `TurnGMissile` | 5068 | 19 | 已读·对齐 |
| mainFRM.vb | `UnmuteSounds` | 5105 | 32 | 已读·对齐 |
| mainFRM.vb | `UseControler` | 5155 | 25 | 已读·本轮补(100 次电量) |
| mainFRM.vb | `UseReflector` | 5194 | 13 | 已读·对齐(5 次/30 秒) |
| mainFRM.vb | `UseWeapon` | 5212 | 36 | 已读·本轮补(武器分派/水下发不了) |
| mainFRM.vb | `v1` | 5255 | 5 | 已读·不适用 |
| mainFRM.vb | `v2` | 5266 | 18 | 已读·不适用 |
| mainFRM.vb | `v3` | 5303 | 12 | 已读·不适用 |
| mainFRM.vb | `v4` | 5327 | 12 | 已读·不适用 |
| mainFRM.vb | `v5` | 5351 | 8 | 已读·不适用 |
| mainFRM.vb | `v6` | 5366 | 12 | 已读·不适用 |
| mainFRM.vb | `v7` | 5388 | 16 | 已读·不适用 |
| mainFRM.vb | `v8` | 5416 | 10 | 已读·不适用 |
| mainFRM.vb | `v9` | 5435 | 10 | 已读·不适用 |
| mainFRM.vb | `VoiceNumber` | 5454 | 33 | 已读·不适用(读屏读数字) |
| mainFRM.vb | `Won` | 5489 | 18 | 已读·对齐 |
| mainFRM.vb | `getPageContent` | 5517 | 11 | 已读·不适用(自动更新) |
| mainFRM.vb | `updateTo` | 5533 | 4 | 已读·不适用(自动更新) |
| mainFRM.vb | `downloadUpdate` | 5545 | 7 | 已读·不适用 |
| mainFRM.vb | `progressUpdated` | 5555 | 5 | 已读·不适用 |
| mainFRM.vb | `downloadComplete` | 5564 | 11 | 已读·不适用(自动更新) |
| mainFRM.vb | `isUpdating` | 5581 | 13 | 已读·不适用(自动更新) |
| DXSound.vb | `GetWhere` | 11 | 18 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `InitDX` | 41 | 1 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `LoadSound` | 50 | 4 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `LocaleNotify` | 58 | 22 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `PlayAroundCenter` | 95 | 22 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `PlaySound` | 126 | 9 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `Radio` | 143 | 12 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `ResetSoundCard` | 162 | 3 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `SetCoordinates` | 172 | 1 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `SetSoundPosition1` | 176 | 53 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `smethod_0` | 257 | 11 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| DXSound.vb | `smethod_1` | 275 | 9 | 已读·不适用(DirectSound 层，本版用 sound_pool) |
| modDirectShow.vb | `LoadMP3` | 9 | 14 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `PauseMP3` | 29 | 5 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `PlayMP3` | 38 | 5 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `SetPlayBackBalance` | 47 | 5 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `SetPlayBackSpeed` | 56 | 5 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `SetPlayBackVolume` | 65 | 5 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `StopMP3` | 74 | 6 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| modDirectShow.vb | `TerminateEngine` | 84 | 9 | 已读·不适用(MP3 播放，本版用 sound_pool) |
| EllReg.vb | `DeleteSubkey` | 10 | 49 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `DeleteValue` | 67 | 48 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `ReadRegistry` | 123 | 159 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `ReadRegistryGetAll` | 296 | 116 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `ReadRegistryGetSubkey` | 424 | 84 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegCloseKey` | 518 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegCreateKeyA` | 522 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegDeleteKeyA` | 526 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegDeleteValueA` | 530 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegEnumKeyA` | 534 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegEnumValueA` | 538 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegFlushKey` | 542 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegOpenKeyA` | 546 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegOpenKeyExA` | 550 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegQueryValueExA` | 554 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegSetValueExA` | 558 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `RegSetValueExA_1` | 562 | 1 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| EllReg.vb | `WriteRegistry` | 565 | 99 | 未读·不适用(Windows 注册表 P/Invoke，共 567 行) |
| THReg.vb | `GetProductID` | 11 | 13 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THReg.vb | `GetProductReg` | 33 | 23 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THReg.vb | `GetRegChar` | 61 | 127 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THReg.vb | `IsDiv` | 215 | 4 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THReg.vb | `RegGetAlpha` | 223 | 22 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THReg.vb | `ValRegString` | 251 | 31 | 未读·不适用(注册码/产品 ID，最新版已移除) |
| THF.vb | `init` | 7 | 2 | 已读·不适用 |
| Addendums.vb | `WriteToClipboard` | 10 | 4 | 已读·不适用 |
| THConstVars.vb | `GetTickCount` | 12 | 1 | 已读·不适用 |
| THConstVars.vb | `handleException` | 15 | 4 | 已读·不适用 |
| THConstVars.vb | `MWait` | 27 | 4 | 已读·不适用 |
| THConstVars.vb | `smethod_0` | 34 | 1 | 已读·不适用 |
