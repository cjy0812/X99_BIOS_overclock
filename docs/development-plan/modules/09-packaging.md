# M9 — Windows 打包与发布

## 目标
交付可在目标 Windows 系统运行的桌面程序，并明确第三方工具与许可边界。

## 文件规划
```text
packaging/windows/
docs/USER_GUIDE.md
docs/THIRD_PARTY_TOOLS.md
docs/LICENSE_COMPLIANCE.md
```

## 具体开发步骤
1. 建立最小 GUI 打包原型，分别评估 PyInstaller 与 Qt 官方 pyside6-deploy。
2. 比较体积、启动时间、Qt 插件收集、杀软误报、中文/空格路径和干净系统启动。
3. 固定最终构建参数和版本；CI 可重复构建。
4. 建立第三方工具清单：名称、版权方、版本、来源、用户自备说明和哈希方式。
5. 不打包或再分发 AMI MMTool、AFUWIN、Intel FPT 或未经许可的 FFS/ROM 样本。
6. 审查 PySide6/Qt 所用模块的 LGPL/GPL 或商业许可，按实际分发方式准备 notices 和合规措施。
7. 发布包仅含应用与明确许可资源；用户自行指定外部工具路径。
8. 提供安装/升级/卸载、日志/配置路径和故障排查说明。

## 验收
干净 Windows 环境可启动；不依赖开发机绝对路径；未未经许可打包第三方工具；许可文件随发布包提供；锁定依赖可重复构建。

## 待确认
Windows 最低版本、闭源/开源发布方式、是否需要代码签名与安装器。
