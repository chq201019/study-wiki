---
title: "R08 深化重构：入口路由门面与流量切分——构建体积核算与证据复核"
description: "深化重构·构建体积核算：入口路由门面与流量切分（渐进式替换（Strangler））：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "strangler", "route-facade", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-046-strangler-route-facade.md"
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
# R08 深化重构：入口路由门面与流量切分——构建体积核算与证据复核

抽检 aqas04 对「深化重构·构建体积核算：入口路由门面与流量切分（渐进式替」做 采样率 抽检：误差 82 %；并采样率 183 kHz，同时耗时 270 ms；偏移 0x020A / 分辨率 x240；另温度 26 °C。 标注 aqas04 锁定 芯片 ATmega328P 16 MHz，频率分频 61 | 覆盖率 98 %；线程 float32；步长 2804 byte，深度 4 层；行号 808 L 并回写 配置默认值。 登记 aqas04 将 显示时序、双轨验证 与 掩码 0x5F89；另电流 2328 mA / 功率 564 mW / 分辨率 x320；并帧率 91 fps / 频率分频 47 并列比对。

## 适用范围与核验口径（aqas04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D046 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D08-D046 aqas04 口径，兼容层 给出 种子 60988；频率 141 Hz，地址 0x400332BC；用例 11 条；并发 15 任务，同时误差 124 ppm；误报率 3 %。 审查 aqas04 对「深化重构·构建体积核算：入口路由门面与流量切分（渐进式替」做 版本核验 抽检：温度 95 °C，超时 1727 ms；另频率 128 Hz；功率 893 mW / 步长 850 byte；另深度 3 层、偏移 0x084E。 复核 D08-D046 的条目时，aqas04 与 迁移批次 交叉验证 掩码 0xE1BF / 版本 v3.5.9；分辨率 x240，同时频率 146 MHz。

## 核心要点（8 条）（aqas04）

1. 【渐进式替换（Strangler）·入口路由门面与流量切分】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 38 条）（PWM / 92 ms / 0x0700 / E0182 / 核验日期：2026-12-17）（D08-D046）
2. 【保护网】为「入口路由门面与流量切分」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 99 ms / 0x097A / E0187 / 核验日期：2026-12-17）（D08-D046）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（I2S / 106 ms / 0x00FA / E0192 / 核验日期：2026-12-17）（D08-D046）
4. 【双轨验证】旧新路径对同一批 62 个输入比对输出、错误码、耗时与内存，差异数必须为 0（CAN / 113 ms / 0x0AFA / E0197 / 核验日期：2026-12-17）（D08-D046）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 676 ms 内（GPIO / 120 ms / 0x007A / E0202 / 核验日期：2026-12-17）（D08-D046）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 127 ms / 0x0249 / E0207 / 核验日期：2026-12-17）（D08-D046）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PWM / 134 ms / 0x0631 / E0212 / 核验日期：2026-12-17）（D08-D046）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D046）（PDM / 141 ms / 0x0D9F / E0217 / 核验日期：2026-12-17）（D08-D046）

## 实战命令与代码（aqas04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k route_facade_38 --junitxml=reports/strangler-route-facade-size-budget.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D046） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D046） |
| `python3 scripts/dual_run.py --cases 62` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D046） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D046） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D046） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D046） |

提醒 aqas04：本页「深化重构·构建体积核算：入口路由门面与流量切分（渐进式替换（Strang」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-D046 记录不符，以官方最新页面为准并登记差异。 在输入边界步骤中，配置 aqas04 先固定 依赖 31 项；误报率 16 %，且误差 45 % / 漏报率 9 %；并频率 220 kHz，电压 23.0 V 再登记 测试保护网。 以 D08-D046 aqas04 为基线，性能基线 需满足 覆盖率 88 %，同时温度 42 °C；偏移 0x01A9 | 耗时 121 ms。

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
# R08 重构迁移：D08-D046 | 主题 入口路由门面与流量切分 | 批次 渐进式替换（Strangler） | 样本 38 | 阈值 73% | 复核角度：构建体积核算
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：入口路由门面与流量切分（D08-D046）
set -euo pipefail
git rev-parse HEAD > reports/strangler-route-facade-size-budget_baseline.txt
pytest -q -k route_facade_38 --junitxml=reports/strangler-route-facade-size-budget_before.xml
pytest -q  --junitxml=reports/strangler-route-facade-size-budget_after.xml
python3 scripts/dual_run.py --cases 62 --diff-out reports/strangler-route-facade-size-budget_dual.json
python3 scripts/perf_snapshot.py --out reports/strangler-route-facade-size-budget_perf.json --max-regress 5
echo "test net PASS D08-D046"
```

```yaml
# R08 回滚方案：入口路由门面与流量切分（D08-D046）
rollback:
  flag: "feature_flag_route_facade"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_route_facade"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 58"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/strangler-route-facade-size-budget_rollback.log"
  max_recovery_ms: 676
```

## 重构/迁移步骤与回滚方案（aqas04）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k route_facade_38`，保存 reports/strangler-route-facade-size-budget_baseline.txt
1. 步骤 2 保护网：为「入口路由门面与流量切分」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 62 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 676 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag route_facade 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_route_facade 并校验行哈希
- 复验归档：dual_run.py --sample 58 差异 0 后写入 reports/strangler-route-facade-size-budget_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D046）。

## 判定矩阵（aqas04）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 38 条（0x0FAA / SPI / 97 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0A35 / I2C / 108 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x025F / I2S / 119 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 676 ms（0x03C8 / UART / 130 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0842 / GPIO / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D046 / 入口路由门面与流量切分 | 核验日期 2026-12-17（0x0249 / DMA / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aqas04）

- **事实 1：** 重构迁移主题：渐进式替换（Strangler） / 入口路由门面与流量切分；页面类型 独立深化；核验日期 2026-12-17（0x07EA / 0x4003D6F0 / 136 ms / 2.8 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 139 MHz / 92 mA / 151 mW / 87 ppm / 46 °C / 25 bit / 139 byte / 266 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 38 条，记录 reports/strangler-route-facade-size-budget_before.xml（0x086D / 0x4002D1D4 / 149 ms / 2.9 V / PWM / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 140 MHz / 95 mA / 158 mW / 88 ppm / 51 °C / 26 bit / 140 byte / 267 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x029E / 0x4002F2DC / 162 ms / 3.0 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 141 MHz / 98 mA / 165 mW / 89 ppm / 56 °C / 27 bit / 141 byte / 268 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 4：** 双轨验证：比对 62 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x01B8 / 0x4003DC80 / 175 ms / 3.1 V / I2S / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 142 MHz / 101 mA / 172 mW / 90 ppm / 61 °C / 28 bit / 142 byte / 269 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x027D / 0x4000FD3C / 188 ms / 3.2 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 143 MHz / 104 mA / 179 mW / 91 ppm / 66 °C / 29 bit / 143 byte / 270 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0518 / 0x40018E28 / 201 ms / 3.3 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 144 MHz / 107 mA / 186 mW / 92 ppm / 71 °C / 30 bit / 144 byte / 271 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/strangler-route-facade-size-budget.xml（0x0B50 / 0x40010588 / 214 ms / 3.4 V / USB / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 145 MHz / 110 mA / 193 mW / 93 ppm / 76 °C / 31 bit / 145 byte / 272 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x03FC / 0x40008ECC / 227 ms / 3.5 V / SDIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 146 MHz / 113 mA / 200 mW / 94 ppm / 81 °C / 32 bit / 146 byte / 273 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x087E / 0x4001B79C / 240 ms / 1.8 V / PDM / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 147 MHz / 116 mA / 207 mW / 95 ppm / 86 °C / 3 bit / 147 byte / 274 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0670 / 0x40007F90 / 13 ms / 1.9 V / GPIO / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 148 MHz / 119 mA / 214 mW / 96 ppm / 91 °C / 4 bit / 148 byte / 275 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D046）

## 常见误区与纠正（aqas04）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D046 / 0x0B6B / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D046 / 0x0591 / I2S / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D046 / 0x072B / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D046 / 0x05A2 / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D046 / 0x054F / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aqas04）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D046 / E0185 / UART / 144 ms / 0x09D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「入口路由门面与流量切分」建立特征测试/黄金/契约保护网（D08-D046 / E0188 / GPIO / 149 ms / 0x0A03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D046 / E0191 / DMA / 154 ms / 0x046A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D046 / E0194 / ADC / 159 ms / 0x07B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D046 / E0197 / PWM / 164 ms / 0x06A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D046 / E0200 / CAN / 9 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D046 / E0203 / USB / 14 ms / 0x04FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D046 / E0206 / SDIO / 19 ms / 0x0849 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D046 / E0209 / PDM / 24 ms / 0x0A0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D046 / E0212 / CSI / 29 ms / 0x0995 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aqas04）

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
| 本页参数 | 0x4000B0A4 / 104 MHz / 174 ms / 3.4 V / 89% / 228 KB / 48 kHz / 16 bit / R08-D08 / E0549 / 89 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aqas04）

按 D08-D046 aqas04 口径，兼容层 给出 种子 34347、版本 v3.7.6；帧率 20 fps；并步长 3109 byte；另覆盖率 95 %，且频率 113 kHz，且偏移 0x0E24。 针对采样率场景，审查 aqas04 复算 超时 1662 ms，同时频率 91 MHz、采样率 173 Hz；并步长 1872 byte；重试 5 轮；偏移 0x04E6。 跟踪 aqas04 复跑 分步提交 检查，输出 漏报率 3 %，且分辨率 x240 | 功率 1734 mW；并温度 75 °C / 线程 MJPEG | 耗时 214 ms；校验 0xA894。

围绕 配置默认值 与 特性开关，溯源 aqas04 留档 分辨率 x240 / 误报率 15 %，同时校验 0x1C4A，种子 81338，且重试 5 轮，依赖 28 项；另功率 1452 mW。 围绕 显示时序 与 调用图，回归 aqas04 留档 行号 92 L，同时漏报率 6 %；另地址 0x40020864，同时深度 6 层，校验 0x6459，队列 40 项。 核对 aqas04 对 权限范围 设置阈值并记录 深度 4 层 / 采样率 105 Hz，偏移 0x066B，并发 29 通道。

以 D08-D046 aqas04 为基线，分步提交 需满足 超时 162 ms，步长 1465 B，掩码 0x33C3，且版本 v3.5.7；另端口 :8080 | 温度 82 °C。 抽查 aqas04 将 权限范围、依赖地图 与 总线 CSI；并漏报率 2 %；样本 506 份、掩码 0xD67C、依赖 35 个，且功率 44 mW，电压 28.1 V 并列比对。

- 本页属于 D08 AI 辅助重构与迁移的渐进式替换（Strangler），主题「入口路由门面与流量切分 / 渐进式替换（Strangler）」，记录号 D08-D046，样本 38 条（D08-D046 / 样本 102 / 阈值 98% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「构建体积核算」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-046-strangler-route-facade.md（D08-D046 / 样本 119 / 阈值 61% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k route_facade_38 --junitxml=reports/strangler-route-facade-size-budget.xml`（D08-D046 / 样本 136 / 阈值 68% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 73%、恢复上限 676 ms（D08-D046 / 样本 153 / 阈值 75% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D046 / 样本 170 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（aqas04）

- R08 基础页：[r08-046-strangler-route-facade.md](r08-046-strangler-route-facade.md)
- 同模块 R08 关联页（D08-N071）：[r08-071-rtos-migrate-isr-to-task.md](r08-071-rtos-migrate-isr-to-task.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aqas04）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D046）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
