# Component Selection Guide

## Description
电子元器件选型知识库 — 电阻、电容、二极管、MOSFET、IC 芯片、连接器的选型准则和常用型号参考。

## 触发条件
- 用户要求选型/推荐元器件
- 设计原理图时需要确定具体型号
- BOM 优化/替代料查找

## 选型流程

### 1. 参数确定
- 根据电路需求确定关键参数（耐压、电流、精度等）

### 2. 型号筛选
- 参考 skills/component-selection-guide.md 中的常用型号表
- 交叉验证 datasheet、价格、供货

### 3. 封装确认
- 优先 0603/0805（阻容），SOT-23/QFN（IC）
- 避免 0201 和 BGA（除非必要）

## 关键原则
- 元器件留足降额空间（电容耐压 ≥ 2×工作电压）
- BOM 成本敏感的优先用通用型号
- 每个选型保留备选料号

## 资源
- 选型手册: skills/component-selection-guide.md
- 知识库: skills/knowledge-base.md
