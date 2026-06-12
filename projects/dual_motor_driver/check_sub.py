src = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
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

after_lib = data[ls_end:]
print("After lib_symbols (first 800 chars):")
print(repr(after_lib[:800]))
print("")
print("Has ') (symbol':", ") (symbol" in after_lib)
print("Has '(text':", "(text" in after_lib)
print("After lib starts with:", repr(after_lib[:50]))