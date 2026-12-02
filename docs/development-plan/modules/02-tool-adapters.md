# M2 — 外部工具管理与进程适配

## 阶段划分

- **M2-A：工具链可行性验证**，与 M1-A Figma POC 并行。使用隔离副本和独立验证脚本，不先建设完整 GUI。
- **M2-B：正式适配层**，仅封装 M2-A 已验证的命令与行为；由 M4 工作流调用。

## 目标
将 MMTool、S3TurboTool 等外部程序纳入可校验、可替换、可 mock 的适配层；首期优先验证 MMTool CLI。

## 文件规划
```text
src/x99_bios_tool/adapters/
  base.py
  mmtool.py
  s3_turbo_tool.py
  afuwin.py
src/x99_bios_tool/services/
  tool_registry.py
  process_runner.py
  tool_probe.py
tools-validation/
  README.md
  mmtool_cli_probe.py
  fixtures/
```

## 核心模型
- ToolDefinition：id、名称、可执行路径、已知哈希、版本探测方式、能力列表。
- ToolStatus：missing、invalid_hash、unsupported_version、ready、unknown。
- ProcessRequest：executable、args、working_directory、timeout。
- ProcessResult：exit_code、stdout、stderr、duration、timed_out、cancelled。
- ToolAdapter：probe()、capabilities()；具体 adapter 负责参数构造，不依赖 GUI。

## M2-A 具体步骤
1. 固定测试工具版本、SHA-256、Windows 环境和样本 ROM 副本哈希。
2. 先仅执行版本/帮助/只读卷信息探测，记录参数、stdout/stderr、退出码、耗时。
3. 对每个拟使用命令，在 ROM 副本上验证输入输出关系；严禁对原始 ROM 操作。
4. 记录工具是否修改文件、输出命名规则、错误时的残留状态及是否可回读。
5. 形成 CLI Compatibility Report：confirmed / failed / unknown，附原始日志和复现步骤。
6. 若 CLI 不可靠，停止该能力并提案，不改用 GUI 按键模拟或自研写入器绕过。

## M2-B 具体开发步骤
1. 建立用户可配置的工具注册表，不硬编码 C 盘根目录。
2. 实现存在性、文件大小、SHA-256、版本检查；哈希未知时标记未验证。
3. 用 QProcess 实现异步启动、stdout/stderr 分块读取、退出码、超时、取消和清理。
4. 命令使用参数数组，默认不启用 shell；测试空格、中文路径。
5. MMToolAdapter 仅实现通过 M2-A 验证的能力；未验证命令不暴露给工作流。
6. S3TurboToolAdapter 首期仅检测和显式启动，不自动触发 FPT 写入操作。
7. AFUWINAdapter 因旧按钮行为未证实，默认禁用；补充证据并审阅后才能启用。
8. 每个 adapter 使用 fake executable 或 mock QProcess 测试。

## MMTool CLI 验证门槛
记录工具 SHA-256、FileVersion、参数、工作目录、stdout/stderr、退出码、耗时、输入/输出副本哈希及回读结果。静态帮助文本不能直接当作已支持命令。

## 验收
- M2-A 每项能力都有可复现的验证记录。
- M2-B 不包含未经验证的命令。
- QProcess 不阻塞 UI；输出、退出码和超时可观测。
- 工具路径可配置；未知哈希/版本清晰标识。
- 测试不启动刷写命令。
