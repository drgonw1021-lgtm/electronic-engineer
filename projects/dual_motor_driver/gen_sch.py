#!/usr/bin/env python3
"""
从 KiCad 官方符号库提取符号，构建 KiCad 10.0.3 合规原理图

KiCad 10 要求:
- version = 20250610 (YYYYMMDD)
- lib_symbols 包含完整内联符号定义（不能引用外部库）
- 根 sheet path 为 "/"
- 每个符号实例必须有 pin uuid 映射
"""
import re, uuid as _uuid, os

KIcad_sym = r"F:\KiCad\10.0\share\kicad\symbols"
PROJ_DIR  = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SCH_VER   = "20250610"   # KiCad 10.0 格式版本

def u():
    return str(_uuid.uuid4()).upper()

def extract_symbol(lib_path, symbol_name):
    """从 .kicad_sym 库提取完整符号定义"""
    with open(lib_path, 'r', encoding='utf-8') as f:
        data = f.read()

    # 找基础符号（含 _0_1 等版本后缀的内部单元）
    candidates = [symbol_name, symbol_name + "_0_1", symbol_name + "_1_1", symbol_name + "_0_0"]
    start_idx = None
    end_idx = None
    found_name = None

    for cand in candidates:
        pattern = r'\(symbol "' + re.escape(cand) + r'"'
        m = re.search(pattern, data)
        if m:
            start_idx = m.start()
            found_name = cand
            # 找符号结束（下一个 (symbol "..." 或文件尾）
            next_m = re.search(r'\(symbol "[^"]+"', data[start_idx + 8:])
            end_idx = start_idx + 8 + (next_m.start() if next_m else len(data))
            break

    if start_idx is None:
        return None, None

    raw = data[start_idx:end_idx]
    # 修改库标识符为内联格式（去掉版本后缀用于 lib_id）
    base_name = symbol_name.split("_")[0]
    # 保持原始库名:符号名的格式
    lib_id_prefix = os.path.basename(lib_path).replace(".kicad_sym", "")
    inline_raw = raw.replace(f'(symbol "{found_name}"', f'(symbol "{lib_id_prefix}:{base_name}"')
    return inline_raw, found_name

def extract_symbol_with_prefix(lib_path, lib_name, symbol_name):
    """提取并修正 lib_id"""
    raw, found = extract_symbol(lib_path, symbol_name)
    if raw is None:
        return None
    # 替换为 lib_prefix:symbol_name 格式
    base_sym = symbol_name.split("_")[0]
    # 已知: ATtiny13A-S 在 MCU_Microchip_ATtiny 库 → MCU_Microchip_ATtiny:ATtiny13A-S
    raw = re.sub(r'\(symbol "[^"]*"\s*\n?\s*\(pin_names', f'(symbol "{lib_name}:{base_sym}"\n        (pin_names', raw)
    return raw

def main():
    # ===== 提取符号定义 =====
    libs = [
        (os.path.join(KIcad_sym, "MCU_Microchip_ATtiny.kicad_sym"), "MCU_Microchip_ATtiny", "ATtiny13A-S"),
        (os.path.join(KIcad_sym, "Driver_Motor.kicad_sym"),         "Driver_Motor",         "DRV8833PW"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"),                "Device",               "C"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"),                "Device",               "R"),
        (os.path.join(KIcad_sym, "Device.kicad_sym"),                "Device",               "LED"),
        (os.path.join(KIcad_sym, "Switch.kicad_sym"),                "Switch",               "SW_Push"),
        (os.path.join(KIcad_sym, "Connector.kicad_sym"),             "Connector",            "Conn_01x02_Pin"),
    ]

    symbols = {}  # lib_id -> (raw_def, ref_name)
    for lib_path, lib_name, sym_name in libs:
        raw = extract_symbol_with_prefix(lib_path, lib_name, sym_name)
        if raw:
            base = sym_name.split("_")[0]
            lib_id = f"{lib_name}:{base}"
            symbols[lib_id] = raw
            print(f"[OK] {lib_id}")
        else:
            print(f"[FAIL] {lib_name}:{sym_name}")

    # ===== 生成原理图 =====
    proj_uuid = u()
    sheet_uuid = u()

    # lib_symbols 块
    lib_symbols_parts = []
    for lib_id, raw in symbols.items():
        lib_symbols_parts.append("    " + raw)

    lib_symbols_block = "\n".join(lib_symbols_parts)

    # ===== 根级符号实例 =====
    # U1 ATtiny13A
    u1_uuid = u()
    u1_pin_uuids = {str(i+1): u() for i in range(8)}

    # U2 DRV8833
    u2_uuid = u()
    u2_pin_uuids = {str(i+1): u() for i in range(16)}  # DRV8833 has more pins

    # J1 BAT_IN
    j1_uuid = u()
    j1_pin_uuids = {"1": u(), "2": u()}

    # J2 M1_OUT
    j2_uuid = u()
    j2_pin_uuids = {"1": u(), "2": u()}

    # J3 M2_OUT
    j3_uuid = u()
    j3_pin_uuids = {"1": u(), "2": u()}

    def make_sym_instance(lib_id, ref, val, footprint, x, y, pin_uuids):
        pin_lines = "\n".join([f'        (pin "{n}" (uuid "{uid}"))'
                               for n, uid in pin_uuids.items()])
        inst_path = "/" + u1_uuid if "ATtiny" in lib_id else "/" + u2_uuid
        return f"""  (symbol
    (lib_id "{lib_id}")
    (at {x} {y} 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{u()}")
    (property (id 0) (astring "{ref}") (at {x-5} {y-3.5} 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "{val}") (at {x+5} {y-3.5} 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 2) (astring "{footprint}") (at 0 0 0)
      (effects (font (size 1.27 1.27)) (hide yes))
    )
{pin_lines}
    (instances
      (project "dual_motor_driver"
        (path "/{sheet_uuid}"
          (reference "{ref}")
          (unit 1)
        )
      )
    )
  )"""

    u1 = make_sym_instance("MCU_Microchip_ATtiny:ATtiny13A", "U1", "ATtiny13A",
                           "Package_DIP:DIP-8_W7.62mm", 100, 100, u1_pin_uuids)
    u2 = make_sym_instance("Driver_Motor:DRV8833", "U2", "DRV8833PW",
                           "Package_SO:TSSOP-16_4.4x5mm_P0.65mm", 200, 100, u2_pin_uuids)
    j1 = make_sym_instance("Connector:Conn", "J1", "BAT_IN",
                           "Connector_PinSocket_1.00mm:PinSocket_1x02_P2.00mm", 100, 160, j1_pin_uuids)
    j2 = make_sym_instance("Connector:Conn", "J2", "M1_OUT",
                           "TerminalBlock:TerminalBlock_1x02_P5.08mm", 300, 160, j2_pin_uuids)
    j3 = make_sym_instance("Connector:Conn", "J3", "M2_OUT",
                           "TerminalBlock:TerminalBlock_1x02_P5.08mm", 300, 200, j3_pin_uuids)

    sch = f"""(kicad_sch (version {SCH_VER})
  (generator "kicad-cli (CircuitCraftsman)")
  (uuid "{proj_uuid}")
  (paper "A4")
  (lib_symbols
{lib_symbols_block}
  )
{u1}
{u2}
{j1}
{j2}
{j3}
  (symbol_instances
    (path "/{u1_uuid}"
      (reference "U1")
      (unit 1)
      (value "ATtiny13A")
      (footprint "Package_DIP:DIP-8_W7.62mm")
    )
    (path "/{u2_uuid}"
      (reference "U2")
      (unit 1)
      (value "DRV8833PW")
      (footprint "Package_SO:TSSOP-16_4.4x5mm_P0.65mm")
    )
    (path "/{j1_uuid}"
      (reference "J1")
      (unit 1)
      (value "BAT_IN")
      (footprint "Connector_PinSocket_1.00mm:PinSocket_1x02_P2.00mm")
    )
    (path "/{j2_uuid}"
      (reference "J2")
      (unit 1)
      (value "M1_OUT")
      (footprint "TerminalBlock:TerminalBlock_1x02_P5.08mm")
    )
    (path "/{j3_uuid}"
      (reference "J3")
      (unit 1)
      (value "M2_OUT")
      (footprint "TerminalBlock:TerminalBlock_1x02_P5.08mm")
    )
  )
)
"""
    out_path = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(sch)

    print(f"\n[OK] Written: {out_path}")
    print(f"     Size: {os.path.getsize(out_path)} bytes")
    print(f"     Version: {SCH_VER}")

if __name__ == "__main__":
    main()
