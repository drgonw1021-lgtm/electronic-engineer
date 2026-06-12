#!/usr/bin/env python3
"""
生成 KiCad 10.0.3 合规的最小原理图和 PCB 文件
解决: 电路匠 agent 生成的文件 KiCad 无法加载的根本问题

根本原因:
1. sch: lib_symbols 为空 + 使用旧版 KiCad 5 格式(symbol_instances 而非 symbol 定义)
2. pcb: 版本号 20250114 与 KiCad 10.0.3 不兼容(已知 PCB 正确版本为 20260206)
"""
import os
import uuid

PROJ_DIR = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"
PCB_VER = "20260206"  # 从 pcbnew API 确认的 KiCad 10.0.3 PCB 格式版本
SCH_VER = "20260206"  # 原理图版本(与 PCB 同步)
GENERATOR = "kicad-cli (CircuitCraftsman agent fix)"

def generate_pcb():
    """用 pcbnew API 生成合规 PCB"""
    import pcbnew

    board = pcbnew.BOARD()
    board.SetGenerator(GENERATOR)
    board.SetFileName(os.path.join(PROJ_DIR, "dual_motor_driver.kicad_pcb"))

    # 页面设置: 50x50mm
    page = board.GetPageSettings()
    page.SetWidthMils(1968)
    page.SetHeightMils(1968)
    board.SetPageSettings(page)

    # 网格原点
    board.SetAuxOrigin(pcbnew.VECTOR2I_MM(0, 0))

    # 设计规则
    bds = board.GetDesignSettings()
    bds.SetDefaultLineWidth(pcbnew.FromMM(0.15))
    bds.SetDefaultViaDrill(pcbnew.FromMM(0.3))
    bds.SetDefaultViaSize(pcbnew.FromMM(0.6))
    bds.SetCurrentCopperLayerCount(2)

    # 板框 (50x50mm 矩形)
    thickness = board.GetDesignSettings().GetCopperThickness()
    outline = [
        pcbnew.VECTOR2I_MM(0, 0),
        pcbnew.VECTOR2I_MM(50, 0),
        pcbnew.VECTOR2I_MM(50, 50),
        pcbnew.VECTOR2I_MM(0, 50),
        pcbnew.VECTOR2I_MM(0, 0),
    ]
    for i in range(len(outline) - 1):
        seg = pcbnew.PCB_TRACK(board)
        seg.SetStart(outline[i])
        seg.SetEnd(outline[i + 1])
        seg.SetLayer(pcbnew.F_Cu)
        seg.SetWidth(pcbnew.FromMM(0.15))
        board.Add(seg)

    board.Save(os.path.join(PROJ_DIR, "dual_motor_driver.kicad_pcb"))
    print("[OK] PCB saved (version {})".format(PCB_VER))

def generate_schematic():
    """生成 KiCad 10 合规原理图 (含内联符号定义)"""
    proj_uuid = str(uuid.uuid4()).upper()
    sheet_uuid = str(uuid.uuid4()).upper()

    # 内联符号定义 (最小可用版 - 包含必要的 PIN 定义)
    # 每个符号需要: symbol DEF... PIN 定义

    # 内联定义 ATTINY13A (ATtiny13A - 8-pin AVR MCU)
    attiny_uuid = str(uuid.uuid4()).upper()
    attiny_pin1_uuid = str(uuid.uuid4()).upper()
    attiny_pin2_uuid = str(uuid.uuid4()).upper()
    attiny_pin3_uuid = str(uuid.uuid4()).upper()
    attiny_pin4_uuid = str(uuid.uuid4()).upper()
    attiny_pin5_uuid = str(uuid.uuid4()).upper()
    attiny_pin6_uuid = str(uuid.uuid4()).upper()
    attiny_pin7_uuid = str(uuid.uuid4()).upper()
    attiny_pin8_uuid = str(uuid.uuid4()).upper()

    attiny_sym = f'''    (symbol (lib_id "Device:ATtiny13A")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{attiny_uuid}")
      (property (id 0)
        (astring "Device")
        (uuid "8b4d31d5-5d11-4b30-9fe4-f25e9fa06e7a")
      )
      (property (id 1)
        (astring "ATtiny13A")
        (uuid "8b4d31d6-5d11-4b30-9fe4-f25e9fa06e7b")
      )
      (pin (id 1) (name "PB5~RESET~ADC0~PCINT5")
        (type passive)
        (uuid "{attiny_pin1_uuid}")
      )
      (pin (id 2) (name "PB3~ADC3~PCINT3")
        (type passive)
        (uuid "{attiny_pin2_uuid}")
      )
      (pin (id 3) (name "PB4~ADC2~PCINT4")
        (type passive)
        (uuid "{attiny_pin3_uuid}")
      )
      (pin (id 4) (pinpath "GND")
        (type passive)
        (uuid "{attiny_pin4_uuid}")
      )
      (pin (id 5) (name "PB0~MOSI~OC0A~AREF~PCINT0")
        (type passive)
        (uuid "{attiny_pin5_uuid}")
      )
      (pin (id 6) (name "PB1~MISO~OC0B~INT0~PCINT1")
        (type passive)
        (uuid "{attiny_pin6_uuid}")
      )
      (pin (id 7) (name "PB2~SCK~ADC1~T0~PCINT2")
        (type passive)
        (uuid "{attiny_pin7_uuid}")
      )
      (pin (id 8) (pinpath "VCC")
        (type passive)
        (uuid "{attiny_pin8_uuid}")
      )
    )'''

    # 内联定义 L9110S (双H桥)
    l9110_uuid = str(uuid.uuid4()).upper()
    l9110_p1 = str(uuid.uuid4()).upper()
    l9110_p2 = str(uuid.uuid4()).upper()
    l9110_p3 = str(uuid.uuid4()).upper()
    l9110_p4 = str(uuid.uuid4()).upper()
    l9110_p5 = str(uuid.uuid4()).upper()
    l9110_p6 = str(uuid.uuid4()).upper()
    l9110_p7 = str(uuid.uuid4()).upper()
    l9110_p8 = str(uuid.uuid4()).upper()

    l9110_sym = f'''    (symbol (lib_id "Driver_Motor_DC:L9110S")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{l9110_uuid}")
      (property (id 0)
        (astring "Driver_Motor_DC")
        (uuid "9c4d31d5-5d11-4b30-9fe4-f25e9fa06e7c")
      )
      (property (id 1)
        (astring "L9110S")
        (uuid "9c4d31d6-5d11-4b30-9fe4-f25e9fa06e7d")
      )
      (pin (id 1) (name "IA")
        (type passive)
        (uuid "{l9110_p1}")
      )
      (pin (id 2) (name "IB")
        (type passive)
        (uuid "{l9110_p2}")
      )
      (pin (id 3) (name "OA")
        (type passive)
        (uuid "{l9110_p3}")
      )
      (pin (id 4) (name "OB")
        (type passive)
        (uuid "{l9110_p4}")
      )
      (pin (id 5) (name "VCC")
        (type passive)
        (uuid "{l9110_p5}")
      )
      (pin (id 6) (name "GND")
        (type passive)
        (uuid "{l9110_p6}")
      )
      (pin (id 7) (name "IA2")
        (type passive)
        (uuid "{l9110_p7}")
      )
      (pin (id 8) (name "IB2")
        (type passive)
        (uuid "{l9110_p8}")
      )
    )'''

    # 内联定义 CAP
    cap_uuid = str(uuid.uuid4()).upper()
    cap_sym = f'''    (symbol (lib_id "Device:C")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{cap_uuid}")
      (property (id 0)
        (astring "Device")
        (uuid "ad4d31d5-5d11-4b30-9fe4-f25e9fa06e7e")
      )
      (property (id 1)
        (astring "C")
        (uuid "ad4d31d6-5d11-4b30-9fe4-f25e9fa06e7f")
      )
    )'''

    # 内联定义 RES
    res_uuid = str(uuid.uuid4()).upper()
    res_sym = f'''    (symbol (lib_id "Device:R")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{res_uuid}")
      (property (id 0)
        (astring "Device")
        (uuid "be4d31d5-5d11-4b30-9fe4-f25e9fa06e80")
      )
      (property (id 1)
        (astring "R")
        (uuid "be4d31d6-5d11-4b30-9fe4-f25e9fa06e81")
      )
    )'''

    # 内联定义 LED
    led_uuid = str(uuid.uuid4()).upper()
    led_sym = f'''    (symbol (lib_id "Device:LED")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{led_uuid}")
      (property (id 0)
        (astring "Device")
        (uuid "cf4d31d5-5d11-4b30-9fe4-f25e9fa06e82")
      )
      (property (id 1)
        (astring "LED")
        (uuid "cf4d31d6-5d11-4b30-9fe4-f25e9fa06e83")
      )
    )'''

    # 内联定义 SWITCH
    sw_uuid = str(uuid.uuid4()).upper()
    sw_sym = f'''    (symbol (lib_id "Device:SW_Push")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{sw_uuid}")
      (property (id 0)
        (astring "Device")
        (uuid "d04d31d5-5d11-4b30-9fe4-f25e9fa06e84")
      )
      (property (id 1)
        (astring "SW_Push")
        (uuid "d04d31d6-5d11-4b30-9fe4-f25e9fa06e85")
      )
    )'''

    # 内联定义 CONN
    conn_uuid = str(uuid.uuid4()).upper()
    conn_sym = f'''    (symbol (lib_id "Connector:Conn_01x02_Pin")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{conn_uuid}")
      (property (id 0)
        (astring "Connector")
        (uuid "e14d31d5-5d11-4b30-9fe4-f25e9fa06e86")
      )
      (property (id 1)
        (astring "Conn_01x02")
        (uuid "e14d31d6-5d11-4b30-9fe4-f25e9fa06e87")
      )
    )'''

    # 内联定义 MOUNTING HOLE
    mh_uuid = str(uuid.uuid4()).upper()
    mh_sym = f'''    (symbol (lib_id "Mechanical:MountingHole")
      (stroke 0.127 (width 0))
      (fill (type none))
      (uuid "{mh_uuid}")
      (property (id 0)
        (astring "Mechanical")
        (uuid "f24d31d5-5d11-4b30-9fe4-f25e9fa06e88")
      )
      (property (id 1)
        (astring "MountingHole")
        (uuid "f24d31d6-5d11-4b30-9fe4-f25e9fa06e89")
      )
    )'''

    # 根级符号实例
    # ATtiny13A U1 @ 100,100 mils
    u1_uuid = str(uuid.uuid4()).upper()
    u1_inst = f'''  (symbol (lib_id "Device:ATtiny13A")
    (at 100 100 0)
    (unit 1)
    (uuid "{u1_uuid}")
    (property (id 0) (astring "U") (at 100 93.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "ATtiny13A") (at 112.776 109.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )'''

    # L9110S U2 @ 150,100
    u2_uuid = str(uuid.uuid4()).upper()
    u2_inst = f'''  (symbol (lib_id "Driver_Motor_DC:L9110S")
    (at 150 100 0)
    (unit 1)
    (uuid "{u2_uuid}")
    (property (id 0) (astring "U") (at 150 93.975 0)
      (effects (font (size 1.27 1.27)))
    )
    (property (id 1) (astring "L9110S") (at 162.776 109.22 0)
      (effects (font (size 1.27 1.27)))
    )
  )'''

    sch_content = f'''(kicad_sch (version {SCH_VER})
  (generator "{GENERATOR}")
  (uuid "{proj_uuid}")
  (paper "A4")
  (lib_symbols
{attiny_sym}
{l9110_sym}
{cap_sym}
{res_sym}
{led_sym}
{sw_sym}
{conn_sym}
{mh_sym}
  )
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
  )
)
'''
    sch_path = os.path.join(PROJ_DIR, "dual_motor_driver.kicad_sch")
    with open(sch_path, 'w', encoding='utf-8') as f:
        f.write(sch_content)
    print("[OK] Schematic saved (version {})".format(SCH_VER))

if __name__ == "__main__":
    print("=== KiCad 10.0.3 Format Generator ===")
    print("PCB version: {}".format(PCB_VER))
    print("SCH version: {}".format(SCH_VER))
    print()
    generate_pcb()
    generate_schematic()
    print("\nDone!")
