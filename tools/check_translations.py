#!/usr/bin/env python3
"""检查中文翻译覆盖率：
1) 每条 say()/say_seq()/say_extra() 的整句英文，是否在 lang.nvgt 的 tr_add 词条里；
2) inline T("en","zh") 是否有中文为空、或中英完全相同（作弊码除外）；
3) 统计动态拼接句（用 + 拼出来的），提示它们必须自己用 T()。
用法：python3 tools/check_translations.py
"""
import re, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
lang = (root / 'lang.nvgt').read_text(encoding='utf-8')
entries = {}
for m in re.finditer(r'tr_add\("((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\)', lang):
    entries[m.group(1)] = m.group(2)

CHEAT_CODES = {'i hate teleports!', 'i want all weapons!',
               'unlimit my health now!', 'unlimit my bullets now!'}

# 首次运行选语言时还不知道用户选哪种语言，这三句本来就是中英各说一遍
FIRST_RUN = {'Choose a language.', '中文。', 'English.'}

def first_arg(t, start):
    depth, i = 1, start
    while i < len(t) and depth > 0:
        c = t[i]
        if c == '"':
            i += 1
            while i < len(t) and t[i] != '"':
                if t[i] == '\\': i += 1
                i += 1
        elif c in '([': depth += 1
        elif c in ')]': depth -= 1
        elif c == ',' and depth == 1: return t[start:i]
        i += 1
    return t[start:i]

missing, dynamic, inline_same = [], [], []
for p in sorted(root.glob('*.nvgt')):
    if p.name == 'lang.nvgt': continue
    t = p.read_text(encoding='utf-8')
    for m in re.finditer(r'\b(say|say_seq|say_extra|say_extra_t)\s*\(', t):
        arg = first_arg(t, m.end()).strip()
        line = t[:m.end()].count('\n') + 1
        if arg.startswith('T('):
            continue
        if arg.startswith('"') and arg.endswith('"') and '"' not in arg[1:-1]:
            lit = arg[1:-1]
            if lit not in entries and lit not in FIRST_RUN:
                missing.append((p.name, line, lit))
        else:
            dynamic.append((p.name, line, arg[:70]))
    for m in re.finditer(r'T\("((?:[^"\\]|\\.)*)",\s*"((?:[^"\\]|\\.)*)"\)', t):
        en, zh = m.group(1), m.group(2)
        if en == zh and en not in CHEAT_CODES:
            inline_same.append((p.name, en))

print(f"词条表 {len(entries)} 条")
print(f"整句缺翻译: {len(missing)}")
for f, l, s in missing: print(f"  {f}:{l}  {s[:70]}")
print(f"中英相同的 T() 对: {len(inline_same)}")
for f, s in inline_same: print(f"  {f}  {s[:60]}")
print(f"动态拼接句（需自行 T 双语）: {len(dynamic)}")
for f, l, s in dynamic: print(f"  {f}:{l}  {s}")
sys.exit(1 if missing or inline_same else 0)
