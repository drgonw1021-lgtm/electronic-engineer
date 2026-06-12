#!/usr/bin/env python3
"""
从 KiCad 官方符号库提取符号定义，用于生成可用的 KiCad 10 原理图
"""
import re, os

KIcad_sym = r"F:\KiCad\10.0\share\kicad\symbols"
OUT = r"C:\Users\WanGL\.qclaw\workspace-agent-ee\projects\dual_motor_driver"

def extract_symbol_from_library(lib_path, lib_name, symbol_name):
    """从 .kicad_sym 库文件中提取指定符号的完整定义"""
    with open(lib_path, 'r', encoding='utf-8') as f:
        data = f.read()
    
    # 找到符号开始
    pattern = r'\(symbol "' + re.escape(symbol_name) + r'"'
    m = re.search(pattern, data)
    if not m:
        return None
    
    start = m.start()
    
    # 提取到下一个 (symbol "..." 或文件结束
    next_m = re.search(r'\(symbol "[^"]+"', data[start+10:])
    if next_m:
        end = start + 10 + next_m.start()
    else:
        end = len(data)
    
    return data[start:end]

def extract_all_symbols(lib_path, symbol_names):
    """从库中提取多个符号"""
    with open(lib_path, 'r', encoding='utf-8') as f:
        data = f.read()
    
    results = []
    for name in symbol_names:
        # 查找完整符号（包括版本化的 _0_1 等后缀）
        # 先找非版本化的基础符号
        patterns = [name, name + '_0_1', name + '_1_1', name + '_0_0']
        found = None
        for p in patterns:
            pattern = r'\(symbol "' + re.escape(p) + r'"'
            m = re.search(pattern, data)
            if m:
                start = m.start()
                next_m = re.search(r'\(symbol "[^"]+"', data[start+10:])
                if next_m:
                    end = start + 10 + next_m.start()
                else:
                    end = len(data)
                found = data[start:end]
                break
        results.append(found)
    return results

# 需要提取的符号
targets = [
    (os.path.join(KIcad_sym, "MCU_Microchip_ATtiny.kicad_sym"), "MCU_Microchip_ATtiny", "ATtiny13A-S"),
    (os.path.join(KIcad_sym, "Driver_Motor.kicad_sym"), "Driver_Motor", "DRV8833PW"),
    (os.path.join(KIcad_sym, "Device.kicad_sym"), "Device", "C"),
    (os.path.join(KIcad_sym, "Device.kicad_sym"), "Device", "R"),
    (os.path.join(KIcad_sym, "Device.kicad_sym"), "Device", "LED"),
    (os.path.join(KIcad_sym, "Device.kicad_sym"), "Device", "SW_Push"),
    (os.path.join(KIcad_sym, "Connector.kicad_sym"), "Connector", "Conn_01x02_Pin"),
]

for lib_path, lib_name, sym_name in targets:
    data = extract_symbol_from_library(lib_path, lib_name, sym_name)
    if data:
        print(f"[OK] {lib_name}:{sym_name} ({len(data)} chars)")
    else:
        print(f"[FAIL] {lib_name}:{sym_name} NOT FOUND")
