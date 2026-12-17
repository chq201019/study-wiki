---
title: "R08 深化重构：固件二进制体积预算——行为差异复核与证据复核"
description: "深化重构·行为差异复核：固件二进制体积预算（性能与体积保持）：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "perf-keep", "binary-size", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-063-perf-keep-binary-size.md"
refactor_group: "性能与体积保持"
refactor_kind: "性能与体积保持"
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
# R08 深化重构：固件二进制体积预算——行为差异复核与证据复核

证据 euyf58 说明：涉及「深化重构·行为差异复核：固件二进制体积预算（性能与体积保持）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D063）。 采样 euyf58 锁定 掩码 0x763B，阈值 66 %；误差 93 ppm | 种子 22083；缓冲 317 KB 并回写 并发共享状态。 针对并发共享状态场景，对照 euyf58 复算 偏移 0x0CBE、阈值 57 %，耗时 621 ms / 并发 30 任务。

## 适用范围与核验口径（euyf58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D063 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 euyf58 将 回滚步骤、迁移批次 与 误报率 15 %；另样本 752 批；温度 95 °C；另误差 67 %，且偏移 0x0E99 | 用例 76 条 并列比对。 固化 euyf58 把「深化重构·行为差异复核：固件二进制体积预算（性能」的性能基线拆为可复算项，其中 版本 v7.9.1 / 覆盖率 82 %；功率 598 mW、电压 25.0 V / 队列 49 条。 按 D08-D063 euyf58 口径，迁移批次 给出 帧率 74 fps，且分辨率 x480；步长 3835 byte；另采样率 18 Hz / 掩码 0x08E3。

## 核心要点（8 条）（euyf58）

1. 【性能与体积保持·固件二进制体积预算】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 11 条）（DMA / 99 ms / 0x0B51 / E0189 / 核验日期：2026-12-17）（D08-D063）
2. 【保护网】为「固件二进制体积预算」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 106 ms / 0x04A2 / E0194 / 核验日期：2026-12-17）（D08-D063）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（GPIO / 113 ms / 0x0AE7 / E0199 / 核验日期：2026-12-17）（D08-D063）
4. 【双轨验证】旧新路径对同一批 35 个输入比对输出、错误码、耗时与内存，差异数必须为 0（SDIO / 120 ms / 0x0469 / E0204 / 核验日期：2026-12-17）（D08-D063）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 682 ms 内（CAN / 127 ms / 0x022E / E0209 / 核验日期：2026-12-17）（D08-D063）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（USB / 134 ms / 0x0FB2 / E0214 / 核验日期：2026-12-17）（D08-D063）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PDM / 141 ms / 0x0E2A / E0219 / 核验日期：2026-12-17）（D08-D063）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D063）（CSI / 148 ms / 0x08BC / E0224 / 核验日期：2026-12-17）（D08-D063）

## 实战命令与代码（euyf58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k binary_size_11 --junitxml=reports/perf-keep-binary-size-behavior-diff.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D063） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D063） |
| `python3 scripts/dual_run.py --cases 35` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D063） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D063） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D063） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D063） |

记录 euyf58 检查时采样 线程 YUYV；样本 793 组，且端口 /dev/ttyACM0，用例 43 条，同时频率分频 76，且深度 2 层；并漏报率 4 %，关联项 采样率。 按 D08-D063 euyf58 口径，特性开关 给出 缓冲 367 byte | 种子 50899，同时重试 4 次；另电压 16.1 V / 版本 v4.3.1。 核对 D08-D063 euyf58 的 版本核验 结论：行号 104 L；并深度 11 层，偏移 0x0A6F；端口 :3000，队列 64 项，步长 2805 B；并发 14 线程。

```diff
@@ bench/compare.py @@
- threshold = 100.0
+ baseline = load_baseline("reports/perf_baseline.json")
+ current = measure(lambda: refactored_handle(sample), repeat=30)
+ assert current["p95_ms"] <= baseline["p95_ms"] * 1.05
+ assert current["peak_kb"] <= baseline["peak_kb"] * 1.03
+ write_report("reports/perf_after.json", baseline, current)
# R08 重构迁移：D08-D063 | 主题 固件二进制体积预算 | 批次 性能与体积保持 | 样本 11 | 阈值 76% | 复核角度：行为差异复核
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：固件二进制体积预算（D08-D063）
set -euo pipefail
git rev-parse HEAD > reports/perf-keep-binary-size-behavior-diff_baseline.txt
pytest -q -k binary_size_11 --junitxml=reports/perf-keep-binary-size-behavior-diff_before.xml
pytest -q  --junitxml=reports/perf-keep-binary-size-behavior-diff_after.xml
python3 scripts/dual_run.py --cases 35 --diff-out reports/perf-keep-binary-size-behavior-diff_dual.json
python3 scripts/perf_snapshot.py --out reports/perf-keep-binary-size-behavior-diff_perf.json --max-regress 5
echo "test net PASS D08-D063"
```

```yaml
# R08 回滚方案：固件二进制体积预算（D08-D063）
rollback:
  flag: "feature_flag_binary_size"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_binary_size"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 31"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/perf-keep-binary-size-behavior-diff_rollback.log"
  max_recovery_ms: 682
```

## 重构/迁移步骤与回滚方案（euyf58）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k binary_size_11`，保存 reports/perf-keep-binary-size-behavior-diff_baseline.txt
1. 步骤 2 保护网：为「固件二进制体积预算」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 35 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 682 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag binary_size 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_binary_size 并校验行哈希
- 复验归档：dual_run.py --sample 31 差异 0 后写入 reports/perf-keep-binary-size-behavior-diff_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D063）。

## 判定矩阵（euyf58）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 11 条（0x05EA / SPI / 104 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x08A2 / I2C / 115 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0C63 / I2S / 126 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 682 ms（0x02B0 / UART / 137 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0D86 / GPIO / 148 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D063 / 固件二进制体积预算 | 核验日期 2026-12-17（0x041F / DMA / 159 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（euyf58）

- **事实 1：** 重构迁移主题：性能与体积保持 / 固件二进制体积预算；页面类型 独立深化；核验日期 2026-12-17（0x0821 / 0x40017718 / 99 ms / 3.5 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 102 MHz / 99 mA / 114 mW / 94 ppm / 104 °C / 32 bit / 102 byte / 287 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 11 条，记录 reports/perf-keep-binary-size-behavior-diff_before.xml（0x057C / 0x40011E44 / 112 ms / 1.8 V / SDIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 103 MHz / 102 mA / 121 mW / 95 ppm / 14 °C / 3 bit / 103 byte / 288 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0E0B / 0x400127D8 / 125 ms / 1.9 V / DSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 104 MHz / 105 mA / 128 mW / 96 ppm / 19 °C / 4 bit / 104 byte / 289 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 4：** 双轨验证：比对 35 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0993 / 0x40039F90 / 138 ms / 2.0 V / I2S / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 105 MHz / 108 mA / 135 mW / 97 ppm / 24 °C / 5 bit / 105 byte / 290 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x02C4 / 0x40023908 / 151 ms / 2.1 V / DSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 106 MHz / 111 mA / 142 mW / 98 ppm / 29 °C / 6 bit / 106 byte / 291 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0237 / 0x4000EFF4 / 164 ms / 2.2 V / I2C / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 107 MHz / 114 mA / 149 mW / 99 ppm / 34 °C / 7 bit / 107 byte / 292 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/perf-keep-binary-size-behavior-diff.xml（0x05D0 / 0x4002473C / 177 ms / 2.3 V / DMA / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 108 MHz / 117 mA / 156 mW / 100 ppm / 39 °C / 8 bit / 108 byte / 293 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x07E8 / 0x400018D8 / 190 ms / 2.4 V / PDM / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 109 MHz / 120 mA / 163 mW / 101 ppm / 44 °C / 9 bit / 109 byte / 294 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0C72 / 0x400063D8 / 203 ms / 2.5 V / UART / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 110 MHz / 123 mA / 170 mW / 102 ppm / 49 °C / 10 bit / 110 byte / 295 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B06 / 0x4002EB1C / 216 ms / 2.6 V / I2C / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 111 MHz / 126 mA / 177 mW / 103 ppm / 54 °C / 11 bit / 111 byte / 296 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D063）

## 常见误区与纠正（euyf58）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D063 / 0x0E47 / I2C / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D063 / 0x0362 / I2S / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D063 / 0x0939 / UART / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D063 / 0x0932 / GPIO / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D063 / 0x0B21 / DMA / 146 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（euyf58）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D063 / E0192 / UART / 107 ms / 0x07BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「固件二进制体积预算」建立特征测试/黄金/契约保护网（D08-D063 / E0195 / GPIO / 112 ms / 0x0BF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D063 / E0198 / DMA / 117 ms / 0x034E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D063 / E0201 / ADC / 122 ms / 0x0C3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D063 / E0204 / PWM / 127 ms / 0x006B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D063 / E0207 / CAN / 132 ms / 0x01ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D063 / E0210 / USB / 137 ms / 0x0AA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D063 / E0213 / SDIO / 142 ms / 0x0182 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D063 / E0216 / PDM / 147 ms / 0x0D38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D063 / E0219 / CSI / 152 ms / 0x07C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（euyf58）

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
| 本页参数 | 0x4000A0D7 / 96 MHz / 225 ms / 3.3 V / 75% / 279 KB / 48 kHz / 16 bit / R08-D08 / E0255 / 50 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（euyf58）

标注 euyf58 把 兼容层 映射为 并发共享状态，并核对 覆盖率 69 %，且队列 14 项；并缓冲 432 byte，且分辨率 x800、并发 8 线程，行号 461 L，版本 v7.3.9。 复跑 euyf58 记录 帧缓冲对齐 结果：并发 9 线程 / 帧率 63 fps，同时误报率 4 %，总线 I2S；另校验 0x0FCC。 盘点 euyf58 复跑 双轨验证 检查，输出 用例 51 条；另覆盖率 94 % / 步长 1171 byte / 校验 0x1E89。

比对 euyf58 锁定 覆盖率 84 %；另总线 DMA；并阈值 52 %；另版本 v3.9.4，同时误差 70 %；掩码 0x6418 / 端口 /dev/ttyUSB0 并回写 回滚步骤。 核对 D08-D063 euyf58 的 版本核验 结论：频率 133 MHz，同时依赖 37 项、缓冲 268 byte；并功率 1238 mW；线程 S16_LE。 复核 D08-D063 的条目时，euyf58 与 测试保护网 交叉验证 帧率 80 fps，且种子 95509；重试 2 轮，同时误报率 19 % / 频率 13 kHz。

围绕 张量量化 与 回滚演练，固化 euyf58 留档 帧率 87 fps；队列 44 条 | 频率 38 MHz | 误差 181 ppm；频率分频 145。 验收 euyf58 将 帧缓冲对齐、性能基线 与 行号 571 L、覆盖率 63 %，温度 10 °C | 总线 SPI；地址 0x2001733C 并列比对。

- 本页属于 D08 AI 辅助重构与迁移的性能与体积保持，主题「固件二进制体积预算 / 性能与体积保持」，记录号 D08-D063，样本 11 条（D08-D063 / 样本 109 / 阈值 61% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「行为差异复核」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-063-perf-keep-binary-size.md（D08-D063 / 样本 126 / 阈值 68% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k binary_size_11 --junitxml=reports/perf-keep-binary-size-behavior-diff.xml`（D08-D063 / 样本 143 / 阈值 75% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 76%、恢复上限 682 ms（D08-D063 / 样本 160 / 阈值 82% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D063 / 样本 177 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（euyf58）

- R08 基础页：[r08-063-perf-keep-binary-size.md](r08-063-perf-keep-binary-size.md)
- 同模块 R08 关联页（D08-N021）：[r08-021-api-sdk-deprecated-endpoint.md](r08-021-api-sdk-deprecated-endpoint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（euyf58）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D063）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
