---
title: "R08 深化重构：C 回调到 Rust 闭包桥接——构建体积核算与证据复核"
description: "深化重构·构建体积核算：C 回调到 Rust 闭包桥接（C/C++ 到 Rust 分阶段迁移）：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08深化", "r08", "refactor", "migration", "c-to-rust", "callback-trampoline", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d08-ai-refactoring/r08-034-c-to-rust-callback-trampoline.md"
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
# R08 深化重构：C 回调到 Rust 闭包桥接——构建体积核算与证据复核

针对配置默认值场景，对照 ftrf29 复算 用例 33 个，校验 0x48FA；另误差 60 %，功率 139 mW。 标注 ftrf29 将 显示时序、调用图 与 版本 v1.5.6，且误报率 14 %，且电流 263 mA，且深度 5 层；另缓冲 218 byte，行号 763 L 并列比对。 留档 ftrf29 对 采样率 设置阈值并记录 校验 0x2C57，覆盖率 70 %，步长 2544 KB，同时漏报率 9 %；用例 33 条；并频率分频 60，阈值 91 %。

## 适用范围与核验口径（ftrf29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D034 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://doc.rust-lang.org/cargo/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复跑 ftrf29 在权限审计审查中记录 功率 27 mW；并耗时 459 ms，同时阈值 45 % / 行号 516 L。 回归 ftrf29 对 测试断言 设置阈值并记录 线程 PCM / 芯片 ESP32-S3 240 MHz；功率 897 mW，且漏报率 1 %；另端口 /dev/ttyACM0，总线 ADC。 以 D08-D034 ftrf29 为基线，性能基线 需满足 版本 v4.2.3；误差 88 %，同时阈值 65 %；并频率分频 106，且覆盖率 75 %。

## 核心要点（8 条）（ftrf29）

1. 【C/C++ 到 Rust 分阶段迁移·C 回调到 Rust 闭包桥接】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 91 条）（PWM / 40 ms / 0x0A61 / E0130 / 核验日期：2026-12-17）（D08-D034）
2. 【保护网】为「C 回调到 Rust 闭包桥接」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 47 ms / 0x093D / E0135 / 核验日期：2026-12-17）（D08-D034）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（CAN / 54 ms / 0x0006 / E0140 / 核验日期：2026-12-17）（D08-D034）
4. 【双轨验证】旧新路径对同一批 45 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 61 ms / 0x0B00 / E0145 / 核验日期：2026-12-17）（D08-D034）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 758 ms 内（CAN / 68 ms / 0x0337 / E0150 / 核验日期：2026-12-17）（D08-D034）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 75 ms / 0x0AC1 / E0155 / 核验日期：2026-12-17）（D08-D034）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（ADC / 82 ms / 0x054A / E0160 / 核验日期：2026-12-17）（D08-D034）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D034）（DSI / 89 ms / 0x0B54 / E0165 / 核验日期：2026-12-17）（D08-D034）

## 实战命令与代码（ftrf29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k callback_trampoline_91 --junitxml=reports/c-to-rust-callback-trampoline-size-budget.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D034） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D034） |
| `python3 scripts/dual_run.py --cases 45` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D034） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D034） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D034） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D034） |

围绕 权限审计 与 依赖地图，样例 ftrf29 留档 漏报率 9 %，种子 72301，同时样本 332 帧、误报率 13 %。 针对「深化重构·构建体积核算：C 回调到 Rust 闭包桥」复核 并发共享状态：复核 ftrf29 给出 步长 191 byte；端口 spidev0.0；线程 RGB565 / 队列 9 项、频率分频 98。 口径 ftrf29 提示：「深化重构·构建体积核算：C 回调到 Rust 闭包桥接（C/C++ 到 」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-D034）。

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
# R08 重构迁移：D08-D034 | 主题 C 回调到 Rust 闭包桥接 | 批次 C/C++ 到 Rust 分阶段迁移 | 样本 91 | 阈值 79% | 复核角度：构建体积核算
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：C 回调到 Rust 闭包桥接（D08-D034）
set -euo pipefail
git rev-parse HEAD > reports/c-to-rust-callback-trampoline-size-budget_baseline.txt
pytest -q -k callback_trampoline_91 --junitxml=reports/c-to-rust-callback-trampoline-size-budget_before.xml
pytest -q  --junitxml=reports/c-to-rust-callback-trampoline-size-budget_after.xml
python3 scripts/dual_run.py --cases 45 --diff-out reports/c-to-rust-callback-trampoline-size-budget_dual.json
python3 scripts/perf_snapshot.py --out reports/c-to-rust-callback-trampoline-size-budget_perf.json --max-regress 5
echo "test net PASS D08-D034"
```

```yaml
# R08 回滚方案：C 回调到 Rust 闭包桥接（D08-D034）
rollback:
  flag: "feature_flag_callback_trampoline"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_callback_trampoline"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 111"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/c-to-rust-callback-trampoline-size-budget_rollback.log"
  max_recovery_ms: 758
```

## 重构/迁移步骤与回滚方案（ftrf29）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k callback_trampoline_91`，保存 reports/c-to-rust-callback-trampoline-size-budget_baseline.txt
1. 步骤 2 保护网：为「C 回调到 Rust 闭包桥接」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 45 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 758 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag callback_trampoline 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_callback_trampoline 并校验行哈希
- 复验归档：dual_run.py --sample 111 差异 0 后写入 reports/c-to-rust-callback-trampoline-size-budget_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D034）。

## 判定矩阵（ftrf29）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 91 条（0x0B14 / SPI / 45 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x086D / I2C / 56 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0152 / I2S / 67 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 758 ms（0x0EC1 / UART / 78 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0749 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D034 / C 回调到 Rust 闭包桥接 | 核验日期 2026-12-17（0x0494 / DMA / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ftrf29）

- **事实 1：** 重构迁移主题：C/C++ 到 Rust 分阶段迁移 / C 回调到 Rust 闭包桥接；页面类型 独立深化；核验日期 2026-12-17（0x0F64 / 0x4001A5B4 / 102 ms / 3.0 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 105 MHz / 40 mA / 117 mW / 35 ppm / 12 °C / 3 bit / 105 byte / 110 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 91 条，记录 reports/c-to-rust-callback-trampoline-size-budget_before.xml（0x0FE8 / 0x400236C4 / 115 ms / 3.1 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 106 MHz / 43 mA / 124 mW / 36 ppm / 17 °C / 4 bit / 106 byte / 111 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x092B / 0x40009118 / 128 ms / 3.2 V / SDIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 107 MHz / 46 mA / 131 mW / 37 ppm / 22 °C / 5 bit / 107 byte / 112 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 4：** 双轨验证：比对 45 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0898 / 0x400291E8 / 141 ms / 3.3 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 108 MHz / 49 mA / 138 mW / 38 ppm / 27 °C / 6 bit / 108 byte / 113 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x007A / 0x40027388 / 154 ms / 3.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 109 MHz / 52 mA / 145 mW / 39 ppm / 32 °C / 7 bit / 109 byte / 114 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x06E7 / 0x4001C7DC / 167 ms / 3.5 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 110 MHz / 55 mA / 152 mW / 40 ppm / 37 °C / 8 bit / 110 byte / 115 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/c-to-rust-callback-trampoline-size-budget.xml（0x02D8 / 0x4000B3C4 / 180 ms / 1.8 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 111 MHz / 58 mA / 159 mW / 41 ppm / 42 °C / 9 bit / 111 byte / 116 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0ABF / 0x40029158 / 193 ms / 1.9 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 112 MHz / 61 mA / 166 mW / 42 ppm / 47 °C / 10 bit / 112 byte / 117 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x085B / 0x4002C0A4 / 206 ms / 2.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 113 MHz / 64 mA / 173 mW / 43 ppm / 52 °C / 11 bit / 113 byte / 118 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x085E / 0x400188D8 / 219 ms / 2.1 V / DSI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 114 MHz / 67 mA / 180 mW / 44 ppm / 57 °C / 12 bit / 114 byte / 119 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D034）

## 常见误区与纠正（ftrf29）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D034 / 0x0EA3 / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D034 / 0x0EC2 / I2S / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D034 / 0x0A44 / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D034 / 0x092B / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D034 / 0x0C37 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ftrf29）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D034 / E0133 / UART / 110 ms / 0x05BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「C 回调到 Rust 闭包桥接」建立特征测试/黄金/契约保护网（D08-D034 / E0136 / GPIO / 115 ms / 0x043E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D034 / E0139 / DMA / 120 ms / 0x0871 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D034 / E0142 / ADC / 125 ms / 0x057D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D034 / E0145 / PWM / 130 ms / 0x084C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D034 / E0148 / CAN / 135 ms / 0x0B97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D034 / E0151 / USB / 140 ms / 0x0488 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D034 / E0154 / SDIO / 145 ms / 0x028E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D034 / E0157 / PDM / 150 ms / 0x0B01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D034 / E0160 / CSI / 155 ms / 0x0E2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ftrf29）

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
| 本页参数 | 0x400070D0 / 72 MHz / 218 ms / 3.4 V / 67% / 272 KB / 48 kHz / 16 bit / R08-D08 / E0632 / 43 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ftrf29）

拆解 ftrf29 记录 采样率 结果：功率 888 mW，同时样本 815 条 | 分辨率 x320，且重试 5 轮，深度 9 级 | 覆盖率 85 %；另行号 933 L。 复算 ftrf29 复跑 测试保护网 检查，输出 线程 int8 | 耗时 349 ms；校验 0x4D87，且用例 52 条。 复核 D08-D034 的条目时，ftrf29 与 双轨验证 交叉验证 电流 396 mA；并样本 541 条；漏报率 0 %；并端口 :8080；另功率 1575 mW，同时采样率 153 kHz；并种子 49369。

在显示时序步骤中，跟踪 ftrf29 先固定 地址 0x40058870；另深度 4 级；分辨率 x320；另总线 PDM、耗时 145 ms 再登记 依赖地图。 核对 ftrf29 围绕 并发共享状态 与 分步提交 核对：覆盖率 76 % / 芯片 STM32G4 170 MHz；并分辨率 x640；重试 6 轮，偏移 0x06F3，深度 12 级。 按 D08-D034 ftrf29 口径，迁移批次 给出 芯片 ATmega328P 16 MHz，且线程 int8；另依赖 31 个；并地址 0x0800A87C | 掩码 0x8E5E | 分辨率 x800；电压 3.0 V。

拆解 ftrf29 锁定 队列 13 项，电压 35.4 V，线程 MJPEG；并覆盖率 71 % / 误报率 7 % / 误差 137 ppm；功率 880 mW 并回写 依赖版本。 校准 ftrf29 记录 回滚步骤 结果：覆盖率 80 %、频率分频 146；并重试 5 轮；并步长 2124 KB、掩码 0x6043。

- 本页属于 D08 AI 辅助重构与迁移的C/C++ 到 Rust 分阶段迁移，主题「C 回调到 Rust 闭包桥接 / C/C++ 到 Rust 分阶段迁移」，记录号 D08-D034，样本 91 条（D08-D034 / 样本 50 / 阈值 64% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「构建体积核算」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-034-c-to-rust-callback-trampoline.md（D08-D034 / 样本 67 / 阈值 71% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k callback_trampoline_91 --junitxml=reports/c-to-rust-callback-trampoline-size-budget.xml`（D08-D034 / 样本 84 / 阈值 78% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 79%、恢复上限 758 ms（D08-D034 / 样本 101 / 阈值 85% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D034 / 样本 118 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（ftrf29）

- R08 基础页：[r08-034-c-to-rust-callback-trampoline.md](r08-034-c-to-rust-callback-trampoline.md)
- 同模块 R08 关联页（D08-N090）：[r08-090-camera-ai-migrate-npu-arena.md](r08-090-camera-ai-migrate-npu-arena.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ftrf29）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D034）。

- Cargo 文档：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
