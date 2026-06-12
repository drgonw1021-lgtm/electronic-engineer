import re, os, uuid

src = r"F:\KiCad\10.0\share\kicad\demos\royalblue54L_feather\nfc_antenna\RoyalBlue54L-NFC-Antenna\RoyalBlue54L-NFC-Antenna.kicad_sch"
with open(src, 'r', encoding='utf-8') as f:
    data = f.read()

lines = data.split('\n')
print("=== RoyalBlue54L-NFC-Antenna.kicad_sch ===")
print("Lines 1-20:")
for i, l in enumerate(lines[:20], 1):
    print(f"{i}: {repr(l)}")

print(f"\nHas title_block: {data.find('(title_block') >= 0}")
print(f"Has symbol_instances: {data.find('(symbol_instances') >= 0}")

# lib_symbols end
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
print(f"\nAfter lib_symbols (first 600 chars):")
print(repr(after_lib[:600]))