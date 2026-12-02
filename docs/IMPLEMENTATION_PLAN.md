# X99 BIOS Tool 重构开发总计划

> 状态：供审阅（Review Required）｜版本：1.1｜日期：2026-12-02
> 本 PR 仅新增开发规划，不创建应用代码、不修改现有逆向材料、不合并 PR。

## 1. 项目目标与已确认决策

在 Windows 上重构 X99 BIOS 制作工具，形成可测试、可维护、可扩展的桌面应用。

| 项目 | 决策 |
|---|---|
| 平台 | Windows |
| 主语言 | Python |
| GUI | PySide6 + Qt Widgets |
| 外观 / 布局 / 开发方式 | Modern / Professional（左导航+右工作区）/ Mixed（Qt Designer+Python） |
| BIOS 处理 | Reuse：首期复用外部工具，不重写 UEFI/FV/FFS 引擎 |
| 长期目标 | Maintain：模块化、可测试、可替换 |
| UI 前期开发 | Mock Service，模拟工具状态、进度、日志和结果 |
| 开发顺序 | C：M2-A 工具可行性验证与 M1-A Figma/UI POC 并行；再分别完成 M2-B 适配器与 M1-B GUI |
| 合并策略 | 人工审阅与 CI 通过后才合并 |

## 2. 证据基线与事实边界

依据：
- [逆向分析与重构指南](./X99鸡血工具-逆向分析与重构指南.md)
- [内嵌资产清单](./assets-manifest.json)

逆向文档确认旧程序是易语言 Win32 GUI，借助窗口查找、剪贴板和模拟按键操作 AMI MMTool；旧程序把工具和载荷释放到 C 盘根目录。文档恢复了 MMTool 命令行帮助文本，并记录 S3TurboTool、FPT、AFUWIN 等资产。

静态逆向结果不等于目标环境中的运行时验证。MMTool CLI 参数、退出码、输出格式、卷索引、微码删除范围、AFUWIN 按钮行为、单路 E5-80 异常均须实测。

**首期不实现自研 FV/FFS 写入引擎，不复刻 GUI 按键自动化。** 先验证 MMTool CLI；若 CLI 不可靠，暂停相关自动化并提交技术变更供审阅，不得暗中改用 GUI 模拟或自研固件写入。

## 3. 总体架构

```text
PySide6 GUI (Qt Widgets)
        |
        v
Application / Workflow Services
        |
        +---- Preset & Asset Registry
        +---- Tool Adapters (MMTool CLI / S3TurboTool / AFUWIN*)
        +---- Safety & Workspace
        +---- Verification / Reports
        |
        v
User-provided external tools and firmware files
```

依赖方向：UI → Application/Workflow → Domain contracts → Adapters。Adapter 不依赖 GUI。任何刷写能力不得被制作工作流隐式调用。

## 4. 模块分组

| ID | 模块 | 主要交付 |
|---|---|---|
| M0 | 工程基础与启动 | Python 项目骨架、配置、日志、启动入口 |
| M1 | GUI 主框架 | Modern/Professional 主窗口、导航、页面、日志面板 |
| M2 | 外部工具适配 | 工具注册、路径/哈希/版本检查、QProcess、MMTool/S3/AFUWIN adapter |
| M3 | 档位与载荷 | 单路/双路档位模型、FFS 清单、哈希与来源 |
| M4 | BIOS 工作流 | 前置检查、MMTool CLI 工作流、状态机、报告 |
| M5 | 安全工作区 | 临时目录、输入保护、原子输出、备份、运行记录 |
| M6 | 验证诊断 | 工具探测、ROM 只读检查、输出验证 |
| M7 | 微码策略 | 默认保留；经验证后才考虑显式可选处理 |
| M8 | 测试门禁 | 单元/集成/回归测试、模拟工具、CI |
| M9 | 打包发布 | Windows 打包、第三方工具自备、许可审查 |

模块级文件规划、接口、开发步骤、测试和验收见 [模块实施说明](./development-plan/README.md)。

## 5. 技术栈

| 层 | 技术 | 约束 |
|---|---|---|
| Runtime | Python，建议 3.11+，最终以兼容性验证锁定 | pathlib、类型标注、dataclass |
| GUI | PySide6 + Qt Widgets | 首期不采用 QML |
| UI 设计 | Figma POC + Qt Designer + Python | Figma 用于交互/视觉验证；.ui 保存布局，业务逻辑放 Python |
| 外部进程 | QProcess | 异步 stdout/stderr、退出码、超时、取消 |
| 后台任务 | QThreadPool / QRunnable | 哈希/扫描等任务；外部程序优先 QProcess |
| 配置 | TOML | tomllib 读取；写入方案需另行选定 |
| 日志 | logging | 文件日志 + UI 信号转发 |
| 测试 | pytest | 单元、集成、回归分层 |
| 代码质量 | Ruff | `ruff check` + `ruff format --check`；行宽 100；规则 E4/E7/E9/F/I/UP/B |
| 依赖 | uv | 锁文件入库 |
| 打包 | PyInstaller、Nuitka、PyInstaller-compatible alternatives 与 pyside6-deploy 进行原型比较 | 不预设编译方案，见 M9 商讨项 |

## 6. 工程硬约束

1. GUI 主线程不得同步等待长任务。
2. 外部命令以参数数组传递，默认不启用 shell。
3. 记录工具路径、版本/哈希、参数摘要、时间、退出码和输出摘要。
4. 工具路径由用户配置；不写 C 盘根目录、不覆盖同名文件。
5. AMI MMTool、AFUWIN、Intel FPT 等专有工具不随开源应用打包或再分发；用户自行提供并核验。
6. 默认只生成新输出，不覆盖输入 ROM；目标文件已存在时拒绝覆盖。
7. 不自动刷写 BIOS，不自动调用会写入 SPI Flash 的 FPT/AFUWIN 命令。
8. 微码默认保留；删除功能未完成实测、风险审阅前不得实现。
9. 未知 ROM、未知载荷、哈希不符、工具结果不可判定或验证失败时 fail closed。
10. 文件存在不等于成功；结合退出码、输出哈希及工具回读检查。

## 7. 领域规则

### 档位和载荷
- 单路档位在逆向材料中记录为 E5-20 至 E5-110、步进 5；但 E5-80.ffs 实际为 ser8989 驱动，不符合其他 XFModV3 载荷，必须禁用或标记异常。
- 双路档位记录为 E5-20 至 E5-110、步进 10。
- 不得按数值序列推算并生成缺失 FFS。没有可信载荷和哈希时档位不可用。
- 清单区分模式、驱动家族、GUID、版本、档位、SHA-256、来源和验证状态。

### 微码
旧工具会操作 CPU Patch 列表，但实际删除范围未验证。删除微码可能移除 CPU 勘误修复与安全缓解。首期默认保留。

### 外部工具
MMTool CLI 帮助文本有静态证据，实际命令行为尚未证实。先做隔离环境验证，再实现正式 Adapter。

## 8. 开发顺序与里程碑

采用已确认的 C 顺序：**M2-A 与 M1-A 并行，随后 M2-B 与 M1-B 分别落地，再集成**。

1. P0 规划审阅：确认本计划、模块和工程约束。
2. P1 M0 工程基础：Python/uv、Ruff、pytest、最小 CI 骨架。
3. P2 并行探索：
   - M2-A：用隔离副本验证 MMTool CLI 的参数、退出码、输出和回读行为。
   - M1-A：使用 Figma 制作 GUI POC；用 Mock Service 演示状态、进度、日志、取消和错误。
4. P3 并行实现：
   - M2-B：将已验证能力封装为工具注册与 Adapter/QProcess。
   - M1-B：按通过评审的 Figma POC 实现 PySide6 页面，并通过 Service 接口接入 Mock。
5. P4 领域与安全基础：M3、M5、M6；补齐资产可信度、只读检查、dry-run。
6. P5 工作流集成：M4；以真实 Adapter 替换 Mock，未通过 M2-A 的命令不得启用。
7. P6 微码策略：M7 单独审阅，默认保留。
8. P7 测试与发布：M8、M9；CI 门禁通过后才考虑发布。

阶段未通过验收，不得进入修改 BIOS 文件或刷写硬件的阶段。

## 9. 测试总则

- PR 必须通过 `ruff check .`、`ruff format --check .`、pytest 和构建检查；类型检查暂不纳入首期门禁，后续单独评估。
- 单元测试使用合成输入与 mock 外部进程。
- 集成测试使用用户合法持有的 ROM 和自备工具；真实 ROM 不默认上传公开 CI。
- 不执行真实 BIOS 刷写测试。
- 校验输入输出 SHA-256，原始输入必须保持不变。

## 10. 待审阅决策

| ID | 问题 | 当前处理 |
|---|---|---|
| D-01 | Windows 最低版本 | 暂按 Windows 10 22H2+ 设计，实施前确认 |
| D-02 | MMTool CLI 兼容性 | 未验证，M2-A 必须先验证 |
| D-03 | 单路 E5-80 异常 | 默认禁用 |
| D-04 | 微码删除范围 | 未证实，默认保留 |
| D-05 | AFUWIN 按钮真实行为 | 未证实，首期不自动化 |
| D-06 | 打包方案 | 待 M9 原型比较后决定 |
| D-07 | PySide6 许可 | 发布前按具体模块和分发方式审查 LGPL/GPL 义务 |
| D-08 | ROM 测试样本 | 使用授权样本，不未经许可公开分发 |

## 11. Definition of Done

首个可审阅版本：Windows 可启动；主界面、工具检查和 ROM 只读检查可用；外部进程非阻塞且日志完整；失败时不覆盖输入、不刷写硬件；异常档位 fail closed；微码默认保留；测试可重复运行；用户文档明确工具自备与风险。

---
本计划定义开发工作，不代表 MMTool CLI 或固件处理算法已通过运行验证。
