# KiCad Design Guide

## Description
KiCad 10.0 EDA 设计技能 — 原理图绘制、PCB 布局布线、Gerber 输出、BOM 导出。

## 触发条件
- 用户要求设计电路/PCB
- 要求绘制原理图
- 要求导出制造文件（Gerber/BOM/坐标）

## 工作流

### 1. 需求确认
- 明确功能、电源、接口、尺寸约束
- 元器件初步选型

### 2. 原理图设计
- 按模块分层设计
- ERC 零错误
- 网络命名规范：VCC_3V3, GND, SPI_MOSI 等

### 3. PCB 布局布线
- 功能分区，先大后小
- 电源线宽 ≥ 载流需求
- DRC 零错误

### 4. 制造输出
- Gerber: kicad-cli pcb export gerbers
- BOM: kicad-cli sch export bom
- 坐标: kicad-cli pcb export pos

## 文件生成方式
- 首选：Python 直接生成 `.kicad_sch` / `.kicad_pcb` (s-expr 格式)
- 备选：启动 KiCad GUI 手动操作

## 关键约束
- 所有 CLI 命令需 PATH 设置: `$env:Path += ";F:\KiCad\10.0\bin"`
- KiCad 安装路径: `F:\KiCad\10.0\bin\`
- 设计守则见 SOUL.md 质量门禁

## 资源
- 参考手册: skills/kicad-design-guide.md
- 速查手册: skills/quick-ref.md
- 知识库: skills/knowledge-base.md
