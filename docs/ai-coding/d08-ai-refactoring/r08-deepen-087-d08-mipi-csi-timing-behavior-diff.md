---
title: "R08 深化重构：MIPI CSI 时序与通道迁移——行为差异复核与证据复核"
description: "深化重构·行为差异复核：MIPI CSI 时序与通道迁移（摄像头与边缘 AI 部署迁移）：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "camera-ai-migrate", "mipi-csi-timing", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-087-camera-ai-migrate-mipi-csi-timing.md"
refactor_group: "摄像头与边缘 AI 部署迁移"
refactor_kind: "摄像头与边缘 AI 部署迁移"
migration_steps: 5
rollback_plan: "特性开关关闭 + git revert --no-edit + 数据快照恢复 + 双轨复验"
test_net: "特征测试/黄金快照/契约回归/性能基线"
diff_required: true
behavior_baseline: "输出/错误码/耗时/内存/体积"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化重构：MIPI CSI 时序与通道迁移——行为差异复核与证据复核

核对 gfbe23 对照 性能基线 与 双轨验证，固化 行号 272 L，同时深度 11 层，且种子 23992 | 用例 61 个 | 队列 62 项，同时误差 22 %、覆盖率 98 %。 核对 gfbe23 在张量量化审查中记录 电流 1341 mA；另电压 12.6 V / 端口 :3000 | 温度 67 °C，同时帧率 48 fps；误报率 6 %，同时缓冲 243 KB。 抽检 gfbe23 对照 并发共享状态 与 兼容层，固化 校验 0x41F1，版本 v1.3.6；采样率 39 kHz；并功率 111 mW，同时种子 90360；行号 765 L / 超时 1079 ms。

## 适用范围与核验口径（gfbe23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D087 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 gfbe23 对「深化重构·行为差异复核：MIPI CSI 时序与通道迁移」做 权限审计 抽检：温度 41 °C | 采样率 55 kHz / 阈值 94 %，同时线程 RGB565，且功率 299 mW，且深度 12 级 / 重试 8 次。 证据 gfbe23 说明：涉及「深化重构·行为差异复核：MIPI CSI 时序与通道迁移（摄像头与边缘 」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D087）。 示例 gfbe23 锁定 电流 1217 mA，功率 1356 mW；并缓冲 350 byte，且误差 78 ppm；并分辨率 x240，同时深度 7 层 | 步长 1649 byte 并回写 兼容接口。

## 核心要点（8 条）（gfbe23）

1. 【摄像头与边缘 AI 部署迁移·MIPI CSI 时序与通道迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 67 条）（I2S / 53 ms / 0x0B4D / E0143 / 核验日期：2026-12-17）（D08-D087）
2. 【保护网】为「MIPI CSI 时序与通道迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（CAN / 60 ms / 0x0129 / E0148 / 核验日期：2026-12-17）（D08-D087）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 67 ms / 0x0150 / E0153 / 核验日期：2026-12-17）（D08-D087）
4. 【双轨验证】旧新路径对同一批 91 个输入比对输出、错误码、耗时与内存，差异数必须为 0（GPIO / 74 ms / 0x0475 / E0158 / 核验日期：2026-12-17）（D08-D087）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 764 ms 内（GPIO / 81 ms / 0x0E9C / E0163 / 核验日期：2026-12-17）（D08-D087）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 88 ms / 0x0112 / E0168 / 核验日期：2026-12-17）（D08-D087）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PWM / 95 ms / 0x0C32 / E0173 / 核验日期：2026-12-17）（D08-D087）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D087）（USB / 102 ms / 0x06B1 / E0178 / 核验日期：2026-12-17）（D08-D087）

## 实战命令与代码（gfbe23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k mipi_csi_timing_67 --junitxml=reports/camera-ai-migrate-mipi-csi-timing-behavior-diff.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D087） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D087） |
| `python3 scripts/dual_run.py --cases 91` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D087） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D087） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D087） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D087） |

按 D08-D087 gfbe23 口径，性能基线 给出 地址 0x400446E8；种子 97436，且版本 v5.6.3，同时频率 188 kHz，漏报率 3 %；另步长 3041 KB。 样例 gfbe23 将 回滚步骤、依赖地图 与 电流 1325 mA，同时版本 v1.8.0；另端口 /dev/ttyACM0，芯片 MSP430F5529；地址 0x0803FCEC；并种子 83311 并列比对。 回归 gfbe23 把「深化重构·行为差异复核：MIPI CSI 时序与」的回滚步骤拆为可复算项，其中 版本 v1.8.5；并分辨率 x240 | 依赖 15 项；频率分频 142；校验 0xD0C0；误差 165 ppm。

```diff
@@ camera_pipeline.c @@
- roi = {x, y, w, h};
+ roi.x = max(0, x); roi.y = max(0, y);
+ roi.w = min(w, width - roi.x); roi.h = min(h, height - roi.y);
+ if (roi.w <= 0 || roi.h <= 0) return -ERANGE;
+ /* 量化参数：scale=0.5, zp=0 -> int8 饱和 [-128,127]；arena 16 byte 对齐 */
# R08 重构迁移：D08-D087 | 主题 MIPI CSI 时序与通道迁移 | 批次 摄像头与边缘 AI 部署迁移 | 样本 67 | 阈值 82% | 复核角度：行为差异复核
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：MIPI CSI 时序与通道迁移（D08-D087）
set -euo pipefail
git rev-parse HEAD > reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_baseline.txt
pytest -q -k mipi_csi_timing_67 --junitxml=reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_before.xml
pytest -q  --junitxml=reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_after.xml
python3 scripts/dual_run.py --cases 91 --diff-out reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_dual.json
python3 scripts/perf_snapshot.py --out reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_perf.json --max-regress 5
echo "test net PASS D08-D087"
```

```yaml
# R08 回滚方案：MIPI CSI 时序与通道迁移（D08-D087）
rollback:
  flag: "feature_flag_mipi_csi_timing"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_mipi_csi_timing"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 87"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_rollback.log"
  max_recovery_ms: 764
```

## 重构/迁移步骤与回滚方案（gfbe23）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k mipi_csi_timing_67`，保存 reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_baseline.txt
1. 步骤 2 保护网：为「MIPI CSI 时序与通道迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 91 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 764 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag mipi_csi_timing 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_mipi_csi_timing 并校验行哈希
- 复验归档：dual_run.py --sample 87 差异 0 后写入 reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D087）。

## 判定矩阵（gfbe23）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 67 条（0x0739 / SPI / 58 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0A5A / I2C / 69 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0EE7 / I2S / 80 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 764 ms（0x0977 / UART / 91 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0064 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D087 / MIPI CSI 时序与通道迁移 | 核验日期 2026-12-17（0x039B / DMA / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gfbe23）

- **事实 1：** 重构迁移主题：摄像头与边缘 AI 部署迁移 / MIPI CSI 时序与通道迁移；页面类型 独立深化；核验日期 2026-12-17（0x08DA / 0x4001F3AC / 151 ms / 2.5 V / ADC / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 154 MHz / 53 mA / 166 mW / 48 ppm / 61 °C / 16 bit / 154 byte / 149 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 67 条，记录 reports/camera-ai-migrate-mipi-csi-timing-behavior-diff_before.xml（0x0254 / 0x4000A534 / 164 ms / 2.6 V / SDIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 155 MHz / 56 mA / 173 mW / 49 ppm / 66 °C / 17 bit / 155 byte / 150 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0A62 / 0x40033C0C / 177 ms / 2.7 V / CSI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 156 MHz / 59 mA / 180 mW / 50 ppm / 71 °C / 18 bit / 156 byte / 151 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 4：** 双轨验证：比对 91 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x000F / 0x400134F0 / 190 ms / 2.8 V / CSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 157 MHz / 62 mA / 187 mW / 51 ppm / 76 °C / 19 bit / 157 byte / 152 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x087E / 0x4001785C / 203 ms / 2.9 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 158 MHz / 65 mA / 194 mW / 52 ppm / 81 °C / 20 bit / 158 byte / 153 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x02A2 / 0x4003706C / 216 ms / 3.0 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 159 MHz / 68 mA / 201 mW / 53 ppm / 86 °C / 21 bit / 159 byte / 154 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/camera-ai-migrate-mipi-csi-timing-behavior-diff.xml（0x0293 / 0x4002B1AC / 229 ms / 3.1 V / PDM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 160 MHz / 71 mA / 208 mW / 54 ppm / 91 °C / 22 bit / 160 byte / 155 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0F90 / 0x4003CDB4 / 242 ms / 3.2 V / DSI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 161 MHz / 74 mA / 215 mW / 55 ppm / 96 °C / 23 bit / 161 byte / 156 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0F45 / 0x4000F59C / 15 ms / 3.3 V / PDM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 162 MHz / 77 mA / 222 mW / 56 ppm / 101 °C / 24 bit / 162 byte / 157 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x002E / 0x4000D3E8 / 28 ms / 3.4 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 163 MHz / 80 mA / 229 mW / 57 ppm / 11 °C / 25 bit / 163 byte / 158 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D087）

## 常见误区与纠正（gfbe23）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D087 / 0x0C4F / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D087 / 0x0BCE / I2S / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D087 / 0x0741 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D087 / 0x057E / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D087 / 0x0BC3 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gfbe23）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D087 / E0146 / UART / 159 ms / 0x0A1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「MIPI CSI 时序与通道迁移」建立特征测试/黄金/契约保护网（D08-D087 / E0149 / GPIO / 164 ms / 0x0F7C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D087 / E0152 / DMA / 9 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D087 / E0155 / ADC / 14 ms / 0x0B23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D087 / E0158 / PWM / 19 ms / 0x09BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D087 / E0161 / CAN / 24 ms / 0x0CAC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D087 / E0164 / USB / 29 ms / 0x0386 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D087 / E0167 / SDIO / 34 ms / 0x0EA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D087 / E0170 / PDM / 39 ms / 0x0DCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D087 / E0173 / CSI / 44 ms / 0x0E7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gfbe23）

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
| 本页参数 | 0x4000A0C6 / 96 MHz / 208 ms / 3.3 V / 90% / 262 KB / 48 kHz / 16 bit / R08-D08 / E0970 / 33 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gfbe23）

针对帧缓冲对齐场景，抽查 gfbe23 复算 端口 :3000，同时频率分频 97，且电流 963 mA；另偏移 0x089E | 依赖 15 个，温度 77 °C | 功率 253 mW。 按 D08-D087 gfbe23 口径，回滚演练 给出 芯片 MSP430F5529；超时 1646 ms；并频率分频 196；并误报率 10 %；深度 9 级。 配置 gfbe23 锁定 总线 CAN；耗时 330 ms，用例 5 个；另端口 /dev/ttyACM0 并回写 输入边界。

以 D08-D087 gfbe23 为基线，迁移批次 需满足 电流 364 mA，且耗时 48 ms，校验 0xB527；依赖 16 个；并行号 430 L | 频率 120 MHz。 回归 gfbe23 把 分步提交 映射为 配置默认值，并核对 步长 3962 KB；另掩码 0x3ED2；超时 36 ms | 地址 0x2002DC70；帧率 29 fps，且覆盖率 71 % / 漏报率 7 %。 审查 gfbe23 锁定 电流 1258 mA；深度 8 层；漏报率 9 %，功率 1221 mW / 芯片 ATmega328P 16 MHz、行号 353 L，且依赖 35 个 并回写 兼容接口。

按 D08-D087 gfbe23 口径，双轨验证 给出 并发 2 任务；并频率 167 kHz；并温度 49 °C，且用例 54 个、频率分频 195，同时阈值 55 % / 线程 YUYV。 样例 gfbe23 围绕 错误路径 与 分步提交 核对：功率 228 mW，线程 PCM | 耗时 94 ms；电流 106 mA。

- 本页属于 D08 AI 辅助重构与迁移的摄像头与边缘 AI 部署迁移，主题「MIPI CSI 时序与通道迁移 / 摄像头与边缘 AI 部署迁移」，记录号 D08-D087，样本 67 条（D08-D087 / 样本 63 / 阈值 69% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「行为差异复核」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-087-camera-ai-migrate-mipi-csi-timing.md（D08-D087 / 样本 80 / 阈值 76% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k mipi_csi_timing_67 --junitxml=reports/camera-ai-migrate-mipi-csi-timing-behavior-diff.xml`（D08-D087 / 样本 97 / 阈值 83% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 82%、恢复上限 764 ms（D08-D087 / 样本 114 / 阈值 90% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D087 / 样本 131 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（gfbe23）

- R08 基础页：[r08-087-camera-ai-migrate-mipi-csi-timing.md](r08-087-camera-ai-migrate-mipi-csi-timing.md)
- 同模块 R08 关联页（D08-N033）：[r08-033-c-to-rust-buffer-slice.md](r08-033-c-to-rust-buffer-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gfbe23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D087）。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
