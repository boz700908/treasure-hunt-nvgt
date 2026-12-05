# 安卓触屏手势方案（待评审，未实现）

> 目标：在安卓上不用键盘也能完整玩 Treasure Hunt（走路、望远镜、开门、用武器、报状态、切武器、菜单、存档）。
> 约束：玩家是盲人；手机上通常开着 TalkBack；游戏内所有反馈都靠声音。
> 结论先说：**手势本身不难，难的是“和 TalkBack 抢手指”**。所以方案分三层，按你选的档位上。

## 一、可选的三层输入

| 层 | 内容 | 依赖 | 说明 |
| --- | --- | --- | --- |
| L1 键盘 / 蓝牙键盘 / 手柄 | 现有按键全部可用 | 无 | 已经能用，什么都不用做 |
| L2 手势 → 模拟按键 | 用 NVGT 的 `touch.nvgt`（`touch_gesture_manager` + `touch_keyboard_interface`）把滑动/点击**翻译成 KEY_***，游戏逻辑一行都不用改 | 需要 TalkBack 让出手指 | 最省事、最符合“音频游戏”习惯 |
| L3 屏幕按钮（TalkBack 友好） | 屏幕上放 9 个可聚焦按钮（前/后/左/右/扫描/动作/菜单/状态/存档），TalkBack 能正常聚焦双击激活 | 需要能画出可访问的控件 | 和 TalkBack 100% 兼容，但没有“手势的爽快感” |

**关键事实**：NVGT 的 `touch_keyboard_interface` 就是“手势 → 模拟键盘”，映射表的键名形如
`swipe_left`、`swipe_right2f`（两指）、`double_tap`、`long_press`、`flick_up`、`swipe_left_up`（L 形）。
所以 L2 只写一张映射表 + 一个 manager 循环，不改游戏逻辑。

## 二、手势映射（建议稿）

### 方案 A：单指手势（TalkBack 关闭时）
| 手势 | 等于按键 | 作用 |
| --- | --- | --- |
| 单指上/下/左/右滑 | ↑ ↓ ← → | 走一步（滑一次走一格） |
| 手指按住不放 + 滑动保持 | 持续方向键 | 连走（相当于按住方向键） |
| 单指点击（屏幕任意处） | 空格 | 使用武器 / 动作 |
| 双击 | 回车 | 开门 / 确认 |
| 单指快速上滑（flick） | Shift+↑ | 望远镜看北方（flick 四向 = 四方向扫描） |
| 双指左/右滑 | 数字键 8/1 | 切换武器（上/下一件） |
| 双指点击 | Esc | 菜单 |
| 三指点击 | S | 全状态播报 |
| 长按（1 秒） | H | 报生命值 |
| 从屏幕底部上滑 | T | 报方位 |

### 方案 B：双指手势（TalkBack 开着时，单指会被 TalkBack 吃掉）
| 手势 | 等于按键 | 作用 |
| --- | --- | --- |
| 双指上/下/左/右滑 | ↑ ↓ ← → | 走一步 |
| 双指双击 | 空格 | 使用武器 |
| 三指上滑 | Shift+↑ | 扫描北方（三指四向 = 四向扫描） |
| 三指双击 | 回车 | 开门 |
| 四指点击 | Esc | 菜单 |

> TalkBack 对三指/四指手势的占用较少，但仍然不完全可靠；**真机上必须实测**再定最终映射。

## 三、必须解决的几个难点

1. **TalkBack 抢指尖**
   - 检测：`SCREEN_READER_AVAILABLE`（NVGT 全局属性）。
   - 策略：开局问一次“当前是否开着屏幕阅读器”，据此选方案 A 或 B；菜单里可以手动切换并记住。
   - 兜底：无论哪种，都保留 L3 屏幕按钮入口（`Esc → 触屏模式` 可切）。

2. **误触与重复**
   - 用 NVGT 的阈值参数：最小滑动距离（建议屏高的 8%）、最短时间、长按阈值 800ms、双击间隔 400ms。
   - 走一步就**播一次脚步 + 一句确认**（可选），避免“我到底走了没”的疑惑。
   - 边角死区：屏幕最下方 12% 留给“系统手势区”，不接收游戏手势。

3. **没有手机振动 API**
   - NVGT 只有手柄的 `joystick.vibrate()`，没有手机马达接口。
   - 替代：**每个手势给一个极短的 tick 音**（`click.wav`，音量很低），比语音更快、不打断朗读；重要动作才用语音。

4. **语音与手感的速度**
   - 走路/扫描这类高频动作**不朗读**，只用声音定位（脚步/风声/提示音）；
   - 报状态类（H/S/T/L/I）才朗读，并且**打断**上一句（`speak(text, true)`），符合读屏习惯。

5. **手势教学**
   - 新开一页“手势说明”：进入后逐条演示（播 tick + 朗读该手势的作用），玩家照做一次才算学会。
   - 复用原版 `learn game sounds` 的思路。

6. **方向语义**
   - 用**绝对方位**（上滑=北），不用“屏幕相对”。盲人玩家没有屏幕朝向概念，绝对方位稳定、可预期。
   - 导弹飞行中，手势自动切到“导弹控制”语义（上滑=加速，左右滑=转向，点击=引爆），和键盘一致。

## 四、实施阶段（每阶段都能单独验收）

| 阶段 | 内容 | 预估 |
| --- | --- | --- |
| P1 | 接 `touch.nvgt`，做映射表（方案 A），实现走路/扫描/动作/开门四类手势；写“手势说明”页 | 半天 |
| P2 | 加 TalkBack 检测与方案 B（双指映射），菜单里可切换，选择持久化 | 半天 |
| P3 | L3 屏幕按钮（若 P1/P2 在真机上不可用才做） | 1 天 |
| P4 | 真机联调：阈值、误触、与朗读的配合；按验收清单逐项过 | 需你配合 |

## 五、验收清单（真机）

1. 开着 TalkBack、关着 TalkBack 各走 20 步，不误触发、不掉步。
2. 单指/双指滑动连续 10 次，方向 100% 正确。
3. 快速滑动（flick）不会和普通滑动混淆。
4. 手势期间语音不被截断或重复播报。
5. 菜单内手势不会误触发游戏动作。
6. 屏幕边缘、系统手势区不会误触。
7. 中途接电话/切后台回来，手势仍正常。

## 六、风险

- **最大风险**：TalkBack 在部分机型/版本上会吞掉双指手势 → 只能退到 L3 屏幕按钮。这一点只能在真机上验证。
- 手机振动不可用（NVGT 无接口），触感反馈只能靠极短音效。
- 手势与“读屏浏览模式”存在天然冲突：玩家在浏览界面时需要 TalkBack，在游戏时需要原始触摸。方案里用“一局开始就切换到游戏手势模式”来规避。


## 七、触摸浏览的暂停 / 恢复（解决“抢手指”的正解）

你给的资料正好掐住了本方案最关键的一环：**只要能让读屏暂停触摸浏览，单指手势就能正常工作，而且读屏语音仍然可以给游戏朗读。**

### 5 家读屏的接口（来自你给的文件，原样登记）

| 读屏 | 暂停 | 恢复 | 备注 |
| --- | --- | --- | --- |
| 天坦 | 广播 `net.tatans.talkback.action_touch_exploration_stop` + 字符串参数 `android.intent.extra.PACKAGE_NAME`（未申请时用 `com.happydqy`） | 广播 `...action_touch_exploration_start`，参数同上 | 需要包名标识；暂停/恢复用同一个值 |
| 解说 | 广播 `com.nirenr.talkman.ACTION_DISENABLED_FEEDBACK`（注意 DISENABLED 拼写） | 广播 `com.nirenr.talkman.ACTION_ENABLED_FEEDBACK` | 无参数；可能同时影响语音反馈 |
| 保益（voiceback） | 广播 `android.intent.action.voiceback_close_barrier` | 广播 `android.intent.action.voiceback_open_barrier` | 是否被所用版本接收需实测 |
| 点明 | `startService`，Action `com.dianming.phoneapp.SpeakServiceForApp`，int 参数 `TouchExplorationMode = 128` | 同一个服务，`TouchExplorationMode = 129` | 隐式服务，取决于系统与版本 |
| SuperFree | 广播 `com.android.talkback.SuperFree.USER_ACTION`，布尔参数 `super_free_enabled = false` | 同一广播，`super_free_enabled = true` | 接收端未确认，不代表官方 TalkBack |

> 重要：**发送成功 ≠ 状态已改变**。各家都可能因版本/权限静默忽略。

### 怎么从 NVGT 里发这些 Intent？两条路

NVGT 的脚本层只有 `android_show_toast`、`android_request_permission`、`android_send_back_button` 三个安卓函数，
**没有**发送广播 / 启动服务的接口。所以只有两种做法：

**路线甲：写一个小原生插件（自动暂停/恢复）**
- 用 NDK 编译一个约百来行的 `nvgt_androidintent.so`，导出脚本函数：
  - `bool android_broadcast(string action, string extra_key = "", string extra_value = "")`
  - `bool android_broadcast_bool(string action, string extra_key, bool value)`
  - `bool android_start_service_int(string action, string extra_key, int value)`
  - `bool android_pause_touch_exploration(bool pause)`（按顺序依次尝试上面 5 家，返回“至少发出了一条”）
- 实现要点：插件里 `JNI_GetCreatedJavaVMs()` 拿到 JavaVM → `ActivityThread.currentApplication()` 反射拿 Context →
  构造 `Intent` 调 `sendBroadcast` / `startService`。纯 JNI，不依赖 NDK 的 Java 头。
- 打包：`.so` 放进 NVGT 的 Android 库目录，脚本写 `#pragma plugin nvgt_androidintent`，
  打包器会把它复制进 APK 的 `lib/arm64-v8a/`（已确认 NVGT 的 Android 打包器会这么做）。
- 游戏行为：进入一局 → 暂停触摸浏览；回菜单 / 退出 / 切后台 → 恢复。
- 代价：服务器要装 **Android NDK**（约 2 GB），而这套东西**只能在你的真机上验证**，我这边无法测试。

**路线乙：不写原生代码，玩家手动暂停**
- 各家读屏都有自己的“暂停触摸浏览”入口（快手势 / 读屏菜单 / 快捷方式）。
- 游戏进场时只播一句提示：“建议先暂停触摸浏览，手势会更灵敏”，并在菜单里保留“手势说明”页。
- 代价：每次开局要手动一次；好处是零风险、立刻能用。

**路线丙（兜底）：多指手势**
- 触摸浏览没暂停时，用双指/三指手势（方案 B），不依赖任何原生代码。

### 建议的组合

1. 先做 **路线乙 + 方案 A 单指手势 + 手势说明页**（能立刻用）；
2. 再做 **路线甲**（自动暂停/恢复），失败时自动回落路线乙的提示；
3. **路线丙** 只作为“触摸浏览暂停失败”时的提示项，不做主路径（多指手势在不同读屏上行为差异太大）。

---

请选一个档位，我按它实现：

- **档位 1（推荐，零原生代码）**：方案 A 单指手势 + 手势说明页 + 进场提示“请先暂停触摸浏览”。
- **档位 2（全自动）**：档位 1 + 原生插件自动暂停/恢复触摸浏览（需要 NDK，需你真机验证）。
- **档位 3**：档位 2 + 多指手势兜底（触摸浏览暂停失败时仍可玩）。
- **档位 4**：再加 L3 屏幕按钮（对读屏最稳，但操作最慢）。
