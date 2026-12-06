# 播报内容核对：原版有的 vs 我自己加的

原版的"朗读"只有这些来源：`narratives/n*.wav`（物品/方位名）、`i/i1..i3`（背包）、
`nums/`（数字）、`npos1..6`（方位）、`menu*`（菜单）、`nbuyamunition*`（买弹药）、
`status*`、`nyes/nno`、`ncannot`、`nloading/nloadsuccessful` 等少量提示音，加上 `r1..r17` 总部电台。

我把代码里 158 条 `say(...)` 全列出来对照，**39 条属于原版没有的**（原版在那些时刻只有音效），
**已经全部删除**（不是开关，是直接拿掉）：代码里不再有这些句子，也不再输出。

## 已被关掉的（原版此刻只有音效）

| 类别 | 例子 |
| --- | --- |
| 战斗命中/落空 | "The shot hits nothing." / "The sword connects." / "The sword misses." / "You swing at nothing." / "The laser burns a hole in the wall." / "The bomb lands on the floor." |
| 拾取物品 | "You found a laser gun, two hundred charges." / "You found ten rounds." / "You found a sword..." / "Health pack. Five health restored." / "你捡到了心灵控制装置…" |
| 所在格子 | "You are standing at the control panel…" / "This is the Mind Control Center…" / "A guard is here." / "James Brutus is here." / "You feel air moving…" |
| 状态提醒 | "The machine is more than half way down." / "Thirty seconds of power left." / "Sixty seconds." / "You are running out of air…" / "The supply room has been restocked." / "The reflector shield is spent." |
| 叙事 | 布鲁图斯三段台词前后的旁白、"The explosion tears the cloning machine apart."、"The mind control center explodes…"、"You open the chest…"、"You unlock the vault…" |
| 杂项 | "You climb out of the water." / "You return to your starting point." / "The guard was carrying the master key…" / "The missile is away, heading north…" / "The missile explodes." |

## 保留的（原版就有对应播报）

- **看的动作**：距离 + 物品名（原版 `LookInDir` 就是 数字音 + `n××.wav`）
- **数字化播报**：生命、分数、弹药、坐标、深度、警戒数、难度、导弹速度/朝向（原版 `VoiceNumber`）
- **背包清单**：开头 "inventory listing." 就是原版 `i.wav` 的内容
- **拒绝类**：撞墙/锁门/"you cannot go that way"（原版 `ncannot` 等）
- **存档/读档**：成功与失败提示（原版 `nsavegame*` / `nloadsuccessful` / `nnotslot`）
- **死亡与胜利**："You have died…" / "Congratulations, you win!"（原版靠 `r12` / "Congratulations, you win!" 弹窗）
- **总部电台字幕**：中文模式下 `r1..r17` 的中文对照（这是字幕，不是额外播报）
- **面板/数字盘/菜单操作提示**：本版是无障碍重写，没有这些就没法用触屏操作（保留）

## 现在的行为
游戏只播原版本来就有的内容（看的距离+物品名、数字、背包、拒绝提示、存档提示、死亡/胜利、电台与字幕）。
上面这些额外描述已经整段删除，设置里也没有相关开关了。
