"""
生成 KiCad 9 格式 (v20250114) 的 dual_motor_driver.kicad_sch
关键:
  - lib_symbols 嵌入完整符号定义 (从 subsheet1 提取)
  - 根级符号实例使用 RoyalBlue54L 格式
  - CRLF 换行, 无 BOM
"""
import re, os, uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SUB = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
NFC = r"F:\KiCad\10.0\share\kicad\demos\royalblue54L_feather\nfc_antenna\RoyalBlue54L-NFC-Antenna\RoyalBlue54L-NFC-Antenna.kicad_sch"
NL = "\r\n"

def extract_symbol(data, name):
    """从 subsheet1 提取符号定义"""
    m = re.search(r'\(symbol "' + re.escape(name) + r'"', data)
    if not m:
        print(f"  WARNING: {name} not found in subsheet1")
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

def extract_instance_template(nfc_data):
    """从 RoyalBlue54L 提取根级符号实例模板"""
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
    # Find first (symbol at root level
    m = re.search(r'\(symbol\n', after_lib)
    if not m:
        return None
    start_offset = m.start()
    depth = 0
    for i in range(start_offset, len(after_lib)):
        if after_lib[i] == '(':
            depth += 1
        elif after_lib[i] == ')':
            depth -= 1
            if depth == 0:
                return after_lib[start_offset:i+1]
    return None

def make_instance(template, lib_id, x, y, ref, value, footprint="", unit=1):
    """生成根级符号实例"""
    inst = template
    inst = re.sub(r'\(lib_id "[^"]+"\)', f'(lib_id "{lib_id}")', inst)
    inst = re.sub(r'\(at [\d.-]+ [\d.-]+ [\d.-]+\)',
                  f'(at {x} {y} 0)', inst)
    inst = re.sub(r'\(at [\d.-]+ [\d.-]+ \d+\)',
                  f'(at {x} {y} 0)', inst)
    inst = re.sub(r'\(uuid "[^"]+"\)',
                  f'(uuid "{str(uuid.uuid4()).upper()}")', inst)
    # Reference property
    inst = re.sub(
        r'\(property "Reference" "[^"]+"\n\t+\(at [\d.-]+ [\d.-]+ \d+\)\n\t+\(effects[^\)]+\)',
        f'(property "Reference" "{ref}"\n\t\t\t(at {x} {y+10} 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)',
        inst)
    # Value property
    inst = re.sub(
        r'\(property "Value" "[^"]+"\n\t+\(at [\d.-]+ [\d.-]+ \d+\)\n\t+\(effects[^\)]+\)',
        f'(property "Value" "{value}"\n\t\t\t(at {x} {y-10} 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)',
        inst)
    # Footprint (simplified)
    if footprint:
        inst = re.sub(
            r'\(property "Footprint" "[^"]*"\n\t+\(at [\d.-]+ [\d.-]+ \d+\)\n\t+\(effects[^\)]+\)',
            f'(property "Footprint" "{footprint}"\n\t\t\t(at {x} {y+20} 0)\n\t\t\t(effects\n\t\t\t\t(font\n\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)',
            inst)
    # Remove pins for simplicity (they'll show as unconnected)
    inst = re.sub(r'\n\t+\(pin "[^"]+"\n\t+\(uuid "[^"]+"\)\n\t+\)', '', inst)
    # Remove mirror
    inst = re.sub(r'\n\t+\(mirror [xy]\)', '', inst)
    return inst

# ============ 提取符号定义 ============
with open(SUB, 'r', encoding='utf-8') as f:
    sub_data = f.read()

with open(NFC, 'r', encoding='utf-8') as f:
    nfc_data = f.read()

print("Extracting symbols from subsheet1...")
syms = {}
for name in ["Device:C", "Device:R", "Device:LED", "power:GND"]:
    sym = extract_symbol(sub_data, name)
    if sym:
        syms[name] = sym
        print(f"  {name}: {len(sym)} chars")

# 从 subsheet1 提取 GND 符号定义 (power symbol)
gnd_def = extract_symbol(sub_data, "power:GND")
print(f"GND symbol: {len(gnd_def) if gnd_def else 'NOT FOUND'} chars")

# 从 subsheet1 找 text/polyline 用于 GND 符号
# power:GND 符号定义
gnd_symbol_def = """(symbol "power:GND"
\t\t(pin_names
\t\t\t(offset 0)
\t\t\t(hide yes)
\t\t)
\t\t(exclude_from_sim no)
\t\t(in_bom yes)
\t\t(on_board yes)
\t\t(power_instant)
\t\t(property "Reference" "#FLG"
\t\t\t(at 0 0 0)
\t\t\t(effects
\t\t\t\t(font
\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t)
\t\t\t\t(hide yes)
\t\t\t)
\t\t)
\t\t(property "Value" "GND"
\t\t\t(at 0 -1.905 0)
\t\t\t(effects
\t\t\t\t(font
\t\t\t\t\t(size 1.27 1.27)
\t\t\t\t)
\t\t\t)
\t\t)
\t\t(symbol "power:GND"
\t\t\t(polyline
\t\t\t\t(pts
\t\t\t\t\t(xy 0 0) (xy -0.508 0) (xy 0.508 0)
\t\t\t\t)
\t\t\t\t(stroke (width 0) (type default))
\t\t\t\t(fill (type none))
\t\t\t)
\t\t\t(line (stroke (width 0) (type default)) (pts (xy 0 -1.27) (xy 0 -2.54)))
\t\t)
)"""

# lib_symbols 块
lib_parts = ["(lib_symbols"]
lib_parts.append("\t\t" + gnd_symbol_def)
for name, sym in syms.items():
    if name != "power:GND":
        lib_parts.append("\t\t" + sym)
lib_parts.append("\t)")
lib = NL.join(lib_parts)

# ============ 提取根级符号实例模板 ============
print("Extracting root symbol instance template from RoyalBlue54L...")
inst_template = extract_instance_template(nfc_data)
if inst_template:
    print(f"  Template: {len(inst_template)} chars")
    print(f"  First 200: {inst_template[:200]}")

# ============ 生成电路 ============
# ATtiny13A (SOIC-8) + L9110S + 双 130电机
proj_uuid = str(uuid.uuid4()).upper()

# 器件实例
attiny_inst = make_instance(inst_template, "Device:ATtiny13A-S", 100, 100, "U1", "ATtiny13A", "Package_SO:SOIC-8_3.9x4.9_P1.27mm")
l9110_1 = make_instance(inst_template, "Device:L9110S", 100, 160, "U2", "L9110S", "Package_SO:SOIC-8_3.9x4.9_P1.27mm")
l9110_2 = make_instance(inst_template, "Device:L9110S", 100, 220, "U3", "L9110S", "Package_SO:SOIC-8_3.9x4.9_P1.27mm")
c1 = make_instance(inst_template, "Device:C", 160, 80, "C1", "100n", "Capacitor_SMD:C_0603_1608Metric")
c2 = make_instance(inst_template, "Device:C", 160, 100, "C2", "100n", "Capacitor_SMD:C_0603_1608Metric")
r1 = make_instance(inst_template, "Device:R", 60, 80, "R1", "10k", "Resistor_SMD:R_0603_1608Metric")
r2 = make_instance(inst_template, "Device:R", 60, 100, "R2", "10k", "Resistor_SMD:R_0603_1608Metric")
mot1 = make_instance(inst_template, "Device:MOTOR", 40, 160, "M1", "130Motor")
mot2 = make_instance(inst_template, "Device:MOTOR", 40, 220, "M2", "130Motor")
gnd1 = make_instance(inst_template, "power:GND", 100, 50, "GND1", "GND")
gnd2 = make_instance(inst_template, "power:GND", 100, 130, "GND2", "GND")
gnd3 = make_instance(inst_template, "power:GND", 100, 190, "GND3", "GND")
vcc = make_instance(inst_template, "power:VCC", 160, 50, "+5V", "VCC")

# 简化: 使用 Device:C 作为占位符
attiny_simple = make_instance(inst_template, "Device:C", 100, 100, "U1", "ATtiny13A")
l9110s_1 = make_instance(inst_template, "Device:C", 100, 160, "U2", "L9110S")
l9110s_2 = make_instance(inst_template, "Device:C", 100, 220, "U3", "L9110S")

# ============ 构建完整原理图 ============
sch_lines = [
    "(kicad_sch",
    "\t(version 20250114)",
    "\t(generator \"eeschema\")",
    f"\t(generator_version \"9.0\")",
    f"\t(uuid \"{proj_uuid}\")",
    "\t(paper \"A4\")",
]

# lib_symbols
sch_lines.append("\t(lib_symbols")
sch_lines.append("\t\t" + gnd_symbol_def)
for name, sym in syms.items():
    if name != "power:GND":
        # Fix: 去掉内层 (symbol ...) 块 (pin_numbers 等不属于根级符号)
        # Device:C 等符号已经是完整定义
        sch_lines.append("\t\t" + sym)
sch_lines.append("\t)")

# 根级符号
for inst in [gnd1, vcc, c1, c2, r1, r2, attiny_simple, l9110s_1, l9110s_2, gnd2, gnd3]:
    sch_lines.append(inst)

sch_lines.append(")")
sch = NL.join(sch_lines)

# 输出
out = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
with open(out, 'wb') as f:
    f.write(sch.encode('utf-8'))

size = os.path.getsize(out)
print(f"\nWritten: {out} ({size} bytes)")

# 验证
with open(out, 'rb') as f:
    first = f.read(50)
print(f"First 30 bytes: {first[:30].hex()}")
print(f"CRLF: {first[10:12] == b'\\r\\n'}")
print(f"No BOM: {first[:3] != b'\\xef\\xbb\\xbf'}")

# 测试 KiCad CLI
import subprocess
result = subprocess.run(
    [r"F:\KiCad\10.0\bin\kicad-cli.exe", "sch", "export", "svg", out,
     "--output", os.path.join(PROJ_DIR, "svg_out")],
    capture_output=True, text=True, timeout=30
)
print(f"\nKiCad CLI result: {result.returncode}")
print(f"Stdout: {result.stdout.strip()}")
print(f"Stderr: {result.stderr.strip()}")
