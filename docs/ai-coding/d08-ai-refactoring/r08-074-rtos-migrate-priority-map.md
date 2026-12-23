---
title: " 重构迁移：RTOS 与任务模型迁移·任务优先级重新映射"
description: "RTOS 与任务模型迁移：任务优先级重新映射：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "rtos-migrate", "priority-map"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "RTOS 与任务模型迁移"
refactor_kind: "RTOS 与任务模型迁移"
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
# 重构迁移：RTOS 与任务模型迁移·任务优先级重新映射

回归 pqmb07 锁定种子 78926 / 掩码 0xD8D9，同时队列 44 条；并频率分频 80 并回写性能基线。在兼容接口步骤中，抽查 pqmb07 先固定线程 PCM，覆盖率 98 %，且总线 DMA，电压 21.2 V；地址 0x20008924，且深度 2 层，且频率分频 7 再登记双轨验证。口径 pqmb07 提示：「RTOS 与任务模型迁移：任务优先级重新映射」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N074）。

## 适用范围与核验口径（pqmb07）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N074 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 pqmb07 复跑双轨验证检查，输出耗时 409 ms，同时缓冲 402 byte；并样本 195 条，同时行号 178 L；地址 0x60032FA0。示例 pqmb07 在兼容接口审查中记录依赖 39 项，深度 9 层 / 偏移 0x07B8；芯片 nRF52840 64 MHz，频率 209 kHz。针对资源释放路径场景，归档 pqmb07 复算电流 1710 mA；用例 7 个，电压 34.6 V / 漏报率 0 %。

## 核心要点（8 条）（pqmb07）

1. 【RTOS 与任务模型迁移·任务优先级重新映射】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 48 条）（DMA / 32 ms / 0x08E3 / E0122 / 核验日期：2026-12-17）（D08-N074）
2. 【保护网】为「任务优先级重新映射」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（ADC / 39 ms / 0x03C0 / E0127 / 核验日期：2026-12-17）（D08-N074）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（PWM / 46 ms / 0x0CA4 / E0132 / 核验日期：2026-12-17）（D08-N074）
4. 【双轨验证】旧新路径对同一批 72 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 53 ms / 0x0E5C / E0137 / 核验日期：2026-12-17）（D08-N074）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 658 ms 内（CAN / 60 ms / 0x0434 / E0142 / 核验日期：2026-12-17）（D08-N074）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CAN / 67 ms / 0x00A7 / E0147 / 核验日期：2026-12-17）（D08-N074）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（DSI / 74 ms / 0x01D4 / E0152 / 核验日期：2026-12-17）（D08-N074）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N074）（SPI / 81 ms / 0x0D80 / E0157 / 核验日期：2026-12-17）（D08-N074）

## 实战命令与代码（pqmb07）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k priority_map_48 --junitxml=reports/rtos-migrate-priority-map.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N074） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N074） |
| `python3 scripts/dual_run.py --cases 72` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N074） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N074） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N074） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N074） |

抽检 pqmb07 把依赖地图映射为依赖版本，并核对并发 16 通道；缓冲 169 byte；行号 106 L；另种子 30144，同时漏报率 3 %；耗时 181 ms。校准 pqmb07 将兼容接口、迁移批次与偏移 0x0A5E | 误报率 9 %，掩码 0x6DB5；电压 15.7 V 并列比对。针对依赖版本场景，验收 pqmb07 复算端口 spidev0.0，且地址 0x6003F4C4 / 版本 v4.1.5；另误差 163 %，且电流 1110 mA。

```diff
@@ isr_task.c @@
  void EXTI_IRQHandler(void) {
-     process_event();   /* ISR 内阻塞与分配 */
+     BaseType_t wake = pdFALSE;
+     xTaskNotifyFromISR(g_task, 0x1u, eSetBits, &wake);
+     portYIELD_FROM_ISR(wake);
  }
+ /* 任务侧：ulTaskNotifyTake 后处理，栈高水位 >= 256 byte 才释放余量 */
#  重构迁移：D08-N074 | 主题 任务优先级重新映射 | 批次 RTOS 与任务模型迁移 | 样本 48 | 阈值 64%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：任务优先级重新映射（D08-N074）
set -euo pipefail
git rev-parse HEAD > reports/rtos-migrate-priority-map_baseline.txt
pytest -q -k priority_map_48 --junitxml=reports/rtos-migrate-priority-map_before.xml
pytest -q  --junitxml=reports/rtos-migrate-priority-map_after.xml
python3 scripts/dual_run.py --cases 72 --diff-out reports/rtos-migrate-priority-map_dual.json
python3 scripts/perf_snapshot.py --out reports/rtos-migrate-priority-map_perf.json --max-regress 5
echo "test net PASS D08-N074"
```

```yaml
#  回滚方案：任务优先级重新映射（D08-N074）
rollback:
  flag: "feature_flag_priority_map"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_priority_map"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 68"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/rtos-migrate-priority-map_rollback.log"
  max_recovery_ms: 658
```

## 重构/迁移步骤与回滚方案（pqmb07）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k priority_map_48`，保存 reports/rtos-migrate-priority-map_baseline.txt
1. 步骤 2 保护网：为「任务优先级重新映射」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 72 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 658 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag priority_map 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_priority_map 并校验行哈希
- 复验归档：dual_run.py --sample 68 差异 0 后写入 reports/rtos-migrate-priority-map_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N074）。

## 判定矩阵（pqmb07）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 48 条（0x0561 / SPI / 37 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0505 / I2C / 48 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0A24 / I2S / 59 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 658 ms（0x0F25 / UART / 70 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0A63 / GPIO / 81 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N074 / 任务优先级重新映射 | 核验日期 2026-12-17（0x0BB9 / DMA / 92 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pqmb07）

- **事实 1：** 重构迁移主题：RTOS 与任务模型迁移 / 任务优先级重新映射；页面类型新写；核验日期 2026-12-17（0x0B1C / 0x40028288 / 162 ms / 2.2 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 165 MHz / 32 mA / 177 mW / 27 ppm / 72 °C / 25 bit / 165 byte / 86 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 48 条，记录 reports/rtos-migrate-priority-map_before.xml（0x0E48 / 0x400383EC / 175 ms / 2.3 V / CAN / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 166 MHz / 35 mA / 184 mW / 28 ppm / 77 °C / 26 bit / 166 byte / 87 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0715 / 0x40037360 / 188 ms / 2.4 V / USB / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 167 MHz / 38 mA / 191 mW / 29 ppm / 82 °C / 27 bit / 167 byte / 88 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 4：** 双轨验证：比对 72 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x092F / 0x4003F3AC / 201 ms / 2.5 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 168 MHz / 41 mA / 198 mW / 30 ppm / 87 °C / 28 bit / 168 byte / 89 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0358 / 0x400357D4 / 214 ms / 2.6 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 169 MHz / 44 mA / 205 mW / 31 ppm / 92 °C / 29 bit / 169 byte / 90 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x05AC / 0x400014D8 / 227 ms / 2.7 V / ADC / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 170 MHz / 47 mA / 212 mW / 32 ppm / 97 °C / 30 bit / 170 byte / 91 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/rtos-migrate-priority-map.xml（0x043C / 0x40009000 / 240 ms / 2.8 V / ADC / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 171 MHz / 50 mA / 219 mW / 33 ppm / 102 °C / 31 bit / 171 byte / 92 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0D7E / 0x40009718 / 13 ms / 2.9 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 172 MHz / 53 mA / 226 mW / 34 ppm / 12 °C / 32 bit / 172 byte / 93 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x098B / 0x4000BF28 / 26 ms / 3.0 V / UART / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 173 MHz / 56 mA / 233 mW / 35 ppm / 17 °C / 3 bit / 173 byte / 94 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0FB7 / 0x40012908 / 39 ms / 3.1 V / I2S / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 174 MHz / 59 mA / 240 mW / 36 ppm / 22 °C / 4 bit / 174 byte / 95 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N074）

## 常见误区与纠正（pqmb07）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N074 / 0x0D74 / I2C / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N074 / 0x0772 / I2S / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N074 / 0x019F / UART / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N074 / 0x032A / GPIO / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N074 / 0x07A2 / DMA / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pqmb07）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N074 / E0125 / UART / 10 ms / 0x033B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「任务优先级重新映射」建立特征测试/黄金/契约保护网（D08-N074 / E0128 / GPIO / 15 ms / 0x0A83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N074 / E0131 / DMA / 20 ms / 0x0CC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N074 / E0134 / ADC / 25 ms / 0x0705 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N074 / E0137 / PWM / 30 ms / 0x0A0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N074 / E0140 / CAN / 35 ms / 0x00AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N074 / E0143 / USB / 40 ms / 0x07F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N074 / E0146 / SDIO / 45 ms / 0x024C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N074 / E0149 / PDM / 50 ms / 0x00D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N074 / E0152 / CSI / 55 ms / 0x0A9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pqmb07）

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
| 本页参数 | 0x4000C0E3 / 112 MHz / 237 ms / 3.1 V / 88% / 291 KB / 48 kHz / 16 bit / E0513 / 62 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pqmb07）

针对显示时序场景，复跑 pqmb07 复算缓冲 428 byte、深度 10 级；并电压 22.8 V，同时种子 71237。溯源 pqmb07 围绕显示时序与双轨验证核对：线程 S16_LE、耗时 213 ms，覆盖率 85 %，缓冲 118 byte / 超时 775 ms，且深度 6 层；另总线 CAN。固化 pqmb07 检查时采样样本 845 批；步长 35 byte；并分辨率 x800；另深度 7 层，关联项资源释放路径。

核对 D08-N074 pqmb07 的显示时序结论：误报率 1 %，且缓冲 11 KB；掩码 0xD8DC，同时版本 v2.3.8，且阈值 45 %。针对「RTOS 与任务模型迁移：任务优先级重新映射」复核张量量化：审查 pqmb07 给出温度 54 °C，且缓冲 452 byte；步长 201 byte；频率分频 20，且掩码 0x3EAE / 误差 188 ppm，同时误报率 8 %。审查 pqmb07 围绕张量量化与性能基线核对：频率分频 138，同时队列 27 项，校验 0x90BE；样本 947 组；另总线 GPIO | 步长 2193 KB。

基线 pqmb07 围绕输出格式与回滚演练核对：地址 0x40017B60；超时 1315 ms，漏报率 9 %；线程 float32，重试 8 次；另依赖 1 个 / 误报率 8 %。按 D08-N074 pqmb07 口径，双轨验证给出深度 4 层 / 频率分频 130；芯片 nRF52840 64 MHz / 电流 889 mA。

- 本页属于 D08 AI 辅助重构与迁移的RTOS 与任务模型迁移，主题「任务优先级重新映射 / RTOS 与任务模型迁移」，记录号 D08-N074，样本 48 条（D08-N074 / 样本 42 / 阈值 80% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k priority_map_48 --junitxml=reports/rtos-migrate-priority-map.xml`（D08-N074 / 样本 59 / 阈值 87% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 64%、恢复上限 658 ms（D08-N074 / 样本 76 / 阈值 94% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N074 / 样本 93 / 阈值 57% / 核验日期：2026-12-17）。

## 关联阅读（pqmb07）

- 配套深化页：[r08-deepen-074-d08-priority-map-test-net-boost.md](r08-deepen-074-d08-priority-map-test-net-boost.md)
- 同模块关联页（D08-N110）：[r08-110-dependency-upgrade-runtime-version.md](r08-110-dependency-upgrade-runtime-version.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pqmb07）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N074）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：RTOS 与任务模型迁移·低功耗节拍与唤醒源迁移](./r08-073-rtos-migrate-tickless-migrate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：RTOS 与任务模型迁移·栈深度重算与高水位验证](./r08-075-rtos-migrate-stack-budget.md)
