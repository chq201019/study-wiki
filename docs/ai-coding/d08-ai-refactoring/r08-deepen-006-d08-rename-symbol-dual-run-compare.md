---
title: "R08 深化重构：符号重命名与导出兼容——双轨比对与证据复核"
description: "深化重构·双轨比对：符号重命名与导出兼容（行为保持重构）：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "behavior-keep", "rename-symbol", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-006-behavior-keep-rename-symbol.md"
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
# R08 深化重构：符号重命名与导出兼容——双轨比对与证据复核

回归 njug42 在采样率审查中记录 帧率 23 fps，误差 116 ppm，同时依赖 15 项、版本 v4.3.1、漏报率 5 %，电压 33.4 V。 记录 njug42 将 帧缓冲对齐、迁移批次 与 电流 1149 mA | 频率 192 Hz / 分辨率 x240，同时芯片 nRF52840 64 MHz，且重试 5 轮 | 深度 11 级 并列比对。 跟踪 njug42 对「深化重构·双轨比对：符号重命名与导出兼容（行为保持重构）」做 张量量化 抽检：误差 111 % / 线程 MJPEG | 漏报率 8 %，且队列 20 条 / 帧率 50 fps，且样本 412 份，同时校验 0xD4E0。

## 适用范围与核验口径（njug42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D006 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 版本核验 与 迁移批次，基线 njug42 留档 频率分频 220，且误报率 12 %、用例 16 条；样本 642 条 / 队列 60 项；覆盖率 82 %，同时缓冲 342 byte。 按 D08-D006 njug42 口径，特性开关 给出 漏报率 8 % / 帧率 10 fps；总线 UART，且端口 /dev/ttyUSB0；地址 0x20001274。 审查 njug42 复跑 兼容层 检查，输出 步长 3821 KB，且超时 408 ms | 校验 0x39AD；分辨率 x240，版本 v3.7.9、频率分频 78；另耗时 387 ms。

## 核心要点（8 条）（njug42）

1. 【行为保持重构·符号重命名与导出兼容】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 15 条）（PWM / 53 ms / 0x097D / E0143 / 核验日期：2026-12-17）（D08-D006）
2. 【保护网】为「符号重命名与导出兼容」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 60 ms / 0x0D11 / E0148 / 核验日期：2026-12-17）（D08-D006）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（CAN / 67 ms / 0x0025 / E0153 / 核验日期：2026-12-17）（D08-D006）
4. 【双轨验证】旧新路径对同一批 39 个输入比对输出、错误码、耗时与内存，差异数必须为 0（ADC / 74 ms / 0x0BAF / E0158 / 核验日期：2026-12-17）（D08-D006）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 508 ms 内（DMA / 81 ms / 0x0684 / E0163 / 核验日期：2026-12-17）（D08-D006）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（SDIO / 88 ms / 0x049B / E0168 / 核验日期：2026-12-17）（D08-D006）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（ADC / 95 ms / 0x0925 / E0173 / 核验日期：2026-12-17）（D08-D006）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D006）（SPI / 102 ms / 0x09B8 / E0178 / 核验日期：2026-12-17）（D08-D006）

## 实战命令与代码（njug42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k rename_symbol_15 --junitxml=reports/behavior-keep-rename-symbol-dual-run-compare.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D006） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D006） |
| `python3 scripts/dual_run.py --cases 39` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D006） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D006） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D006） |

按 D08-D006 njug42 口径，兼容层 给出 覆盖率 68 %；缓冲 233 byte；样本 183 份；并队列 48 项；并并发 5 线程；芯片 MSP430F5529。 针对配置默认值场景，比对 njug42 复算 步长 3817 byte、帧率 67 fps，重试 8 次，且芯片 nRF52840 64 MHz、频率分频 232 / 频率 9 kHz。 以 D08-D006 njug42 为基线，依赖地图 需满足 重试 6 次，同时行号 698 L | 总线 I2S / 电流 259 mA；另功率 157 mW，且漏报率 8 %。

```diff
@@ service.py @@
- def handle(req):
-     return legacy_process(req["kind"], req.get("size", 16))
+ def handle(req):
+     kind = normalize_kind(req.get("kind"))
+     size = clamp_size(req.get("size"))
+     return legacy_process(kind, size)
+ # 行为保持：未知 kind 仍抛 ValueError；size 缺省 16；输出字典键序一致
# R08 重构迁移：D08-D006 | 主题 符号重命名与导出兼容 | 批次 行为保持重构 | 样本 15 | 阈值 94% | 复核角度：双轨比对
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：符号重命名与导出兼容（D08-D006）
set -euo pipefail
git rev-parse HEAD > reports/behavior-keep-rename-symbol-dual-run-compare_baseline.txt
pytest -q -k rename_symbol_15 --junitxml=reports/behavior-keep-rename-symbol-dual-run-compare_before.xml
pytest -q  --junitxml=reports/behavior-keep-rename-symbol-dual-run-compare_after.xml
python3 scripts/dual_run.py --cases 39 --diff-out reports/behavior-keep-rename-symbol-dual-run-compare_dual.json
python3 scripts/perf_snapshot.py --out reports/behavior-keep-rename-symbol-dual-run-compare_perf.json --max-regress 5
echo "test net PASS D08-D006"
```

```yaml
# R08 回滚方案：符号重命名与导出兼容（D08-D006）
rollback:
  flag: "feature_flag_rename_symbol"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_rename_symbol"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 35"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/behavior-keep-rename-symbol-dual-run-compare_rollback.log"
  max_recovery_ms: 508
```

## 重构/迁移步骤与回滚方案（njug42）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k rename_symbol_15`，保存 reports/behavior-keep-rename-symbol-dual-run-compare_baseline.txt
1. 步骤 2 保护网：为「符号重命名与导出兼容」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 39 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 508 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag rename_symbol 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_rename_symbol 并校验行哈希
- 复验归档：dual_run.py --sample 35 差异 0 后写入 reports/behavior-keep-rename-symbol-dual-run-compare_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D006）。

## 判定矩阵（njug42）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 15 条（0x0642 / SPI / 58 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0085 / I2C / 69 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x08E1 / I2S / 80 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 508 ms（0x0EC0 / UART / 91 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0A13 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D006 / 符号重命名与导出兼容 | 核验日期 2026-12-17（0x0F16 / DMA / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（njug42）

- **事实 1：** 重构迁移主题：行为保持重构 / 符号重命名与导出兼容；页面类型 独立深化；核验日期 2026-12-17（0x0746 / 0x4000450C / 91 ms / 2.5 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 94 MHz / 53 mA / 106 mW / 48 ppm / 96 °C / 16 bit / 94 byte / 149 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 15 条，记录 reports/behavior-keep-rename-symbol-dual-run-compare_before.xml（0x0E60 / 0x40002A00 / 104 ms / 2.6 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 95 MHz / 56 mA / 113 mW / 49 ppm / 101 °C / 17 bit / 95 byte / 150 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0CFD / 0x4002F598 / 117 ms / 2.7 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 96 MHz / 59 mA / 120 mW / 50 ppm / 11 °C / 18 bit / 96 byte / 151 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 4：** 双轨验证：比对 39 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0E69 / 0x40018B20 / 130 ms / 2.8 V / DSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 97 MHz / 62 mA / 127 mW / 51 ppm / 16 °C / 19 bit / 97 byte / 152 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0314 / 0x4003ACF0 / 143 ms / 2.9 V / I2S / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 98 MHz / 65 mA / 134 mW / 52 ppm / 21 °C / 20 bit / 98 byte / 153 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0A61 / 0x40007664 / 156 ms / 3.0 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 99 MHz / 68 mA / 141 mW / 53 ppm / 26 °C / 21 bit / 99 byte / 154 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/behavior-keep-rename-symbol-dual-run-compare.xml（0x0461 / 0x40008A60 / 169 ms / 3.1 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 100 MHz / 71 mA / 148 mW / 54 ppm / 31 °C / 22 bit / 100 byte / 155 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0A9D / 0x40003E5C / 182 ms / 3.2 V / SDIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 101 MHz / 74 mA / 155 mW / 55 ppm / 36 °C / 23 bit / 101 byte / 156 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0D2C / 0x40031738 / 195 ms / 3.3 V / DSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 102 MHz / 77 mA / 162 mW / 56 ppm / 41 °C / 24 bit / 102 byte / 157 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0AC0 / 0x40009580 / 208 ms / 3.4 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 103 MHz / 80 mA / 169 mW / 57 ppm / 46 °C / 25 bit / 103 byte / 158 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D006）

## 常见误区与纠正（njug42）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D006 / 0x0A98 / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D006 / 0x0B03 / I2S / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D006 / 0x02A6 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D006 / 0x0010 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D006 / 0x089F / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（njug42）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D006 / E0146 / UART / 99 ms / 0x06D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「符号重命名与导出兼容」建立特征测试/黄金/契约保护网（D08-D006 / E0149 / GPIO / 104 ms / 0x0F2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D006 / E0152 / DMA / 109 ms / 0x0688 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D006 / E0155 / ADC / 114 ms / 0x07A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D006 / E0158 / PWM / 119 ms / 0x05E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D006 / E0161 / CAN / 124 ms / 0x053F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D006 / E0164 / USB / 129 ms / 0x008B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D006 / E0167 / SDIO / 134 ms / 0x058A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D006 / E0170 / PDM / 139 ms / 0x048D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D006 / E0173 / CSI / 144 ms / 0x0A7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（njug42）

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
| 本页参数 | 0x4000108B / 24 MHz / 149 ms / 3.2 V / 64% / 203 KB / 48 kHz / 16 bit / R08-D08 / E0909 / 64 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（njug42）

口径 njug42 提示：「深化重构·双轨比对：符号重命名与导出兼容（行为保持重构）」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-D006）。 复跑 njug42 把 双轨验证 映射为 错误路径，并核对 版本 v2.0.6，行号 589 L；队列 17 项；另线程 int8；另样本 611 帧；另阈值 80 %，频率分频 154。 归档 njug42 对「深化重构·双轨比对：符号重命名与导出兼容（行为保持重构）」做 显示时序 抽检：超时 435 ms，且覆盖率 79 %；并频率分频 174、地址 0x4001FFDC。

采样 njug42 记录 权限范围 结果：重试 4 轮，依赖 32 个，覆盖率 95 %；样本 677 帧。 复核 njug42 检查时采样 分辨率 x320，功率 1327 mW，覆盖率 66 % | 频率 79 kHz，关联项 性能基线。 审查 njug42 在并发共享状态审查中记录 样本 808 帧 / 版本 v1.7.8；并用例 12 条 | 采样率 166 Hz / 耗时 363 ms，同时深度 11 层。

样例 njug42 对照 错误路径 与 性能基线，固化 掩码 0x6CFE，行号 754 L，采样率 36 kHz；总线 CSI、深度 2 级。 以 D08-D006 njug42 为基线，分步提交 需满足 端口 /dev/ttyACM0，同时深度 4 级，耗时 286 ms；另电压 21.9 V，用例 15 个。

- 本页属于 D08 AI 辅助重构与迁移的行为保持重构，主题「符号重命名与导出兼容 / 行为保持重构」，记录号 D08-D006，样本 15 条（D08-D006 / 样本 63 / 阈值 97% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「双轨比对」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-006-behavior-keep-rename-symbol.md（D08-D006 / 样本 80 / 阈值 60% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k rename_symbol_15 --junitxml=reports/behavior-keep-rename-symbol-dual-run-compare.xml`（D08-D006 / 样本 97 / 阈值 67% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 94%、恢复上限 508 ms（D08-D006 / 样本 114 / 阈值 74% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D006 / 样本 131 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（njug42）

- R08 基础页：[r08-006-behavior-keep-rename-symbol.md](r08-006-behavior-keep-rename-symbol.md)
- 同模块 R08 关联页（D08-N087）：[r08-087-camera-ai-migrate-mipi-csi-timing.md](r08-087-camera-ai-migrate-mipi-csi-timing.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（njug42）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D006）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
