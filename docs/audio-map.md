# 音频文件 ↔ 代码 对应表

原版的每个声音都存放在一个具名变量里（`Me.GunSound`、`Me.MachineSound` …），变量的初值就是音频文件。
下表按「原版变量 → 文件 → 本版在哪个函数里播」列全（合成语音类见文末）。

## 一、武器与战斗

| 原版变量 | 文件 | 本版播放处 |
| --- | --- | --- |
| `GunSound` | `gun.wav` | `use_weapon`（槽 0 手枪） |
| `SwingSwordSound` | `swingsword.wav` | `use_weapon`（槽 1 剑） |
| `LaserGunSound` | `sweapon2.wav` | `use_weapon`（槽 3 激光） |
| `GLaunchSound` | `sweapon1.wav` | `missile_launch`（槽 4 遥控导弹发射） |
| `GExplodeSound` | `explodemissile.wav` | `missile_explode` |
| `NeedleLaunchSound` / `NeedleHitSound` | `needlelaunch.wav` / `needlehit.wav` | `use_weapon`（槽 2 毒针） |
| `ControlLaunchSound` / `ControlHitSound` | `wcontrol.wav` / `wcontrolhit.wav` | `mcb_cast` |
| `BombLaunchSound` | `launch.wav` | `use_weapon`（槽 7 炸弹）、`guard_bomb` |
| `ExplodeSound`（守卫炸弹） | `explode.wav` | `guard_bomb_tick` |
| `ShieldSound` / `ReflectorSound` | `shield.wav` / `reflector.wav` | `player_hurt` / `use_weapon`（反射罩） |
| `CharHitSound` / `CharDieSound` | `chargrunt.wav` / `chardie.wav` | `player_hurt` / `die` |
| `challGunSound` / `challgunl` | `challgun.wav` / `challgunl.wav` | `guard_shoot`（普通/布鲁图斯） |
| `ChallGrunt` / `challgruntl` | `challgrunt.wav` / `challgruntl.wav` | `guard_hurt` |
| `ChallDieSound` | `challdie.wav` | `guard_dies` |
| `CFootstepSound` | `challstep.wav` | `guard_patrol` |
| `CaughtSound` / `caught1..5` | `caught.wav` / `caught1..5.wav` | `guard_spots_player` |
| `RedAlertSound` | `redalert.wav` | `guard_spots_player`（只警告那次） |
| `LostSound` | `lost.wav` | `guards_tick`（追丢） |
| `BAttemptEscape1/2` | `brutus4.wav` / … | 布鲁图斯脱离时的喊话 |
| `MachineExplodeSound` / `MachineSound` / `MachineTurnOffSound` | `m3.wav` / `m1.wav` / `m2.wav` | `blow_machine` / `tick_audio_loops`（循环） / `tick_machine` |
| `BigBlastSound` | `bigblast.wav` | `destroy_mine_control`、`tick_too_close_to_machine` |
| `BombAlarmSound` | `bombalarm.wav` | `tick_audio_loops`（逃生期间循环） |
| `DestroyWallSound` | `destroywall.wav` | `missile_explode` |
| `AlarmSound` | `alarm.wav` | （原版只在 LoadAllSounds 里加载，未被播放） |

## 二、地图与走位

| 原版变量 | 文件 | 本版播放处 |
| --- | --- | --- |
| `Footstep1/2Sound` | `footstep.wav` / `footstep2.wav` | `footstep`（交替） |
| `OpenDoorSound` / `CloseDoorSound` | `opendoor.wav` / `closedoor.wav` | `toggle_door`、`guard_open_door` |
| `LockDoorSound` / `UnlockDoorSound` | `doorlock.wav` / `doorunlock.wav` | `try_move`（撞锁）/ `lock_door` |
| `WallCrashSound` | `wallcrash.wav` | `try_move`（撞墙） |
| `JumpInWaterSound` / `SwimSound` | `jumpinwater.wav` / `swim.wav` | `enter_cell` / `handle_water_input` |
| `WaterSound` / `BreathSound` | `water.wav` / `breath.wav` | `tick_audio_loops`（进水、潜水时循环） |
| `GetSound` | `obtain.wav` | 拿钥匙/子弹/剑 |
| `PickUpHealthSound` | `energy.wav` | `enter_cell`（回血包） |
| `PickUpSWeaponSound` | `pweapon1.wav` | `enter_cell`（激光/反射罩等） |
| `VaultUpSound` | `openvault.wav` | `open_vault` |
| `WorkedPanelSound` | `panel.wav` | `password_pad` / `use_panel` |
| `AccessDeniedSound` | `denied.wav` | 各处拒绝提示 |
| `TeleportSound` | `teleport.wav` | 传送、回起点、金库现身 |
| `TurnKnobSound` | `knob.wav` | `select_weapon`（换武器） |
| `TargetSound` | `target.wav` | `tick_target_beep`（同格） |
| `BeepSound` / `fbeep.wav` / `LastBeepSound` | `beep.wav` / `fbeep.wav` / `lastbeep.wav` | `guard_beeps`（方位/远近） |
| `PassageSound(1..4)` | `passageopening.wav`（原版是 4 个方向各一路循环） | `tick_passage_cues`：**四个方向各一个 600ms 计时器，独立、同时、带声道定位** |
| `DoorSound(1..4)` | `door.wav` | 同上（门的方向提示） |
| `EmptySound` | `empty.wav` | `use_weapon`（没子弹） |
| `ClickSound` | `click.wav` | 存档/读档 |
| `BPCLogoSound` | `logo.wav` | 启动 logo |
| `MenuSound` | `menus.wav` | 主菜单 |

## 三、音乐 / 剧情（真人录音，全部保留）

| 原版变量 | 文件 | 本版播放处 |
| --- | --- | --- |
| `BackgroundSound` | `background.wav` | 无警戒时循环 |
| `DuelSound` | `battle.wav` | 有警戒时循环 |
| `FinalDuelSound` | `finalfight.wav` | 最终战（`g_brutus_stage > 0`）循环 |
| `WonSound` | `won.mp3` | `win_game` |
| `RadioSound` / `r1..r17` | `r1..r17.wav` | `radio()`（按原版行号挂钩，见 `docs/audio-subtitles.md`） |
| `TalkToBrutusSound` / `KillBrutusSound` | `talk2brutus.wav` / `brutusdietalk.wav` | `start_brutus_fight` / `brutus_died` |
| `brutus1/2/3/4` | `brutus1..4.wav` | 变身与各阶段 |
| `storyline.mp3` | 开场 8 分钟剧情 | 主菜单 Storyline |

## 四、刻意不播的（换成读屏）

原版有 139 个合成语音文件（`narratives/` 下的 `n*.wav`、`i*.wav`、`menu*.wav`、`nums/*.wav`、
`intro.wav`、`reg1.wav`、`s_*.wav`、`nbuyamunition*.wav` 等），按你的要求**全部删除**，
改由屏幕阅读器朗读对应中英文串。这些文件的「播放位置」在代码里同样存在，只是出口换成了 `say()`。
