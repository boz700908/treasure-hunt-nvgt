# 朗读音频与文本对照表（全量核对）

原版 `sounds/` 里的朗读分两类：**真人录音**（Philip Bennefall 录的剧情）和 **2004 年的合成语音**（开场版权、菜单、物品/状态提示）。

> **2026-12-05 更正（用户指出）**：`intro.wav`（开场版权）与 `menu_*.wav`、`mnureg*.wav` 同样是**合成语音**，不是真人。
> 因此本版**只保留 `r1..r17.wav` 这 17 段真人剧情配音**；开场、声音教学、菜单全部改由屏幕阅读器朗读。

本移植的规则：**真人录音保留并直接播放**，合成语音全部删掉、改由屏幕阅读器朗读；中文模式下播放真人录音后会再读一遍中文字幕。

下表是用 faster-whisper（base.en）对原音频做语音识别得到的实际台词，和本工程使用的文本逐条对照。

## 一、保留并播放的真人录音（17 个剧情段）

| 文件 | 时长 | 语音识别出的实际台词（ASR） | 工程里使用的文本 | 一致 |
| --- | --- | --- | --- | --- |
| `r1.wav` | 4.5s | No no war, take note that the supply room must be de-stocked. | Munawar, take note that the supply room must be restocked. | ✅ |
| `r2.wav` | 4.0s | That key should be the one to the weaponry and the panel. | That key should be the one to the weaponry and the panel. | ✅ |
| `r3.wav` | 5.3s | Good work. Now take care of the Mind Control Center. | Good work. Now take care of the mine control center. | ✅ |
| `r4.wav` | 7.6s | wow you were doing very well seems like it was water under the mines swim across to the chest now | Wow, you are doing very well. Seems like there was water under the mines. Swim across to the chest now. | ✅ |
| `r5.wav` | 6.35s | Nice job! Now get back to the vault. The authorization card should be there. | Nice job! Now get back to the vault. The authorization card should be there. | ✅ |
| `r6.wav` | 4.25s | Holy hell! Moonawar! Take cover! | Holy hell, Munawar! Take cover! | ✅ |
| `r7.wav` | 5.4s | What? That appears to be Brutus. Too bad you will have to fight him. | What? That appears to be Brutus. Too bad, you will have to fight him. | ✅ |
| `r8.wav` | 7.4s | Excellent work, Mona War. You are doing very well, but be patient, the machine should shoot off soon. | Excellent work, Munawar. You are doing very well, but be patient, the machine should shut off soon. | ✅ |
| `r9.wav` | 9.0s | Okay, it's off. But be careful of the camera. Don't get too close. There should be a way to destroy it from a long shot though. | Okay, it is off. But be careful of the camera. Do not get too close. There should be a way to destroy it from a long shot though. | ✅ |
| `r10.wav` | 5.15s | Oh no! Be careful! That looks like Brutus experiment! | Oh no! Be careful! That looks like Brutus's experiment! | ✅ |
| `r11.wav` | 8.55s | Oh, job, well done. Hang in there, we'll be landing a chopper and boobers roof, then we'll send someone inside to pick you up. | Oh, job well done. Hang in there, we will be landing a chopper on Brutus's roof, then we will send someone inside to pick you up. | ✅ |
| `r12.wav` | 8.28s | Moonawar! Moonawar! Can you hear me? Moonawar! Moonawar! Hahahahaha! | Munawar! Munawar! Can you hear me? Munawar! Munawar! Hahahahaha! | ✅ |
| `r13.wav` | 3.4s | Hey, that must be the supply room! | Hey, that must be the supply room! | ✅ |
| `r14.wav` | 5.65s | That looks like the panel room. The control panel should be in the northeast corner. | That looks like the panel room. The control panel should be in the northeast corner. | ✅ |
| `r15.wav` | 5.25s | That appears to be the weaponry. The weapons are in the corners of the room. | That appears to be the weaponry. The weapons are in the corners of the room. | ✅ |
| `r16.wav` | 3.75s | Moon I work, your health is dangerously low. | Munawar, your health is dangerously low. | ✅ |
| `r17.wav` | 4.5s | Oh damn! Moonawar! Run! Run! | Oh damn! Munawar! Run! Run! | ✅ |
| ~~`narratives/intro.wav`~~（合成语音，已移除，改屏幕阅读器） | 13.37s | Treasure Hunt version 4, Copyrighted 2002-2004 by Munawar Bajani and the BPC program software division. This game is written by Munawar Bajani sounds produced by Philip Benfall Music composed by Kelly Soperja. Press spac | Treasure Hunt version 4, copyrighted 2002 to 2004 by Munawar Bijani and the BPC Programs software division. This game is written by Munawar Bijani, sounds produced by Philip Bennefall, music composed by Kelly Sapergia. P | ✅ |

> 说明：ASR 会把专有名词听错（`Munawar` 被识别成 `Moonawar`/`No no war`，`Bennefall` 成 `Benfall`，`Sapergia` 成 `Soperja`，`shut off` 成 `shoot off`，`restocked` 成 `de-stocked`，`chopper on Brutus's roof` 成 `chopper and boobers roof`）。工程里的文本按**语义正确的拼写**整理，语序与录音一致；逐字差异仅限这些专有名词/同音词。

## 二、删除的合成语音（改由屏幕阅读器朗读）

`sounds/narratives/` 下的单字/短语提示（`nwall`、`nchest`、`npos1`、`neast`、`ntfeet`、`nums/*` 等）是 2004 年合成语音。抽查识别结果（ASR 对合成语音准确率很低，这是合成音的典型特征）：

| 文件 | ASR | 该格子的语义（工程里用屏幕阅读器读） |
| --- | --- | --- |
| `narratives/nwall.wav` | of all | wall / 墙 |
| `narratives/nchest.wav` | Let's test | chest / 箱子 |
| `narratives/nnothing.wav` | Nothing. | nothing / 没有 |
| `narratives/nsouth.wav` | out | south / 南 |
| `narratives/ntfeet.wav` | Please | feet / 英尺 |
| `narratives/nums/10.wav` | 10 | 数字 10 |
| `narratives/nyes.wav` | Yes. | yes / 是 |

## 三、未使用的真人录音

`menu_*.wav`（31 个菜单项朗读）与 `mnureg*.wav`（注册说明）也是真人录音，但本移植的菜单项与注册流程都和原版不同（新增了语言切换、没有注册），所以没有打进游戏；原始文件仍在 `Treasure-Hunt` 仓库里。

## 四、复核方法

```
python3 tools/transcribe_audio.py     # 需要 faster-whisper（pip install faster-whisper）
```

脚本会把每个 wav 的 ASR 结果写成 TSV，便于和 `strings.nvgt` 里的文本对照。

## 六、2026-12-05 第二次更正：合成语音范围与播放方式

- `intro.wav`、`menu_*.wav`、`mnureg*.wav`、`narratives/n*`、`nums/*` 全部是 **2004 年合成语音**，
  只有 `r1..r17.wav` 是真人（Philip Bennefall 录的剧情）。
- 因此本版**只播放 r1..r17 的录音**；开场版权、声音教学、菜单、物体提示改由屏幕阅读器朗读。
- 播放方式：**不用 `sound` 对象**，全部走 `sound_pool`（槽位播完自动回收）。
  用 `sound` 播开场与循环音乐时，播完/循环一次后游戏会卡死——这是已修掉的 bug。
- 开场顺序按原版：先念版权 → 再念「Press space or enter to continue」→ **等玩家确认**才进菜单，
  保证提示不会被菜单播报打断（触屏点一下等同按空格）。
