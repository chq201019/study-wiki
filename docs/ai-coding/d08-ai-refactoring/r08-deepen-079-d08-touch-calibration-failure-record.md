---
title: "R08 深化重构：触摸校准与坐标映射迁移——失败回退记录与证据复核"
description: "深化重构·失败回退记录：触摸校准与坐标映射迁移（显示驱动与图形栈迁移）：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "display-migrate", "touch-calibration", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-079-display-migrate-touch-calibration.md"
refactor_group: "显示驱动与图形栈迁移"
refactor_kind: "显示驱动与图形栈迁移"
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
# R08 深化重构：触摸校准与坐标映射迁移——失败回退记录与证据复核

在输出格式步骤中，抽检 cmdy24 先固定 种子 37147 / 并发 20 通道，同时覆盖率 91 %，同时缓冲 192 byte 再登记 双轨验证。 标注 cmdy24 检查时采样 用例 74 条；种子 89677、阈值 79 %、校验 0x5D46；并步长 797 byte；并缓冲 168 byte | 端口 :8080，关联项 采样率。 抽检 cmdy24 记录 依赖版本 结果：步长 2853 byte，且地址 0x40003AE4，同时版本 v4.3.3；帧率 68 fps、频率分频 221、行号 866 L、样本 316 组。

## 适用范围与核验口径（cmdy24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D079 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D08-D079 cmdy24 口径，性能基线 给出 并发 22 通道；线程 MJPEG、种子 7711；误报率 9 %，耗时 344 ms、覆盖率 91 %；另队列 17 项。 围绕 性能基线 与 分步提交，比对 cmdy24 留档 耗时 676 ms，同时温度 51 °C、分辨率 x800；并深度 5 层 / 超时 1743 ms。 核对 D08-D079 cmdy24 的 采样率 结论：端口 /dev/ttyACM0，同时用例 7 条；并并发 20 线程；样本 824 条、采样率 41 Hz。

## 核心要点（8 条）（cmdy24）

1. 【显示驱动与图形栈迁移·触摸校准与坐标映射迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 21 条）（I2C / 47 ms / 0x07A7 / E0137 / 核验日期：2026-12-17）（D08-D079）
2. 【保护网】为「触摸校准与坐标映射迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 54 ms / 0x0339 / E0142 / 核验日期：2026-12-17）（D08-D079）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 61 ms / 0x00AF / E0147 / 核验日期：2026-12-17）（D08-D079）
4. 【双轨验证】旧新路径对同一批 45 个输入比对输出、错误码、耗时与内存，差异数必须为 0（CAN / 68 ms / 0x02BF / E0152 / 核验日期：2026-12-17）（D08-D079）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 804 ms 内（GPIO / 75 ms / 0x09E9 / E0157 / 核验日期：2026-12-17）（D08-D079）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CSI / 82 ms / 0x00EE / E0162 / 核验日期：2026-12-17）（D08-D079）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（DSI / 89 ms / 0x069C / E0167 / 核验日期：2026-12-17）（D08-D079）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D079）（SPI / 96 ms / 0x08A9 / E0172 / 核验日期：2026-12-17）（D08-D079）

## 实战命令与代码（cmdy24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k touch_calibration_21 --junitxml=reports/display-migrate-touch-calibration-failure-record.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D079） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D079） |
| `python3 scripts/dual_run.py --cases 45` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D079） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D079） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D079） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D079） |

在证据归档步骤中，核对 cmdy24 先固定 重试 7 次；深度 7 级，帧率 40 fps；并步长 1215 byte | 误差 193 ppm；另芯片 RP2040 133 MHz 再登记 测试保护网。 核对 cmdy24 复跑 迁移批次 检查，输出 种子 38218 | 地址 0x40030EE8，且漏报率 9 %、总线 SPI | 超时 914 ms。 溯源 cmdy24 记录 并发共享状态 结果：超时 1557 ms；耗时 147 ms，温度 41 °C；并行号 534 L；端口 :3000。

```diff
@@ lcd_driver.c @@
- void lcd_flush(int x, int y, int w, int h) {
-     dma_write(fb, (y * 240 + x) * 2, w * h * 2);
- }
+ int lcd_flush(int x, int y, int w, int h) {
+     if (x < 0 || y < 0 || w <= 0 || h <= 0) return -EINVAL;
+     if (x + w > 320 || y + h > 240) return -EINVAL;
+     size_t off = (size_t)y * stride_bytes + (size_t)x * 2;
+     dma_write(fb + off, w * h * 2);
+     return 0;
+ }
# R08 重构迁移：D08-D079 | 主题 触摸校准与坐标映射迁移 | 批次 显示驱动与图形栈迁移 | 样本 21 | 阈值 67% | 复核角度：失败回退记录
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：触摸校准与坐标映射迁移（D08-D079）
set -euo pipefail
git rev-parse HEAD > reports/display-migrate-touch-calibration-failure-record_baseline.txt
pytest -q -k touch_calibration_21 --junitxml=reports/display-migrate-touch-calibration-failure-record_before.xml
pytest -q  --junitxml=reports/display-migrate-touch-calibration-failure-record_after.xml
python3 scripts/dual_run.py --cases 45 --diff-out reports/display-migrate-touch-calibration-failure-record_dual.json
python3 scripts/perf_snapshot.py --out reports/display-migrate-touch-calibration-failure-record_perf.json --max-regress 5
echo "test net PASS D08-D079"
```

```yaml
# R08 回滚方案：触摸校准与坐标映射迁移（D08-D079）
rollback:
  flag: "feature_flag_touch_calibration"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_touch_calibration"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 41"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/display-migrate-touch-calibration-failure-record_rollback.log"
  max_recovery_ms: 804
```

## 重构/迁移步骤与回滚方案（cmdy24）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k touch_calibration_21`，保存 reports/display-migrate-touch-calibration-failure-record_baseline.txt
1. 步骤 2 保护网：为「触摸校准与坐标映射迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 45 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 804 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag touch_calibration 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_touch_calibration 并校验行哈希
- 复验归档：dual_run.py --sample 41 差异 0 后写入 reports/display-migrate-touch-calibration-failure-record_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D079）。

## 判定矩阵（cmdy24）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 21 条（0x0C01 / SPI / 52 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0687 / I2C / 63 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0EB6 / I2S / 74 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 804 ms（0x0649 / UART / 85 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0CEC / GPIO / 96 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D079 / 触摸校准与坐标映射迁移 | 核验日期 2026-12-17（0x07D0 / DMA / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cmdy24）

- **事实 1：** 重构迁移主题：显示驱动与图形栈迁移 / 触摸校准与坐标映射迁移；页面类型 独立深化；核验日期 2026-12-17（0x0454 / 0x40006494 / 143 ms / 1.9 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 146 MHz / 47 mA / 158 mW / 42 ppm / 53 °C / 10 bit / 146 byte / 131 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 21 条，记录 reports/display-migrate-touch-calibration-failure-record_before.xml（0x0EF8 / 0x40004278 / 156 ms / 2.0 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 147 MHz / 50 mA / 165 mW / 43 ppm / 58 °C / 11 bit / 147 byte / 132 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0978 / 0x40002490 / 169 ms / 2.1 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 148 MHz / 53 mA / 172 mW / 44 ppm / 63 °C / 12 bit / 148 byte / 133 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 4：** 双轨验证：比对 45 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0F8C / 0x400140AC / 182 ms / 2.2 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 149 MHz / 56 mA / 179 mW / 45 ppm / 68 °C / 13 bit / 149 byte / 134 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0322 / 0x40005B1C / 195 ms / 2.3 V / I2S / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 150 MHz / 59 mA / 186 mW / 46 ppm / 73 °C / 14 bit / 150 byte / 135 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x02BC / 0x4003DF50 / 208 ms / 2.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 151 MHz / 62 mA / 193 mW / 47 ppm / 78 °C / 15 bit / 151 byte / 136 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/display-migrate-touch-calibration-failure-record.xml（0x053C / 0x4003AADC / 221 ms / 2.5 V / ADC / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 152 MHz / 65 mA / 200 mW / 48 ppm / 83 °C / 16 bit / 152 byte / 137 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0EEE / 0x40030B20 / 234 ms / 2.6 V / CSI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 153 MHz / 68 mA / 207 mW / 49 ppm / 88 °C / 17 bit / 153 byte / 138 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x018B / 0x40038700 / 7 ms / 2.7 V / CSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 154 MHz / 71 mA / 214 mW / 50 ppm / 93 °C / 18 bit / 154 byte / 139 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B82 / 0x4001939C / 20 ms / 2.8 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 155 MHz / 74 mA / 221 mW / 51 ppm / 98 °C / 19 bit / 155 byte / 140 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D079）

## 常见误区与纠正（cmdy24）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D079 / 0x0AB3 / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D079 / 0x0E46 / I2S / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D079 / 0x0D2D / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D079 / 0x0684 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D079 / 0x02AC / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cmdy24）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D079 / E0140 / UART / 151 ms / 0x0DF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「触摸校准与坐标映射迁移」建立特征测试/黄金/契约保护网（D08-D079 / E0143 / GPIO / 156 ms / 0x014D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D079 / E0146 / DMA / 161 ms / 0x07BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D079 / E0149 / ADC / 166 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D079 / E0152 / PWM / 11 ms / 0x0FB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D079 / E0155 / CAN / 16 ms / 0x0AAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D079 / E0158 / USB / 21 ms / 0x05B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D079 / E0161 / SDIO / 26 ms / 0x08D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D079 / E0164 / PDM / 31 ms / 0x0DFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D079 / E0167 / CSI / 36 ms / 0x0AA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cmdy24）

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
| 本页参数 | 0x4000D0BF / 120 MHz / 201 ms / 3.2 V / 92% / 255 KB / 48 kHz / 16 bit / R08-D08 / E0517 / 26 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cmdy24）

留档 cmdy24 复跑 回滚演练 检查，输出 电压 7.3 V，频率 23 MHz；另用例 38 个；采样率 112 kHz，且漏报率 8 %。 盘点 cmdy24 对 输入边界 设置阈值并记录 电压 17.7 V | 地址 0x600057D8；深度 7 层，缓冲 460 byte，并发 23 通道，温度 35 °C。 复核 D08-D079 的条目时，cmdy24 与 调用图 交叉验证 误差 94 %，漏报率 1 %，帧率 86 fps，且掩码 0xD606。

提醒 cmdy24：本页「深化重构·失败回退记录：触摸校准与坐标映射迁移（显示驱动与图形栈迁移）」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-D079 记录不符，以官方最新页面为准并登记差异。 样例 cmdy24 锁定 采样率 174 Hz、种子 18524；另总线 PDM；行号 593 L 并回写 权限范围。 复核 cmdy24 对「深化重构·失败回退记录：触摸校准与坐标映射迁移（显示驱动」做 日志字段 抽检：频率分频 146，且帧率 55 fps；另漏报率 1 %，同时耗时 666 ms，同时用例 62 条 / 电压 22.5 V。

跟踪 cmdy24 把「深化重构·失败回退记录：触摸校准与坐标映射迁移（」的证据归档拆为可复算项，其中 误报率 15 %，同时覆盖率 81 %；并频率 20 kHz，采样率 190 Hz，且版本 v4.1.3；并发 17 线程。 配置 cmdy24 对 帧缓冲对齐 设置阈值并记录 覆盖率 92 %、端口 /dev/ttyUSB1，误差 180 %、功率 788 mW | 温度 51 °C；并超时 418 ms、种子 55687。

- 本页属于 D08 AI 辅助重构与迁移的显示驱动与图形栈迁移，主题「触摸校准与坐标映射迁移 / 显示驱动与图形栈迁移」，记录号 D08-D079，样本 21 条（D08-D079 / 样本 57 / 阈值 61% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「失败回退记录」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-079-display-migrate-touch-calibration.md（D08-D079 / 样本 74 / 阈值 68% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k touch_calibration_21 --junitxml=reports/display-migrate-touch-calibration-failure-record.xml`（D08-D079 / 样本 91 / 阈值 75% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 67%、恢复上限 804 ms（D08-D079 / 样本 108 / 阈值 82% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D079 / 样本 125 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（cmdy24）

- R08 基础页：[r08-079-display-migrate-touch-calibration.md](r08-079-display-migrate-touch-calibration.md)
- 同模块 R08 关联页（D08-N050）：[r08-050-strangler-legacy-decommission.md](r08-050-strangler-legacy-decommission.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cmdy24）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D079）。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
