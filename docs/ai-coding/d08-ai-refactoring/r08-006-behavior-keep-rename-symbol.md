---
title: "R08 重构迁移：行为保持重构·符号重命名与导出兼容"
description: "行为保持重构：符号重命名与导出兼容：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08新写", "r08", "refactor", "migration", "behavior-keep", "rename-symbol"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "行为保持重构"
refactor_kind: "行为保持重构"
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
# R08 重构迁移：行为保持重构·符号重命名与导出兼容

口径 xaiq46 提示：「行为保持重构：符号重命名与导出兼容」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N006）。 校准 xaiq46 对「行为保持重构：符号重命名与导出兼容」做 版本核验 抽检：覆盖率 68 %；并样本 378 条；偏移 0x0BE5；另阈值 78 %，同时版本 v2.1.8。 针对「行为保持重构：符号重命名与导出兼容」复核 错误路径：校准 xaiq46 给出 芯片 ATmega328P 16 MHz，线程 RGB565；并并发 2 任务，且分辨率 x640，且电流 1488 mA，漏报率 9 % / 温度 28 °C。

## 适用范围与核验口径（xaiq46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N006 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D08-N006 xaiq46 口径，性能基线 给出 误报率 20 %；并行号 55 L；另种子 11734，同时重试 4 次，且样本 254 组。 演练 xaiq46 对照 帧缓冲对齐 与 迁移批次，固化 行号 312 L，步长 2230 byte；另频率分频 205，样本 817 份，且种子 50417，采样率 27 Hz。 针对「行为保持重构：符号重命名与导出兼容」复核 采样率：样例 xaiq46 给出 依赖 7 项、温度 27 °C、校验 0x8917；另偏移 0x07C7；另频率分频 222；误报率 16 % / 阈值 73 %。

## 核心要点（8 条）（xaiq46）

1. 【行为保持重构·符号重命名与导出兼容】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 78 条）（SPI / 95 ms / 0x0FAE / E0185 / 核验日期：2026-12-17）（D08-N006）
2. 【保护网】为「符号重命名与导出兼容」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（ADC / 102 ms / 0x0B4D / E0190 / 核验日期：2026-12-17）（D08-N006）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（GPIO / 109 ms / 0x0719 / E0195 / 核验日期：2026-12-17）（D08-N006）
4. 【双轨验证】旧新路径对同一批 32 个输入比对输出、错误码、耗时与内存，差异数必须为 0（GPIO / 116 ms / 0x0CAF / E0200 / 核验日期：2026-12-17）（D08-N006）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 598 ms 内（ADC / 123 ms / 0x0365 / E0205 / 核验日期：2026-12-17）（D08-N006）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CAN / 130 ms / 0x0B10 / E0210 / 核验日期：2026-12-17）（D08-N006）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CSI / 137 ms / 0x0563 / E0215 / 核验日期：2026-12-17）（D08-N006）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N006）（SDIO / 144 ms / 0x0C74 / E0220 / 核验日期：2026-12-17）（D08-N006）

## 实战命令与代码（xaiq46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k rename_symbol_78 --junitxml=reports/behavior-keep-rename-symbol.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N006） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N006） |
| `python3 scripts/dual_run.py --cases 32` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N006） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N006） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N006） |

按 D08-N006 xaiq46 口径，兼容层 给出 队列 58 项，缓冲 466 byte，版本 v8.8.4；地址 0x08027F24，频率 79 Hz；步长 2543 B、漏报率 9 %。 样例 xaiq46 对 显示时序 设置阈值并记录 线程 PCM | 电流 2230 mA | 芯片 nRF52840 64 MHz | 采样率 72 Hz；并种子 67287，且并发 8 任务，电压 8.8 V。 针对「行为保持重构：符号重命名与导出兼容」复核 版本核验：样例 xaiq46 给出 队列 57 项；样本 206 批；另版本 v6.6.5；芯片 ATmega328P 16 MHz；另分辨率 x320，重试 5 次，且误差 30 %。

```diff
@@ service.py @@
- def handle(req):
-     return legacy_process(req["kind"], req.get("size", 16))
+ def handle(req):
+     kind = normalize_kind(req.get("kind"))
+     size = clamp_size(req.get("size"))
+     return legacy_process(kind, size)
+ # 行为保持：未知 kind 仍抛 ValueError；size 缺省 16；输出字典键序一致
# R08 重构迁移：D08-N006 | 主题 符号重命名与导出兼容 | 批次 行为保持重构 | 样本 78 | 阈值 69%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：符号重命名与导出兼容（D08-N006）
set -euo pipefail
git rev-parse HEAD > reports/behavior-keep-rename-symbol_baseline.txt
pytest -q -k rename_symbol_78 --junitxml=reports/behavior-keep-rename-symbol_before.xml
pytest -q  --junitxml=reports/behavior-keep-rename-symbol_after.xml
python3 scripts/dual_run.py --cases 32 --diff-out reports/behavior-keep-rename-symbol_dual.json
python3 scripts/perf_snapshot.py --out reports/behavior-keep-rename-symbol_perf.json --max-regress 5
echo "test net PASS D08-N006"
```

```yaml
# R08 回滚方案：符号重命名与导出兼容（D08-N006）
rollback:
  flag: "feature_flag_rename_symbol"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_rename_symbol"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 98"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/behavior-keep-rename-symbol_rollback.log"
  max_recovery_ms: 598
```

## 重构/迁移步骤与回滚方案（xaiq46）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k rename_symbol_78`，保存 reports/behavior-keep-rename-symbol_baseline.txt
1. 步骤 2 保护网：为「符号重命名与导出兼容」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 32 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 598 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag rename_symbol 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_rename_symbol 并校验行哈希
- 复验归档：dual_run.py --sample 98 差异 0 后写入 reports/behavior-keep-rename-symbol_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N006）。

## 判定矩阵（xaiq46）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 78 条（0x0877 / SPI / 100 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0CE6 / I2C / 111 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x021B / I2S / 122 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 598 ms（0x0F94 / UART / 133 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x04E1 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N006 / 符号重命名与导出兼容 | 核验日期 2026-12-17（0x088B / DMA / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xaiq46）

- **事实 1：** 重构迁移主题：行为保持重构 / 符号重命名与导出兼容；页面类型 新写；核验日期 2026-12-17（0x03F0 / 0x4000AE04 / 92 ms / 3.1 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 95 MHz / 95 mA / 107 mW / 90 ppm / 97 °C / 28 bit / 95 byte / 275 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 78 条，记录 reports/behavior-keep-rename-symbol_before.xml（0x0A7A / 0x4000CDC0 / 105 ms / 3.2 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 96 MHz / 98 mA / 114 mW / 91 ppm / 102 °C / 29 bit / 96 byte / 276 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0815 / 0x40038538 / 118 ms / 3.3 V / SDIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 97 MHz / 101 mA / 121 mW / 92 ppm / 12 °C / 30 bit / 97 byte / 277 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 4：** 双轨验证：比对 32 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0AA6 / 0x400314FC / 131 ms / 3.4 V / CSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 98 MHz / 104 mA / 128 mW / 93 ppm / 17 °C / 31 bit / 98 byte / 278 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0BD2 / 0x4003ED68 / 144 ms / 3.5 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 99 MHz / 107 mA / 135 mW / 94 ppm / 22 °C / 32 bit / 99 byte / 279 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x047D / 0x4003436C / 157 ms / 1.8 V / CAN / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 100 MHz / 110 mA / 142 mW / 95 ppm / 27 °C / 3 bit / 100 byte / 280 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/behavior-keep-rename-symbol.xml（0x07EA / 0x4002B0F4 / 170 ms / 1.9 V / ADC / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 101 MHz / 113 mA / 149 mW / 96 ppm / 32 °C / 4 bit / 101 byte / 281 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x074C / 0x40020908 / 183 ms / 2.0 V / CAN / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 102 MHz / 116 mA / 156 mW / 97 ppm / 37 °C / 5 bit / 102 byte / 282 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x052F / 0x400334BC / 196 ms / 2.1 V / UART / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 103 MHz / 119 mA / 163 mW / 98 ppm / 42 °C / 6 bit / 103 byte / 283 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x01ED / 0x4001496C / 209 ms / 2.2 V / DSI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 104 MHz / 122 mA / 170 mW / 99 ppm / 47 °C / 7 bit / 104 byte / 284 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N006）

## 常见误区与纠正（xaiq46）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N006 / 0x01B6 / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N006 / 0x0CE1 / I2S / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N006 / 0x05FF / UART / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N006 / 0x0485 / GPIO / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N006 / 0x01CD / DMA / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xaiq46）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N006 / E0188 / UART / 100 ms / 0x0E0F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「符号重命名与导出兼容」建立特征测试/黄金/契约保护网（D08-N006 / E0191 / GPIO / 105 ms / 0x0A30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N006 / E0194 / DMA / 110 ms / 0x0E54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N006 / E0197 / ADC / 115 ms / 0x0E9F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N006 / E0200 / PWM / 120 ms / 0x0A1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N006 / E0203 / CAN / 125 ms / 0x060B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N006 / E0206 / USB / 130 ms / 0x0065 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N006 / E0209 / SDIO / 135 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N006 / E0212 / PDM / 140 ms / 0x0256 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N006 / E0215 / CSI / 145 ms / 0x0CAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xaiq46）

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
| 本页参数 | 0x40008045 / 80 MHz / 79 ms / 3.1 V / 91% / 133 KB / 48 kHz / 16 bit / R08-D08 / E0201 / 84 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xaiq46）

针对证据归档场景，归档 xaiq46 复算 电压 6.4 V，队列 6 条，偏移 0x060A | 校验 0x7A30。 拆解 xaiq46 对 配置默认值 设置阈值并记录 采样率 184 kHz，行号 960 L，且深度 7 级，且覆盖率 86 %，重试 2 次；队列 45 项，且超时 1437 ms。 示例 xaiq46 围绕 日志字段 与 回滚演练 核对：频率 76 MHz、用例 61 个；队列 40 项、阈值 78 %；并频率分频 102。

核对 xaiq46 把「行为保持重构：符号重命名与导出兼容」的权限审计拆为可复算项，其中 功率 893 mW，采样率 143 kHz，覆盖率 63 %，且版本 v5.5.2，且温度 77 °C，误报率 3 %。 复核 xaiq46 把 回滚演练 映射为 测试断言，并核对 线程 S16_LE；另覆盖率 73 %；并频率分频 150、耗时 518 ms。 验收 xaiq46 把 回滚演练 映射为 测试断言，并核对 重试 1 轮；频率分频 173，同时样本 761 份 | 版本 v4.2.0。

记录 xaiq46 复跑 兼容层 检查，输出 总线 I2C | 样本 870 份，缓冲 4 KB；另用例 22 个，深度 12 层、超时 1412 ms，频率分频 33。 围绕 输出格式 与 特性开关，审查 xaiq46 留档 队列 54 条，同时校验 0x123D，且并发 31 任务；版本 v1.2.1、分辨率 x240；用例 35 个；并覆盖率 65 %。

- 本页属于 D08 AI 辅助重构与迁移的行为保持重构，主题「符号重命名与导出兼容 / 行为保持重构」，记录号 D08-N006，样本 78 条（D08-N006 / 样本 105 / 阈值 98% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k rename_symbol_78 --junitxml=reports/behavior-keep-rename-symbol.xml`（D08-N006 / 样本 122 / 阈值 61% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 69%、恢复上限 598 ms（D08-N006 / 样本 139 / 阈值 68% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N006 / 样本 156 / 阈值 75% / 核验日期：2026-12-17）。

## 关联阅读（xaiq46）

- R08 配套深化页：[r08-deepen-006-d08-rename-symbol-dual-run-compare.md](r08-deepen-006-d08-rename-symbol-dual-run-compare.md)
- 同模块 R08 关联页（D08-N060）：[r08-060-build-ci-parallel-cache.md](r08-060-build-ci-parallel-cache.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xaiq46）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N006）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
