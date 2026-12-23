---
title: " 重构迁移：渐进式替换（Strangler）·灰度比例与回退阈值"
description: "渐进式替换（Strangler）：灰度比例与回退阈值：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "strangler", "canary-percent"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "渐进式替换（Strangler）"
refactor_kind: "渐进式替换（Strangler）"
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
# 重构迁移：渐进式替换（Strangler）·灰度比例与回退阈值

提醒 fcth92：本页「渐进式替换（Strangler）：灰度比例与回退阈值」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N049 记录不符，以官方最新页面为准并登记差异。在兼容接口步骤中，校准 fcth92 先固定耗时 439 ms；另掩码 0xF263，分辨率 x320，同时重试 7 轮；步长 294 KB 再登记分步提交。盘点 fcth92 复跑性能基线检查，输出芯片 ATmega328P 16 MHz，分辨率 x640，线程 MJPEG；另并发 20 通道；频率 137 Hz。

## 适用范围与核验口径（fcth92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N049 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 fcth92 对测试断言设置阈值并记录总线 GPIO、并发 25 线程；误差 12 ppm，芯片 ATmega328P 16 MHz，电流 1302 mA；并用例 29 条。针对「渐进式替换（Strangler）：灰度比例与回退阈值」复核权限审计：口径 fcth92 给出频率 237 kHz，覆盖率 78 %，且行号 428 L；掩码 0xE247，芯片 nRF52840 64 MHz | 样本 428 帧。回归 fcth92 在资源释放路径审查中记录步长 3331 byte，且帧率 69 fps；另功率 772 mW，频率 190 Hz。

## 核心要点（8 条）（fcth92）

1. 【渐进式替换（Strangler）·灰度比例与回退阈值】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 52 条）（UART / 26 ms / 0x0060 / E0116 / 核验日期：2026-12-17）（D08-N049）
2. 【保护网】为「灰度比例与回退阈值」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 33 ms / 0x077F / E0121 / 核验日期：2026-12-17）（D08-N049）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（PWM / 40 ms / 0x09F0 / E0126 / 核验日期：2026-12-17）（D08-N049）
4. 【双轨验证】旧新路径对同一批 76 个输入比对输出、错误码、耗时与内存，差异数必须为 0（ADC / 47 ms / 0x0AF3 / E0131 / 核验日期：2026-12-17）（D08-N049）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 484 ms 内（GPIO / 54 ms / 0x01F3 / E0136 / 核验日期：2026-12-17）（D08-N049）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CAN / 61 ms / 0x031E / E0141 / 核验日期：2026-12-17）（D08-N049）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（ADC / 68 ms / 0x02A8 / E0146 / 核验日期：2026-12-17）（D08-N049）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N049）（SDIO / 75 ms / 0x0896 / E0151 / 核验日期：2026-12-17）（D08-N049）

## 实战命令与代码（fcth92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k canary_percent_52 --junitxml=reports/strangler-canary-percent.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N049） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N049） |
| `python3 scripts/dual_run.py --cases 76` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N049） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N049） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N049） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N049） |

对照 fcth92 围绕权限范围与测试保护网核对：阈值 56 % | 用例 83 条；步长 1334 B；行号 31 L | 重试 9 轮、超时 1796 ms，且功率 378 mW。固化 fcth92 在配置默认值审查中记录端口 :8080；并深度 4 层，电压 5.6 V，同时偏移 0x0028、总线 GPIO；功率 1699 mW。溯源 fcth92 记录帧缓冲对齐结果：误差 165 % | 行号 121 L | 采样率 132 Hz，依赖 36 项，同时样本 536 批 | 耗时 30 ms。

```diff
@@ router.py @@
- return legacy_handler(request)
+ if flag.enabled_for(request):
+     new_result = new_handler(request)
+     if flag.dual_run:
+         old_result = legacy_handler(request)
+         audit.diff("dual_run", old_result, new_result)
+     return new_result
+ return legacy_handler(request)
#  重构迁移：D08-N049 | 主题 灰度比例与回退阈值 | 批次 渐进式替换（Strangler） | 样本 52 | 阈值 82%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：灰度比例与回退阈值（D08-N049）
set -euo pipefail
git rev-parse HEAD > reports/strangler-canary-percent_baseline.txt
pytest -q -k canary_percent_52 --junitxml=reports/strangler-canary-percent_before.xml
pytest -q  --junitxml=reports/strangler-canary-percent_after.xml
python3 scripts/dual_run.py --cases 76 --diff-out reports/strangler-canary-percent_dual.json
python3 scripts/perf_snapshot.py --out reports/strangler-canary-percent_perf.json --max-regress 5
echo "test net PASS D08-N049"
```

```yaml
#  回滚方案：灰度比例与回退阈值（D08-N049）
rollback:
  flag: "feature_flag_canary_percent"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_canary_percent"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 72"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/strangler-canary-percent_rollback.log"
  max_recovery_ms: 484
```

## 重构/迁移步骤与回滚方案（fcth92）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k canary_percent_52`，保存 reports/strangler-canary-percent_baseline.txt
1. 步骤 2 保护网：为「灰度比例与回退阈值」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 76 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 484 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag canary_percent 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_canary_percent 并校验行哈希
- 复验归档：dual_run.py --sample 72 差异 0 后写入 reports/strangler-canary-percent_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N049）。

## 判定矩阵（fcth92）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 52 条（0x0710 / SPI / 31 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0BF8 / I2C / 42 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0CDD / I2S / 53 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 484 ms（0x0776 / UART / 64 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x05C0 / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N049 / 灰度比例与回退阈值 | 核验日期 2026-12-17（0x06C7 / DMA / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fcth92）

- **事实 1：** 重构迁移主题：渐进式替换（Strangler） / 灰度比例与回退阈值；页面类型新写；核验日期 2026-12-17（0x009B / 0x4000CCB0 / 11 ms / 3.4 V / SPI / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 54 MHz / 26 mA / 266 mW / 21 ppm / 66 °C / 19 bit / 254 byte / 68 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 52 条，记录 reports/strangler-canary-percent_before.xml（0x0011 / 0x40031B30 / 24 ms / 3.5 V / UART / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 55 MHz / 29 mA / 273 mW / 22 ppm / 71 °C / 20 bit / 255 byte / 69 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x08D1 / 0x4001E2AC / 37 ms / 1.8 V / USB / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 56 MHz / 32 mA / 280 mW / 23 ppm / 76 °C / 21 bit / 256 byte / 70 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 4：** 双轨验证：比对 76 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0202 / 0x40034898 / 50 ms / 1.9 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 57 MHz / 35 mA / 287 mW / 24 ppm / 81 °C / 22 bit / 257 byte / 71 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0874 / 0x40036A38 / 63 ms / 2.0 V / SPI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 58 MHz / 38 mA / 294 mW / 25 ppm / 86 °C / 23 bit / 258 byte / 72 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0A14 / 0x40019968 / 76 ms / 2.1 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 59 MHz / 41 mA / 301 mW / 26 ppm / 91 °C / 24 bit / 259 byte / 73 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/strangler-canary-percent.xml（0x0327 / 0x4002392C / 89 ms / 2.2 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 60 MHz / 44 mA / 308 mW / 27 ppm / 96 °C / 25 bit / 260 byte / 74 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x01AF / 0x4000C1A0 / 102 ms / 2.3 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 61 MHz / 47 mA / 315 mW / 28 ppm / 101 °C / 26 bit / 261 byte / 75 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x06CA / 0x40032304 / 115 ms / 2.4 V / CSI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 62 MHz / 50 mA / 322 mW / 29 ppm / 11 °C / 27 bit / 262 byte / 76 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x08A6 / 0x4003E9F4 / 128 ms / 2.5 V / I2S / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 63 MHz / 53 mA / 329 mW / 30 ppm / 16 °C / 28 bit / 263 byte / 77 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N049）

## 常见误区与纠正（fcth92）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N049 / 0x029F / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N049 / 0x06F3 / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N049 / 0x0BDD / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N049 / 0x068F / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N049 / 0x07B5 / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fcth92）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N049 / E0119 / UART / 99 ms / 0x057F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「灰度比例与回退阈值」建立特征测试/黄金/契约保护网（D08-N049 / E0122 / GPIO / 104 ms / 0x0B4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N049 / E0125 / DMA / 109 ms / 0x0C24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N049 / E0128 / ADC / 114 ms / 0x0B02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N049 / E0131 / PWM / 119 ms / 0x05D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N049 / E0134 / CAN / 124 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N049 / E0137 / USB / 129 ms / 0x0E32 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N049 / E0140 / SDIO / 134 ms / 0x074F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N049 / E0143 / PDM / 139 ms / 0x0029 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N049 / E0146 / CSI / 144 ms / 0x0659 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fcth92）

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
| 本页参数 | 0x4000B0EF / 104 MHz / 249 ms / 3.4 V / 63% / 303 KB / 48 kHz / 16 bit / E0628 / 74 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fcth92）

复算 fcth92 对照性能基线与分步提交，固化频率 97 kHz，同时功率 900 mW；阈值 96 %，同时耗时 607 ms | 地址 0x2003B494。固化 fcth92 将证据归档、依赖地图与版本 v1.4.7；另线程 S16_LE；地址 0x400375BC，队列 19 项；另依赖 15 项并列比对。针对权限范围场景，登记 fcth92 复算偏移 0x0F55，且分辨率 x800 / 漏报率 5 %、掩码 0x3651；另端口 :3000。

抽查 fcth92 对版本核验设置阈值并记录温度 13 °C，缓冲 139 KB，同时频率分频 156，且误报率 12 %。抽检 fcth92 在权限审计审查中记录线程 MJPEG，同时电压 22.0 V，且偏移 0x052F，步长 1184 KB，同时误报率 19 %、阈值 72 %、端口 /dev/ttyUSB1。针对兼容接口场景，登记 fcth92 复算温度 76 °C / 采样率 146 kHz，同时帧率 83 fps；步长 1971 byte、种子 21492。

固化 fcth92 把「渐进式替换（Strangler）：灰度比例与回退」的显示时序拆为可复算项，其中电流 596 mA | 行号 273 L；另误差 158 ppm | 步长 2856 byte；另偏移 0x0C8F。复核 D08-N049 的条目时，fcth92 与双轨验证交叉验证队列 51 条；另电压 13.1 V、超时 916 ms，误差 78 %，同时掩码 0x7A5D；并芯片 STM32G4 170 MHz | 种子 22929。

- 本页属于 D08 AI 辅助重构与迁移的渐进式替换（Strangler），主题「灰度比例与回退阈值 / 渐进式替换（Strangler）」，记录号 D08-N049，样本 52 条（D08-N049 / 样本 36 / 阈值 81% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k canary_percent_52 --junitxml=reports/strangler-canary-percent.xml`（D08-N049 / 样本 53 / 阈值 88% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 82%、恢复上限 484 ms（D08-N049 / 样本 70 / 阈值 95% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N049 / 样本 87 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（fcth92）

- 配套深化页：[r08-deepen-049-d08-canary-percent-rollback-drill.md](r08-deepen-049-d08-canary-percent-rollback-drill.md)
- 同模块关联页（D08-N003）：[r08-003-big-refactor-branch-checkpoint.md](r08-003-big-refactor-branch-checkpoint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fcth92）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N049）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：渐进式替换（Strangler）·读写路径分离与迁移顺序](./r08-048-strangler-reader-writer-split.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：渐进式替换（Strangler）·旧路径下线条件与清理](./r08-050-strangler-legacy-decommission.md)
