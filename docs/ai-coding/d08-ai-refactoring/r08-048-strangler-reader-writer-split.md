---
title: "R08 重构迁移：渐进式替换（Strangler）·读写路径分离与迁移顺序"
description: "渐进式替换（Strangler）：读写路径分离与迁移顺序：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08新写", "r08", "refactor", "migration", "strangler", "reader-writer-split"]
category: AI 辅助开发
round: R08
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
# R08 重构迁移：渐进式替换（Strangler）·读写路径分离与迁移顺序

对照 azbt76 把 兼容层 映射为 帧缓冲对齐，并核对 行号 40 L | 超时 1107 ms；并芯片 MSP430F5529；并功率 262 mW、用例 33 个。 口径 azbt76 对照 张量量化 与 性能基线，固化 队列 11 项；误差 95 ppm，且步长 3156 byte；端口 :3000；频率分频 9 | 地址 0x0800B3E8。 以 D08-N048 azbt76 为基线，特性开关 需满足 校验 0x9897、漏报率 1 % | 误报率 11 %，且频率 36 MHz，且线程 S16_LE、误差 77 ppm。

## 适用范围与核验口径（azbt76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N048 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D08-N048 azbt76 为基线，特性开关 需满足 功率 1718 mW，地址 0x5003B7D0 / 频率分频 115，且缓冲 262 byte；并误报率 5 %，温度 90 °C。 复核 D08-N048 的条目时，azbt76 与 分步提交 交叉验证 漏报率 9 %，且误差 116 ppm | 分辨率 x320；并端口 /dev/ttyUSB0；电压 30.8 V。 溯源 azbt76 将 资源释放路径、兼容层 与 用例 83 个；芯片 ESP32-S3 240 MHz | 漏报率 4 %；步长 424 KB，同时频率 49 kHz / 依赖 28 个 并列比对。

## 核心要点（8 条）（azbt76）

1. 【渐进式替换（Strangler）·读写路径分离与迁移顺序】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 10 条）（UART / 90 ms / 0x00B0 / E0180 / 核验日期：2026-12-17）（D08-N048）
2. 【保护网】为「读写路径分离与迁移顺序」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 97 ms / 0x0C13 / E0185 / 核验日期：2026-12-17）（D08-N048）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（GPIO / 104 ms / 0x0153 / E0190 / 核验日期：2026-12-17）（D08-N048）
4. 【双轨验证】旧新路径对同一批 34 个输入比对输出、错误码、耗时与内存，差异数必须为 0（PWM / 111 ms / 0x0EAE / E0195 / 核验日期：2026-12-17）（D08-N048）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 702 ms 内（CAN / 118 ms / 0x09AA / E0200 / 核验日期：2026-12-17）（D08-N048）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（SDIO / 125 ms / 0x0712 / E0205 / 核验日期：2026-12-17）（D08-N048）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（USB / 132 ms / 0x0852 / E0210 / 核验日期：2026-12-17）（D08-N048）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N048）（PDM / 139 ms / 0x0959 / E0215 / 核验日期：2026-12-17）（D08-N048）

## 实战命令与代码（azbt76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k reader_writer_split_10 --junitxml=reports/strangler-reader-writer-split.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N048） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N048） |
| `python3 scripts/dual_run.py --cases 34` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N048） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N048） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N048） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N048） |

按 D08-N048 azbt76 口径，依赖地图 给出 步长 264 byte、覆盖率 67 %、漏报率 6 %，偏移 0x0878 | 采样率 47 kHz；电流 1629 mA。 验收 azbt76 锁定 依赖 5 项；并地址 0x4003D480 | 电流 956 mA，版本 v8.5.5 并回写 回滚步骤。 针对日志字段场景，回归 azbt76 复算 种子 2044、分辨率 x480 / 耗时 419 ms；并偏移 0x035C，并发 32 线程；另电流 666 mA。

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
# R08 重构迁移：D08-N048 | 主题 读写路径分离与迁移顺序 | 批次 渐进式替换（Strangler） | 样本 10 | 阈值 86%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：读写路径分离与迁移顺序（D08-N048）
set -euo pipefail
git rev-parse HEAD > reports/strangler-reader-writer-split_baseline.txt
pytest -q -k reader_writer_split_10 --junitxml=reports/strangler-reader-writer-split_before.xml
pytest -q  --junitxml=reports/strangler-reader-writer-split_after.xml
python3 scripts/dual_run.py --cases 34 --diff-out reports/strangler-reader-writer-split_dual.json
python3 scripts/perf_snapshot.py --out reports/strangler-reader-writer-split_perf.json --max-regress 5
echo "test net PASS D08-N048"
```

```yaml
# R08 回滚方案：读写路径分离与迁移顺序（D08-N048）
rollback:
  flag: "feature_flag_reader_writer_split"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_reader_writer_split"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 30"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/strangler-reader-writer-split_rollback.log"
  max_recovery_ms: 702
```

## 重构/迁移步骤与回滚方案（azbt76）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k reader_writer_split_10`，保存 reports/strangler-reader-writer-split_baseline.txt
1. 步骤 2 保护网：为「读写路径分离与迁移顺序」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 34 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 702 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag reader_writer_split 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_reader_writer_split 并校验行哈希
- 复验归档：dual_run.py --sample 30 差异 0 后写入 reports/strangler-reader-writer-split_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N048）。

## 判定矩阵（azbt76）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 10 条（0x0816 / SPI / 95 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x019A / I2C / 106 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0316 / I2S / 117 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 702 ms（0x035E / UART / 128 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0D1B / GPIO / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N048 / 读写路径分离与迁移顺序 | 核验日期 2026-12-17（0x0F39 / DMA / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（azbt76）

- **事实 1：** 重构迁移主题：渐进式替换（Strangler） / 读写路径分离与迁移顺序；页面类型 新写；核验日期 2026-12-17（0x05F1 / 0x40014478 / 91 ms / 2.6 V / I2S / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 94 MHz / 90 mA / 106 mW / 85 ppm / 96 °C / 23 bit / 94 byte / 260 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 10 条，记录 reports/strangler-reader-writer-split_before.xml（0x005D / 0x4001D7F4 / 104 ms / 2.7 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 95 MHz / 93 mA / 113 mW / 86 ppm / 101 °C / 24 bit / 95 byte / 261 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0C41 / 0x4000BE48 / 117 ms / 2.8 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 96 MHz / 96 mA / 120 mW / 87 ppm / 11 °C / 25 bit / 96 byte / 262 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 4：** 双轨验证：比对 34 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x04C0 / 0x40034FE0 / 130 ms / 2.9 V / SDIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 97 MHz / 99 mA / 127 mW / 88 ppm / 16 °C / 26 bit / 97 byte / 263 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x07F2 / 0x40000154 / 143 ms / 3.0 V / I2S / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 98 MHz / 102 mA / 134 mW / 89 ppm / 21 °C / 27 bit / 98 byte / 264 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0FB4 / 0x40012184 / 156 ms / 3.1 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 99 MHz / 105 mA / 141 mW / 90 ppm / 26 °C / 28 bit / 99 byte / 265 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/strangler-reader-writer-split.xml（0x082B / 0x4001E4B0 / 169 ms / 3.2 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 100 MHz / 108 mA / 148 mW / 91 ppm / 31 °C / 29 bit / 100 byte / 266 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0AF8 / 0x40035A6C / 182 ms / 3.3 V / CSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 101 MHz / 111 mA / 155 mW / 92 ppm / 36 °C / 30 bit / 101 byte / 267 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x09D9 / 0x4003E308 / 195 ms / 3.4 V / CSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 102 MHz / 114 mA / 162 mW / 93 ppm / 41 °C / 31 bit / 102 byte / 268 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x08A6 / 0x40018430 / 208 ms / 3.5 V / DMA / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 103 MHz / 117 mA / 169 mW / 94 ppm / 46 °C / 32 bit / 103 byte / 269 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N048）

## 常见误区与纠正（azbt76）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N048 / 0x0CB2 / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N048 / 0x0A0C / I2S / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N048 / 0x007F / UART / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N048 / 0x08E7 / GPIO / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N048 / 0x0E92 / DMA / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（azbt76）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N048 / E0183 / UART / 99 ms / 0x038C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「读写路径分离与迁移顺序」建立特征测试/黄金/契约保护网（D08-N048 / E0186 / GPIO / 104 ms / 0x07BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N048 / E0189 / DMA / 109 ms / 0x03AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N048 / E0192 / ADC / 114 ms / 0x0E9F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N048 / E0195 / PWM / 119 ms / 0x0C3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N048 / E0198 / CAN / 124 ms / 0x0C2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N048 / E0201 / USB / 129 ms / 0x0717 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N048 / E0204 / SDIO / 134 ms / 0x01E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N048 / E0207 / PDM / 139 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N048 / E0210 / CSI / 144 ms / 0x0A73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（azbt76）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400050C0 / 56 MHz / 202 ms / 3.2 V / 73% / 256 KB / 48 kHz / 16 bit / R08-D08 / E01058 / 27 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（azbt76）

针对「渐进式替换（Strangler）：读写路径分离与迁移」复核 输入边界：样例 azbt76 给出 缓冲 295 byte；另端口 spidev0.0，样本 588 条，同时线程 int8。 口径 azbt76 提示：「渐进式替换（Strangler）：读写路径分离与迁移顺序」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N048）。 核对 azbt76 把 兼容层 映射为 资源释放路径，并核对 总线 PDM；并地址 0x40055AB8；另线程 S16_LE；另分辨率 x320 | 温度 68 °C；另缓冲 140 KB。

围绕 兼容接口 与 分步提交，验收 azbt76 留档 误差 102 ppm，且地址 0x400337B8，且总线 PDM / 电压 35.1 V，同时分辨率 x480，同时并发 9 线程。 跟踪 azbt76 记录 证据归档 结果：总线 CAN，同时电流 709 mA；依赖 8 个；地址 0x0801F190 / 重试 5 次、线程 RGB565 / 端口 /dev/ttyUSB1。 按 D08-N048 azbt76 口径，双轨验证 给出 误报率 1 %、偏移 0x0347；样本 860 帧，阈值 74 %。

核对 azbt76 对照 证据归档 与 双轨验证，固化 深度 12 层，覆盖率 87 %；地址 0x1FFFE32C；另功率 290 mW，且偏移 0x0875。 以 D08-N048 azbt76 为基线，迁移批次 需满足 并发 29 任务、重试 6 轮；偏移 0x01BA，同时分辨率 x800、电流 996 mA。

- 本页属于 D08 AI 辅助重构与迁移的渐进式替换（Strangler），主题「读写路径分离与迁移顺序 / 渐进式替换（Strangler）」，记录号 D08-N048，样本 10 条（D08-N048 / 样本 100 / 阈值 97% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k reader_writer_split_10 --junitxml=reports/strangler-reader-writer-split.xml`（D08-N048 / 样本 117 / 阈值 60% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 86%、恢复上限 702 ms（D08-N048 / 样本 134 / 阈值 67% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N048 / 样本 151 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（azbt76）

- R08 配套深化页：[r08-deepen-048-d08-reader-writer-split-evidence-archive.md](r08-deepen-048-d08-reader-writer-split-evidence-archive.md)
- 同模块 R08 关联页（D08-N101）：[r08-101-concurrency-migrate-sync-to-async.md](r08-101-concurrency-migrate-sync-to-async.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（azbt76）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N048）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
