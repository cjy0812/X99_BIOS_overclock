# M3 — 档位与载荷注册

## 目标
分离单路/双路档位定义和实际 FFS 文件；每个启用档位都必须对应明确来源、驱动身份和 SHA-256。

## 文件规划
```text
src/x99_bios_tool/domain/
  preset.py
  asset.py
src/x99_bios_tool/services/
  preset_registry.py
config/presets.example.toml
```

## 数据模型
- PresetMode：single / dual。
- Preset：id、mode、level、driver_family、asset_id、enabled、notes。
- FirmwareAsset：path、sha256、size、ffs_guid、driver_version、source、verification_status。
- 档位存在不代表载荷文件存在；两者分开管理。

## 具体开发步骤
1. 从逆向文档与 assets-manifest 提取已证实档位、GUID、大小和哈希，并保留来源。
2. 实现单路/双路档位约束；双路只列 20、30…110。
3. 单路 E5-80 标记异常/禁用：清单记录其实际为 ser8989，而非预期 XFModV3。
4. 扫描用户提供的 FFS 文件并计算哈希；未来如实现 FFS 头读取，必须独立测试边界。
5. 只有哈希与已批准 manifest 匹配时标记 verified；否则为 user_supplied_unverified。
6. UI 只展示可用且满足模式的档位；缺失载荷时禁止执行并说明原因。
7. manifest 加 schema_version，未知版本 fail closed。

## 验收
启用档位有明确载荷和哈希；E5-80 不会被误标为 XFModV3；缺失、篡改、模式错误载荷均不能进入制作流程；不得按数值序列推算并生成 FFS。
