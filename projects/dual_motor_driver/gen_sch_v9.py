#!/usr/bin/env python3
"""
用 KiCad 9 格式 (version=20241209) 生成原理图
验证结论: KiCad 10 CLI 可以读取 KiCad 9 格式 (20241209) 文件
"""
import re, uuid as _uuid, os

KIcad_sym = r"F:\KiCad\10.0\share\kicad\symbols"
PROJ_DIR  = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SCH_VER   = "20241209"   # KiCad 9 格式（KiCad 10 CLI 确认可读）

def u():
    return str(_uuid.uuid4()).upper()

def extract_symbol_raw(lib_path, symbol_name):
    """从 .kicad_sym 库提取完整符号定义（KiCad 9 格式）"""
    with open(lib_path, 'r', encoding='utf-8') as f:
        data = f.read()

    # 库名 (用于 lib_id: libname:symbolname)
    lib_basename = os.path.basename(lib_path).replace(".kicad_sym", "")

    candidates = [symbol_name, symbol_name + "_0_1", symbol_name + "_1_1", symbol_name + "_0_0"]
    for cand in candidates:
        pattern = r'\(symbol "' + re.escape(cand) + r'"'
        m = re.search(pattern, data)
        if m:
            start = m.start()
            next_m = re.search(r'\(symbol "[^"]+"', data[start + 8:])
            end = start + 8 + (next_m.start() if next_m else len(data))
            raw = data[start:end]

            # 修正 lib_id: libname:symbolname (去掉版本后缀)
            base = cand.split("_")[0]
            raw = re.sub(r'\(symbol "' + re.escape(cand) + r'"',
                         f'(symbol "{lib_basename}:{base}"', raw)
            return raw, f"{lib_basename}:{base}"
    return None, None

def main():
    print("=== KiCad 9 格式原理图生成器 ===")
    print(f"版本: {SCH_VER} (KiCad 10 CLI 验证可读)")

    # 符号列表
    targets = [
        (os.path.join(KIcad_sym, "MCU_Microchip_ATtiny.kicad_sym"), "ATtiny13A-S"),
        (os.path.join(KIcad_sym, "Driver_Motor.kicad_sym"), "DRV8833PW"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"), "C"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"), "R"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"), "LED"),
        (os.path.join(KIcad_sym, "Switch.kicad_sym"), "SW_Push"),
        (os.path.join(KIcad_sym, "Connector.kicad_sym"), "Conn_01x02_Pin"),
    ]

    symbols = {}
    for lib_path, sym_name in targets:
        raw, lib_id = extract_symbol_raw(lib_path, sym_name)
        if raw:
            symbols[lib_id] = raw
            print(f"  [OK] {lib_id}")
        else:
            print(f"  [FAIL] {sym_name} in {os.path.basename(lib_path)}")

    # === 构建原理图 ===
    proj_uuid = u()

    # lib_symbols 块
    lib_parts = ["(lib_symbols"]
    for lib_id, raw in symbols.items():
        lib_parts.append("  " + raw)
    lib_parts.append(")")
    lib_block = "\n".join(lib_parts)

    # === 根级符号实例 ===
    def make_instance(lib_id, ref, val, fp, x, y):
        inst_uuid = u()
        return f"""(symbol
    (lib_id "{lib_id}")
    (at {x} {y} 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{inst_uuid}")
    (property (id 0) (astring "{ref}") (at {x-5} {y-3} 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "{val}") (at {x+5} {y-3} 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 2) (astring "{fp}") (at 0 0 0)
      (effects (font (size 1.27 1.27)) (hide yes))
    )
    (instances
      (project ""
        (path "/{proj_uuid}"
          (reference "{ref}")
          (unit 1)
        )
      )
    )
  )"""

    u1 = make_instance("MCU_Microchip_ATtiny:ATtiny13A", "U1", "ATtiny13A",
                        "Package_DIP:DIP-8_W7.62mm", 100, 100)
    u2 = make_instance("Driver_Motor:DRV8833", "U2", "DRV8833PW",
                        "Package_SO:TSSOP-16_4.4x5mm_P0.65mm", 200, 100)
    j1 = make_instance("Connector:Conn", "J1", "BAT_IN",
                        "Connector_PinSocket_1.00mm:PinSocket_1x02_P2.00mm", 100, 160)
    j2 = make_instance("Connector:Conn", "J2", "M1_OUT",
                        "TerminalBlock:TerminalBlock_1x02_P5.08mm", 300, 160)
    j3 = make_instance("Connector:Conn", "J3", "M2_OUT",
                        "TerminalBlock:TerminalBlock_1x02_P5.08mm", 300, 200)

    sch = f"""(kicad_sch
  (version {SCH_VER})
  (generator "eeschema")
  (generator_version "9.0")
  (uuid "{proj_uuid}")
  (paper "A4")
  {lib_block}
  {u1}
  {u2}
  {j1}
  {j2}
  {j3}
)
"""
    out_path = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(sch)
    print(f"\n[OK] Written: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    main()
