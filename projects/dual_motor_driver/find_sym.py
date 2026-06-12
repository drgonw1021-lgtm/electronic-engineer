import re, os

src = r"F:\KiCad\10.0\share\kicad\demos\cm5_minima\CM5.kicad_sch"
with open(src, 'r', encoding='utf-8') as f:
    data = f.read()

# Find lib_symbols end
ls_start = data.index("(lib_symbols")
depth = 0
for i in range(ls_start, len(data)):
    if data[i] == '(':
        depth += 1
    elif data[i] == ')':
        depth -= 1
        if depth == 0:
            ls_end = i + 1
            break

# Find first root-level symbol
after_lib = data[ls_end:]
m = re.search(r'\(symbol\s+\(', after_lib)
if m:
    print("Found root symbol at offset:", m.start())
    print("Context (400 chars):")
    print(repr(after_lib[m.start():m.start()+400]))