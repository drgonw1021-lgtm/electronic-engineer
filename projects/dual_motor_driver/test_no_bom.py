import re, os, uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SUB = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
NL = "\r\n"   # CRLF

def extract(data, name):
    m = re.search(r'\(symbol "' + re.escape(name) + r'"', data)
    if not m: return None
    start = m.start()
    depth = 0
    for i in range(start, len(data)):
        if data[i] == '(': depth += 1
        elif data[i] == ')':
            depth -= 1
            if depth == 0:
                return data[start:i+1]
    return None

with open(SUB, 'r', encoding='utf-8') as f:
    data = f.read()

sym_c   = extract(data, "Device:C")
sym_r   = extract(data, "Device:R")
sym_gnd = extract(data, "power:GND")

# lib_symbols 块 (保持 subsheet1 的缩进格式)
lib = "(lib_symbols" + NL + NL.join([
    "\t\t" + s for s in [sym_c, sym_r, sym_gnd]
]) + NL + "\t)"

proj_uuid = str(uuid.uuid4()).upper()
c_uuid = str(uuid.uuid4()).upper()

inst = f"(symbol{NL}" + \
    f"\t(lib_id \"Device:C\"){NL}" + \
    f"\t(at 100 100 0){NL}" + \
    f"\t(unit 1){NL}" + \
    f"\t(exclude_from_sim no){NL}" + \
    f"\t(in_bom yes){NL}" + \
    f"\t(on_board yes){NL}" + \
    f"\t(dnp no){NL}" + \
    f"\t(fields_autoplaced yes){NL}" + \
    f"\t(uuid \"{c_uuid}\"){NL}" + \
    f"\t(property (id 0) (astring \"C1\") (at 103 99 0){NL}" + \
    f"\t\t(effects (font (size 1.27 1.27))){NL}" + \
    f"\t){NL}" + \
    f"\t(property (id 1) (astring \"100n\") (at 103 103 0){NL}" + \
    f"\t\t(effects (font (size 1.27 1.27))){NL}" + \
    f"\t){NL}" + \
    f"\t(instances{NL}" + \
    f"\t\t(project \"dual_motor_driver\"){NL}" + \
    f"\t\t(path \"/\"){NL}" + \
    f"\t\t(reference \"C1\"){NL}" + \
    f"\t\t(unit 1){NL}" + \
    f"\t){NL}" + \
    f")"

sch = f"(kicad_sch{NL}" + \
    f"\t(version 20241209){NL}" + \
    f"\t(generator \"eeschema\"){NL}" + \
    f"\t(generator_version \"9.0\"){NL}" + \
    f"\t(uuid \"{proj_uuid}\"){NL}" + \
    f"\t(paper \"A4\"){NL}" + \
    f"\t{lib}{NL}" + \
    f"\t{inst}{NL}" + \
    f")"

out = os.path.join(PROJ_DIR, "test_no_bom.sch")
with open(out, 'wb') as f:
    f.write(sch.encode('utf-8'))

# Verify bytes
with open(out, 'rb') as f:
    b = f.read(30)
print(f"First 30 bytes: {b.hex()}")
print(f"  -> {repr(b)}")
# Should be: 28-6B-69-63-61-64-5F-73-63-68-0D-0A-09-28-76-65-72
print(f"Expected first bytes (CRLF): 28-6b-69-63-61-64-5f-73-63-68-0d-0a...")