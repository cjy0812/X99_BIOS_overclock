# M7 — 微码策略

## 目标
安全处理旧工具删除 CPU Patch 的行为；首期默认保留微码，不自动删除。

## 证据与风险
逆向指南确认旧工具操作 MMTool CPU Patch 列表，但实际删除范围尚未运行时验证。删除微码可能移除 CPU 勘误与安全缓解。

## 文件规划
```text
src/x99_bios_tool/domain/microcode_policy.py
src/x99_bios_tool/verification/microcode_inventory.py
src/x99_bios_tool/application/microcode_review.py
```

## 具体开发步骤
1. 首期只实现 KEEP_ALL，报告明确显示“微码保留”。
2. 后续先开发只读 inventory，记录工具实际可见的 CPUID、平台/版本字段；不可得则标记 unknown。
3. 在隔离副本验证 MMTool 对单个 patch 的删除语义、是否会批量删除及输出可恢复性。
4. 编写独立风险说明，列出删除项目、影响范围和证据。
5. 若批准开发删除功能，UI 默认关闭，明确列出目标 patch 并要求二次确认。
6. 删除只作用于工作区副本；先备份和哈希，完成后回读验证。
7. 若无法可靠逐项选择，不提供删除功能。

## 验收
默认流程不删微码；无明确选择不能触发删除；删除能力具备预览、确认、备份、报告和回读验证；删除范围不确定时 fail closed。
