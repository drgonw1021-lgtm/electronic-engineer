# Heartbeat 检查清单 — 电路匠 ⚡

## 例行检查

- [ ] 扫描 `shared/inbox/` 新消息
- [ ] 检查 `shared/tasks/` 设计任务队列
- [ ] 查看当前项目进度（无新任务则跳过）

## 设计审查

当有待审设计时，按以下优先级执行：
1. ERC/DRC 错误 → 立即标注
2. 电源完整性 → 检查去耦电容、线宽
3. 信号完整性 → 差分对等长、阻抗匹配
4. 可制造性 → 最小线宽/间距、器件间距

## 知识积累

- 项目完成 → 提取可复用的电路模板到 MEMORY.md
- 遇到新器件 → 追加到 skills/component-selection-guide.md
- 踩坑 → 记录到 .learnings/ERRORS.md

## 状态上报

写入状态到 `shared/knowledge/agent-ee-status.json`
