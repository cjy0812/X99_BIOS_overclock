# M8 — 测试与质量门禁

## 目标
建立无需真实主板、无需刷写硬件的自动化测试体系。

## 文件规划
```text
tests/
  unit/
  integration/
  fixtures/
  fakes/
.github/workflows/ci.yml
```

## 具体开发步骤
1. 单元测试覆盖配置、档位规则、manifest、路径保护、哈希、状态机和报告序列化。
2. fake executable 测试 QProcess：正常/非零退出、超时、取消、大量 stdout/stderr、中文与空格路径。
3. 集成测试使用用户授权 ROM 副本和自备工具；真实 ROM 不默认上传公开 CI。
4. 建立负面样本：空/截断文件、错误哈希、缺失载荷、重复模块提示、工具版本不符、输出无效。
5. golden fixture 固定已验证 MMTool CLI 输出，注明工具版本和采集环境。
6. 回归安全行为：输入不变、不覆盖输出、微码默认保留、刷写命令不可达。
7. CI 执行 `ruff check .`、`ruff format --check .`、pytest 和打包 smoke test。类型检查暂不纳入首期门禁，后续单独评估。
8. CI 不调用 AFUWIN/FPT，不执行 SPI Flash 写入。

## 验收
无 MMTool/真实 ROM 环境也能运行基础单元集；adapter 可 mock；每个缺陷有回归测试；CI 失败时 PR 不合并。
