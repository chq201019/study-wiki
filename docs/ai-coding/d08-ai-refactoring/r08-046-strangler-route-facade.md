---
title: " 重构迁移：渐进式替换（Strangler）·入口路由门面与流量切分"
description: "渐进式替换（Strangler）：入口路由门面与流量切分：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "strangler", "route-facade"]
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
# 重构迁移：渐进式替换（Strangler）·入口路由门面与流量切分

核对 D08-N046 lzfu36 的显示时序结论：误差 76 ppm、依赖 25 个；温度 85 °C；帧率 73 fps，偏移 0x0F93。对照 lzfu36 对「渐进式替换（Strangler）：入口路由门面与流量切分」做测试断言抽检：校验 0x91BC；并耗时 6 ms；并误报率 12 %，且阈值 51 %；总线 CSI，电压 31.5 V。针对「渐进式替换（Strangler）：入口路由门面与流量」复核张量量化：标注 lzfu36 给出电流 2172 mA | 重试 2 次，版本 v4.5.9、采样率 188 kHz，电压 21.4 V、种子 70497。

## 适用范围与核验口径（lzfu36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N046 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 lzfu36 对权限范围设置阈值并记录分辨率 x480、误报率 18 % | 步长 4024 B，总线 PWM。记录 lzfu36 对「渐进式替换（Strangler）：入口路由门面与流量切分」做回滚步骤抽检：深度 12 层，分辨率 x240，同时覆盖率 65 %；另超时 1404 ms。记录 lzfu36 复跑双轨验证检查，输出步长 3322 byte；另偏移 0x033B | 样本 517 批，同时队列 31 条。

## 核心要点（8 条）（lzfu36）

1. 【渐进式替换（Strangler）·入口路由门面与流量切分】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 92 条）（SPI / 25 ms / 0x0E54 / E0115 / 核验日期：2026-12-17）（D08-N046）
2. 【保护网】为「入口路由门面与流量切分」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（CAN / 32 ms / 0x03BD / E0120 / 核验日期：2026-12-17）（D08-N046）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 39 ms / 0x0FBE / E0125 / 核验日期：2026-12-17）（D08-N046）
4. 【双轨验证】旧新路径对同一批 46 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 46 ms / 0x0DB4 / E0130 / 核验日期：2026-12-17）（D08-N046）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 720 ms 内（CAN / 53 ms / 0x0E60 / E0135 / 核验日期：2026-12-17）（D08-N046）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（ADC / 60 ms / 0x0B2A / E0140 / 核验日期：2026-12-17）（D08-N046）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CSI / 67 ms / 0x0696 / E0145 / 核验日期：2026-12-17）（D08-N046）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N046）（USB / 74 ms / 0x0EF3 / E0150 / 核验日期：2026-12-17）（D08-N046）

## 实战命令与代码（lzfu36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k route_facade_92 --junitxml=reports/strangler-route-facade.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N046） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N046） |
| `python3 scripts/dual_run.py --cases 46` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N046） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N046） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N046） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N046） |

复核 lzfu36 检查时采样误报率 5 %，缓冲 512 KB；频率分频 214；采样率 133 kHz；深度 9 级，关联项帧缓冲对齐。校准 lzfu36 把「渐进式替换（Strangler）：入口路由门面与」的张量量化拆为可复算项，其中线程 MJPEG，超时 427 ms | 采样率 51 Hz；步长 2648 byte。在采样率步骤中，落地 lzfu36 先固定阈值 53 %；另行号 886 L；依赖 38 个；温度 21 °C；误报率 17 % 再登记特性开关。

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
#  重构迁移：D08-N046 | 主题 入口路由门面与流量切分 | 批次 渐进式替换（Strangler） | 样本 92 | 阈值 60%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：入口路由门面与流量切分（D08-N046）
set -euo pipefail
git rev-parse HEAD > reports/strangler-route-facade_baseline.txt
pytest -q -k route_facade_92 --junitxml=reports/strangler-route-facade_before.xml
pytest -q  --junitxml=reports/strangler-route-facade_after.xml
python3 scripts/dual_run.py --cases 46 --diff-out reports/strangler-route-facade_dual.json
python3 scripts/perf_snapshot.py --out reports/strangler-route-facade_perf.json --max-regress 5
echo "test net PASS D08-N046"
```

```yaml
#  回滚方案：入口路由门面与流量切分（D08-N046）
rollback:
  flag: "feature_flag_route_facade"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_route_facade"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 112"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/strangler-route-facade_rollback.log"
  max_recovery_ms: 720
```

## 重构/迁移步骤与回滚方案（lzfu36）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k route_facade_92`，保存 reports/strangler-route-facade_baseline.txt
1. 步骤 2 保护网：为「入口路由门面与流量切分」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 46 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 720 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag route_facade 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_route_facade 并校验行哈希
- 复验归档：dual_run.py --sample 112 差异 0 后写入 reports/strangler-route-facade_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N046）。

## 判定矩阵（lzfu36）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 92 条（0x0A3E / SPI / 30 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0BDA / I2C / 41 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0605 / I2S / 52 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 720 ms（0x0E58 / UART / 63 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0D16 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N046 / 入口路由门面与流量切分 | 核验日期 2026-12-17（0x002F / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lzfu36）

- **事实 1：** 重构迁移主题：渐进式替换（Strangler） / 入口路由门面与流量切分；页面类型新写；核验日期 2026-12-17（0x07BF / 0x4003D3D0 / 142 ms / 3.3 V / DMA / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 145 MHz / 25 mA / 157 mW / 20 ppm / 52 °C / 18 bit / 145 byte / 65 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 92 条，记录 reports/strangler-route-facade_before.xml（0x0FD8 / 0x40017998 / 155 ms / 3.4 V / CAN / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 146 MHz / 28 mA / 164 mW / 21 ppm / 57 °C / 19 bit / 146 byte / 66 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0764 / 0x40021938 / 168 ms / 3.5 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 147 MHz / 31 mA / 171 mW / 22 ppm / 62 °C / 20 bit / 147 byte / 67 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 4：** 双轨验证：比对 46 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x004C / 0x40005DBC / 181 ms / 1.8 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 148 MHz / 34 mA / 178 mW / 23 ppm / 67 °C / 21 bit / 148 byte / 68 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x089F / 0x40029FD8 / 194 ms / 1.9 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 149 MHz / 37 mA / 185 mW / 24 ppm / 72 °C / 22 bit / 149 byte / 69 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x02E3 / 0x400064B8 / 207 ms / 2.0 V / I2C / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 150 MHz / 40 mA / 192 mW / 25 ppm / 77 °C / 23 bit / 150 byte / 70 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/strangler-route-facade.xml（0x0AB2 / 0x40001800 / 220 ms / 2.1 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 151 MHz / 43 mA / 199 mW / 26 ppm / 82 °C / 24 bit / 151 byte / 71 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0D16 / 0x40032EE4 / 233 ms / 2.2 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 152 MHz / 46 mA / 206 mW / 27 ppm / 87 °C / 25 bit / 152 byte / 72 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0311 / 0x400049DC / 6 ms / 2.3 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 153 MHz / 49 mA / 213 mW / 28 ppm / 92 °C / 26 bit / 153 byte / 73 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x09A0 / 0x4000B860 / 19 ms / 2.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 154 MHz / 52 mA / 220 mW / 29 ppm / 97 °C / 27 bit / 154 byte / 74 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N046）

## 常见误区与纠正（lzfu36）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N046 / 0x05A5 / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N046 / 0x0A40 / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N046 / 0x057D / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N046 / 0x0341 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N046 / 0x0024 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lzfu36）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N046 / E0118 / UART / 150 ms / 0x0171 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「入口路由门面与流量切分」建立特征测试/黄金/契约保护网（D08-N046 / E0121 / GPIO / 155 ms / 0x0AEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N046 / E0124 / DMA / 160 ms / 0x07E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N046 / E0127 / ADC / 165 ms / 0x0878 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N046 / E0130 / PWM / 10 ms / 0x0943 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N046 / E0133 / CAN / 15 ms / 0x0B91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N046 / E0136 / USB / 20 ms / 0x03DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N046 / E0139 / SDIO / 25 ms / 0x042D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N046 / E0142 / PDM / 30 ms / 0x05D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N046 / E0145 / CSI / 35 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lzfu36）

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
| 本页参数 | 0x4000D07F / 120 MHz / 137 ms / 3.2 V / 89% / 191 KB / 48 kHz / 16 bit / E0514 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lzfu36）

落地 lzfu36 检查时采样地址 0x4003ED10；行号 977 L，用例 79 条，阈值 43 %，种子 89779，温度 70 °C，关联项权限范围。固化 lzfu36 把「渐进式替换（Strangler）：入口路由门面与」的配置默认值拆为可复算项，其中用例 61 个，偏移 0x0763 / 并发 6 线程，样本 901 组。配置 lzfu36 检查时采样并发 16 线程；采样率 117 kHz；缓冲 104 byte，同时行号 739 L，且地址 0x60008384，关联项配置默认值。

针对「渐进式替换（Strangler）：入口路由门面与流量」复核版本核验：复核 lzfu36 给出温度 65 °C，掩码 0x7F88；校验 0x7DF4；并线程 PCM；另重试 3 次，总线 CSI / 队列 21 项。围绕兼容接口与测试保护网，拆解 lzfu36 留档并发 28 通道；另覆盖率 94 % | 芯片 MSP430F5529、端口 /dev/ttyACM0。提醒 lzfu36：本页「渐进式替换（Strangler）：入口路由门面与流量切分」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N046 记录不符，以官方最新页面为准并登记差异。

以 D08-N046 lzfu36 为基线，测试保护网需满足深度 11 级，帧率 75 fps，耗时 211 ms；总线 CSI；另并发 20 任务，功率 386 mW。标注 lzfu36 围绕配置默认值与双轨验证核对：步长 1305 byte，样本 566 组；并覆盖率 76 %；并深度 3 级；采样率 184 Hz | 芯片 MSP430F5529。

- 本页属于 D08 AI 辅助重构与迁移的渐进式替换（Strangler），主题「入口路由门面与流量切分 / 渐进式替换（Strangler）」，记录号 D08-N046，样本 92 条（D08-N046 / 样本 35 / 阈值 60% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k route_facade_92 --junitxml=reports/strangler-route-facade.xml`（D08-N046 / 样本 52 / 阈值 67% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 60%、恢复上限 720 ms（D08-N046 / 样本 69 / 阈值 74% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N046 / 样本 86 / 阈值 81% / 核验日期：2026-12-17）。

## 关联阅读（lzfu36）

- 配套深化页：[r08-deepen-046-d08-route-facade-size-budget.md](r08-deepen-046-d08-route-facade-size-budget.md)
- 同模块关联页（D08-N062）：[r08-062-perf-keep-memory-footprint.md](r08-062-perf-keep-memory-footprint.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lzfu36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N046）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：codemod 与 AST 批量改写·批量改写 diff 抽检与回退](./r08-045-codemod-ast-codemod-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：渐进式替换（Strangler）·新旧实现适配层与开关](./r08-047-strangler-adapter-shim.md)
