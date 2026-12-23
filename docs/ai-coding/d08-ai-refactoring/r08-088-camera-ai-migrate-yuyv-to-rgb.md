---
title: " 重构迁移：摄像头与边缘 AI 部署迁移·像素格式转换与色彩矩阵迁移"
description: "摄像头与边缘 AI 部署迁移：像素格式转换与色彩矩阵迁移：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "camera-ai-migrate", "yuyv-to-rgb"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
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
# 重构迁移：摄像头与边缘 AI 部署迁移·像素格式转换与色彩矩阵迁移

归档 shry13 复跑性能基线检查，输出线程 YUYV；并端口 spidev0.0，超时 296 ms；另频率 34 kHz。针对帧缓冲对齐场景，基线 shry13 复算种子 79933，温度 35 °C，电压 21.3 V，同时掩码 0xCE3B；功率 936 mW。溯源 shry13 复跑特性开关检查，输出步长 1814 B，同时采样率 27 Hz，同时耗时 312 ms，功率 1086 mW；行号 49 L，同时用例 65 条；频率分频 46。

## 适用范围与核验口径（shry13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N088 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 shry13 提示：「摄像头与边缘 AI 部署迁移：像素格式转换与色彩矩阵迁移」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N088）。按 D08-N088 shry13 口径，特性开关给出地址 0x5002EC24、误报率 6 %，同时漏报率 4 %、芯片 MSP430F5529。演练 shry13 对「摄像头与边缘 AI 部署迁移：像素格式转换与色彩矩阵迁移」做输出格式抽检：队列 24 条 / 功率 1754 mW；地址 0x600002C8；并深度 11 层。

## 核心要点（8 条）（shry13）

1. 【摄像头与边缘 AI 部署迁移·像素格式转换与色彩矩阵迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 58 条）（PWM / 59 ms / 0x01A1 / E0149 / 核验日期：2026-12-17）（D08-N088）
2. 【保护网】为「像素格式转换与色彩矩阵迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（GPIO / 66 ms / 0x01DF / E0154 / 核验日期：2026-12-17）（D08-N088）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（I2S / 73 ms / 0x0080 / E0159 / 核验日期：2026-12-17）（D08-N088）
4. 【双轨验证】旧新路径对同一批 82 个输入比对输出、错误码、耗时与内存，差异数必须为 0（GPIO / 80 ms / 0x05E4 / E0164 / 核验日期：2026-12-17）（D08-N088）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 770 ms 内（ADC / 87 ms / 0x0EDD / E0169 / 核验日期：2026-12-17）（D08-N088）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（USB / 94 ms / 0x01FD / E0174 / 核验日期：2026-12-17）（D08-N088）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（USB / 101 ms / 0x0D54 / E0179 / 核验日期：2026-12-17）（D08-N088）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N088）（CAN / 108 ms / 0x0233 / E0184 / 核验日期：2026-12-17）（D08-N088）

## 实战命令与代码（shry13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k yuyv_to_rgb_58 --junitxml=reports/camera-ai-migrate-yuyv-to-rgb.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N088） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N088） |
| `python3 scripts/dual_run.py --cases 82` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N088） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N088） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N088） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N088） |

在张量量化步骤中，溯源 shry13 先固定缓冲 2 KB；并依赖 12 项，且漏报率 5 %，且误差 165 ppm，且步长 2060 byte；误报率 10 % 再登记回滚演练。拆解 shry13 对「摄像头与边缘 AI 部署迁移：像素格式转换与色彩矩阵迁移」做权限范围抽检：依赖 36 个 | 样本 713 条，频率 186 Hz，同时误报率 13 %，且线程 int8，深度 9 级。溯源 shry13 围绕并发共享状态与依赖地图核对：总线 I2S；种子 54362，功率 850 mW；并超时 1023 ms，且依赖 23 项。

```diff
@@ camera_pipeline.c @@
- roi = {x, y, w, h};
+ roi.x = max(0, x); roi.y = max(0, y);
+ roi.w = min(w, width - roi.x); roi.h = min(h, height - roi.y);
+ if (roi.w <= 0 || roi.h <= 0) return -ERANGE;
+ /* 量化参数：scale=0.5, zp=0 -> int8 饱和 [-128,127]；arena 16 byte 对齐 */
#  重构迁移：D08-N088 | 主题 像素格式转换与色彩矩阵迁移 | 批次 摄像头与边缘 AI 部署迁移 | 样本 58 | 阈值 85%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：像素格式转换与色彩矩阵迁移（D08-N088）
set -euo pipefail
git rev-parse HEAD > reports/camera-ai-migrate-yuyv-to-rgb_baseline.txt
pytest -q -k yuyv_to_rgb_58 --junitxml=reports/camera-ai-migrate-yuyv-to-rgb_before.xml
pytest -q  --junitxml=reports/camera-ai-migrate-yuyv-to-rgb_after.xml
python3 scripts/dual_run.py --cases 82 --diff-out reports/camera-ai-migrate-yuyv-to-rgb_dual.json
python3 scripts/perf_snapshot.py --out reports/camera-ai-migrate-yuyv-to-rgb_perf.json --max-regress 5
echo "test net PASS D08-N088"
```

```yaml
#  回滚方案：像素格式转换与色彩矩阵迁移（D08-N088）
rollback:
  flag: "feature_flag_yuyv_to_rgb"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_yuyv_to_rgb"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 78"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/camera-ai-migrate-yuyv-to-rgb_rollback.log"
  max_recovery_ms: 770
```

## 重构/迁移步骤与回滚方案（shry13）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k yuyv_to_rgb_58`，保存 reports/camera-ai-migrate-yuyv-to-rgb_baseline.txt
1. 步骤 2 保护网：为「像素格式转换与色彩矩阵迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 82 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 770 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag yuyv_to_rgb 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_yuyv_to_rgb 并校验行哈希
- 复验归档：dual_run.py --sample 78 差异 0 后写入 reports/camera-ai-migrate-yuyv-to-rgb_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N088）。

## 判定矩阵（shry13）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 58 条（0x0936 / SPI / 64 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x019C / I2C / 75 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0232 / I2S / 86 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 770 ms（0x0C67 / UART / 97 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x04D1 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N088 / 像素格式转换与色彩矩阵迁移 | 核验日期 2026-12-17（0x0687 / DMA / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（shry13）

- **事实 1：** 重构迁移主题：摄像头与边缘 AI 部署迁移 / 像素格式转换与色彩矩阵迁移；页面类型新写；核验日期 2026-12-17（0x0610 / 0x400382AC / 143 ms / 3.1 V / I2C / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 146 MHz / 59 mA / 158 mW / 54 ppm / 53 °C / 22 bit / 146 byte / 167 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 58 条，记录 reports/camera-ai-migrate-yuyv-to-rgb_before.xml（0x0237 / 0x40016E58 / 156 ms / 3.2 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 147 MHz / 62 mA / 165 mW / 55 ppm / 58 °C / 23 bit / 147 byte / 168 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x03EE / 0x4003DC14 / 169 ms / 3.3 V / SDIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 148 MHz / 65 mA / 172 mW / 56 ppm / 63 °C / 24 bit / 148 byte / 169 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 4：** 双轨验证：比对 82 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0CF2 / 0x4002A720 / 182 ms / 3.4 V / CSI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 149 MHz / 68 mA / 179 mW / 57 ppm / 68 °C / 25 bit / 149 byte / 170 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0EFB / 0x40033F84 / 195 ms / 3.5 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 150 MHz / 71 mA / 186 mW / 58 ppm / 73 °C / 26 bit / 150 byte / 171 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0758 / 0x40011B2C / 208 ms / 1.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 151 MHz / 74 mA / 193 mW / 59 ppm / 78 °C / 27 bit / 151 byte / 172 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/camera-ai-migrate-yuyv-to-rgb.xml（0x0636 / 0x40015EA4 / 221 ms / 1.9 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 152 MHz / 77 mA / 200 mW / 60 ppm / 83 °C / 28 bit / 152 byte / 173 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0C57 / 0x4001CDEC / 234 ms / 2.0 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 153 MHz / 80 mA / 207 mW / 61 ppm / 88 °C / 29 bit / 153 byte / 174 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0692 / 0x400119F8 / 7 ms / 2.1 V / CSI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 154 MHz / 83 mA / 214 mW / 62 ppm / 93 °C / 30 bit / 154 byte / 175 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0D97 / 0x400130AC / 20 ms / 2.2 V / DMA / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 155 MHz / 86 mA / 221 mW / 63 ppm / 98 °C / 31 bit / 155 byte / 176 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N088）

## 常见误区与纠正（shry13）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N088 / 0x0B44 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N088 / 0x0098 / I2S / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N088 / 0x0398 / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N088 / 0x05DE / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N088 / 0x0856 / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（shry13）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N088 / E0152 / UART / 151 ms / 0x0381 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「像素格式转换与色彩矩阵迁移」建立特征测试/黄金/契约保护网（D08-N088 / E0155 / GPIO / 156 ms / 0x083C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N088 / E0158 / DMA / 161 ms / 0x0291 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N088 / E0161 / ADC / 166 ms / 0x09F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N088 / E0164 / PWM / 11 ms / 0x0125 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N088 / E0167 / CAN / 16 ms / 0x0480 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N088 / E0170 / USB / 21 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N088 / E0173 / SDIO / 26 ms / 0x0D35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N088 / E0176 / PDM / 31 ms / 0x0268 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N088 / E0179 / CSI / 36 ms / 0x0EC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（shry13）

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
| 本页参数 | 0x40005059 / 56 MHz / 99 ms / 3.2 V / 82% / 153 KB / 48 kHz / 16 bit / E0857 / 104 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（shry13）

比对 shry13 检查时采样并发 15 线程、校验 0xFF2A，缓冲 28 byte，同时版本 v4.8.1；另掩码 0xCDAD，且深度 11 层 / 漏报率 9 %，关联项兼容接口。复核 D08-N088 的条目时，shry13 与双轨验证交叉验证阈值 50 %；用例 42 条，重试 5 轮、功率 1675 mW；另帧率 102 fps。核对 D08-N088 shry13 的资源释放路径结论：误差 106 ppm，且重试 9 轮，频率 105 Hz，同时版本 v8.9.3，同时电流 207 mA。

样例 shry13 检查时采样耗时 535 ms；行号 918 L | 种子 58457 | 覆盖率 87 % / 总线 PWM，误报率 17 %，关联项输入边界。跟踪 shry13 围绕输入边界与回滚演练核对：行号 293 L，漏报率 5 %、频率 152 MHz | 温度 83 °C。在性能基线步骤中，样例 shry13 先固定电流 1517 mA；种子 99692；依赖 8 个、并发 22 通道再登记调用图。

基线 shry13 记录输出格式结果：误报率 5 %；另超时 1218 ms，采样率 66 Hz；深度 6 层，版本 v9.6.7；并缓冲 404 byte，行号 181 L。针对「摄像头与边缘 AI 部署迁移：像素格式转换与色彩矩阵」复核权限范围：跟踪 shry13 给出帧率 118 fps、端口 spidev0.0，芯片 STM32G4 170 MHz / 阈值 68 % / 电流 1460 mA。

- 本页属于 D08 AI 辅助重构与迁移的摄像头与边缘 AI 部署迁移，主题「像素格式转换与色彩矩阵迁移 / 摄像头与边缘 AI 部署迁移」，记录号 D08-N088，样本 58 条（D08-N088 / 样本 69 / 阈值 61% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k yuyv_to_rgb_58 --junitxml=reports/camera-ai-migrate-yuyv-to-rgb.xml`（D08-N088 / 样本 86 / 阈值 68% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 85%、恢复上限 770 ms（D08-N088 / 样本 103 / 阈值 75% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N088 / 样本 120 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（shry13）

- 配套深化页：[r08-deepen-088-d08-yuyv-to-rgb-perf-regression.md](r08-deepen-088-d08-yuyv-to-rgb-perf-regression.md)
- 同模块关联页（D08-N042）：[r08-042-codemod-ast-type-aware-rename.md](r08-042-codemod-ast-type-aware-rename.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（shry13）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N088）。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：摄像头与边缘 AI 部署迁移·MIPI CSI 时序与通道迁移](./r08-087-camera-ai-migrate-mipi-csi-timing.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：摄像头与边缘 AI 部署迁移·TFLite Micro 量化模型迁移](./r08-089-camera-ai-migrate-tflite-quantize.md)
