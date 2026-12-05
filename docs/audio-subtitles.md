# 真人录音 ↔ 游戏内字幕 对照表

所有保留播放的真人录音，逐条列出「录音里实际说的话（Whisper 转录）」与游戏内显示/朗读的字幕，
并注明在原版源码里的触发位置，方便核对触发点有没有搞错。

> 转录方法：`faster-whisper` small/tiny.en + ffmpeg 解码 16k 单声道（脚本 `tools/tr_radio.py`、`tools/tr_all.py`）。
> 合成语音（`n*`/`i*`/`menu*`/`nums*`/`status*`…）已按用户要求从本版删除，改由屏幕阅读器朗读对应英文/中文串。

| 录音文件 | 录音原话 | 游戏内英文串 | 中文字幕 | 触发点 |
| --- | --- | --- | --- | --- |
| `trailers/storyline.mp3` | 481 秒完整剧情（分段 ASR 见下） | 英文模式不显示字幕（就是英文原声） | string story_zh() 逐段对应，见文末 | 主菜单 → Storyline |
| `r1.wav` | Munawar, take note that the supply room must be restocked. | Munawar, take note that the supply room must be restocked. | 穆纳瓦，注意，补给室必须补充物资。 | 补给室每 10 分钟补货（原版 GenHealth，mainFRM 2147） |
| `r2.wav` | That key should be the one to the weaponry and the panel. | That key should be the one to the weaponry and the panel. | 那把钥匙应该是开武器库和控制面板的。 | 打死带钥匙的守卫（chall.vb 199） |
| `r3.wav` | Good work. Now take care of the mine control center. | Good work. Now take care of the mine control center. | 干得好。现在去解决雷区控制中心。 | 面板密码 kill all! die! 通过（mainFRM 844） |
| `r4.wav` | Wow, you are doing very well. Seems like it was water under the mines. Swim across to the chest now. | Wow, you are doing very well. Seems like there was water under the mines. Swim across to the chest now. | 哇，你做得非常好。看来雷区下面原来是水。现在游到箱子那边去。 | 雷区控制中心被炸掉（mainFRM 4312） |
| `r5.wav` | Nice job, now get back to the vault, the authorization card should be there. | Nice job! Now get back to the vault. The authorization card should be there. | 漂亮！现在回金库去，授权卡应该在那里。 | 开箱子拿到钥匙（mainFRM 1282） |
| `r6.wav` | Holy hell, Munawar, take cover! | Holy hell, Munawar! Take cover! | 我的天，穆纳瓦！找掩体！ | 最后一战开始（mainFRM 808） |
| `r7.wav` | What? That appears to be Brutus. Too bad, you'll have to fight him. | What? That appears to be Brutus. Too bad, you will have to fight him. | 什么？那好像是布鲁图斯。真糟糕，你得和他打一场。 | 与 Brutus 对话结束（mainFRM 1160） |
| `r8.wav` | Excellent work, Munawar. You are doing very well, but be patient, the machine should shut off soon. | 同类 | 干得漂亮，穆纳瓦。你做得很好，但要有耐心，机器很快就会停下来。 | 面板插卡、机器开始停（mainFRM 776） |
| `r9.wav` | Okay, it's off, but be careful of the camera. Don't get too close. There should be a way to destroy it from a long shot though. | 同类 | 好，它停了。但要小心摄像头，别靠太近。应该有办法远距离把它毁掉。 | 机器停下（mainFRM 1000） |
| `r10.wav` | Oh no! Be careful! That looks like Brutus's experiment! | 同类 | 哦不！小心！那看起来像布鲁图斯的实验体！ | 炸掉机器、开始逃生（mainFRM 2546） |
| `r11.wav` | Oh, job well done. Hang in there. We'll be landing a chopper on Brutus's roof. Then we'll send someone inside to pick you up. | 同类 | 干得好。撑住，我们会派直升机落到布鲁图斯的屋顶，然后派人进去接你。 | 最终决斗胜利、传送出去（mainFRM 5508） |
| `r12.wav` | Munawar! Munawar! Can you hear me? Munawar! Munawar! | Munawar! Munawar! Can you hear me? Munawar! Munawar! | 穆纳瓦！穆纳瓦！你听得见我吗？穆纳瓦！ | 死亡（mainFRM 725）—— 录音里没有笑声，字幕已去掉 |
| `r13.wav` | Hey, that must be the supply room. | 同类 | 嘿，那一定是补给室！ | 第一次走进补给室（TSSRooms，mainFRM 5038） |
| `r14.wav` | That looks like the panel room. The control panel should be in the northeast corner. | 同类 | 那看起来是面板室。控制面板应该在东北角。 | 第一次走进面板室（mainFRM 5048） |
| `r15.wav` | That appears to be the weaponry. The weapons are in the corners of the room. | 同类 | 那应该是武器库。武器都放在房间的角落里。 | 第一次走进武器库（mainFRM 5058） |
| `r16.wav` | Munawar, your health is dangerously low. | 同类 | 穆纳瓦，你的生命值已经非常危险了。 | 血量 ≤ 30，每次只提醒一次（mainFRM 745） |
| `r17.wav` | Oh damn! Munawar! Run! Run! | 同类 | 该死！穆纳瓦！快跑！快跑！ | 守卫第一次喊人（chall.vb 571，50% 概率） |
| `talk2brutus.wav` | Ah, so you think so? Let's just see whose gun is better. | （英文原声，无字幕） | 哦？你这么想？那就看看谁的枪更准吧。 | Brutus 登场对话（mainFRM 1160 前） |
| `brutus1.wav` | Ha ha ha ha ha ha. Think you can escape that easy. | （英文原声） | 哈——哈——哈——，你以为这么容易就能逃掉？ | Brutus 第一次交手 |
| `brutus2.wav` | hahahahahaha | （英文原声） | 哈哈哈哈哈！ | Brutus 第二阶段 |
| `brutus3.wav` | Ah, there you are, trying to run again, eh? | （英文原声） | 啊，你又想跑？ | Brutus 第三阶段 |
| `brutus4.wav` | There you go, your only Christmas present, fool. Do not attempt to refer again. | （英文原声） | 你的圣诞礼物就这个了，蠢货。别再想第二次。 | Brutus 第二次死亡 |
| `brutusdietalk.wav` | I believe I have placed you where you belong, Brutus. | （英文原声） | 我想，我已经把你放回你该待的地方了，布鲁图斯。 | Brutus 最终死亡 |

## 开场剧情（trailers/storyline.mp3，481 秒）

录音分段大意与 `string story_zh()` 的对应：
1. 詹姆斯下楼梯进地下基地，惦记实验能不能完成；想到教授那句「你会成为出色的克隆者」
2. 找不到书 → 发现楼梯里的暗门 → 拿到书，明白克隆要用的东西一直就在自己身上
3. 向北走、右手一扇门、第二扇门进东西走廊 → 东北角面板输密码 → 金库取启动卡 → 插回面板，机器开始嗡鸣
4. FBI 简报到：闯入布鲁图斯家、必要时拿个人资料
5. 进屋：文件、茶几、左手厨房、右手走廊、空调声 → 地板方形开口 → 跪下拿手电 → 三名守卫把你按住 → 队员把你救回
6. 上级肯定照片、警告布鲁图斯已高度警戒 → 把卡插进奥迪恩特背后读任务
7. 任务正文：停机器、证明授权、找钥匙（先面板验证再开箱）、进金库取卡、插面板关机器降罩、炸机器但别靠近、机器约一分钟分路断电、武器库锁着（同一把钥匙）、补给室走南北走廊、雷区有暗道、雷区控制中心可炸
8. 奥迪恩特＝读卡器＋定位仪（耳机、20 英尺量程、金库/面板/箱子方位；红警、被发现更急、身后高音、前方低音；还有通讯系统）
9. 验证码 kill all! die!；没有支援，只有奥迪恩特、通讯、枪、剑；面板在东北角；守卫训练有素且带炸弹；祝好运
10. 回到布鲁图斯宅前 → 下楼梯听到尖叫 → 深吸气 → 检查枪、奥迪恩特、剑 → 到底部是东西走廊，前方一扇门，感觉被困住，安静得反常

## 顺带核对出来的两处原版细节
- **`ncmine.wav` 与 `npos1.wav` 里念的是 “the Mind Control Center”**（两个不同模型分别转录，结果一致），
  不是 “mine control center”。英文串已改成录音里的说法；中文仍写「雷区控制中心」，因为它实际控制的是雷区。
- **`r12.wav` 里没有笑声**：原话只有 “Munawar! Munawar! Can you hear me?”（去掉 VAD 重转确认），
  英文表里的 “Hahahahaha!” 与中文表里的「哈哈哈哈」都已删掉。
