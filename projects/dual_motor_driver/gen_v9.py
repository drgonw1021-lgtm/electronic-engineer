#!/usr/bin/env python3
"""
KiCad 9 格式 (version=20241209) 原理图生成器
KiCad 10 CLI 验证可读取 KiCad 9 格式

策略: 直接从 subsheet1.kicad_sch 提取 Device:C/R/GND 符号，
      手写 ATtiny13A/DRV8833 的 KiCad 9 格式定义。
"""
import re, uuid as _uuid, os

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SUB_PATH  = r"F:\KiCad\10.0\share\kicad\demos\simulation\subsheets\subsheet1.kicad_sch"
SCH_VER   = "20241209"

def u():
    return str(_uuid.uuid4()).upper()

def extract_symbol_kicad9(data, sym_name):
    """从 KiCad 9 格式文件中提取指定符号的完整定义"""
    # 找 (symbol "sym_name" 开头的位置
    pat = r'\(symbol "' + re.escape(sym_name) + r'"'
    m = re.search(pat, data)
    if not m:
        return None
    start = m.start()
    # 找这个符号的结束（深度平衡）
    depth = 0
    i = data.find('(', start)
    for i in range(start, len(data)):
        if data[i] == '(':
            depth += 1
        elif data[i] == ')':
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    return data[start:end]

# === 读取 subsheet1 作为符号库参考 ===
with open(SUB_PATH, 'r', encoding='utf-8') as f:
    sub_data = f.read()

# === 提取 KiCad 9 格式的 Device:C ===
sym_c   = extract_symbol_kicad9(sub_data, "Device:C")
sym_r   = extract_symbol_kicad9(sub_data, "Device:R")
sym_gnd = extract_symbol_kicad9(sub_data, "power:GND")
print(f"Device:C   → {len(sym_c)} chars")
print(f"Device:R   → {len(sym_r)} chars")
print(f"power:GND  → {len(sym_gnd)} chars")

# === 手写 KiCad 9 格式的 ATtiny13A-S 符号 (简化版) ===
# lib_id: MCU_Microchip_ATtiny:ATtiny13A
attiny_p1 = u()  # PB5/RESET
attiny_p2 = u()  # PB3
attiny_p3 = u()  # PB4
attiny_p4 = u()  # GND
attiny_p5 = u()  # PB0/MOSI
attiny_p6 = u()  # PB1/MISO
attiny_p7 = u()  # PB2/SCK
attiny_p8 = u()  # VCC

sym_attiny = f"""(symbol "MCU_Microchip_ATtiny:ATtiny13A"
  (pin_numbers (hide yes))
  (pin_names (offset 0))
  (exclude_from_sim no)
  (in_bom yes)
  (on_board yes)
  (property "Reference" "U"
    (at -5.08 15.24 0)
    (effects (font (size 1.27 1.27)))
  )
  (property "Value" "ATtiny13A"
    (at -5.08 12.7 0)
    (effects (font (size 1.27 1.27)))
  )
  (property "Footprint" ""
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (property "Datasheet" "~"
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (property "Description" "8-bit AVR microcontroller, 1KB Flash, 64B SRAM"
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (symbol "ATtiny13A_0_1"
    (rectangle
      (start -7.62 12.7)
      (end 7.62 -12.7)
      (stroke (width 0.254) (type default))
      (fill (type none))
    )
  )
  (symbol "ATtiny13A_1_1"
    (pin input line
      (at -10.16 7.62 0)
      (length 2.54)
      (name "PB5/RESET"
        (effects (font (size 1.27 1.27)))
      )
      (number "1"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin bidirectional line
      (at -10.16 2.54 0)
      (length 2.54)
      (name "PB3"
        (effects (font (size 1.27 1.27)))
      )
      (number "2"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin bidirectional line
      (at -10.16 -2.54 0)
      (length 2.54)
      (name "PB4"
        (effects (font (size 1.27 1.27)))
      )
      (number "3"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 -7.62 0)
      (length 2.54)
      (name "GND"
        (effects (font (size 1.27 1.27)))
      )
      (number "4"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin bidirectional line
      (at 10.16 -7.62 180)
      (length 2.54)
      (name "PB0"
        (effects (font (size 1.27 1.27)))
      )
      (number "5"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin bidirectional line
      (at 10.16 -2.54 180)
      (length 2.54)
      (name "PB1"
        (effects (font (size 1.27 1.27)))
      )
      (number "6"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin bidirectional line
      (at 10.16 2.54 180)
      (length 2.54)
      (name "PB2"
        (effects (font (size 1.27 1.27)))
      )
      (number "7"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 7.62 180)
      (length 2.54)
      (name "VCC"
        (effects (font (size 1.27 1.27)))
      )
      (number "8"
        (effects (font (size 1.27 1.27)))
      )
    )
  )
  (embedded_fonts no)
)"""

# === 手写 KiCad 9 格式的 DRV8833 符号 ===
sym_drv = f"""(symbol "Driver_Motor:DRV8833"
  (pin_numbers (hide yes))
  (pin_names (offset 0))
  (exclude_from_sim no)
  (in_bom yes)
  (on_board yes)
  (property "Reference" "U"
    (at -5.08 25.4 0)
    (effects (font (size 1.27 1.27)))
  )
  (property "Value" "DRV8833PW"
    (at -5.08 22.86 0)
    (effects (font (size 1.27 1.27)))
  )
  (property "Footprint" ""
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (property "Datasheet" "~"
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (property "Description" "Dual H-bridge motor driver, 1.2A per channel"
    (at 0 0 0)
    (effects (font (size 1.27 1.27)) (hide yes))
  )
  (symbol "DRV8833_0_1"
    (rectangle
      (start -7.62 22.86)
      (end 7.62 -22.86)
      (stroke (width 0.254) (type default))
      (fill (type none))
    )
  )
  (symbol "DRV8833_1_1"
    (pin passive line
      (at -10.16 17.78 0)
      (length 2.54)
      (name "INA1"
        (effects (font (size 1.27 1.27)))
      )
      (number "1"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 10.16 0)
      (length 2.54)
      (name "INA2"
        (effects (font (size 1.27 1.27)))
      )
      (number "2"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 2.54 0)
      (length 2.54)
      (name "OUT1A"
        (effects (font (size 1.27 1.27)))
      )
      (number "3"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 -5.08 0)
      (length 2.54)
      (name "OUT2A"
        (effects (font (size 1.27 1.27)))
      )
      (number "4"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 -12.7 0)
      (length 2.54)
      (name "VM"
        (effects (font (size 1.27 1.27)))
      )
      (number "5"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at -10.16 -20.32 0)
      (length 2.54)
      (name "GND"
        (effects (font (size 1.27 1.27)))
      )
      (number "6"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 17.78 180)
      (length 2.54)
      (name "INB1"
        (effects (font (size 1.27 1.27)))
      )
      (number "7"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 10.16 180)
      (length 2.54)
      (name "INB2"
        (effects (font (size 1.27 1.27)))
      )
      (number "8"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 2.54 180)
      (length 2.54)
      (name "OUT1B"
        (effects (font (size 1.27 1.27)))
      )
      (number "9"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 -5.08 180)
      (length 2.54)
      (name "OUT2B"
        (effects (font (size 1.27 1.27)))
      )
      (number "10"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 -12.7 180)
      (length 2.54)
      (name "VCC"
        (effects (font (size 1.27 1.27)))
      )
      (number "11"
        (effects (font (size 1.27 1.27)))
      )
    )
    (pin passive line
      (at 10.16 -20.32 180)
      (length 2.54)
      (name "NSLEEP"
        (effects (font (size 1.27 1.27)))
      )
      (number "12"
        (effects (font (size 1.27 1.27)))
      )
    )
  )
  (embedded_fonts no)
)"""

# === 构建 lib_symbols 块 ===
lib_symbols = f"""(lib_symbols
  {sym_c}
  {sym_r}
  {sym_gnd}
  {sym_attiny}
  {sym_drv}
)"""

# === 根级符号实例 ===
proj_uuid = u()
sheet_uuid = u()

# U1 ATtiny13A
u1_uuid = u()
u1_inst = f"""(symbol
    (lib_id "MCU_Microchip_ATtiny:ATtiny13A")
    (at 100 100 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{u1_uuid}")
    (property (id 0) (astring "U1") (at 95 94 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "ATtiny13A") (at 95 130 0)
      (effects (font (size 1.27 1.27)))
    )
    (instances
      (project "dual_motor_driver"
        (path "/{proj_uuid}"
          (reference "U1")
          (unit 1)
        )
      )
    )
  )"""

# U2 DRV8833
u2_uuid = u()
u2_inst = f"""(symbol
    (lib_id "Driver_Motor:DRV8833")
    (at 200 100 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{u2_uuid}")
    (property (id 0) (astring "U2") (at 195 94 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "DRV8833PW") (at 195 130 0)
      (effects (font (size 1.27 1.27)))
    )
    (instances
      (project "dual_motor_driver"
        (path "/{proj_uuid}"
          (reference "U2")
          (unit 1)
        )
      )
    )
  )"""

# C1 滤波电容
c1_uuid = u()
c1_inst = f"""(symbol
    (lib_id "Device:C")
    (at 130 130 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board yes)
    (dnp no)
    (fields_autoplaced yes)
    (uuid "{c1_uuid}")
    (property (id 0) (astring "C1") (at 133.5 129.5 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "100n") (at 133.5 133.5 0)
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

# R1, R2 LED限流电阻
r1_uuid = u()
r2_uuid = u()

# GND 符号
gnd_uuid = u()

sch = f"""(kicad_sch
  (version {SCH_VER})
  (generator "eeschema")
  (generator_version "9.0")
  (uuid "{proj_uuid}")
  (paper "A4")
  {lib_symbols}
  {u1_inst}
  {u2_inst}
  {c1_inst}
  (symbol_instances
    (path "/{u1_uuid}"
      (reference "U1")
      (unit 1)
    )
    (path "/{u2_uuid}"
      (reference "U2")
      (unit 1)
    )
    (path "/{c1_uuid}"
      (reference "C1")
      (unit 1)
    )
  )
)
"""

out_path = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(sch)
print(f"[OK] Written: {out_path} ({os.path.getsize(out_path)} bytes)")
