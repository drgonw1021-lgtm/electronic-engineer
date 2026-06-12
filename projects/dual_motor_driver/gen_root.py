import re, os, uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SUB = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
CMPX = r"F:\KiCad\10.0\share\kicad\demos\complex_hierarchy\complex_hierarchy.kicad_sch"
NL = "\r\n"

def extract(data, name):
    m = re.search(r'\(symbol "' + re.escape(name) + r'"', data)
    if not m:
        print(f"NOT FOUND: {name}")
        return None
    start = m.start()
    depth = 0
    for i in range(start, len(data)):
        if data[i] == '(':
            depth += 1
        elif data[i] == ')':
            depth -= 1
            if depth == 0:
                return data[start:i+1]
    return None

# 从 subsheet1 提取符号
with open(SUB, 'r', encoding='utf-8') as f:
    sub_data = f.read()

sym_c   = extract(sub_data, "Device:C")
sym_r   = extract(sub_data, "Device:R")
sym_gnd = extract(sub_data, "power:GND")

# lib_symbols
lib = "(lib_symbols" + NL + NL.join([
    "\t\t" + s for s in [sym_c, sym_r, sym_gnd]
]) + NL + "\t)"

# 从 complex_hierarchy 提取根级符号实例
with open(CMPX, 'r', encoding='utf-8') as f:
    cmp_data = f.read()

# 找第一个根级符号
ls_start = cmp_data.index("(lib_symbols")
depth = 0
for i in range(ls_start, len(cmp_data)):
    if cmp_data[i] == '(':
        depth += 1
    elif cmp_data[i] == ')':
        depth -= 1
        if depth == 0:
            ls_end = i + 1
            break

after_lib = cmp_data[ls_end:]
m = re.search(r'\(symbol\s+\(', after_lib)
if m:
    start = m.start()
    depth = 0
    for i in range(ls_end + start, len(cmp_data)):
        if cmp_data[i] == '(':
            depth += 1
        elif cmp_data[i] == ')':
            depth -= 1
            if depth == 0:
                inst = cmp_data[ls_end + start:i+1]
                break

# 修改符号实例
proj_uuid = str(uuid.uuid4()).upper()
c_uuid = str(uuid.uuid4()).upper()

# 修改实例：lib_id = Device:C, 位置 = 100 100, 移除 mirror
inst_modified = inst.replace(
    '(lib_id "complex_hierarchy:CONN_2")',
    '(lib_id "Device:C")'
).replace(
    '(at 41.91 66.04 0)',
    '(at 100 100 0)'
)
# 移除 mirror y
inst_modified = re.sub(r'\(mirror y\)' + NL + r'\t+', '', inst_modified)
# 修改 uuid
inst_modified = re.sub(
    r'\(uuid "[^"]+"\)',
    f'(uuid "{c_uuid}")',
    inst_modified
)
# 修改 reference
inst_modified = re.sub(
    r'\(property "Reference" "[^"]+"',
    '(property "Reference" "C1"',
    inst_modified
)
# 修改 value
inst_modified = re.sub(
    r'\(property "Value" "[^"]+"',
    '(property "Value" "100n"',
    inst_modified
)
# 修改 instances path: 使用 root_uuid
inst_modified = re.sub(
    r'\(project "[^"]+"\s*\(path "/[^"]+"\s*\(reference "[^"]+"\)\s*\(unit 1\)\s*\)',
    f'(project "dual_motor_driver"{NL}\t\t\t\t(path "/{proj_uuid}"{NL}\t\t\t\t\t(reference "C1"){NL}\t\t\t\t\t(unit 1){NL}\t\t\t\t))',
    inst_modified
)

proj_uuid2 = str(uuid.uuid4()).upper()
inst_modified2 = inst.replace(
    '(lib_id "complex_hierarchy:CONN_2")',
    '(lib_id "Device:R")'
).replace(
    '(at 41.91 66.04 0)',
    '(at 150 100 0)'
)
inst_modified2 = re.sub(r'\(mirror y\)' + NL + r'\t+', '', inst_modified2)
inst_modified2 = re.sub(
    r'\(uuid "[^"]+"\)',
    f'(uuid "{str(uuid.uuid4()).upper()}")',
    inst_modified2
)
inst_modified2 = re.sub(
    r'\(property "Reference" "[^"]+"',
    '(property "Reference" "R1"',
    inst_modified2
)
inst_modified2 = re.sub(
    r'\(property "Value" "[^"]+"',
    '(property "Value" "10k"',
    inst_modified2
)
inst_modified2 = re.sub(
    r'\(project "[^"]+"\s*\(path "/[^"]+"\s*\(reference "[^"]+"\)\s*\(unit 1\)\s*\)',
    f'(project "dual_motor_driver"{NL}\t\t\t\t(path "/{proj_uuid2}"{NL}\t\t\t\t\t(reference "R1"){NL}\t\t\t\t\t(unit 1){NL}\t\t\t\t))',
    inst_modified2
)

sch = (
    f"(kicad_sch{NL}" +
    f"\t(version 20250114){NL}" +
    f"\t(generator \"eeschema\"){NL}" +
    f"\t(generator_version \"9.0\"){NL}" +
    f"\t(uuid \"{proj_uuid}\"){NL}" +
    f"\t(paper \"A4\"){NL}" +
    f"\t(title_block{NL}" +
    f"\t\t(title \"Dual Motor Driver\"){NL}" +
    f"\t\t(date \"2026-06-11\"){NL}" +
    f"\t\t(rev \"1.0\"){NL}" +
    f"\t\t(company \"CircuitCraftsman\"){NL}" +
    f"\t){NL}" +
    f"\t{lib}{NL}" +
    f"\t(inst_modified = ''){inst_modified}{NL}" +
    f"\t{inst_modified2}{NL}" +
    f")"
)

out = os.path.join(PROJ_DIR, "test_root.sch")
with open(out, 'wb') as f:
    f.write(sch.encode('utf-8'))
print(f"Written: {out} ({os.path.getsize(out)} bytes)")
print(f"UUID: {proj_uuid}")

# Show first 200 chars
with open(out, 'rb') as f:
    print("First 200 bytes:")
    print(f.read(200).decode('utf-8'))