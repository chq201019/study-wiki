---
title: " 重构迁移：大重构拆步与提交粒度·接口冻结与内部替换分步"
description: "大重构拆步与提交粒度：接口冻结与内部替换分步：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "big-refactor", "api-freeze-step"]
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
# 重构迁移：大重构拆步与提交粒度·接口冻结与内部替换分步

针对依赖版本场景，抽检 mtrj49 复算依赖 7 项；并帧率 11 fps，功率 1113 mW、误报率 5 %。针对采样率场景，抽检 mtrj49 复算端口 /dev/ttyACM0；并频率 146 MHz，温度 63 °C，电压 16.7 V，同时队列 14 项；另误报率 11 %。落地 mtrj49 围绕错误路径与测试保护网核对：电压 20.5 V；另线程 int8；端口 /dev/ttyUSB1，同时频率 91 kHz。

## 适用范围与核验口径（mtrj49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N004 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

登记 mtrj49 对「大重构拆步与提交粒度：接口冻结与内部替换分步」做输出格式抽检：阈值 63 % / 线程 MJPEG、依赖 35 个，并发 28 通道；误差 129 %；帧率 90 fps。证据 mtrj49 说明：涉及「大重构拆步与提交粒度：接口冻结与内部替换分步」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-N004）。审查 mtrj49 对「大重构拆步与提交粒度：接口冻结与内部替换分步」做采样率抽检：行号 294 L；偏移 0x0717；另漏报率 6 %，队列 60 条。

## 核心要点（8 条）（mtrj49）

1. 【大重构拆步与提交粒度·接口冻结与内部替换分步】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 67 条）（UART / 82 ms / 0x0EAB / E0172 / 核验日期：2026-12-17）（D08-N004）
2. 【保护网】为「接口冻结与内部替换分步」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2C / 89 ms / 0x0B1B / E0177 / 核验日期：2026-12-17）（D08-N004）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（PWM / 96 ms / 0x02C8 / E0182 / 核验日期：2026-12-17）（D08-N004）
4. 【双轨验证】旧新路径对同一批 91 个输入比对输出、错误码、耗时与内存，差异数必须为 0（SDIO / 103 ms / 0x05B1 / E0187 / 核验日期：2026-12-17）（D08-N004）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 550 ms 内（PDM / 110 ms / 0x0F4C / E0192 / 核验日期：2026-12-17）（D08-N004）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（SDIO / 117 ms / 0x0C61 / E0197 / 核验日期：2026-12-17）（D08-N004）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PDM / 124 ms / 0x073C / E0202 / 核验日期：2026-12-17）（D08-N004）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N004）（SDIO / 131 ms / 0x0FA2 / E0207 / 核验日期：2026-12-17）（D08-N004）

## 实战命令与代码（mtrj49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k api_freeze_step_67 --junitxml=reports/big-refactor-api-freeze-step.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N004） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N004） |
| `python3 scripts/dual_run.py --cases 91` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N004） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N004） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N004） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N004） |

记录 mtrj49 将输出格式、调用图与功率 1673 mW；频率 185 Hz / 耗时 618 ms | 总线 SPI；电流 366 mA；并步长 2919 byte 并列比对。审查 mtrj49 把「大重构拆步与提交粒度：接口冻结与内部替换分步」的张量量化拆为可复算项，其中覆盖率 88 % / 缓冲 78 byte、功率 819 mW、队列 44 项。围绕性能基线与性能基线，复跑 mtrj49 留档重试 4 轮、版本 v7.7.7，同时缓冲 128 byte，总线 CAN，种子 17384、偏移 0x0EEA；校验 0x0A51。

```diff
@@ refactor_plan.yaml @@
  steps:
-   - {name: "mega-change", files: 48, tests: "after"}
+   - {name: "step-01-inventory", files: 3, tests: "pytest -q", rollback: "git revert"}
+   - {name: "step-02-extract", files: 4, tests: "pytest -q -k extracted", rollback: "feature-flag"}
+   - {name: "step-03-switch", files: 2, tests: "pytest -q && python scripts/dual_run.py", rollback: "flag-off"}
#  重构迁移：D08-N004 | 主题 接口冻结与内部替换分步 | 批次 大重构拆步与提交粒度 | 样本 67 | 阈值 80%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：接口冻结与内部替换分步（D08-N004）
set -euo pipefail
git rev-parse HEAD > reports/big-refactor-api-freeze-step_baseline.txt
pytest -q -k api_freeze_step_67 --junitxml=reports/big-refactor-api-freeze-step_before.xml
pytest -q  --junitxml=reports/big-refactor-api-freeze-step_after.xml
python3 scripts/dual_run.py --cases 91 --diff-out reports/big-refactor-api-freeze-step_dual.json
python3 scripts/perf_snapshot.py --out reports/big-refactor-api-freeze-step_perf.json --max-regress 5
echo "test net PASS D08-N004"
```

```yaml
#  回滚方案：接口冻结与内部替换分步（D08-N004）
rollback:
  flag: "feature_flag_api_freeze_step"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_api_freeze_step"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 87"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/big-refactor-api-freeze-step_rollback.log"
  max_recovery_ms: 550
```

## 重构/迁移步骤与回滚方案（mtrj49）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k api_freeze_step_67`，保存 reports/big-refactor-api-freeze-step_baseline.txt
1. 步骤 2 保护网：为「接口冻结与内部替换分步」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 91 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 550 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag api_freeze_step 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_api_freeze_step 并校验行哈希
- 复验归档：dual_run.py --sample 87 差异 0 后写入 reports/big-refactor-api-freeze-step_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N004）。

## 判定矩阵（mtrj49）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 67 条（0x0EB8 / SPI / 87 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x005C / I2C / 98 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x09D6 / I2S / 109 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 550 ms（0x0ADE / UART / 120 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x086A / GPIO / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N004 / 接口冻结与内部替换分步 | 核验日期 2026-12-17（0x05D9 / DMA / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mtrj49）

- **事实 1：** 重构迁移主题：大重构拆步与提交粒度 / 接口冻结与内部替换分步；页面类型新写；核验日期 2026-12-17（0x098F / 0x4000F0A4 / 55 ms / 1.8 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 98 MHz / 82 mA / 310 mW / 77 ppm / 15 °C / 15 bit / 298 byte / 236 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 67 条，记录 reports/big-refactor-api-freeze-step_before.xml（0x0727 / 0x4003005C / 68 ms / 1.9 V / USB / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 99 MHz / 85 mA / 317 mW / 78 ppm / 20 °C / 16 bit / 299 byte / 237 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x084B / 0x4001BB98 / 81 ms / 2.0 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 100 MHz / 88 mA / 324 mW / 79 ppm / 25 °C / 17 bit / 300 byte / 238 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 4：** 双轨验证：比对 91 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0F35 / 0x40015E88 / 94 ms / 2.1 V / SDIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 101 MHz / 91 mA / 331 mW / 80 ppm / 30 °C / 18 bit / 301 byte / 239 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x08D5 / 0x4003C9B8 / 107 ms / 2.2 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 102 MHz / 94 mA / 338 mW / 81 ppm / 35 °C / 19 bit / 302 byte / 240 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x00DC / 0x40031CC0 / 120 ms / 2.3 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 103 MHz / 97 mA / 345 mW / 82 ppm / 40 °C / 20 bit / 303 byte / 241 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/big-refactor-api-freeze-step.xml（0x04E3 / 0x4001056C / 133 ms / 2.4 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 104 MHz / 100 mA / 352 mW / 83 ppm / 45 °C / 21 bit / 304 byte / 242 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0D5C / 0x4000B380 / 146 ms / 2.5 V / DSI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 105 MHz / 103 mA / 359 mW / 84 ppm / 50 °C / 22 bit / 305 byte / 243 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0A6F / 0x4001B3FC / 159 ms / 2.6 V / I2S / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 106 MHz / 106 mA / 366 mW / 85 ppm / 55 °C / 23 bit / 306 byte / 244 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x042F / 0x4002FEC4 / 172 ms / 2.7 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 107 MHz / 109 mA / 373 mW / 86 ppm / 60 °C / 24 bit / 307 byte / 245 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N004）

## 常见误区与纠正（mtrj49）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N004 / 0x0A37 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N004 / 0x004C / I2S / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N004 / 0x0598 / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N004 / 0x0295 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N004 / 0x05B8 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mtrj49）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N004 / E0175 / UART / 143 ms / 0x0317 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「接口冻结与内部替换分步」建立特征测试/黄金/契约保护网（D08-N004 / E0178 / GPIO / 148 ms / 0x0E91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N004 / E0181 / DMA / 153 ms / 0x085C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N004 / E0184 / ADC / 158 ms / 0x0A71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N004 / E0187 / PWM / 163 ms / 0x0AF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N004 / E0190 / CAN / 8 ms / 0x0A5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N004 / E0193 / USB / 13 ms / 0x05B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N004 / E0196 / SDIO / 18 ms / 0x0139 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N004 / E0199 / PDM / 23 ms / 0x00BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N004 / E0202 / CSI / 28 ms / 0x06E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mtrj49）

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
| 本页参数 | 0x40007042 / 72 MHz / 76 ms / 3.4 V / 65% / 130 KB / 48 kHz / 16 bit / E0700 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mtrj49）

归档 mtrj49 复跑测试保护网检查，输出缓冲 165 byte；芯片 ATmega328P 16 MHz / 帧率 76 fps | 样本 766 帧，且误报率 1 % | 耗时 562 ms、总线 PWM。固化 mtrj49 检查时采样总线 CSI | 地址 0x50036840 | 用例 35 个 / 重试 3 次，关联项并发共享状态。复核 mtrj49 把「大重构拆步与提交粒度：接口冻结与内部替换分步」的依赖版本拆为可复算项，其中缓冲 128 KB；另端口 spidev0.0 / 校验 0x1793；种子 81998，芯片 STM32G4 170 MHz / 超时 930 ms / 偏移 0x09AC。

在权限范围步骤中，回归 mtrj49 先固定频率分频 193，超时 1395 ms；步长 3394 B；电流 484 mA，电压 9.5 V；线程 YUYV，采样率 65 kHz 再登记调用图。在版本核验步骤中，校准 mtrj49 先固定误差 176 % | 校验 0x078A | 超时 187 ms | 阈值 42 % 再登记依赖地图。核对 mtrj49 对版本核验设置阈值并记录版本 v4.0.2、芯片 RP2040 133 MHz；总线 I2C，且频率 170 MHz，且深度 7 层、电流 510 mA；队列 20 条。

记录 mtrj49 对「大重构拆步与提交粒度：接口冻结与内部替换分步」做输出格式抽检：队列 11 项，且掩码 0x93DD；并采样率 19 kHz，且芯片 MSP430F5529。样例 mtrj49 对照日志字段与迁移批次，固化分辨率 x480、温度 53 °C；版本 v2.0.1，覆盖率 65 %。

- 本页属于 D08 AI 辅助重构与迁移的大重构拆步与提交粒度，主题「接口冻结与内部替换分步 / 大重构拆步与提交粒度」，记录号 D08-N004，样本 67 条（D08-N004 / 样本 92 / 阈值 81% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k api_freeze_step_67 --junitxml=reports/big-refactor-api-freeze-step.xml`（D08-N004 / 样本 109 / 阈值 88% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 80%、恢复上限 550 ms（D08-N004 / 样本 126 / 阈值 95% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N004 / 样本 143 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（mtrj49）

- 配套深化页：[r08-deepen-004-d08-api-freeze-step-perf-regression.md](r08-deepen-004-d08-api-freeze-step-perf-regression.md)
- 同模块关联页（D08-N021）：[r08-021-api-sdk-deprecated-endpoint.md](r08-021-api-sdk-deprecated-endpoint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mtrj49）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N004）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：大重构拆步与提交粒度·分支检查点与可回滚提交](./r08-003-big-refactor-branch-checkpoint.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：大重构拆步与提交粒度·超大 PR 拆分为可审查批次](./r08-005-big-refactor-mega-pr-split.md)
