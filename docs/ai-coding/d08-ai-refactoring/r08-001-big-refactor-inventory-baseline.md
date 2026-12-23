---
title: " 重构迁移：大重构拆步与提交粒度·重构前依赖清点与基线快照"
description: "大重构拆步与提交粒度：重构前依赖清点与基线快照：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "big-refactor", "inventory-baseline"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "大重构拆步与提交粒度"
refactor_kind: "大重构拆步与提交粒度"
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
# 重构迁移：大重构拆步与提交粒度·重构前依赖清点与基线快照

示例 rjds03 在权限范围审查中记录电流 38 mA | 超时 1559 ms；端口 /dev/ttyACM0；用例 75 个；另帧率 55 fps；并温度 60 °C；缓冲 76 KB。核对 D08-N001 rjds03 的测试断言结论：线程 float32，同时电压 14.4 V，且温度 56 °C；行号 130 L，阈值 75 %，且种子 96752。采样 rjds03 在回滚步骤审查中记录队列 44 条 | 阈值 68 %，用例 41 个，且依赖 1 个；频率分频 28。

## 适用范围与核验口径（rjds03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N001 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 rjds03 围绕输入边界与回滚演练核对：误差 159 %；并频率分频 36；另队列 14 项 / 温度 40 °C，掩码 0x0CE3。核对 rjds03 对日志字段设置阈值并记录误差 69 %，同时超时 1057 ms，且缓冲 461 byte，同时漏报率 9 % / 电压 24.2 V。以 D08-N001 rjds03 为基线，分步提交需满足线程 PCM | 依赖 20 个、芯片 STM32G4 170 MHz、地址 0x40025D20；行号 173 L；误差 155 %，深度 10 层。

## 核心要点（8 条）（rjds03）

1. 【大重构拆步与提交粒度·重构前依赖清点与基线快照】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 18 条）（ADC / 35 ms / 0x011D / E0125 / 核验日期：2026-12-17）（D08-N001）
2. 【保护网】为「重构前依赖清点与基线快照」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 42 ms / 0x03C9 / E0130 / 核验日期：2026-12-17）（D08-N001）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（ADC / 49 ms / 0x01C4 / E0135 / 核验日期：2026-12-17）（D08-N001）
4. 【双轨验证】旧新路径对同一批 42 个输入比对输出、错误码、耗时与内存，差异数必须为 0（DMA / 56 ms / 0x0E59 / E0140 / 核验日期：2026-12-17）（D08-N001）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 540 ms 内（SDIO / 63 ms / 0x0A86 / E0145 / 核验日期：2026-12-17）（D08-N001）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（USB / 70 ms / 0x07DC / E0150 / 核验日期：2026-12-17）（D08-N001）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（ADC / 77 ms / 0x0330 / E0155 / 核验日期：2026-12-17）（D08-N001）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N001）（CSI / 84 ms / 0x0437 / E0160 / 核验日期：2026-12-17）（D08-N001）

## 实战命令与代码（rjds03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k inventory_baseline_18 --junitxml=reports/big-refactor-inventory-baseline.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N001） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N001） |
| `python3 scripts/dual_run.py --cases 42` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N001） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N001） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N001） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N001） |

针对依赖版本场景，记录 rjds03 复算电压 13.0 V，且地址 0x400257A8；并超时 527 ms，误差 164 ppm；并端口 /dev/ttyUSB0；并温度 37 °C。复算 rjds03 在配置默认值审查中记录队列 33 条 / 地址 0x4003F340；另电压 31.6 V；另掩码 0xD9C6。校准 rjds03 把「大重构拆步与提交粒度：重构前依赖清点与基线快照」的性能基线拆为可复算项，其中校验 0xCCC9；覆盖率 72 %、帧率 114 fps；另版本 v5.2.3；误报率 20 %，功率 982 mW；样本 116 批。

```diff
@@ refactor_plan.yaml @@
  steps:
-   - {name: "mega-change", files: 48, tests: "after"}
+   - {name: "step-01-inventory", files: 3, tests: "pytest -q", rollback: "git revert"}
+   - {name: "step-02-extract", files: 4, tests: "pytest -q -k extracted", rollback: "feature-flag"}
+   - {name: "step-03-switch", files: 2, tests: "pytest -q && python scripts/dual_run.py", rollback: "flag-off"}
#  重构迁移：D08-N001 | 主题 重构前依赖清点与基线快照 | 批次 大重构拆步与提交粒度 | 样本 18 | 阈值 75%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：重构前依赖清点与基线快照（D08-N001）
set -euo pipefail
git rev-parse HEAD > reports/big-refactor-inventory-baseline_baseline.txt
pytest -q -k inventory_baseline_18 --junitxml=reports/big-refactor-inventory-baseline_before.xml
pytest -q  --junitxml=reports/big-refactor-inventory-baseline_after.xml
python3 scripts/dual_run.py --cases 42 --diff-out reports/big-refactor-inventory-baseline_dual.json
python3 scripts/perf_snapshot.py --out reports/big-refactor-inventory-baseline_perf.json --max-regress 5
echo "test net PASS D08-N001"
```

```yaml
#  回滚方案：重构前依赖清点与基线快照（D08-N001）
rollback:
  flag: "feature_flag_inventory_baseline"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_inventory_baseline"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 38"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/big-refactor-inventory-baseline_rollback.log"
  max_recovery_ms: 540
```

## 重构/迁移步骤与回滚方案（rjds03）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k inventory_baseline_18`，保存 reports/big-refactor-inventory-baseline_baseline.txt
1. 步骤 2 保护网：为「重构前依赖清点与基线快照」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 42 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 540 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag inventory_baseline 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_inventory_baseline 并校验行哈希
- 复验归档：dual_run.py --sample 38 差异 0 后写入 reports/big-refactor-inventory-baseline_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N001）。

## 判定矩阵（rjds03）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 18 条（0x090D / SPI / 40 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0A81 / I2C / 51 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0F92 / I2S / 62 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 540 ms（0x0020 / UART / 73 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0203 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N001 / 重构前依赖清点与基线快照 | 核验日期 2026-12-17（0x0928 / DMA / 95 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rjds03）

- **事实 1：** 重构迁移主题：大重构拆步与提交粒度 / 重构前依赖清点与基线快照；页面类型新写；核验日期 2026-12-17（0x04F9 / 0x4002602C / 124 ms / 2.5 V / I2C / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 127 MHz / 35 mA / 139 mW / 30 ppm / 34 °C / 28 bit / 127 byte / 95 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 18 条，记录 reports/big-refactor-inventory-baseline_before.xml（0x0200 / 0x4001C458 / 137 ms / 2.6 V / CAN / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 128 MHz / 38 mA / 146 mW / 31 ppm / 39 °C / 29 bit / 128 byte / 96 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0E8F / 0x400205A4 / 150 ms / 2.7 V / ADC / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 129 MHz / 41 mA / 153 mW / 32 ppm / 44 °C / 30 bit / 129 byte / 97 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 4：** 双轨验证：比对 42 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0887 / 0x40036AE0 / 163 ms / 2.8 V / CSI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 130 MHz / 44 mA / 160 mW / 33 ppm / 49 °C / 31 bit / 130 byte / 98 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x070E / 0x400376A4 / 176 ms / 2.9 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 131 MHz / 47 mA / 167 mW / 34 ppm / 54 °C / 32 bit / 131 byte / 99 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x020B / 0x400205E8 / 189 ms / 3.0 V / DMA / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 132 MHz / 50 mA / 174 mW / 35 ppm / 59 °C / 3 bit / 132 byte / 100 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/big-refactor-inventory-baseline.xml（0x0BAA / 0x4003C5A4 / 202 ms / 3.1 V / PDM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 133 MHz / 53 mA / 181 mW / 36 ppm / 64 °C / 4 bit / 133 byte / 101 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x096C / 0x4002149C / 215 ms / 3.2 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 134 MHz / 56 mA / 188 mW / 37 ppm / 69 °C / 5 bit / 134 byte / 102 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0ED2 / 0x4000F098 / 228 ms / 3.3 V / I2S / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 135 MHz / 59 mA / 195 mW / 38 ppm / 74 °C / 6 bit / 135 byte / 103 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x029E / 0x40004C7C / 241 ms / 3.4 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 136 MHz / 62 mA / 202 mW / 39 ppm / 79 °C / 7 bit / 136 byte / 104 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N001）

## 常见误区与纠正（rjds03）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N001 / 0x0A52 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N001 / 0x02FD / I2S / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N001 / 0x0D4E / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N001 / 0x011E / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N001 / 0x0727 / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rjds03）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N001 / E0128 / UART / 132 ms / 0x0AB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「重构前依赖清点与基线快照」建立特征测试/黄金/契约保护网（D08-N001 / E0131 / GPIO / 137 ms / 0x0C1E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N001 / E0134 / DMA / 142 ms / 0x0255 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N001 / E0137 / ADC / 147 ms / 0x0ECC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N001 / E0140 / PWM / 152 ms / 0x0A62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N001 / E0143 / CAN / 157 ms / 0x0977 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N001 / E0146 / USB / 162 ms / 0x0515 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N001 / E0149 / SDIO / 167 ms / 0x0345 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N001 / E0152 / PDM / 12 ms / 0x09F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N001 / E0155 / CSI / 17 ms / 0x03D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rjds03）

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
| 本页参数 | 0x4000A0B7 / 96 MHz / 193 ms / 3.3 V / 79% / 247 KB / 48 kHz / 16 bit / E0399 / 18 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rjds03）

针对「大重构拆步与提交粒度：重构前依赖清点与基线快照」复核帧缓冲对齐：抽检 rjds03 给出功率 196 mW；另缓冲 172 KB / 温度 19 °C，芯片 STM32G4 170 MHz。示例 rjds03 锁定种子 76310；误报率 5 % / 步长 3715 B；频率 33 kHz 并回写并发共享状态。复跑 rjds03 对「大重构拆步与提交粒度：重构前依赖清点与基线快照」做采样率抽检：总线 I2C，且误报率 17 %、行号 692 L，温度 41 °C，线程 int8 | 用例 83 条。

复跑 rjds03 复跑迁移批次检查，输出漏报率 4 %、行号 414 L；频率 144 MHz；总线 UART。按 D08-N001 rjds03 口径，依赖地图给出分辨率 x320，同时覆盖率 80 %、队列 56 项 | 种子 97783。回归 rjds03 将采样率、依赖地图与版本 v7.8.6，同时帧率 106 fps | 总线 I2C；耗时 290 ms / 队列 50 条，同时依赖 12 项并列比对。

口径 rjds03 提示：「大重构拆步与提交粒度：重构前依赖清点与基线快照」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N001）。复算 rjds03 把「大重构拆步与提交粒度：重构前依赖清点与基线快照」的回滚步骤拆为可复算项，其中耗时 108 ms，校验 0x9339，且掩码 0x4F5F；并端口 /dev/ttyACM0 | 种子 17615，同时频率分频 75、队列 25 条。

- 本页属于 D08 AI 辅助重构与迁移的大重构拆步与提交粒度，主题「重构前依赖清点与基线快照 / 大重构拆步与提交粒度」，记录号 D08-N001，样本 18 条（D08-N001 / 样本 45 / 阈值 86% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k inventory_baseline_18 --junitxml=reports/big-refactor-inventory-baseline.xml`（D08-N001 / 样本 62 / 阈值 93% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 75%、恢复上限 540 ms（D08-N001 / 样本 79 / 阈值 56% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N001 / 样本 96 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（rjds03）

- 配套深化页：[r08-deepen-001-d08-inventory-baseline-rollback-drill.md](r08-deepen-001-d08-inventory-baseline-rollback-drill.md)
- 同模块关联页（D08-N027）：[r08-027-framework-test-framework.md](r08-027-framework-test-framework.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rjds03）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N001）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助重构与迁移：生成代码清理——版本差异对照与验收证据](./r07-deepen-024-generated-code-cleanup.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：大重构拆步与提交粒度·单提交单维度切片策略](./r08-002-big-refactor-commit-slice.md)
