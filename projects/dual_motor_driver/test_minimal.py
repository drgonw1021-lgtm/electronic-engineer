import re, os
PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SUB = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
with open(SUB, 'r', encoding='utf-8') as f:
    data = f.read()

def extract(data, name):
    m = re.search(r'\(symbol "' + re.escape(name) + r'"', data)
    if not m: return None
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

sym_c = extract(data, "Device:C")
sym_r = extract(data, "Device:R")
print(f"C: {len(sym_c)}, R: {len(sym_r)}")

lib = f"(lib_symbols\n  {sym_c}\n  {sym_r}\n)"
import uuid
proj_uuid = str(uuid.uuid4()).upper()

# 根级符号实例 (完全仿照 subsheet1)
u1_uuid = str(uuid.uuid4()).upper()
inst = f"""(symbol
    (lib_id "Device:C")
    (at 100 100 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{u1_uuid}")
    (property (id 0) (astring "C1") (at 103 99 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "100n") (at 103 103 0)
      (effects (font (size 1.27 1.27)))
    )
    (instances
      (project "dual_motor_driver"
        (path "/{proj_uuid}"
          (reference "C1")
          (unit 1)
        )
      )
    )
  )"""

sch = f"""(kicad_sch
  (version 20241209)
  (generator "eeschema")
  (generator_version "9.0")
  (uuid "{proj_uuid}")
  (paper "A4")
  {lib}
  {inst}
)
"""
out = os.path.join(PROJ_DIR, "test_minimal.sch")
with open(out, 'w', encoding='utf-8') as f:
    f.write(sch)
print(f"Written: {out} ({len(sch)} chars)")