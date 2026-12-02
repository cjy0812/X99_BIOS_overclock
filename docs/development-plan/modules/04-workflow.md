# M4 — BIOS 工作流编排

## 目标
把旧工具单路/双路流程建模为可观察、可取消、可测试的工作流；只通过 adapter 调用外部工具。

## 文件规划
```text
src/x99_bios_tool/application/
  workflow_engine.py
  workflow_state.py
  commands.py
  reports.py
```

## 状态机
idle → preflight → tool_check → input_check → dry_run → processing → verifying → completed
失败分支：failed / cancelled / blocked。每一步包含时间戳、消息、输入/输出和错误码。

## 具体开发步骤
1. 定义不可变 WorkflowRequest：输入 ROM、输出路径、模式、档位、载荷 ID、微码策略（首期 keep）。
2. preflight 检查文件可读、输入输出路径不同、输出目录可写、空间足够、工具和载荷可用。
3. 根据模式选择预设和载荷；UI 不拼路径、不拼命令。
4. 通过经过验证的 MMToolAdapter 调用 CLI。
5. 非零退出码、超时、无法解析输出或校验失败均停止。
6. 处理前复制输入 ROM 到工作区，不修改原件。
7. 处理后调用 M6 验证；只有验证通过才标记 completed。
8. 发出结构化 WorkflowEvent，供 UI 显示进度；取消时终止子进程并清理临时文件。
9. 生成 WorkflowReport：工具版本、档位、载荷哈希、输入输出哈希、步骤和验证结论。

## 明确不做
不调用 AFUWIN/FPT 刷写；不模拟鼠标键盘操作 MMTool；首期不实现自研 FV/FFS 写入器；不默认删除微码。

## 验收
single/dual 共用 workflow engine；每一步可 mock；输入 ROM 不被覆盖；错误可追踪；MMTool CLI 未通过 M2 验证前制作按钮保持禁用。
