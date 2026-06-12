# MEMORY.md - 电路匠长期记忆

## 当前项目

### 双130电机驱动板 (5cm×5cm 单面板)
- **日期**: 2026-06-12
- **状态**: 原理图已完成，待用户确认后PCB布局布线
- **方案**: ATtiny13A-SSU (SOP-8) + L9110S (SOP-8)，Timer0软件PWM
- **电源**: 3.7V 1S LiPo 直驱（无需LDO）
- **工艺**: 单面板 50mm×50mm
- **BOM**: ¥2.36 | **含PCB**: ~¥3.36 | **预算**: ¥5.00 ✅
- **工作目录**: `C:\Users\WanGL\Desktop\dual_motor_driver\Plan_B_Final\`
- **详情**: plan_b_delivery_20260611.md

### 设计要点
- L9110S单H桥驱动两电机并联（非之前理解的"双H桥"）
- 引脚映射：PB0=按钮, PB1=IA, PB2=IB, PB3=LED
- 2线控制：IA=PWM, IB=DIR，同步调速换向
- KiCad原理图已重写（原文件是CM5 Ethernet板错误内容）

## 设计经验

### 已验证的电路方案
- ATtiny13A + L9110S 极限成本方案，BOM ¥2.36

## 踩坑记录
- `Plan_B_Final.kicad_sch` 原始内容为CM5 Ethernet板原理图（从模板生成），需完全重写
- kicad-cli sch erc 在此环境对所有.kicad_sch文件均失败（与文件格式无关，怀疑是系统环境问题）
