import re, os, uuid
src = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
dst = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver\test_with_titleblock.sch"

with open(src, 'rb') as f:
    data = f.read()

# Insert title_block after (paper "A4")
data_str = data.decode('utf-8')

# Find (paper "A4") and insert title_block after it
title_block = """
  (title_block
    (title "Dual Motor Driver")
    (date "2026-06-11")
    (rev "1.0")
    (company "CircuitCraftsman")
  )"""

# Replace (paper "A4") with (paper "A4") + title_block
data_str = data_str.replace(
    '(paper "A4")',
    '(paper "A4")' + title_block,
    1  # only first occurrence
)

with open(dst, 'wb') as f:
    f.write(data_str.encode('utf-8'))

with open(dst, 'rb') as f:
    first = f.read(50)
print("Written: " + str(os.path.getsize(dst)) + " bytes")
# Check around title_block
idx = data_str.index('(title_block')
print("title_block at index: " + str(idx))