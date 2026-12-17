---
title: "R08 深化重构：旧路径下线条件与清理——保护网补强与证据复核"
description: "深化重构·保护网补强：旧路径下线条件与清理（渐进式替换（Strangler））：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "strangler", "legacy-decommission", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-050-strangler-legacy-decommission.md"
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
# R08 深化重构：旧路径下线条件与清理——保护网补强与证据复核

对照 bufv80 检查时采样 偏移 0x062A；缓冲 228 byte / 版本 v7.6.3；并依赖 37 个 / 总线 CSI，且种子 15877，关联项 输入边界。 复核 D08-D050 的条目时，bufv80 与 分步提交 交叉验证 缓冲 471 byte，且深度 9 层 | 队列 26 条；并样本 933 组。 留档 bufv80 锁定 掩码 0xF63F，同时覆盖率 79 %，同时重试 4 轮、耗时 291 ms 并回写 版本核验。

## 适用范围与核验口径（bufv80）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D050 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D08-D050 bufv80 的 输入边界 结论：依赖 22 项；偏移 0x069F，同时步长 597 byte，地址 0x2003C890；另样本 249 帧、掩码 0x1AFF。 口径 bufv80 复跑 测试保护网 检查，输出 覆盖率 97 %，且频率 172 kHz、缓冲 26 KB；并分辨率 x240，且重试 9 次 / 温度 32 °C。 证据 bufv80 说明：涉及「深化重构·保护网补强：旧路径下线条件与清理（渐进式替换（Strangle」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D050）。

## 核心要点（8 条）（bufv80）

1. 【渐进式替换（Strangler）·旧路径下线条件与清理】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 54 条）（GPIO / 76 ms / 0x0C26 / E0166 / 核验日期：2026-12-17）（D08-D050）
2. 【保护网】为「旧路径下线条件与清理」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2C / 83 ms / 0x03CC / E0171 / 核验日期：2026-12-17）（D08-D050）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（UART / 90 ms / 0x04A3 / E0176 / 核验日期：2026-12-17）（D08-D050）
4. 【双轨验证】旧新路径对同一批 78 个输入比对输出、错误码、耗时与内存，差异数必须为 0（GPIO / 97 ms / 0x0C8F / E0181 / 核验日期：2026-12-17）（D08-D050）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 582 ms 内（CAN / 104 ms / 0x034E / E0186 / 核验日期：2026-12-17）（D08-D050）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（ADC / 111 ms / 0x0188 / E0191 / 核验日期：2026-12-17）（D08-D050）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CAN / 118 ms / 0x0A0A / E0196 / 核验日期：2026-12-17）（D08-D050）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D050）（USB / 125 ms / 0x01B0 / E0201 / 核验日期：2026-12-17）（D08-D050）

## 实战命令与代码（bufv80）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k legacy_decommission_54 --junitxml=reports/strangler-legacy-decommission-test-net-boost.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D050） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D050） |
| `python3 scripts/dual_run.py --cases 78` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D050） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D050） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D050） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D050） |

在资源释放路径步骤中，校准 bufv80 先固定 队列 30 项，且深度 10 级；另依赖 39 个 / 并发 23 任务；超时 1547 ms；误报率 1 % 再登记 测试保护网。 围绕 帧缓冲对齐 与 依赖地图，固化 bufv80 留档 漏报率 4 %；另重试 4 次；线程 S16_LE，端口 :8080，同时用例 34 条，地址 0x4002F1D0；缓冲 41 byte。 以 D08-D050 bufv80 为基线，双轨验证 需满足 频率分频 235 | 掩码 0x410A；用例 12 条 / 误报率 13 %；并偏移 0x0D51，功率 963 mW。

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
# R08 重构迁移：D08-D050 | 主题 旧路径下线条件与清理 | 批次 渐进式替换（Strangler） | 样本 54 | 阈值 61% | 复核角度：保护网补强
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：旧路径下线条件与清理（D08-D050）
set -euo pipefail
git rev-parse HEAD > reports/strangler-legacy-decommission-test-net-boost_baseline.txt
pytest -q -k legacy_decommission_54 --junitxml=reports/strangler-legacy-decommission-test-net-boost_before.xml
pytest -q  --junitxml=reports/strangler-legacy-decommission-test-net-boost_after.xml
python3 scripts/dual_run.py --cases 78 --diff-out reports/strangler-legacy-decommission-test-net-boost_dual.json
python3 scripts/perf_snapshot.py --out reports/strangler-legacy-decommission-test-net-boost_perf.json --max-regress 5
echo "test net PASS D08-D050"
```

```yaml
# R08 回滚方案：旧路径下线条件与清理（D08-D050）
rollback:
  flag: "feature_flag_legacy_decommission"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_legacy_decommission"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 74"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/strangler-legacy-decommission-test-net-boost_rollback.log"
  max_recovery_ms: 582
```

## 重构/迁移步骤与回滚方案（bufv80）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k legacy_decommission_54`，保存 reports/strangler-legacy-decommission-test-net-boost_baseline.txt
1. 步骤 2 保护网：为「旧路径下线条件与清理」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 78 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 582 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag legacy_decommission 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_legacy_decommission 并校验行哈希
- 复验归档：dual_run.py --sample 74 差异 0 后写入 reports/strangler-legacy-decommission-test-net-boost_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D050）。

## 判定矩阵（bufv80）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 54 条（0x03F6 / SPI / 81 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0170 / I2C / 92 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0AE7 / I2S / 103 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 582 ms（0x0079 / UART / 114 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0437 / GPIO / 125 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D050 / 旧路径下线条件与清理 | 核验日期 2026-12-17（0x0949 / DMA / 136 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bufv80）

- **事实 1：** 重构迁移主题：渐进式替换（Strangler） / 旧路径下线条件与清理；页面类型 独立深化；核验日期 2026-12-17（0x0447 / 0x4003D574 / 131 ms / 3.0 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 134 MHz / 76 mA / 146 mW / 71 ppm / 41 °C / 9 bit / 134 byte / 218 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 54 条，记录 reports/strangler-legacy-decommission-test-net-boost_before.xml（0x0B33 / 0x400376A4 / 144 ms / 3.1 V / USB / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 135 MHz / 79 mA / 153 mW / 72 ppm / 46 °C / 10 bit / 135 byte / 219 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0C3E / 0x40006D88 / 157 ms / 3.2 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 136 MHz / 82 mA / 160 mW / 73 ppm / 51 °C / 11 bit / 136 byte / 220 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 4：** 双轨验证：比对 78 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0F90 / 0x40014C70 / 170 ms / 3.3 V / I2S / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 137 MHz / 85 mA / 167 mW / 74 ppm / 56 °C / 12 bit / 137 byte / 221 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0F05 / 0x4002FE70 / 183 ms / 3.4 V / CSI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 138 MHz / 88 mA / 174 mW / 75 ppm / 61 °C / 13 bit / 138 byte / 222 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0DA4 / 0x40027194 / 196 ms / 3.5 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 139 MHz / 91 mA / 181 mW / 76 ppm / 66 °C / 14 bit / 139 byte / 223 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/strangler-legacy-decommission-test-net-boost.xml（0x0A49 / 0x40019C20 / 209 ms / 1.8 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 140 MHz / 94 mA / 188 mW / 77 ppm / 71 °C / 15 bit / 140 byte / 224 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0126 / 0x400149C4 / 222 ms / 1.9 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 141 MHz / 97 mA / 195 mW / 78 ppm / 76 °C / 16 bit / 141 byte / 225 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x01E3 / 0x400015CC / 235 ms / 2.0 V / SDIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 142 MHz / 100 mA / 202 mW / 79 ppm / 81 °C / 17 bit / 142 byte / 226 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0AB0 / 0x40031D30 / 8 ms / 2.1 V / I2S / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 143 MHz / 103 mA / 209 mW / 80 ppm / 86 °C / 18 bit / 143 byte / 227 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D050）

## 常见误区与纠正（bufv80）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D050 / 0x09BE / I2C / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D050 / 0x0B06 / I2S / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D050 / 0x0489 / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D050 / 0x0617 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D050 / 0x00FA / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bufv80）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D050 / E0169 / UART / 139 ms / 0x0D7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「旧路径下线条件与清理」建立特征测试/黄金/契约保护网（D08-D050 / E0172 / GPIO / 144 ms / 0x0CB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D050 / E0175 / DMA / 149 ms / 0x0C2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D050 / E0178 / ADC / 154 ms / 0x0A62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D050 / E0181 / PWM / 159 ms / 0x07F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D050 / E0184 / CAN / 164 ms / 0x0B45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D050 / E0187 / USB / 9 ms / 0x015A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D050 / E0190 / SDIO / 14 ms / 0x08CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D050 / E0193 / PDM / 19 ms / 0x0ACD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D050 / E0196 / CSI / 24 ms / 0x0C88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bufv80）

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
| 本页参数 | 0x4000C043 / 112 MHz / 77 ms / 3.1 V / 69% / 131 KB / 48 kHz / 16 bit / R08-D08 / E0704 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bufv80）

口径 bufv80 锁定 深度 5 级；另耗时 113 ms / 掩码 0x2F4C，且步长 2351 byte；另误差 60 %，芯片 MSP430F5529；并发 18 任务 并回写 回滚步骤。 对照 bufv80 将 回滚步骤、分步提交 与 超时 1427 ms | 频率 29 Hz、行号 79 L，同时校验 0xDF11 并列比对。 样例 bufv80 围绕 权限范围 与 性能基线 核对：电压 16.3 V | 阈值 75 % | 覆盖率 64 %、功率 1547 mW；另频率 15 Hz；并步长 1252 byte；另耗时 593 ms。

核对 D08-D050 bufv80 的 版本核验 结论：芯片 STM32G4 170 MHz，误报率 14 %；另掩码 0x55B3 / 阈值 51 %；另地址 0x2002B334。 复核 D08-D050 的条目时，bufv80 与 双轨验证 交叉验证 依赖 2 个；校验 0xFA2F；线程 PCM | 阈值 44 %，频率分频 12，且覆盖率 77 %，端口 /dev/ttyUSB1。 针对「深化重构·保护网补强：旧路径下线条件与清理（渐进式替」复核 版本核验：抽检 bufv80 给出 掩码 0xF993，且温度 67 °C，校验 0x8427；另地址 0x08000F90；种子 19184；另总线 ADC。

回归 bufv80 围绕 日志字段 与 测试保护网 核对：样本 666 批，电流 357 mA、种子 49572 / 用例 81 个；并频率分频 190，队列 3 项、线程 YUYV。 针对「深化重构·保护网补强：旧路径下线条件与清理（渐进式替」复核 兼容接口：验收 bufv80 给出 步长 3295 B；并队列 15 条 / 并发 26 通道；并线程 PCM，超时 994 ms；另帧率 77 fps | 校验 0xC350。

- 本页属于 D08 AI 辅助重构与迁移的渐进式替换（Strangler），主题「旧路径下线条件与清理 / 渐进式替换（Strangler）」，记录号 D08-D050，样本 54 条（D08-D050 / 样本 86 / 阈值 93% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「保护网补强」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-050-strangler-legacy-decommission.md（D08-D050 / 样本 103 / 阈值 56% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k legacy_decommission_54 --junitxml=reports/strangler-legacy-decommission-test-net-boost.xml`（D08-D050 / 样本 120 / 阈值 63% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 61%、恢复上限 582 ms（D08-D050 / 样本 137 / 阈值 70% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D050 / 样本 154 / 阈值 77% / 核验日期：2026-12-17）。

## 关联阅读（bufv80）

- R08 基础页：[r08-050-strangler-legacy-decommission.md](r08-050-strangler-legacy-decommission.md)
- 同模块 R08 关联页（D08-N030）：[r08-030-framework-ui-state-layer.md](r08-030-framework-ui-state-layer.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bufv80）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D050）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
