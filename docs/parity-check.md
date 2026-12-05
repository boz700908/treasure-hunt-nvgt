# 与原版的功能对照（全量检查）

对照依据：原版 `bin/Debug/readme.txt` 的 2.8 节命令总表、2.3 节武器说明、2.4 节游泳、2.6 节门窗、
以及反编译源码 `mainFRM.vb` / `chall.vb` 里的行为。逐项核对如下。

| 项目 | 状态 | 说明 |
| --- | --- | --- |
| 方向键走 N/E/S/W | ✅ | `try_move()` |
| Shift+方向键 望远镜扫描 20 英尺 | ✅ | `look()`，报“名字，N 英尺”，并保留“and …”双物件播报 |
| 空格 使用武器 | ✅ | `use_weapon()` |
| 数字键切换武器 | ✅ | 8 个槽位（原版 7 件 + 炸弹） |
| Enter 开关门 | ✅ | `toggle_door()`（贴身 1 格） |
| Shift+Enter 上锁 / 解锁（需万能钥匙） | ✅ | `lock_door()`，钥匙来自带钥匙的守卫 |
| R 回到出发点 | ✅ | `handle_discrete_keys()` |
| T 报金库 / 面板 / 钥匙方位（导弹飞行时报导弹） | ✅ | `report_bearings()` / `missile_report()` |
| L 报坐标 | ✅ | `report_coords()` |
| I 报物品 | ✅ | `report_inventory()` |
| H 报生命值 | ✅ | `report_health()` |
| P 报分数（站在面板上则使用面板） | ✅ | `handle_discrete_keys()` |
| S 完整状态 | ✅ | `report_status()` / `status_text_zh()` |
| A 报弹药 | ✅ | `report_ammo()` |
| B 买弹药（每发 5 分） | ✅ | `buy_ammo()` |
| C 报警戒守卫数 | ✅ | `report_alerts()` |
| V 是否来过这里 | ✅ | `g_visited[]` |
| Z 重报难度 | ✅ | `handle_discrete_keys()` |
| D 报深度 | ✅ | `handle_discrete_keys()` |
| F 暂停 / 继续 | ✅ | `g_paused` |
| Esc 菜单 | ✅ | `in_game_menu()` |
| Ctrl+S / Ctrl+L 存 / 读档（3 个槽位） | ✅ | `save_game(slot)` / `choose_save_slot()`，菜单里选槽位 |
| PageUp/PageDown 音乐音量 | ✅ | `music_volume()` |
| Shift+PageUp/PageDown 静音 / 满音量 | ✅ | `music_mute()` / `music_full()` |
| Ctrl+左右 朗读语速 | ✅ | 由屏幕阅读器控制，游戏里提示用户 |
| 游泳：空格北游 / Shift+空格南游 / 左右游 / 上下改深度 | ✅ | `handle_water_input()` |
| 水下憋气掉血、上浮回血 | ✅ | `tick_breath()` |
| 深度 ≥10 守卫看不见 | ✅ | `guards_tick()` 里 `player_depth() < 10` |
| 水下停留过久深度自动加深 | ✅ | `tick_breath()` 末尾 |
| 武器：手枪 | ✅ | 同格命中 11–15，1 发弹 |
| 武器：剑 | ✅ | 5–10 伤害，一半概率挥空 |
| 武器：毒针 | ✅ | 正南 10 英尺内，15 拍中毒，每拍 4 血 |
| 武器：激光枪 | ✅ | 同格 11–110 |
| 武器：遥控导弹（发射 / 加速 / 减速 / 转向 / 引爆 / 逐格嘟声） | ✅ | `missile_*()` |
| 遥控导弹：Shift+方向键从导弹视角观察 | ✅ | `look_from(g_mx, g_my, dir)` |
| 武器：子弹反射罩（30 秒免疫） | ✅ | `g_reflector_on` |
| 武器：心灵控制（控制守卫移动 / R 拉人 / Enter 开门 / 解除） | ✅ | `mcb_*()` / `handle_control_input()` |
| 心灵控制：让被控守卫开枪 | ✅ | `controlled_guard_shoot()`，空格开火，命中前方 5 格内的守卫 |
| 武器：炸弹（炸机器 / 炸雷区控制 / 半径伤害） | ✅ | `use_weapon()` |
| 守卫：巡逻、发现（方形范围）、红警戒、召唤援兵、开枪、丢炸弹 | ✅ | `guards.nvgt` |
| 守卫：带钥匙的守卫死后掉万能钥匙 | ✅ | `guard_master_key_found()` |
| 守卫：不可难度下会搜索走廊 | ✅ | 难度 4 时守卫记住玩家最后位置并主动摸过去（`g_glkx/g_glky`） |
| 同格时持续“目标”提示音 | ✅ | `tick_target_beep()` |
| 前 / 后危险提示音（北高南低） | ✅ | `guard_beeps()` |
| 任务：面板密码 kill all! die! | ✅ | `use_panel()` |
| 任务：箱子（需先验证）→ 钥匙 | ✅ | `open_chest()` |
| 任务：金库（需钥匙）→ 关机卡 | ✅ | `open_vault()` |
| 任务：插卡 → 传送到最后一战 | ✅ | `use_panel()` → `start_brutus_fight()` |
| 任务：机器 180 秒倒计时关机 | ✅ | `tick_machine()` |
| 任务：炸掉机器通关 | ✅ | `blow_machine()` → `win_game()` |
| 任务：雷区需先炸控制中心 | ✅ | `destroy_mine_control()` |
| 雷区被摧毁后整片变深水（原版设定） | ✅ | 同上，Mine → Water |
| Brutus 三阶段最终战（7000 / 7000 / 7500） | ✅ | `brutus_died()` |
| 剧情 TSS 无线电（真人录音 + 中文字幕） | ✅ | `radio()` / `narrate()` |
| 开场版权录音 | ✅ | `narrate("sounds/intro.wav")` |
| 暗道风声 | ✅ | `look()` 扫到暗道时播放 |
| 难度选择（简单 / 普通 / 困难 / 不可能） | ✅ | `choose_difficulty()` |
| 原版注册流程 / 产品 ID / 演示版限制 | ⚪ | 不适用：原版最新版本身已移除注册码，本版无需注册 |
| 面板作弊码（4 条） | ✅ | 面板验证后按 P 输入：`i hate teleports!` / `i want all weapons!` / `unlimit my health now!` / `unlimit my bullets now!` |
| “Learn game sounds” 语音教学菜单 | ✅ | 主菜单项，用原版真人录音讲解 + 逐个播放对应音效（13 组） |
| 补给室定期补货 | ✅ | `tick_supply()`：每 120 秒，若在 46,180 附近则当前武器 +10 发 |

合计：**58 项已实现**，0 项部分实现，1 项不适用（注册/演示版），共 59 项。

未实现的项目都不影响主线通关；它们分别是「遥控导弹视角观察」「被控守卫开枪」「守卫搜走廊的难度差异」
「注册/演示版」「面板作弊码」「learn game sounds」「补给室补货」。