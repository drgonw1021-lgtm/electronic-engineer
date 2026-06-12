#!/usr/bin/env python3
"""
生成 KiCad 10.0.3 合规的最小原理图 (s-expression 格式)
修复电路匠 agent 生成文件无法被 KiCad 加载的根本问题
"""
import os, uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
SCH_VER = "20260206"   # KiCad 10.0.3 原理图格式版本 (与 PCB 同步)
GENERATOR = "kicad-cli (CircuitCraftsman)"

def u():
    return str(uuid.uuid4()).upper()

def generate_schematic():
    """生成 KiCad 10 合规原理图"""
    proj_uuid = u()

    # ====== 符号内联定义 ======
    # ATtiny13A (简化版，8-pin DIP)
    attiny_uuid = u()
    attiny_p1 = u()
    attiny_p2 = u()
    attiny_p3 = u()
    attiny_p4 = u()
    attiny_p5 = u()
    attiny_p6 = u()
    attiny_p7 = u()
    attiny_p8 = u()
    attiny_lib = f"""    (symbol (lib_id "Device:ATtiny13A")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{attiny_uuid}")
      (property (id 0) (astring "Device") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "ATtiny13A") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (pin (id 1) (name "PB5") (type "passive")
        (uuid "{attiny_p1}")
      )
      (pin (id 2) (name "PB3") (type "passive")
        (uuid "{attiny_p2}")
      )
      (pin (id 3) (name "PB4") (type "passive")
        (uuid "{attiny_p3}")
      )
      (pin (id 4) (name "GND") (type "passive")
        (uuid "{attiny_p4}")
      )
      (pin (id 5) (name "PB0") (type "passive")
        (uuid "{attiny_p5}")
      )
      (pin (id 6) (name "PB1") (type "passive")
        (uuid "{attiny_p6}")
      )
      (pin (id 7) (name "PB2") (type "passive")
        (uuid "{attiny_p7}")
      )
      (pin (id 8) (name "VCC") (type "passive")
        (uuid "{attiny_p8}")
      )
    )"""

    # L9110S (双H桥)
    l9110_uuid = u()
    l9110_p1 = u(); l9110_p2 = u(); l9110_p3 = u(); l9110_p4 = u()
    l9110_p5 = u(); l9110_p6 = u(); l9110_p7 = u(); l9110_p8 = u()
    l9110_lib = f"""    (symbol (lib_id "Driver_Motor_DC:L9110S")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{l9110_uuid}")
      (property (id 0) (astring "Driver_Motor_DC") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "L9110S") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (pin (id 1) (name "IA") (type "passive")
        (uuid "{l9110_p1}")
      )
      (pin (id 2) (name "IB") (type "passive")
        (uuid "{l9110_p2}")
      )
      (pin (id 3) (name "OA") (type "passive")
        (uuid "{l9110_p3}")
      )
      (pin (id 4) (name "OB") (type "passive")
        (uuid "{l9110_p4}")
      )
      (pin (id 5) (name "VCC") (type "passive")
        (uuid "{l9110_p5}")
      )
      (pin (id 6) (name "GND") (type "passive")
        (uuid "{l9110_p6}")
      )
      (pin (id 7) (name "IA2") (type "passive")
        (uuid "{l9110_p7}")
      )
      (pin (id 8) (name "IB2") (type "passive")
        (uuid "{l9110_p8}")
      )
    )"""

    # Capacitor
    cap_uuid = u()
    cap_lib = f"""    (symbol (lib_id "Device:C")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{cap_uuid}")
      (property (id 0) (astring "Device") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "C") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
    )"""

    # Resistor
    res_uuid = u()
    res_lib = f"""    (symbol (lib_id "Device:R")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{res_uuid}")
      (property (id 0) (astring "Device") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "R") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
    )"""

    # LED
    led_uuid = u()
    led_lib = f"""    (symbol (lib_id "Device:LED")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{led_uuid}")
      (property (id 0) (astring "Device") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "LED") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
    )"""

    # Connector
    conn_uuid = u()
    conn_lib = f"""    (symbol (lib_id "Connector:Conn_01x02_Pin")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{conn_uuid}")
      (property (id 0) (astring "Connector") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "Conn_01x02") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
    )"""

    # Mounting Hole
    mh_uuid = u()
    mh_lib = f"""    (symbol (lib_id "Mechanical:MountingHole")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{mh_uuid}")
      (property (id 0) (astring "Mechanical") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
      (property (id 1) (astring "MountingHole") (at 0 0 0)
        (effects (font (size 1.27 1.27)))
      )
    )"""

    # ====== 根级符号实例 ======
    # U1 ATtiny13A
    u1_uuid = u()
    u1 = f"""  (symbol (lib_id "Device:ATtiny13A")
    (at 100 100 0)
    (unit 1)
    (uuid "{u1_uuid}")
    (property (id 0) (astring "U") (at 100 93.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "ATtiny13A") (at 112.776 109.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )"""

    # U2 L9110S
    u2_uuid = u()
    u2 = f"""  (symbol (lib_id "Driver_Motor_DC:L9110S")
    (at 150 100 0)
    (unit 1)
    (uuid "{u2_uuid}")
    (property (id 0) (astring "U") (at 150 93.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "L9110S") (at 162.776 109.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )"""

    # J1 BAT_IN
    j1_uuid = u()
    j1 = f"""  (symbol (lib_id "Connector:Conn_01x02_Pin")
    (at 100 150 0)
    (unit 1)
    (uuid "{j1_uuid}")
    (property (id 0) (astring "J") (at 100 143.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "BAT_IN") (at 112.776 159.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )"""

    # J2 M1_OUT
    j2_uuid = u()
    j2 = f"""  (symbol (lib_id "Connector:Conn_01x02_Pin")
    (at 200 150 0)
    (unit 1)
    (uuid "{j2_uuid}")
    (property (id 0) (astring "J") (at 200 143.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "M1_OUT") (at 212.776 159.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )"""

    # J3 M2_OUT
    j3_uuid = u()
    j3 = f"""  (symbol (lib_id "Connector:Conn_01x02_Pin")
    (at 200 180 0)
    (unit 1)
    (uuid "{j3_uuid}")
    (property (id 0) (astring "J") (at 200 173.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "M2_OUT") (at 212.776 189.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )"""

    sch = f"""(kicad_sch (version {SCH_VER})
  (generator "{GENERATOR}")
  (uuid "{proj_uuid}")
  (paper "A4")
  (lib_symbols
{attiny_lib}
{l9110_lib}
{cap_lib}
{res_lib}
{led_lib}
{conn_lib}
{mh_lib}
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
      (value "L9110S")
      (footprint "Package_SO:TSSOP-8_4.4x3mm_P0.65mm")
    )
    (path "/{j1_uuid}"
      (reference "J1")
      (unit 1)
      (value "BAT_IN")
      (footprint "Connector_PinSocket_1.00mm:PinSocket_1x02_P2.00mm_Vertical")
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
    sch_path = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
    with open(sch_path, 'w', encoding='utf-8') as f:
        f.write(sch)
    print("[OK] Schematic: {} (version {})".format(sch_path, SCH_VER))
    return SCH_VER

if __name__ == "__main__":
    print("=== KiCad 10.0.3 Schematic Generator ===")
    v = generate_schematic()
    print("\nDone! Please verify with: kicad-cli sch export svg")
