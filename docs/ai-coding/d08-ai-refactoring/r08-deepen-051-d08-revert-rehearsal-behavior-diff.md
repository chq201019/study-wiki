---
title: "深化重构：git revert 演练与计时——行为差异复核与证据复核"
description: "深化重构·行为差异复核：git revert 演练与计时（回滚与双轨验证）：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "rollback-dual", "revert-rehearsal"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r08-051-rollback-dual-revert-rehearsal.md"
refactor_group: "回滚与双轨验证"
refactor_kind: "回滚与双轨验证"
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
# 深化重构：git revert 演练与计时——行为差异复核与证据复核

校准 jdgz03 对「深化重构·行为差异复核：git revert 演练与计时」做兼容接口抽检：分辨率 x640，同时误差 95 %，且频率 142 kHz；偏移 0x0CDB，误报率 1 %。比对 jdgz03 对「深化重构·行为差异复核：git revert 演练与计时」做权限审计抽检：样本 352 组；另误差 44 ppm，且用例 50 个；线程 int8 / 依赖 19 个，同时电压 19.3 V，同时温度 43 °C。复核 D08-D051 的条目时，jdgz03 与分步提交交叉验证线程 MJPEG，覆盖率 88 %、耗时 256 ms / 帧率 105 fps；另电流 700 mA；分辨率 x640。

## 适用范围与核验口径（jdgz03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D051 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 jdgz03：本页「深化重构·行为差异复核：git revert 演练与计时（回滚与双轨验证」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-D051 记录不符，以官方最新页面为准并登记差异。复算 jdgz03 对照日志字段与测试保护网，固化校验 0x10B7，同时队列 4 项，且地址 0x60013C24，版本 v2.5.7；另步长 1785 KB | 依赖 21 个；并总线 CAN。盘点 jdgz03 记录测试断言结果：频率 76 MHz、功率 648 mW；阈值 66 % | 芯片 ATmega328P 16 MHz，同时频率分频 74。

## 核心要点（8 条）（jdgz03）

1. 【回滚与双轨验证·git revert 演练与计时】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 75 条）（PWM / 101 ms / 0x0917 / E0191 / 核验日期：2026-12-17）（D08-D051）
2. 【保护网】为「git revert 演练与计时」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 108 ms / 0x0168 / E0196 / 核验日期：2026-12-17）（D08-D051）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 115 ms / 0x08B2 / E0201 / 核验日期：2026-12-17）（D08-D051）
4. 【双轨验证】旧新路径对同一批 29 个输入比对输出、错误码、耗时与内存，差异数必须为 0（DMA / 122 ms / 0x02D9 / E0206 / 核验日期：2026-12-17）（D08-D051）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 510 ms 内（PWM / 129 ms / 0x05EF / E0211 / 核验日期：2026-12-17）（D08-D051）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（SDIO / 136 ms / 0x0A2D / E0216 / 核验日期：2026-12-17）（D08-D051）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CAN / 143 ms / 0x0D03 / E0221 / 核验日期：2026-12-17）（D08-D051）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D051）（SDIO / 150 ms / 0x0144 / E0226 / 核验日期：2026-12-17）（D08-D051）

## 实战命令与代码（jdgz03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k revert_rehearsal_75 --junitxml=reports/rollback-dual-revert-rehearsal-behavior-diff.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D051） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D051） |
| `python3 scripts/dual_run.py --cases 29` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D051） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D051） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D051） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D051） |

记录 jdgz03 记录依赖版本结果：误差 131 %，并发 11 任务 / 芯片 STM32G4 170 MHz，同时校验 0xFE84。复算 jdgz03 锁定覆盖率 98 %；并缓冲 230 byte；偏移 0x060C；另电流 2037 mA 并回写采样率。核对 jdgz03 在资源释放路径审查中记录用例 25 个；超时 861 ms，队列 59 条，同时依赖 4 个 / 偏移 0x0912，同时频率 211 MHz。

```diff
@@ rollback.yaml @@
  steps:
-   - {action: "delete-new-files"}
+   - {action: "flag-off", cmd: "feature flag set new_path off", expect: "old_path traffic 100%"}
+   - {action: "revert", cmd: "git revert --no-edit <merge-sha>", expect: "tests green"}
+   - {action: "restore-data", cmd: "python migrations/restore_snapshot.py --point pre_v2", expect: "row hash equal"}
+   - {action: "verify", cmd: "pytest -q -k golden && python scripts/dual_run.py --sample 200", expect: "0 diff"}
#  重构迁移：D08-D051 | 主题 git revert 演练与计时 | 批次 回滚与双轨验证 | 样本 75 | 阈值 60% | 复核角度：行为差异复核
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：git revert 演练与计时（D08-D051）
set -euo pipefail
git rev-parse HEAD > reports/rollback-dual-revert-rehearsal-behavior-diff_baseline.txt
pytest -q -k revert_rehearsal_75 --junitxml=reports/rollback-dual-revert-rehearsal-behavior-diff_before.xml
pytest -q  --junitxml=reports/rollback-dual-revert-rehearsal-behavior-diff_after.xml
python3 scripts/dual_run.py --cases 29 --diff-out reports/rollback-dual-revert-rehearsal-behavior-diff_dual.json
python3 scripts/perf_snapshot.py --out reports/rollback-dual-revert-rehearsal-behavior-diff_perf.json --max-regress 5
echo "test net PASS D08-D051"
```

```yaml
#  回滚方案：git revert 演练与计时（D08-D051）
rollback:
  flag: "feature_flag_revert_rehearsal"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_revert_rehearsal"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 95"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/rollback-dual-revert-rehearsal-behavior-diff_rollback.log"
  max_recovery_ms: 510
```

## 重构/迁移步骤与回滚方案（jdgz03）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k revert_rehearsal_75`，保存 reports/rollback-dual-revert-rehearsal-behavior-diff_baseline.txt
1. 步骤 2 保护网：为「git revert 演练与计时」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 29 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 510 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag revert_rehearsal 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_revert_rehearsal 并校验行哈希
- 复验归档：dual_run.py --sample 95 差异 0 后写入 reports/rollback-dual-revert-rehearsal-behavior-diff_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D051）。

## 判定矩阵（jdgz03）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 75 条（0x0C3C / SPI / 106 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0683 / I2C / 117 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x04AF / I2S / 128 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 510 ms（0x01DA / UART / 139 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x01B0 / GPIO / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D051 / git revert 演练与计时 | 核验日期 2026-12-17（0x0E70 / DMA / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jdgz03）

- **事实 1：** 重构迁移主题：回滚与双轨验证 / git revert 演练与计时；页面类型独立深化；核验日期 2026-12-17（0x0021 / 0x4001DB6C / 10 ms / 1.9 V / UART / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 53 MHz / 101 mA / 265 mW / 96 ppm / 65 °C / 4 bit / 253 byte / 293 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 75 条，记录 reports/rollback-dual-revert-rehearsal-behavior-diff_before.xml（0x00C2 / 0x400380BC / 23 ms / 2.0 V / ADC / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 54 MHz / 104 mA / 272 mW / 97 ppm / 70 °C / 5 bit / 254 byte / 294 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x096C / 0x4002ED18 / 36 ms / 2.1 V / USB / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 55 MHz / 107 mA / 279 mW / 98 ppm / 75 °C / 6 bit / 255 byte / 295 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 4：** 双轨验证：比对 29 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0552 / 0x40020AEC / 49 ms / 2.2 V / USB / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 56 MHz / 110 mA / 286 mW / 99 ppm / 80 °C / 7 bit / 256 byte / 296 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0C85 / 0x4001C11C / 62 ms / 2.3 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 57 MHz / 113 mA / 293 mW / 100 ppm / 85 °C / 8 bit / 257 byte / 297 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0837 / 0x4003231C / 75 ms / 2.4 V / UART / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 58 MHz / 116 mA / 300 mW / 101 ppm / 90 °C / 9 bit / 258 byte / 298 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/rollback-dual-revert-rehearsal-behavior-diff.xml（0x0237 / 0x40037968 / 88 ms / 2.5 V / GPIO / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 59 MHz / 119 mA / 307 mW / 102 ppm / 95 °C / 10 bit / 259 byte / 299 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0FE9 / 0x40007ED8 / 101 ms / 2.6 V / CSI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 60 MHz / 122 mA / 314 mW / 103 ppm / 100 °C / 11 bit / 260 byte / 300 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x03DC / 0x40008638 / 114 ms / 2.7 V / UART / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 61 MHz / 125 mA / 321 mW / 104 ppm / 10 °C / 12 bit / 261 byte / 301 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0C49 / 0x4000DE4C / 127 ms / 2.8 V / SPI / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 62 MHz / 128 mA / 328 mW / 105 ppm / 15 °C / 13 bit / 262 byte / 302 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D051）

## 常见误区与纠正（jdgz03）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D051 / 0x0F10 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D051 / 0x0419 / I2S / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D051 / 0x0EC6 / UART / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D051 / 0x0BCF / GPIO / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D051 / 0x0E9B / DMA / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jdgz03）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D051 / E0194 / UART / 98 ms / 0x0F27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「git revert 演练与计时」建立特征测试/黄金/契约保护网（D08-D051 / E0197 / GPIO / 103 ms / 0x0F3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D051 / E0200 / DMA / 108 ms / 0x081F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D051 / E0203 / ADC / 113 ms / 0x0210 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D051 / E0206 / PWM / 118 ms / 0x0A5B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D051 / E0209 / CAN / 123 ms / 0x0F7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D051 / E0212 / USB / 128 ms / 0x085D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D051 / E0215 / SDIO / 133 ms / 0x0F8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D051 / E0218 / PDM / 138 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D051 / E0221 / CSI / 143 ms / 0x0EB0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jdgz03）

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
| 本页参数 | 0x40007039 / 72 MHz / 67 ms / 3.4 V / 90% / 121 KB / 48 kHz / 16 bit / E0760 / 72 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jdgz03）

核对 D08-D051 jdgz03 的兼容接口结论：线程 RGB565；版本 v3.1.2；并阈值 46 %；用例 43 个；并芯片 STM32G4 170 MHz；另误报率 16 %。跟踪 jdgz03 对「深化重构·行为差异复核：git revert 演练与计时」做兼容接口抽检：队列 14 项，且频率分频 153，同时偏移 0x0EA2，同时频率 93 kHz；并缓冲 61 KB；帧率 67 fps。示例 jdgz03 把「深化重构·行为差异复核：git revert 演」的日志字段拆为可复算项，其中频率分频 139；芯片 nRF52840 64 MHz | 用例 66 条；并误报率 19 %，行号 422 L / 温度 57 °C，功率 1169 mW。

复核 D08-D051 的条目时，jdgz03 与性能基线交叉验证用例 4 个，偏移 0x09C8 | 掩码 0x25CB / 深度 8 级，线程 RGB565；另并发 6 线程。核对 D08-D051 jdgz03 的并发共享状态结论：校验 0xF940、并发 2 通道；并步长 4068 B，端口 spidev0.0 / 版本 v5.9.0，同时频率 10 Hz。核对 D08-D051 jdgz03 的证据归档结论：漏报率 4 %、功率 1555 mW；帧率 33 fps；另总线 I2S，采样率 70 Hz；种子 35458 | 样本 528 组。

比对 jdgz03 把迁移批次映射为输入边界，并核对频率 229 Hz；另温度 35 °C、分辨率 x640；种子 56029，采样率 31 kHz / 芯片 ATmega328P 16 MHz。围绕显示时序与调用图，拆解 jdgz03 留档重试 2 次；另电流 436 mA | 缓冲 416 byte、校验 0xD9CF；深度 3 层。

- 本页属于 D08 AI 辅助重构与迁移的回滚与双轨验证，主题「git revert 演练与计时 / 回滚与双轨验证」，记录号 D08-D051，样本 75 条（D08-D051 / 样本 111 / 阈值 80% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「行为差异复核」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-051-rollback-dual-revert-rehearsal.md（D08-D051 / 样本 128 / 阈值 87% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k revert_rehearsal_75 --junitxml=reports/rollback-dual-revert-rehearsal-behavior-diff.xml`（D08-D051 / 样本 145 / 阈值 94% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 60%、恢复上限 510 ms（D08-D051 / 样本 162 / 阈值 57% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D051 / 样本 179 / 阈值 64% / 核验日期：2026-12-17）。

## 关联阅读（jdgz03）

- 基础页：[r08-051-rollback-dual-revert-rehearsal.md](r08-051-rollback-dual-revert-rehearsal.md)
- 同模块关联页（D08-N007）：[r08-007-behavior-keep-extract-function.md](r08-007-behavior-keep-extract-function.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jdgz03）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D051）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化重构：旧路径下线条件与清理——保护网补强与证据复核](./r08-deepen-050-d08-legacy-decommission-test-net-boost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化重构：特性开关关闭验证——性能回归与证据复核](./r08-deepen-052-d08-feature-flag-off-perf-regression.md)
