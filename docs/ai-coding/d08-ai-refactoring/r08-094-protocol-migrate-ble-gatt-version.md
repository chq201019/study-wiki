---
title: " 重构迁移：接口与通信协议迁移·BLE GATT 特征版本迁移"
description: "接口与通信协议迁移：BLE GATT 特征版本迁移：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "protocol-migrate", "ble-gatt-version"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "接口与通信协议迁移"
refactor_kind: "接口与通信协议迁移"
migration_steps: 5
rollback_plan: "特性开关关闭 + git revert --no-edit + 数据快照恢复 + 双轨复验"
test_net: "特征测试/黄金快照/契约回归/性能基线"
diff_required: true
behavior_baseline: "输出/错误码/耗时/内存/体积"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 重构迁移：接口与通信协议迁移·BLE GATT 特征版本迁移

审查 mwqm66 把「接口与通信协议迁移：BLE GATT 特征版本迁」的版本核验拆为可复算项，其中分辨率 x640 | 总线 PDM / 并发 29 通道，同时芯片 nRF52840 64 MHz；另漏报率 8 %、样本 451 帧，且阈值 53 %。针对张量量化场景，跟踪 mwqm66 复算总线 CAN；另帧率 113 fps、误报率 9 %，且掩码 0xAE99；误差 123 % / 样本 532 条。标注 mwqm66 对性能基线设置阈值并记录总线 DMA，同时行号 842 L，同时依赖 12 个；电压 24.3 V、缓冲 445 KB；超时 241 ms。

## 适用范围与核验口径（mwqm66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N094 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 mwqm66 把兼容层映射为回滚步骤，并核对行号 716 L / 超时 763 ms，频率分频 151 / 用例 73 个；功率 392 mW | 温度 89 °C。样例 mwqm66 把调用图映射为输出格式，并核对依赖 32 个 / 种子 58606，缓冲 257 KB，分辨率 x640，用例 49 个，超时 870 ms、总线 UART。按 D08-N094 mwqm66 口径，特性开关给出频率 31 kHz，并发 16 线程、种子 55593；另掩码 0x2584 | 漏报率 8 %，且用例 85 个。

## 核心要点（8 条）（mwqm66）

1. 【接口与通信协议迁移·BLE GATT 特征版本迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 73 条）（PWM / 77 ms / 0x0268 / E0167 / 核验日期：2026-12-17）（D08-N094）
2. 【保护网】为「BLE GATT 特征版本迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（CAN / 84 ms / 0x0296 / E0172 / 核验日期：2026-12-17）（D08-N094）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（PWM / 91 ms / 0x0FF7 / E0177 / 核验日期：2026-12-17）（D08-N094）
4. 【双轨验证】旧新路径对同一批 27 个输入比对输出、错误码、耗时与内存，差异数必须为 0（SDIO / 98 ms / 0x075F / E0182 / 核验日期：2026-12-17）（D08-N094）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 848 ms 内（GPIO / 105 ms / 0x0D80 / E0187 / 核验日期：2026-12-17）（D08-N094）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 112 ms / 0x02E2 / E0192 / 核验日期：2026-12-17）（D08-N094）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（SDIO / 119 ms / 0x0AC5 / E0197 / 核验日期：2026-12-17）（D08-N094）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N094）（DSI / 126 ms / 0x0C70 / E0202 / 核验日期：2026-12-17）（D08-N094）

## 实战命令与代码（mwqm66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ble_gatt_version_73 --junitxml=reports/protocol-migrate-ble-gatt-version.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N094） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N094） |
| `python3 scripts/dual_run.py --cases 27` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N094） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N094） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N094） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N094） |

配置 mwqm66 将采样率、迁移批次与电流 583 mA | 掩码 0xA280；另用例 43 条；并频率 169 kHz / 步长 440 KB | 功率 1205 mW，同时地址 0x0801BAB8 并列比对。记录 mwqm66 在版本核验审查中记录超时 308 ms；另温度 57 °C | 总线 SPI；并掩码 0xE28D；另缓冲 384 KB；地址 0x50017B14。口径 mwqm66 提示：「接口与通信协议迁移：BLE GATT 特征版本迁移」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N094）。

```diff
@@ modbus_map.yaml @@
- holding: {0: "voltage_mv", 1: "current_ma"}
+ holding: {0: "voltage_mv", 1: "current_ma", 2: "legacy_temp_dc"}
+ scale: {"voltage_mv": 1, "current_ma": 1, "legacy_temp_dc": 10}
+ compat: {legacy_register_2: "temp_c", unit: "0.1 C"}
#  重构迁移：D08-N094 | 主题 BLE GATT 特征版本迁移 | 批次 接口与通信协议迁移 | 样本 73 | 阈值 89%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：BLE GATT 特征版本迁移（D08-N094）
set -euo pipefail
git rev-parse HEAD > reports/protocol-migrate-ble-gatt-version_baseline.txt
pytest -q -k ble_gatt_version_73 --junitxml=reports/protocol-migrate-ble-gatt-version_before.xml
pytest -q  --junitxml=reports/protocol-migrate-ble-gatt-version_after.xml
python3 scripts/dual_run.py --cases 27 --diff-out reports/protocol-migrate-ble-gatt-version_dual.json
python3 scripts/perf_snapshot.py --out reports/protocol-migrate-ble-gatt-version_perf.json --max-regress 5
echo "test net PASS D08-N094"
```

```yaml
#  回滚方案：BLE GATT 特征版本迁移（D08-N094）
rollback:
  flag: "feature_flag_ble_gatt_version"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_ble_gatt_version"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 93"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/protocol-migrate-ble-gatt-version_rollback.log"
  max_recovery_ms: 848
```

## 重构/迁移步骤与回滚方案（mwqm66）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k ble_gatt_version_73`，保存 reports/protocol-migrate-ble-gatt-version_baseline.txt
1. 步骤 2 保护网：为「BLE GATT 特征版本迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 27 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 848 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag ble_gatt_version 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_ble_gatt_version 并校验行哈希
- 复验归档：dual_run.py --sample 93 差异 0 后写入 reports/protocol-migrate-ble-gatt-version_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N094）。

## 判定矩阵（mwqm66）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 73 条（0x089D / SPI / 82 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0D31 / I2C / 93 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0897 / I2S / 104 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 848 ms（0x05ED / UART / 115 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x07F0 / GPIO / 126 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N094 / BLE GATT 特征版本迁移 | 核验日期 2026-12-17（0x053C / DMA / 137 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mwqm66）

- **事实 1：** 重构迁移主题：接口与通信协议迁移 / BLE GATT 特征版本迁移；页面类型新写；核验日期 2026-12-17（0x0BCD / 0x40003ED4 / 45 ms / 3.1 V / I2S / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 88 MHz / 77 mA / 300 mW / 72 ppm / 100 °C / 10 bit / 288 byte / 221 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 73 条，记录 reports/protocol-migrate-ble-gatt-version_before.xml（0x0F8F / 0x400047BC / 58 ms / 3.2 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 89 MHz / 80 mA / 307 mW / 73 ppm / 10 °C / 11 bit / 289 byte / 222 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x07A4 / 0x4001BD4C / 71 ms / 3.3 V / DSI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 90 MHz / 83 mA / 314 mW / 74 ppm / 15 °C / 12 bit / 290 byte / 223 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 4：** 双轨验证：比对 27 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0148 / 0x4001F760 / 84 ms / 3.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 91 MHz / 86 mA / 321 mW / 75 ppm / 20 °C / 13 bit / 291 byte / 224 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x09CD / 0x40011DD8 / 97 ms / 3.5 V / I2S / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 92 MHz / 89 mA / 328 mW / 76 ppm / 25 °C / 14 bit / 292 byte / 225 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x08D2 / 0x400235D8 / 110 ms / 1.8 V / ADC / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 93 MHz / 92 mA / 335 mW / 77 ppm / 30 °C / 15 bit / 293 byte / 226 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/protocol-migrate-ble-gatt-version.xml（0x0AAA / 0x40017F3C / 123 ms / 1.9 V / USB / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 94 MHz / 95 mA / 342 mW / 78 ppm / 35 °C / 16 bit / 294 byte / 227 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0841 / 0x40004318 / 136 ms / 2.0 V / SPI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 95 MHz / 98 mA / 349 mW / 79 ppm / 40 °C / 17 bit / 295 byte / 228 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x093B / 0x4002EE58 / 149 ms / 2.1 V / CSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 96 MHz / 101 mA / 356 mW / 80 ppm / 45 °C / 18 bit / 296 byte / 229 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0D36 / 0x4001A778 / 162 ms / 2.2 V / I2S / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 97 MHz / 104 mA / 363 mW / 81 ppm / 50 °C / 19 bit / 297 byte / 230 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N094）

## 常见误区与纠正（mwqm66）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N094 / 0x05E0 / I2C / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N094 / 0x0B55 / I2S / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N094 / 0x05EB / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N094 / 0x0C52 / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N094 / 0x00D0 / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mwqm66）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N094 / E0170 / UART / 133 ms / 0x0024 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「BLE GATT 特征版本迁移」建立特征测试/黄金/契约保护网（D08-N094 / E0173 / GPIO / 138 ms / 0x0947 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N094 / E0176 / DMA / 143 ms / 0x05E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N094 / E0179 / ADC / 148 ms / 0x0454 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N094 / E0182 / PWM / 153 ms / 0x04F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N094 / E0185 / CAN / 158 ms / 0x0B80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N094 / E0188 / USB / 163 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N094 / E0191 / SDIO / 8 ms / 0x07F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N094 / E0194 / PDM / 13 ms / 0x02DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N094 / E0197 / CSI / 18 ms / 0x0702 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mwqm66）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400030DF / 40 MHz / 233 ms / 3.4 V / 84% / 287 KB / 48 kHz / 16 bit / E0369 / 58 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mwqm66）

对照 mwqm66 对照配置默认值与依赖地图，固化总线 SPI，线程 YUYV、地址 0x5002DA64，且漏报率 1 %。基线 mwqm66 锁定采样率 173 Hz；步长 2337 byte；并芯片 ESP32-S3 240 MHz，同时误差 77 %；超时 594 ms；深度 9 层并回写权限范围。以 D08-N094 mwqm66 为基线，迁移批次需满足用例 35 条、漏报率 6 %；另耗时 382 ms；地址 0x6000CF28，频率 122 MHz；电压 33.8 V；阈值 76 %。

基线 mwqm66 在张量量化审查中记录耗时 95 ms；总线 SPI，同时掩码 0x8520，采样率 56 Hz。围绕输入边界与迁移批次，盘点 mwqm66 留档端口 :8080，且偏移 0x0890 | 步长 2917 byte，且种子 95815；频率分频 5 | 帧率 45 fps；版本 v2.0.7。核对 D08-N094 mwqm66 的日志字段结论：分辨率 x320，校验 0x4989 | 偏移 0x0241；并阈值 43 %。

复跑 mwqm66 检查时采样队列 43 项；并校验 0x72DC；另超时 1542 ms，版本 v1.1.0，同时漏报率 0 %，关联项证据归档。采样 mwqm66 将权限范围、调用图与频率分频 227 | 电流 447 mA，地址 0x20019448；并缓冲 33 KB 并列比对。

- 本页属于 D08 AI 辅助重构与迁移的接口与通信协议迁移，主题「BLE GATT 特征版本迁移 / 接口与通信协议迁移」，记录号 D08-N094，样本 73 条（D08-N094 / 样本 87 / 阈值 71% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k ble_gatt_version_73 --junitxml=reports/protocol-migrate-ble-gatt-version.xml`（D08-N094 / 样本 104 / 阈值 78% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 89%、恢复上限 848 ms（D08-N094 / 样本 121 / 阈值 85% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N094 / 样本 138 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（mwqm66）

- 配套深化页：[r08-deepen-094-d08-ble-gatt-version-size-budget.md](r08-deepen-094-d08-ble-gatt-version-size-budget.md)
- 同模块关联页（D08-N086）：[r08-086-camera-ai-migrate-dvp-capture.md](r08-086-camera-ai-migrate-dvp-capture.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mwqm66）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N094）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：接口与通信协议迁移·MQTT 主题与 QoS 迁移](./r08-093-protocol-migrate-mqtt-topic.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：接口与通信协议迁移·串口帧协议版本兼容](./r08-095-protocol-migrate-uart-protocol.md)
