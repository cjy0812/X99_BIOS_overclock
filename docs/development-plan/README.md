# 开发模块索引

本目录把重构工作拆成可独立审阅的模块。每份说明包含职责边界、拟新增文件、接口草案、具体开发步骤、测试、验收条件和风险。

| ID | 文档 | 责任边界 |
|---|---|---|
| M0 | [工程基础与启动](./modules/00-foundation.md) | Python 工程、依赖、配置、日志 |
| M1 | [GUI 主框架](./modules/01-gui-shell.md) | PySide6 主窗口、导航、页面、日志 UI |
| M2 | [外部工具适配](./modules/02-tool-adapters.md) | 工具发现、校验、QProcess、MMTool/S3/AFUWIN |
| M3 | [档位与载荷](./modules/03-presets-assets.md) | 单路/双路档位、FFS 清单、哈希和来源 |
| M4 | [BIOS 工作流](./modules/04-workflow.md) | 状态机、制作流程、失败边界 |
| M5 | [安全工作区](./modules/05-safety-workspace.md) | 临时目录、输入保护、备份、原子输出 |
| M6 | [验证与诊断](./modules/06-verification.md) | 工具验证、ROM 只读检查、输出校验 |
| M7 | [微码策略](./modules/07-microcode-policy.md) | 默认保留微码，后续显式可选处理 |
| M8 | [测试与质量门禁](./modules/08-testing.md) | 单元、集成、回归、mock、CI |
| M9 | [打包与发布](./modules/09-packaging.md) | Windows 打包、第三方工具自备、许可 |

## 进度跟踪

项目进度统一记录在 [PROGRESS.md](./PROGRESS.md)，采用模块级总览与关键任务清单。任务只有在验收条件满足且附有可检查的验证证据/交付物后，才可勾选完成。模块说明中的步骤用于实施参考，不另行维护重复的完成状态。

## 已确认的实施顺序

用户已确认采用方案 C：
- M0 完成最小工程基础后，M2-A（外部工具 CLI 可行性验证）与 M1-A（Figma/UI POC）并行。
- M1-A 使用 Mock Service，不依赖真实工具；模拟工具状态、进度、日志、取消和失败。
- 两个 POC 评审通过后，M2-B（正式工具适配器）与 M1-B（PySide6 GUI）分别实现。
- 领域、安全、验证模块完成后，再由 M4 集成真实工作流。

## 模块依赖关系

```text
                         +--> M2-A --> M2-B --+
M0 (foundation) ---------+                    +--> M4 (workflow integration)
                         +--> M1-A --> M1-B --+
                              Figma POC
                              Mock Service

M3 (presets/assets) ---+
M5 (safety workspace) -+--> M6 (verification) --> M4
M7 (microcode policy) is separately gated
M8 (tests/quality) starts in M0 and grows with every module
M9 (packaging) starts with an early packaging spike, finalized after M8
```

M4 依赖 M2-A 的 CLI 验证结果。若 CLI 不可靠，暂停相关制作自动化并提交技术变更审阅，不得自动退回 GUI 按键模拟。

## 通用开发约定

- 先实现接口与测试，再实现具体逻辑；UI 不直接调用外部工具。
- 使用类型标注、pathlib、dataclass/Enum，避免全局可变状态。
- 外部命令使用参数数组，默认禁用 shell。
- 外部工具均可 mock；测试不依赖固定个人路径。
- 未知格式、哈希不匹配、版本未知和结果不可判定时 fail closed。
- 模块完成后独立审阅；合并必须人工审阅且 CI 通过。
- 本目录是开发说明，不授权执行 BIOS 刷写或改变已确认的产品决策。
