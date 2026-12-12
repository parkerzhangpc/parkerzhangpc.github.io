import re

p = 'app/src/ui/BlessingFinale.js'
s = open(p, encoding='utf-8').read()
assert 'const TEXT_SECONDS = 4.0;' in s, 'TEXT_SECONDS not found'
s = s.replace('const TEXT_SECONDS = 4.0;', 'const TEXT_SECONDS = 9.0;')
open(p, 'w', encoding='utf-8').write(s)

p = 'app/src/ui/Controls.js'
s = open(p, encoding='utf-8').read()
new = """const DEFAULT_BLESSING = {
  to: 'TO: \u5f20\u7075',
  lines: [
    '\u5723\u8bde\u5feb\u4e50\uff01',
    '\u4f46\u613f\u8fd9\u4e2a\u51ac\u5929\uff0c\u7231\u4e0e\u597d\u8fd0\u540c\u5728\uff0c',
    '\u5728\u65e0\u6cd5\u9884\u6599\u7684\u672a\u6765\u91cc\uff0c',
    '\u6211\u4eec\u5e73\u5b89\u5c31\u597d\u3002',
    '\u795d\u7709\u76ee\u8212\u5c55\uff0c\u987a\u95ee\u51ac\u5b89\u3002',
  ],
  sender: 'parker',
};"""
s2, n = re.subn(r"const DEFAULT_BLESSING = \{.*?\n\};", new, s, flags=re.S)
assert n == 1, 'DEFAULT_BLESSING not replaced'
open(p, 'w', encoding='utf-8').write(s2)
print('patched ok')
