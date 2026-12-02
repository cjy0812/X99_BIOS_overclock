# M2 — 外部工具管理与进程适配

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
```

## 核心模型
- ToolDefinition：id、名称、可执行路径、已知哈希、版本探测方式、能力列表。
- ToolStatus：missing、invalid_hash、unsupported_version、ready、unknown。
- ProcessRequest：executable、args、working_directory、timeout。
- ProcessResult：exit_code、stdout、stderr、duration、timed_out、cancelled。
- ToolAdapter：probe()、capabilities()；具体 adapter 负责参数构造，不依赖 GUI。

## 具体开发步骤
1. 建立用户可配置的工具注册表，不硬编码 C:\\ 根目录。
2. 实现存在性、文件大小、SHA-256、版本检查；哈希未知时标记未验证。
3. 用 QProcess 实现异步启动、stdout/stderr 分块读取、退出码、超时、取消和清理。
4. 命令使用参数数组，默认不启用 shell；测试空格、中文路径。
5. MMToolAdapter 先做只读版本/卷信息探测（逆向材料记录 /v、/s）；实测后再开发插入命令。
6. S3TurboToolAdapter 首期仅检测和显式启动，不自动触发 FPT 写入操作。
7. AFUWINAdapter 因旧按钮行为未证实，默认禁用；补充证据并审阅后才能启用。
8. 每个 adapter 使用 fake executable 或 mock QProcess 测试。

## MMTool CLI 验证门槛
记录工具 SHA-256、FileVersion、参数、工作目录、stdout/stderr、退出码、耗时、输入/输出副本哈希及回读结果。静态帮助文本不能直接当作已支持命令。

## 验收
QProcess 不阻塞 UI；输出、退出码和超时可观测；工具路径可配置；未知哈希/版本清晰标识；测试不启动刷写命令。
