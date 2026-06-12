src = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver\test_root_v2.sch"
with open(src, 'rb') as f:
    data = f.read()
print(f"File size: {len(data)} bytes")
print(f"First 30 bytes hex: {data[:30].hex()}")
decoded = data.decode('utf-8')
lines_dec = decoded.split('\n')
for i, l in enumerate(lines_dec[:20], 1):
    print(f"{i}: {repr(l[:120])}")
print(f"\nTotal lines: {len(lines_dec)}")
print(f"Has title_block: {'(title_block' in decoded}")
print(f"Has lib_symbols: {'(lib_symbols' in decoded}")
