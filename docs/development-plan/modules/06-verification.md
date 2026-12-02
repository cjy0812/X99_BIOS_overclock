# M6 — 验证与诊断

## 目标
外部工具返回成功不等于 BIOS 文件有效；建立制作前检查、制作后验证和诊断报告。

## 文件规划
```text
src/x99_bios_tool/verification/
  preflight.py
  mmtool_checks.py
  output_checks.py
  diagnostics.py
```

## 具体开发步骤
1. 检查输入存在、非空、可读和合理大小；文件格式判断必须有证据。
2. 通过 MMToolAdapter 的只读命令探测版本和卷信息；输出解析规则必须基于实测 fixture。
3. dry-run 展示工具、载荷、模式、档位和目标路径，不修改 ROM。
4. 制作后检查退出码、输出存在且非空、输入未变、输出 SHA-256、MMTool 能否重新读取输出。
5. 若工具提供可靠卷/模块检查，解析并对照预期 GUID、模式、档位；未知输出格式不得硬编码猜测。
6. 结果分 pass、warning、unknown、fail；unknown 不能伪装 pass。
7. 报告记录失败阶段、输出摘要和可执行的诊断建议。

## 验收
dry-run 不写 ROM；退出码成功但输出无效仍判 fail；unknown 阻止标记完成；报告可供人工复核。
