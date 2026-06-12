import re, os, uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SRC = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
NFC = r"F:\KiCad\10.0\share\kicad\demos\royalblue54L_feather\nfc_antenna\RoyalBlue54L-NFC-Antenna\RoyalBlue54L-NFC-Antenna.kicad_sch"
NL = "\r\n"

def extract_sym(data, name):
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
with open(SRC, 'r', encoding='utf-8') as f:
    src_data = f.read()

sym_c   = extract_sym(src_data, "Device:C")
sym_r   = extract_sym(src_data, "Device:R")
sym_gnd = extract_sym(src_data, "power:GND")

# lib_symbols 块 - 2个tab缩进 (与 RoyalBlue54L 一致)
lib_items = "\n\n".join([
    "\t\t" + sym_c,
    "\t\t" + sym_r,
    "\t\t" + sym_gnd
])
lib = "(lib_symbols" + NL + lib_items + NL + "\t)"

# 从 RoyalBlue54L 提取根级符号格式
with open(NFC, 'r', encoding='utf-8') as f:
    nfc_data = f.read()

# 找第一个根级符号
ls_start = nfc_data.index("(lib_symbols")
depth = 0
for i in range(ls_start, len(nfc_data)):
    if nfc_data[i] == '(':
        depth += 1
    elif nfc_data[i] == ')':
        depth -= 1
        if depth == 0:
            ls_end = i + 1
            break

after_lib = nfc_data[ls_end:]
m = re.search(r'\(symbol\n', after_lib)
if not m:
    # try with tab
    m = re.search(r'\(symbol\n\t', after_lib)

start_offset = after_lib.index("(symbol")
depth = 0
for i in range(start_offset, len(after_lib)):
    if after_lib[i] == '(':
        depth += 1
    elif after_lib[i] == ')':
        depth -= 1
        if depth == 0:
            inst_template = after_lib[start_offset:i+1]
            break

print(f"Symbol instance template length: {len(inst_template)}")
print(f"Template:\n{inst_template[:500]}")

# 生成根级符号实例
def make_inst(template, lib_id, x, y, ref, value, u):
    inst = template
    inst = re.sub(r'\(lib_id "[^"]+"\)', f'(lib_id "{lib_id}")', inst)
    inst = re.sub(r'\(at [\d.-]+ [\d.-]+ [\d.-]+\)', f'(at {x} {y} 0)', inst)
    inst = re.sub(r'\(uuid "[^"]+"\)', f'(uuid "{str(uuid.uuid4()).upper()}")', inst)
    inst = re.sub(r'\(property "Reference" "[^"]+"\n\t+\(at [^)]+\)\n\t+\(effects[^)]+\)\s*\)',
                  f'(property "Reference" "{ref}"\n\t\t\t(at {x} {y+10} 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)\n\t\t)',
                  inst)
    inst = re.sub(r'\(property "Value" "[^"]+"\n\t+\(at [^)]+\)\n\t+\(effects[^)]+\)\s*\)',
                  f'(property "Value" "{value}"\n\t\t\t(at {x} {y-10} 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)\n\t\t)',
                  inst)
    # 简化 pin 部分
    pin_m = re.search(r'\(pin "1"\n\t+\(uuid "[^"]+"\)\n\t+\)\n\t+\(pin "2"', inst)
    if not pin_m:
        # Remove pins for simplicity
        inst = re.sub(r'\n\t+\(pin "[^"]+"\n\t+\(uuid "[^"]+"\)\n\t+\)', '', inst)
    return inst

c1_inst = make_inst(inst_template, "Device:C", 100, 100, "C1", "100n", 1)
r1_inst = make_inst(inst_template, "Device:R", 150, 100, "R1", "10k", 1)
gnd1_inst = make_inst(inst_template, "power:GND", 100, 80, "GND1", "GND", 1)

print(f"\nC1 instance:\n{c1_inst[:300]}")

# 构建完整原理图
proj_uuid = str(uuid.uuid4()).upper()
sch = (
    f"(kicad_sch{NL}" +
    f"\t(version 20250114){NL}" +
    f"\t(generator \"eeschema\"){NL}" +
    f"\t(generator_version \"9.0\"){NL}" +
    f"\t(uuid \"{proj_uuid}\"){NL}" +
    f"\t(paper \"A4\"){NL}" +
    f"\t(lib_symbols{NL}" +
    f"\t\t(symbol \"power:GND\"{NL}" +
    f"\t\t\t(pin_names{NL}" +
    f"\t\t\t\t(offset 0){NL}" +
    f"\t\t\t\t(hide yes){NL}" +
    f"\t\t\t){NL}" +
    f"\t\t\t(exclude_from_sim no){NL}" +
    f"\t\t\t(in_bom yes){NL}" +
    f"\t\t\t(on_board yes){NL}" +
    f"\t\t\t(power_instant){NL}" +
    f"\t\t\t(property \"Reference\" \"#FLG\"{NL}" +
    f"\t\t\t\t(at 0 0 0){NL}" +
    f"\t\t\t\t(effects{NL}" +
    f"\t\t\t\t\t(font{NL}" +
    f"\t\t\t\t\t\t(size 1.27 1.27){NL}" +
    f"\t\t\t\t\t){NL}" +
    f"\t\t\t\t\t(hide yes){NL}" +
    f"\t\t\t\t){NL}" +
    f"\t\t\t){NL}" +
    f"\t\t\t(property \"Value\" \"GND\"{NL}" +
    f"\t\t\t\t(at 0 -1.905 0){NL}" +
    f"\t\t\t\t(effects{NL}" +
    f"\t\t\t\t\t(font{NL}" +
    f"\t\t\t\t\t\t(size 1.27 1.27){NL}" +
    f"\t\t\t\t\t){NL}" +
    f"\t\t\t\t){NL}" +
    f"\t\t\t){NL}" +
    f"\t\t\t(symbol \"power:GND\"{NL}" +
    f"\t\t\t\t(polyline{NL}" +
    f"\t\t\t\t\t(pts{NL}" +
    f"\t\t\t\t\t\t(xy 0 0) (xy -0.508 0) (xy 0.508 0){NL}" +
    f"\t\t\t\t\t){NL}" +
    f"\t\t\t\t\t(stroke (width 0) (type default)){NL}" +
    f"\t\t\t\t\t(fill (type none)){NL}" +
    f"\t\t\t\t){NL}" +
    f"\t\t\t\t(line (stroke (width 0) (type default)) (pts (xy 0 -1.27) (xy 0 -2.54))){NL}" +
    f"\t\t\t){NL}" +
    f"\t\t){NL}" +
    f"\t){NL}" +
    f"{lib}{NL}" +
    f"{gnd1_inst}{NL}" +
    f"{c1_inst}{NL}" +
    f"{r1_inst}{NL}" +
    f")"
)

out = os.path.join(PROJ_DIR, "test_root_v2.sch")
with open(out, 'wb') as f:
    f.write(sch.encode('utf-8'))

print(f"\nWritten: {out} ({os.path.getsize(out)} bytes)")

# Quick test
import subprocess
result = subprocess.run(
    [r"F:\KiCad\10.0\bin\kicad-cli.exe", "sch", "export", "svg", out,
     "--output", os.path.join(PROJ_DIR, "svg_test")],
    capture_output=True, text=True
)
print(f"Result: {result.returncode}")
print(f"Stdout: {result.stdout}")
print(f"Stderr: {result.stderr}")