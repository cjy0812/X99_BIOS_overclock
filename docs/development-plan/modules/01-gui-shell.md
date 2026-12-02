# M1 — GUI 主框架

## 阶段划分

- **M1-A：Figma UI POC**，与 M2-A 并行。先确定导航、页面信息架构、关键状态和视觉规范，不接真实 BIOS 工具。
- **M1-B：PySide6 GUI 实现**，在 POC 评审通过后实施。先接 Mock Service，再在 M4 集成阶段切换真实应用服务。

## 目标
交付 Modern 外观、Professional 布局的 Windows 桌面主界面。采用 PySide6 + Qt Widgets，Qt Designer 与 Python 混合开发。

## 文件规划
```text
src/x99_bios_tool/ui/
  main_window.py
  navigation.py
  pages/
    overview_page.py
    bios_page.py
    tools_page.py
    settings_page.py
  widgets/
    log_panel.py
    status_bar.py
  forms/
    main_window.ui
    bios_page.ui
```

## 界面结构
- QMainWindow 主窗口。
- 左侧导航：概览、BIOS 制作、工具管理、设置。
- 右侧 QStackedWidget 页面区。
- 底部可折叠日志面板和状态栏。
- BIOS 页面先展示输入 ROM、模式/档位、工具状态、dry-run 和结果区；未接通业务的控件必须禁用并标注未实现。

## 具体开发步骤
1. M1-A 在 Figma 建立桌面主窗口 POC：左导航、右工作区、底部日志/状态区域。
2. 制作概览、BIOS 制作、工具管理三个关键页面；设置页可先做结构草图。
3. 为 idle/checking/running/success/failed/cancelled 设计状态与交互；覆盖长任务、取消和失败反馈。
4. 用原型演示 Mock Service 数据，不连接真实工具、不读写 ROM。
5. 评审信息层级、窗口尺寸、DPI、键盘可达性、错误可见性后冻结 POC。
6. M1-B 使用 Qt Designer 创建 .ui 布局；Python Controller 绑定导航、页面切换和用户操作。
7. 使用 Qt Palette/QSS 统一间距、字体、焦点、禁用态、错误态和深浅色适配。
8. 日志面板通过 Qt Signal 接收 logging 事件；后台线程不得直接操作 QWidget。
9. 通过依赖注入接入 Mock Service；页面不得拼接 MMTool 命令。
10. 测试键盘导航、DPI、最小窗口尺寸、长路径显示。

## Mock Service 契约
至少提供工具状态、模拟执行进度、日志事件、取消结果、成功/失败结果。Mock 与真实 Service 使用相同应用层接口，避免 UI 绑定模拟实现。

## 验收
- 左导航 + 右工作区布局符合决策。
- Figma POC 经审阅后才进入正式 GUI 实现。
- 页面切换不重建 QApplication。
- 长路径、错误和禁用状态可辨识。
- 日志更新不阻塞 UI。
- UI 可在 offscreen 环境运行基础测试。
- Mock 与真实 Service 可替换，页面无需改写业务逻辑。

## 边界
PySide6 是 Qt 桌面应用，不等于所有控件都是 Win32 原生控件。首期不引入 QML、WebView 或第二套 GUI 框架。
