# M0 — 工程基础与应用启动

## 目标
建立可重复安装、可测试、可启动的 Python 桌面项目骨架，不实现 BIOS 业务。

## 文件规划
```text
pyproject.toml
uv.lock
src/x99_bios_tool/
  __init__.py
  __main__.py
  app.py
  config/settings.py
  logging/setup.py
tests/unit/
```

## 接口与实现
- app.py：创建 QApplication，加载元信息，初始化配置/日志，创建主窗口。
- Settings dataclass：读取 TOML、校验字段；缺省配置采用安全默认值。
- logging/setup.py：配置 rotating file handler，日志存放在用户数据目录。
- __main__.py：支持 python -m x99_bios_tool。
- pyproject.toml：声明 Python、PySide6、pytest 与开发工具；uv 锁定依赖。Ruff 作为唯一 lint/formatter，行宽 100，规则 E4/E7/E9/F/I/UP/B。

## 具体开发步骤
1. 确认包名、最低 Python 版本和 Windows 支持范围。
2. 用 uv 初始化项目并生成锁文件。
3. 创建最小 QApplication 启动测试，不加入业务按钮。
4. 实现 Settings 与 TOML 读取；未知键采取明确策略，不静默误读。
5. 实现日志轮转和未捕获异常记录。
6. 增加启动 smoke test、配置解析测试。
7. 配置 Ruff：`ruff check .` 与 `ruff format --check .`；本地可运行 `ruff check --fix .` 和 `ruff format .`，自动修复后必须复核 diff。\n8. 在干净虚拟环境验证源码启动。

## 验收
- uv sync --locked 可复现环境。
- 应用正常启动和退出。
- 无配置文件时使用安全默认值。
- 日志写入用户数据目录，不写 C 盘根目录。
- 无 BIOS 文件写入行为。\n- Ruff lint 与格式检查通过。

## 风险
tomllib 只提供 TOML 读取；若需程序写回配置，另行评估 tomlkit 等依赖。
