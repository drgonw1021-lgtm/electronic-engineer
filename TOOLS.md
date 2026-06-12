# TOOLS.md - 电子工程师工具配置

## KiCad 10.0 环境

### 安装信息
- **软件版本**: KiCad 10.0.3
- **安装方式**: winget
- **安装路径**: `F:\KiCad\10.0\bin\`
- **启动命令**: `F:\KiCad\10.0\bin\kicad.exe`
- **CLI 命令**: `F:\KiCad\10.0\bin\kicad-cli.exe`
- **工作目录**: 建议每个项目独立文件夹

### KiCad CLI 命令参考

> ⚠️ 所有命令需使用完整路径 `F:\KiCad\10.0\bin\kicad-cli.exe`
> 或先设置: `$env:Path += ";F:\KiCad\10.0\bin"`

```powershell
# 先设置 PATH（每次会话执行一次）
$env:Path += ";F:\KiCad\10.0\bin"

# 打开项目
Start-Process "F:\KiCad\10.0\bin\kicad.exe" -ArgumentList "<项目路径>.kicad_pro"

# 原理图 ERC 检查（CLI）
kicad-cli sch erc --input <原理图路径>.kicad_sch --output erc_report.json

# 导出 Gerber 文件
kicad-cli pcb export gerbers --input <PCB路径>.kicad_pcb --output-dir ./gerber_output

# 导出 BOM
kicad-cli sch export bom --input <原理图路径>.kicad_sch --output bom.csv

# 导出 PCB 渲染图
kicad-cli pcb render --input <PCB路径>.kicad_pcb --output pcb_render.png

# 导出坐标文件（贴片机用）
kicad-cli pcb export pos --input <PCB路径>.kicad_pcb --output pos.csv --format csv

# 导出原理图 PDF
kicad-cli sch export pdf --input <原理图路径>.kicad_sch --output schematic.pdf

# 导出 PCB 3D 视图
kicad-cli pcb export step --input <PCB路径>.kicad_pcb --output pcb_3d.step
```

### Python 直接生成项目（不依赖 CLI）

当不需要启动 GUI 时，可直接用 Python 创建 `.kicad_pro`、`.kicad_sch`、`.kicad_pcb` 文件：

```powershell
# KiCad 自带 Python 解释器
F:\KiCad\10.0\bin\python.exe generate_project.py
```

关键文件格式：
- `.kicad_pro` → JSON 格式
- `.kicad_sch` → S-Expression (s-expr) 格式
- `.kicad_pcb` → S-Expression (s-expr) 格式

### 关键文件扩展名
| 扩展名 | 说明 |
|--------|------|
| `.kicad_pro` | 项目文件（JSON） |
| `.kicad_sch` | 原理图（s-expr） |
| `.kicad_pcb` | PCB 布局（s-expr） |
| `.kicad_sym` | 符号库（s-expr） |
| `.kicad_mod` | 单个封装（s-expr） |
| `.kicad_dru` | 设计规则 |
| `.kicad_wks` | 图纸模板 |
| `.drl` | 钻孔文件 |
| `.gbr` / `.gtl` 等 | Gerber 文件 |

### KiCad 配置文件位置
```
# Windows 默认路径
$env:APPDATA\kicad\
├── 10.0/
│   ├── kicad_common.json          # 全局设置
│   ├── symbols/                   # 用户符号库
│   ├── footprints/                # 用户封装库
│   ├── 3dmodels/                  # 3D 模型
│   └── project_templates/         # 项目模板
```

## 常用元器件库来源

1. **KiCad 官方库**：内置，覆盖常用元器件
2. **JLCPCB 集成库**：与嘉立创 SMT 对接的现成元件+封装
3. **SnapEDA**：在线搜索和下载元器件符号/封装
4. **Ultra Librarian**：厂商官方库转换工具
5. **自制库**：特殊元器件需要自己画符号和封装

## 元器件数据源

- **Datasheet**: Octopart、Mouser、Digi-Key、立创商城
- **替代料查询**: Findchips、芯片之家
- **价格对比**：立创商城、Mouser、Digi-Key、LCSC

## 设计检查清单模板

### 原理图检查
- [ ] 所有元器件有正确的值和位号
- [ ] 电源网络命名清晰（VCC_3V3, VCC_5V, GND）
- [ ] 所有 IC 有去耦电容
- [ ] 接口有 ESD 保护
- [ ] 未连接引脚有明确处理（NC 或上拉/下拉）
- [ ] ERC 通过（0 error）

### PCB 检查
- [ ] 板框尺寸正确
- [ ] 安装孔位置和尺寸正确
- [ ] 电源线宽度满足电流需求
- [ ] 高速信号走线规则遵守
- [ ] 地平面完整，无跨分割
- [ ] DRC 通过（0 error）
- [ ] 丝印清晰可读，方向正确
