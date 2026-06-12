# KiCad 项目模板

## 目录结构

```
<项目名>/
├── <项目名>.kicad_pro        # 项目文件
├── <项目名>.kicad_sch        # 原理图
├── <项目名>.kicad_pcb        # PCB 布局
├── <项目名>.kicad_prl        # 本地库表
├── schematic/                # 原理图（多页时放这里）
├── pcb/                      # PCB 文件
├── library/                  # 自定义符号库 + 封装库
│   ├── symbols/
│   └── footprints/
├── output/                   # 制造输出（Gerber, BOM, 坐标）
├── doc/                      # 设计文档
│   ├── specs.md              # 技术规格书
│   └── design-log.md         # 设计决策日志
└── notes.md                  # 项目笔记
```

## 使用方法

```powershell
# 1. 复制模板
Copy-Item templates/kicad-project-template projects/<项目名> -Recurse

# 2. 用 Python 生成项目文件
F:\KiCad\10.0\bin\python.exe scripts/generate_project.py --name <项目名> --output projects/<项目名>/

# 3. 启动 KiCad
.\kicad-start.bat <项目名>
```

## 设计规范参考

- 原理图网络命名：VCC_3V3, VCC_5V, GND, SPI_MOSI, UART_TX...
- 位号前缀：R(电阻) C(电容) U(IC) D(二极管) Q(MOSFET)
- PCB 最小规则：6mil 线宽/间距，0.3mm 过孔
- 文件编码：UTF-8
