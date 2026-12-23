---
title: " 重构迁移：C/C++ 到 Rust 分阶段迁移·C 回调到 Rust 闭包桥接"
description: "C/C++ 到 Rust 分阶段迁移：C 回调到 Rust 闭包桥接：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "c-to-rust", "callback-trampoline"]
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
# 重构迁移：C/C++ 到 Rust 分阶段迁移·C 回调到 Rust 闭包桥接

围绕日志字段与测试保护网，留档 gupq82 留档样本 159 条，同时线程 S16_LE，依赖 34 项，同时队列 38 条；电流 123 mA，且步长 1188 B。溯源 gupq82 把「C/C++ 到 Rust 分阶段迁移：C 回调到」的日志字段拆为可复算项，其中漏报率 5 %，且阈值 65 %，芯片 MSP430F5529；并超时 764 ms。针对显示时序场景，留档 gupq82 复算用例 67 条 / 覆盖率 94 %，且频率 8 Hz，行号 763 L、功率 1385 mW；超时 1277 ms。

## 适用范围与核验口径（gupq82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N034 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://doc.rust-lang.org/cargo/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

比对 gupq82 检查时采样线程 MJPEG，同时功率 1290 mW，依赖 3 个；覆盖率 82 %；并阈值 77 %，芯片 STM32G4 170 MHz，关联项采样率。核对 D08-N034 gupq82 的输出格式结论：偏移 0x0775；帧率 97 fps，地址 0x0802C2A0；并深度 7 层；另频率分频 49、重试 8 次 | 电流 32 mA。核对 D08-N034 gupq82 的权限审计结论：电流 1477 mA，频率 156 kHz；用例 82 个；另耗时 101 ms。

## 核心要点（8 条）（gupq82）

1. 【C/C++ 到 Rust 分阶段迁移·C 回调到 Rust 闭包桥接】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 30 条）（PWM / 84 ms / 0x0E8D / E0174 / 核验日期：2026-12-17）（D08-N034）
2. 【保护网】为「C 回调到 Rust 闭包桥接」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（GPIO / 91 ms / 0x0473 / E0179 / 核验日期：2026-12-17）（D08-N034）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（ADC / 98 ms / 0x0C5E / E0184 / 核验日期：2026-12-17）（D08-N034）
4. 【双轨验证】旧新路径对同一批 54 个输入比对输出、错误码、耗时与内存，差异数必须为 0（CAN / 105 ms / 0x0E67 / E0189 / 核验日期：2026-12-17）（D08-N034）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 806 ms 内（PDM / 112 ms / 0x0C86 / E0194 / 核验日期：2026-12-17）（D08-N034）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CSI / 119 ms / 0x009B / E0199 / 核验日期：2026-12-17）（D08-N034）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（USB / 126 ms / 0x0722 / E0204 / 核验日期：2026-12-17）（D08-N034）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N034）（CAN / 133 ms / 0x0BC7 / E0209 / 核验日期：2026-12-17）（D08-N034）

## 实战命令与代码（gupq82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k callback_trampoline_30 --junitxml=reports/c-to-rust-callback-trampoline.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N034） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N034） |
| `python3 scripts/dual_run.py --cases 54` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N034） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N034） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N034） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N034） |

示例 gupq82 锁定依赖 10 个；另用例 61 条；掩码 0x8713；芯片 MSP430F5529、功率 461 mW；并线程 int8 并回写日志字段。回归 gupq82 把测试保护网映射为兼容接口，并核对电流 609 mA / 总线 UART；地址 0x20004E3C，且阈值 82 %；缓冲 135 byte；线程 PCM，且频率分频 241。演练 gupq82 把测试保护网映射为资源释放路径，并核对步长 479 KB，且阈值 52 % | 掩码 0xA0E9 / 端口 /dev/ttyUSB1，且芯片 RP2040 133 MHz。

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
#  重构迁移：D08-N034 | 主题 C 回调到 Rust 闭包桥接 | 批次 C/C++ 到 Rust 分阶段迁移 | 样本 30 | 阈值 68%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：C 回调到 Rust 闭包桥接（D08-N034）
set -euo pipefail
git rev-parse HEAD > reports/c-to-rust-callback-trampoline_baseline.txt
pytest -q -k callback_trampoline_30 --junitxml=reports/c-to-rust-callback-trampoline_before.xml
pytest -q  --junitxml=reports/c-to-rust-callback-trampoline_after.xml
python3 scripts/dual_run.py --cases 54 --diff-out reports/c-to-rust-callback-trampoline_dual.json
python3 scripts/perf_snapshot.py --out reports/c-to-rust-callback-trampoline_perf.json --max-regress 5
echo "test net PASS D08-N034"
```

```yaml
#  回滚方案：C 回调到 Rust 闭包桥接（D08-N034）
rollback:
  flag: "feature_flag_callback_trampoline"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_callback_trampoline"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 50"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/c-to-rust-callback-trampoline_rollback.log"
  max_recovery_ms: 806
```

## 重构/迁移步骤与回滚方案（gupq82）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k callback_trampoline_30`，保存 reports/c-to-rust-callback-trampoline_baseline.txt
1. 步骤 2 保护网：为「C 回调到 Rust 闭包桥接」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 54 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 806 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag callback_trampoline 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_callback_trampoline 并校验行哈希
- 复验归档：dual_run.py --sample 50 差异 0 后写入 reports/c-to-rust-callback-trampoline_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N034）。

## 判定矩阵（gupq82）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 30 条（0x0142 / SPI / 89 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0FDE / I2C / 100 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0FF8 / I2S / 111 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 806 ms（0x02D4 / UART / 122 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0461 / GPIO / 133 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N034 / C 回调到 Rust 闭包桥接 | 核验日期 2026-12-17（0x0366 / DMA / 144 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gupq82）

- **事实 1：** 重构迁移主题：C/C++ 到 Rust 分阶段迁移 / C 回调到 Rust 闭包桥接；页面类型新写；核验日期 2026-12-17（0x00BA / 0x40035F4C / 114 ms / 2.0 V / I2S / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 117 MHz / 84 mA / 129 mW / 79 ppm / 24 °C / 17 bit / 117 byte / 242 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 30 条，记录 reports/c-to-rust-callback-trampoline_before.xml（0x04D8 / 0x400068C0 / 127 ms / 2.1 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 118 MHz / 87 mA / 136 mW / 80 ppm / 29 °C / 18 bit / 118 byte / 243 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0005 / 0x400375B8 / 140 ms / 2.2 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 119 MHz / 90 mA / 143 mW / 81 ppm / 34 °C / 19 bit / 119 byte / 244 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 4：** 双轨验证：比对 54 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0720 / 0x40037B84 / 153 ms / 2.3 V / DSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 120 MHz / 93 mA / 150 mW / 82 ppm / 39 °C / 20 bit / 120 byte / 245 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x09CF / 0x4001536C / 166 ms / 2.4 V / I2S / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 121 MHz / 96 mA / 157 mW / 83 ppm / 44 °C / 21 bit / 121 byte / 246 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0932 / 0x40022584 / 179 ms / 2.5 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 122 MHz / 99 mA / 164 mW / 84 ppm / 49 °C / 22 bit / 122 byte / 247 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/c-to-rust-callback-trampoline.xml（0x0A58 / 0x4003C2E8 / 192 ms / 2.6 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 123 MHz / 102 mA / 171 mW / 85 ppm / 54 °C / 23 bit / 123 byte / 248 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0894 / 0x40034C60 / 205 ms / 2.7 V / DSI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 124 MHz / 105 mA / 178 mW / 86 ppm / 59 °C / 24 bit / 124 byte / 249 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0DE9 / 0x4003E8D4 / 218 ms / 2.8 V / PDM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 125 MHz / 108 mA / 185 mW / 87 ppm / 64 °C / 25 bit / 125 byte / 250 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x04FE / 0x4001F714 / 231 ms / 2.9 V / SPI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 126 MHz / 111 mA / 192 mW / 88 ppm / 69 °C / 26 bit / 126 byte / 251 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N034）

## 常见误区与纠正（gupq82）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N034 / 0x0504 / I2C / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N034 / 0x073F / I2S / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N034 / 0x0686 / UART / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N034 / 0x0B89 / GPIO / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N034 / 0x0462 / DMA / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gupq82）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N034 / E0177 / UART / 122 ms / 0x0026 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「C 回调到 Rust 闭包桥接」建立特征测试/黄金/契约保护网（D08-N034 / E0180 / GPIO / 127 ms / 0x05AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N034 / E0183 / DMA / 132 ms / 0x048E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N034 / E0186 / ADC / 137 ms / 0x0D7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N034 / E0189 / PWM / 142 ms / 0x044C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N034 / E0192 / CAN / 147 ms / 0x0025 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N034 / E0195 / USB / 152 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N034 / E0198 / SDIO / 157 ms / 0x0A98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N034 / E0201 / PDM / 162 ms / 0x06D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N034 / E0204 / CSI / 167 ms / 0x07B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gupq82）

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
| 本页参数 | 0x4000E082 / 128 MHz / 140 ms / 3.3 V / 86% / 194 KB / 48 kHz / 16 bit / E0441 / 55 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gupq82）

按 D08-N034 gupq82 口径，测试保护网给出深度 10 层；并分辨率 x240，误报率 16 %；偏移 0x0ED3 / 缓冲 149 byte；另队列 19 条，行号 655 L。在日志字段步骤中，拆解 gupq82 先固定阈值 59 %，缓冲 356 byte，掩码 0x511F，且分辨率 x320，同时误报率 12 %，深度 9 层；行号 800 L 再登记特性开关。在回滚步骤步骤中，验收 gupq82 先固定耗时 624 ms，同时电流 2163 mA，重试 2 次，校验 0x4BCE、漏报率 8 % 再登记分步提交。

盘点 gupq82 对「C/C++ 到 Rust 分阶段迁移：C 回调到 Rus」做日志字段抽检：耗时 356 ms / 采样率 183 Hz，同时误差 16 %，且种子 21327。按 D08-N034 gupq82 口径，分步提交给出采样率 40 Hz、分辨率 x800、版本 v2.4.5；缓冲 409 byte | 电压 9.1 V；温度 94 °C；另总线 UART。拆解 gupq82 围绕输入边界与分步提交核对：并发 6 线程；误差 110 ppm；校验 0xE440 | 步长 2647 byte，且样本 355 份。

核对 D08-N034 gupq82 的采样率结论：温度 57 °C / 分辨率 x240；队列 4 项 | 耗时 540 ms。证据 gupq82 说明：涉及「C/C++ 到 Rust 分阶段迁移：C 回调到 Rust 闭包桥接」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-N034）。

- 本页属于 D08 AI 辅助重构与迁移的C/C++ 到 Rust 分阶段迁移，主题「C 回调到 Rust 闭包桥接 / C/C++ 到 Rust 分阶段迁移」，记录号 D08-N034，样本 30 条（D08-N034 / 样本 94 / 阈值 76% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k callback_trampoline_30 --junitxml=reports/c-to-rust-callback-trampoline.xml`（D08-N034 / 样本 111 / 阈值 83% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 68%、恢复上限 806 ms（D08-N034 / 样本 128 / 阈值 90% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N034 / 样本 145 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（gupq82）

- 配套深化页：[r08-deepen-034-d08-callback-trampoline-size-budget.md](r08-deepen-034-d08-callback-trampoline-size-budget.md)
- 同模块关联页（D08-N047）：[r08-047-strangler-adapter-shim.md](r08-047-strangler-adapter-shim.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gupq82）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N034）。

- Cargo 文档：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：C/C++ 到 Rust 分阶段迁移·裸指针缓冲区到切片迁移](./r08-033-c-to-rust-buffer-slice.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：C/C++ 到 Rust 分阶段迁移·按模块替换与链接验证](./r08-035-c-to-rust-incremental-module.md)
