# M1 — GUI 主框架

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
1. Qt Designer 创建主窗口和页面布局，.ui 只保存控件结构与静态属性。
2. Python Controller 绑定导航、页面切换和用户操作。
3. 使用 Qt Palette/QSS 统一间距、字体、焦点、禁用态、错误态和深浅色适配。
4. 日志面板通过 Qt Signal 接收 logging 事件；后台线程不得直接操作 QWidget。
5. 定义 UI 状态：idle、checking、running、success、failed、cancelled。
6. 业务动作注入 service；页面不得拼接 MMTool 命令。
7. 测试键盘导航、DPI、最小窗口尺寸、长路径显示。

## 验收
- 左导航 + 右工作区布局符合决策。
- 页面切换不重建 QApplication。
- 长路径、错误和禁用状态可辨识。
- 日志更新不阻塞 UI。
- UI 可在 offscreen 环境运行基础测试。

## 边界
PySide6 是 Qt 桌面应用，不等于所有控件都是 Win32 原生控件。首期不引入 QML、WebView 或第二套 GUI 框架。
