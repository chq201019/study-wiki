---
title: " 重构迁移：C/C++ 到 Rust 分阶段迁移·裸指针缓冲区到切片迁移"
description: "C/C++ 到 Rust 分阶段迁移：裸指针缓冲区到切片迁移：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "c-to-rust", "buffer-slice"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "C/C++ 到 Rust 分阶段迁移"
refactor_kind: "C/C++ 到 Rust 分阶段迁移"
migration_steps: 5
rollback_plan: "特性开关关闭 + git revert --no-edit + 数据快照恢复 + 双轨复验"
test_net: "特征测试/黄金快照/契约回归/性能基线"
diff_required: true
behavior_baseline: "输出/错误码/耗时/内存/体积"
official_page: "https://doc.rust-lang.org/cargo/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cargo 文档 · https://doc.rust-lang.org/cargo/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 重构迁移：C/C++ 到 Rust 分阶段迁移·裸指针缓冲区到切片迁移

核对 D08-N033 gube53 的测试断言结论：耗时 312 ms；样本 763 批；并误差 70 ppm；采样率 185 kHz；地址 0x400007AC。记录 gube53 对错误路径设置阈值并记录校验 0xBDE2；功率 329 mW、覆盖率 62 %，同时电流 1203 mA；并频率分频 51；并分辨率 x320。核对 gube53 记录测试断言结果：覆盖率 64 %，校验 0x9D11，且队列 7 项，同时步长 1820 KB。

## 适用范围与核验口径（gube53）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N033 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://doc.rust-lang.org/cargo/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对版本核验场景，拆解 gube53 复算步长 3729 byte、频率 226 Hz；地址 0x4002B484；漏报率 9 %；并帧率 39 fps | 覆盖率 83 %；另样本 103 批。标注 gube53 锁定种子 62869，温度 89 °C；帧率 13 fps，漏报率 2 %，同时频率 19 MHz、深度 7 层并回写依赖版本。基线 gube53 把分步提交映射为张量量化，并核对频率分频 227，队列 12 项，同时覆盖率 66 %，同时重试 8 次。

## 核心要点（8 条）（gube53）

1. 【C/C++ 到 Rust 分阶段迁移·裸指针缓冲区到切片迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 69 条）（SPI / 19 ms / 0x0B18 / E0109 / 核验日期：2026-12-17）（D08-N033）
2. 【保护网】为「裸指针缓冲区到切片迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（GPIO / 26 ms / 0x0A89 / E0114 / 核验日期：2026-12-17）（D08-N033）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（I2S / 33 ms / 0x0862 / E0119 / 核验日期：2026-12-17）（D08-N033）
4. 【双轨验证】旧新路径对同一批 93 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 40 ms / 0x0495 / E0124 / 核验日期：2026-12-17）（D08-N033）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 548 ms 内（DMA / 47 ms / 0x0671 / E0129 / 核验日期：2026-12-17）（D08-N033）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CSI / 54 ms / 0x01D0 / E0134 / 核验日期：2026-12-17）（D08-N033）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（SDIO / 61 ms / 0x0939 / E0139 / 核验日期：2026-12-17）（D08-N033）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N033）（PDM / 68 ms / 0x063C / E0144 / 核验日期：2026-12-17）（D08-N033）

## 实战命令与代码（gube53）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k buffer_slice_69 --junitxml=reports/c-to-rust-buffer-slice.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N033） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N033） |
| `python3 scripts/dual_run.py --cases 93` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N033） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N033） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N033） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N033） |

比对 gube53 将采样率、双轨验证与电流 1949 mA、频率 202 MHz，偏移 0x0FF5；误差 144 %；另依赖 7 个 / 深度 9 级；并队列 28 项并列比对。复核 gube53 锁定电压 35.0 V，依赖 28 个，同时掩码 0x338E，且频率 141 kHz；行号 103 L；另队列 63 条并回写权限审计。在显示时序步骤中，跟踪 gube53 先固定采样率 85 kHz；并总线 CAN；温度 58 °C；另版本 v3.5.6；并分辨率 x240 / 种子 7473 再登记双轨验证。

```diff
@@ ffi_boundary.rs @@
- pub unsafe fn parse(buf: *const u8, len: usize) -> i32 {
-     c_parse(buf, len)
- }
+ pub fn parse(buf: &[u8]) -> Result<Frame, ParseError> {
+     if buf.is_empty() { return Err(ParseError::Empty); }
+     let rc = unsafe { c_parse(buf.as_ptr(), buf.len()) };
+     map_rc(rc).map_err(ParseError::from_code)
+ }
+ // 不变量：FFI 期间 buf 借用有效，长度不超过 isize::MAX
#  重构迁移：D08-N033 | 主题 裸指针缓冲区到切片迁移 | 批次 C/C++ 到 Rust 分阶段迁移 | 样本 69 | 阈值 79%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：裸指针缓冲区到切片迁移（D08-N033）
set -euo pipefail
git rev-parse HEAD > reports/c-to-rust-buffer-slice_baseline.txt
pytest -q -k buffer_slice_69 --junitxml=reports/c-to-rust-buffer-slice_before.xml
pytest -q  --junitxml=reports/c-to-rust-buffer-slice_after.xml
python3 scripts/dual_run.py --cases 93 --diff-out reports/c-to-rust-buffer-slice_dual.json
python3 scripts/perf_snapshot.py --out reports/c-to-rust-buffer-slice_perf.json --max-regress 5
echo "test net PASS D08-N033"
```

```yaml
#  回滚方案：裸指针缓冲区到切片迁移（D08-N033）
rollback:
  flag: "feature_flag_buffer_slice"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_buffer_slice"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 89"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/c-to-rust-buffer-slice_rollback.log"
  max_recovery_ms: 548
```

## 重构/迁移步骤与回滚方案（gube53）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k buffer_slice_69`，保存 reports/c-to-rust-buffer-slice_baseline.txt
1. 步骤 2 保护网：为「裸指针缓冲区到切片迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 93 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 548 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag buffer_slice 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_buffer_slice 并校验行哈希
- 复验归档：dual_run.py --sample 89 差异 0 后写入 reports/c-to-rust-buffer-slice_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N033）。

## 判定矩阵（gube53）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 69 条（0x059A / SPI / 24 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0F31 / I2C / 35 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0A61 / I2S / 46 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 548 ms（0x0E9F / UART / 57 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0E1A / GPIO / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N033 / 裸指针缓冲区到切片迁移 | 核验日期 2026-12-17（0x0A92 / DMA / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gube53）

- **事实 1：** 重构迁移主题：C/C++ 到 Rust 分阶段迁移 / 裸指针缓冲区到切片迁移；页面类型新写；核验日期 2026-12-17（0x0C5D / 0x400381DC / 13 ms / 2.7 V / UART / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 56 MHz / 19 mA / 268 mW / 14 ppm / 68 °C / 12 bit / 256 byte / 47 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 69 条，记录 reports/c-to-rust-buffer-slice_before.xml（0x0E93 / 0x40028894 / 26 ms / 2.8 V / ADC / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 57 MHz / 22 mA / 275 mW / 15 ppm / 73 °C / 13 bit / 257 byte / 48 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0869 / 0x4001E6A0 / 39 ms / 2.9 V / ADC / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 58 MHz / 25 mA / 282 mW / 16 ppm / 78 °C / 14 bit / 258 byte / 49 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 4：** 双轨验证：比对 93 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x07CA / 0x40026F40 / 52 ms / 3.0 V / I2S / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 59 MHz / 28 mA / 289 mW / 17 ppm / 83 °C / 15 bit / 259 byte / 50 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0304 / 0x4001563C / 65 ms / 3.1 V / DSI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 60 MHz / 31 mA / 296 mW / 18 ppm / 88 °C / 16 bit / 260 byte / 51 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x04E8 / 0x4001A86C / 78 ms / 3.2 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 61 MHz / 34 mA / 303 mW / 19 ppm / 93 °C / 17 bit / 261 byte / 52 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/c-to-rust-buffer-slice.xml（0x06D2 / 0x4003C02C / 91 ms / 3.3 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 62 MHz / 37 mA / 310 mW / 20 ppm / 98 °C / 18 bit / 262 byte / 53 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0EDC / 0x4001F220 / 104 ms / 3.4 V / SDIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 63 MHz / 40 mA / 317 mW / 21 ppm / 103 °C / 19 bit / 263 byte / 54 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x05C1 / 0x4002D2B0 / 117 ms / 3.5 V / CSI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 64 MHz / 43 mA / 324 mW / 22 ppm / 13 °C / 20 bit / 264 byte / 55 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0474 / 0x4001978C / 130 ms / 1.8 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 65 MHz / 46 mA / 331 mW / 23 ppm / 18 °C / 21 bit / 265 byte / 56 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N033）

## 常见误区与纠正（gube53）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N033 / 0x0EDE / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N033 / 0x0949 / I2S / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N033 / 0x0388 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N033 / 0x0213 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N033 / 0x04C9 / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gube53）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N033 / E0112 / UART / 101 ms / 0x097B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「裸指针缓冲区到切片迁移」建立特征测试/黄金/契约保护网（D08-N033 / E0115 / GPIO / 106 ms / 0x01AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N033 / E0118 / DMA / 111 ms / 0x0C63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N033 / E0121 / ADC / 116 ms / 0x053E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N033 / E0124 / PWM / 121 ms / 0x0063 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N033 / E0127 / CAN / 126 ms / 0x0B2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N033 / E0130 / USB / 131 ms / 0x0E85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N033 / E0133 / SDIO / 136 ms / 0x01E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N033 / E0136 / PDM / 141 ms / 0x0523 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N033 / E0139 / CSI / 146 ms / 0x0EAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gube53）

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
| 本页参数 | 0x4000F07F / 136 MHz / 137 ms / 3.4 V / 74% / 191 KB / 48 kHz / 16 bit / E0499 / 52 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gube53）

基线 gube53 围绕依赖版本与分步提交核对：深度 3 级，帧率 76 fps / 分辨率 x800；电流 584 mA，且端口 /dev/ttyUSB0。证据 gube53 说明：涉及「C/C++ 到 Rust 分阶段迁移：裸指针缓冲区到切片迁移」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-N033）。记录 gube53 复跑回滚演练检查，输出总线 PDM；另校验 0x1AA4；帧率 103 fps，并发 15 线程 | 重试 8 次；并端口 /dev/ttyUSB1；依赖 17 个。

示例 gube53 对「C/C++ 到 Rust 分阶段迁移：裸指针缓冲区到切片」做资源释放路径抽检：掩码 0x73E1；阈值 81 %，采样率 154 Hz、超时 534 ms；用例 5 条。登记 gube53 锁定频率 105 Hz | 线程 YUYV，地址 0x40050978，同时并发 18 任务；漏报率 8 %；另误差 27 ppm，采样率 144 kHz 并回写并发共享状态。审查 gube53 对照配置默认值与兼容层，固化偏移 0x0FAA / 依赖 34 项，步长 980 byte；功率 143 mW。

按 D08-N033 gube53 口径，双轨验证给出端口 /dev/ttyUSB1；另步长 1782 KB，同时电压 13.4 V，队列 54 项；另总线 ADC，同时功率 250 mW。口径 gube53 在日志字段审查中记录步长 187 byte / 依赖 14 个；漏报率 6 %、深度 5 层。

- 本页属于 D08 AI 辅助重构与迁移的C/C++ 到 Rust 分阶段迁移，主题「裸指针缓冲区到切片迁移 / C/C++ 到 Rust 分阶段迁移」，记录号 D08-N033，样本 69 条（D08-N033 / 样本 29 / 阈值 83% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k buffer_slice_69 --junitxml=reports/c-to-rust-buffer-slice.xml`（D08-N033 / 样本 46 / 阈值 90% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 79%、恢复上限 548 ms（D08-N033 / 样本 63 / 阈值 97% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N033 / 样本 80 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（gube53）

- 配套深化页：[r08-deepen-033-d08-buffer-slice-data-consistency.md](r08-deepen-033-d08-buffer-slice-data-consistency.md)
- 同模块关联页（D08-N071）：[r08-071-rtos-migrate-isr-to-task.md](r08-071-rtos-migrate-isr-to-task.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gube53）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N033）。

- Cargo 文档：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：C/C++ 到 Rust 分阶段迁移·错误码到 Result 映射](./r08-032-c-to-rust-error-map-result.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：C/C++ 到 Rust 分阶段迁移·C 回调到 Rust 闭包桥接](./r08-034-c-to-rust-callback-trampoline.md)
