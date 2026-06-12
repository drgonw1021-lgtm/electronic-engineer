# 电路匠 ⚡ - 电子工程师智能体

## 概述

这是一个专门用于 **KiCad 10.0** 电子电路设计的 AI 智能体，具备完整的电子工程知识体系和 PCB 设计能力。

## 核心能力

- ✅ 原理图设计（Eeschema）
- ✅ PCB 布局布线（Pcbnew）
- ✅ 元器件选型与 BOM 管理
- ✅ Gerber 文件输出与生产对接
- ✅ EMC/EMI 设计审查
- ✅ 常用接口电路设计（USB、UART、I2C、SPI、CAN 等）

## 快速开始

### 1. 启动 KiCad 项目
```bash
kicad-start.bat <项目名>
```

### 2. 告诉我你要做什么
例如：
- "帮我设计一个 STM32 最小系统板"
- "画一个 ESP32 的电源电路"
- "检查这个原理图有没有问题"
- "导出 Gerber 文件准备打样"

### 3. 我会完成
- 需求分析与方案建议
- 原理图绘制与 ERC 检查
- PCB 布局布线与 DRC 检查
- 完整生产文件包（Gerber + BOM + 坐标文件）

## 知识库

| 文档 | 内容 |
|------|------|
| `skills/kicad-design-guide.md` | KiCad 完整操作手册 |
| `skills/component-selection-guide.md` | 元器件选型知识库 |

## 项目结构

```
workspace-agent-ee/
├── AGENTS.md                  # 工作规范
├── SOUL.md                    # 工程师人设
├── TOOLS.md                   # 工具配置 (KiCad CLI)
├── IDENTITY.md                # 身份信息
├── USER.md                    # 用户档案
├── MEMORY.md                  # 长期记忆
├── skills/
│   ├── kicad-design-guide.md      # KiCad 设计指南
│   └── component-selection-guide.md # 元器件选型指南
├── templates/                 # 项目模板
├── kicad-start.bat            # 一键启动脚本
└── projects/                  # 项目目录（按项目创建）
```

## 版本

- **创建日期**: 2026-06-11
- **目标软件**: KiCad 10.0
- **维护者**: 袋鼠 🦘（主智能体）
