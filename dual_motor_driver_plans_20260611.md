# 双130电机驱动板 - 两套方案交付

## 任务目标
用户需要控制两个130微型电机同步加减速，3.7V锂电池供电，5×5cm单面板，**总成本<5元**。
原方案使用STM32F030+DRV8833（成本~¥10），用户要求大幅降本。

## 最终方案

### 方案A: 纯硬件方案 (Plan_A_Hardware_Only)
- **核心**: 2×L9110S 双H桥驱动 + 4档波段开关 + 拨动开关换向
- **成本**: ¥4.39
- **操作**: 旋钮选档位(1-4/OFF) → 拨动开关选方向 → 自锁开关电源
- **优点**: 零编程、极高可靠性、操作直观
- **缺点**: 调速线性度一般、无软启动

### 方案B: ATtiny13A 极简MCU方案 (Plan_B_ATtiny13A)
- **核心**: ATtiny13A(DIP-8) + 2×L9110S + 单按钮(短按调速/长按换向)
- **成本**: ¥4.53
- **操作**: 一个按钮搞定所有功能
- **优点**: 精确PWM调速、可编程扩展、单按钮简洁
- **缺点**: 需要烧录器(~¥5一次性)、GPIO紧张

## 技术发现
- KiCad 10.0.3 原理图 version 字段必须是 `20250610`（不是20250114）
- KiCad Python API (pcbnew): 使用 `PCB_IU_PER_MM`、`VECTOR2I_MM`、`VECTOR2I`、`PAD_ATTRIB_NPTH`
- kicad-cli sch erc 可验证原理图格式是否正确

## 文件位置
```
C:\Users\WanGL\Desktop\dual_motor_driver\
├── Plan_A_Hardware_Only/
│   ├── Plan_A_Hardware_Only.kicad_pro   ✅ KiCad可打开
│   ├── Plan_A_Hardware_Only.kicad_sch   ✅ ERC通过
│   ├── Plan_A_Hardware_Only.kicad_pcb   ✅ 50x50mm板框+安装孔
│   └── BOM.md                            ✅ 物料清单
├── Plan_B_ATtiny13A/
│   ├── Plan_B_ATtiny13A.kicad_pro        ✅ KiCad可打开
│   ├── Plan_B_ATtiny13A.kicad_sch        ✅ ERC通过
│   ├── Plan_B_ATtiny13A.kicad_pcb        ✅ 50x50mm板框+安装孔
│   └── BOM.md                            ✅ 物料清单+引脚分配+固件伪代码
└── generate_final.py                     ✅ 项目生成脚本
```

## 下一步
1. 用户选择方案后，在KiCad中绘制完整原理图（添加元器件符号和连线）
2. PCB布局布线
3. Gerber导出
4. BOM下单

**日期**: 2026-06-11 | **状态**: 待用户选择方案
