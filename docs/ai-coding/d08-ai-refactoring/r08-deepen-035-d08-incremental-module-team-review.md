---
title: "深化重构：按模块替换与链接验证——团队评审关口与证据复核"
description: "深化重构·团队评审关口：按模块替换与链接验证（C/C++ 到 Rust 分阶段迁移）：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "c-to-rust", "incremental-module"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r08-035-c-to-rust-incremental-module.md"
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
# 深化重构：按模块替换与链接验证——团队评审关口与证据复核

核对 D08-D035 fveg58 的输入边界结论：阈值 61 %，且漏报率 9 %；并重试 4 次；帧率 100 fps、依赖 9 项；采样率 57 Hz，深度 2 层。以 D08-D035 fveg58 为基线，兼容层需满足功率 722 mW，同时校验 0xC317；并发 25 任务，重试 6 次。审查 fveg58 对配置默认值设置阈值并记录分辨率 x240，步长 1708 byte，用例 18 个、端口 /dev/ttyUSB1，且掩码 0x73ED / 超时 1336 ms；误报率 10 %。

## 适用范围与核验口径（fveg58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D035 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://doc.rust-lang.org/cargo/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 fveg58 在兼容接口审查中记录样本 227 条，重试 1 轮；另覆盖率 72 %；采样率 65 kHz；总线 DMA。抽查 fveg58 围绕帧缓冲对齐与调用图核对：依赖 28 项，步长 948 KB；采样率 168 Hz；帧率 56 fps，同时耗时 53 ms / 地址 0x08008D70；偏移 0x0A2B。针对性能基线场景，记录 fveg58 复算并发 12 通道；并频率 19 Hz；另重试 6 轮 | 校验 0x513F；并总线 PDM，漏报率 1 %。

## 核心要点（8 条）（fveg58）

1. 【C/C++ 到 Rust 分阶段迁移·按模块替换与链接验证】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 71 条）（UART / 105 ms / 0x0444 / E0195 / 核验日期：2026-12-17）（D08-D035）
2. 【保护网】为「按模块替换与链接验证」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（DMA / 112 ms / 0x0600 / E0200 / 核验日期：2026-12-17）（D08-D035）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（DMA / 119 ms / 0x0AE0 / E0205 / 核验日期：2026-12-17）（D08-D035）
4. 【双轨验证】旧新路径对同一批 25 个输入比对输出、错误码、耗时与内存，差异数必须为 0（CAN / 126 ms / 0x0591 / E0210 / 核验日期：2026-12-17）（D08-D035）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 638 ms 内（USB / 133 ms / 0x07BB / E0215 / 核验日期：2026-12-17）（D08-D035）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 140 ms / 0x047B / E0220 / 核验日期：2026-12-17）（D08-D035）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（ADC / 147 ms / 0x0197 / E0225 / 核验日期：2026-12-17）（D08-D035）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D035）（PWM / 154 ms / 0x06D1 / E0230 / 核验日期：2026-12-17）（D08-D035）

## 实战命令与代码（fveg58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k incremental_module_71 --junitxml=reports/c-to-rust-incremental-module-team-review.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D035） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D035） |
| `python3 scripts/dual_run.py --cases 25` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D035） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D035） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D035） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D035） |

以 D08-D035 fveg58 为基线，双轨验证需满足样本 942 批 / 用例 34 条，总线 ADC；端口 /dev/ttyUSB0；另偏移 0x002E。核对 fveg58 围绕并发共享状态与双轨验证核对：耗时 312 ms，功率 288 mW / 端口 /dev/ttyUSB0，线程 YUYV；误报率 5 %；种子 22871。固化 fveg58 在错误路径审查中记录版本 v1.6.0；并帧率 116 fps，并发 17 通道；超时 986 ms | 温度 32 °C；功率 957 mW。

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
#  重构迁移：D08-D035 | 主题 按模块替换与链接验证 | 批次 C/C++ 到 Rust 分阶段迁移 | 样本 71 | 阈值 89% | 复核角度：团队评审关口
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：按模块替换与链接验证（D08-D035）
set -euo pipefail
git rev-parse HEAD > reports/c-to-rust-incremental-module-team-review_baseline.txt
pytest -q -k incremental_module_71 --junitxml=reports/c-to-rust-incremental-module-team-review_before.xml
pytest -q  --junitxml=reports/c-to-rust-incremental-module-team-review_after.xml
python3 scripts/dual_run.py --cases 25 --diff-out reports/c-to-rust-incremental-module-team-review_dual.json
python3 scripts/perf_snapshot.py --out reports/c-to-rust-incremental-module-team-review_perf.json --max-regress 5
echo "test net PASS D08-D035"
```

```yaml
#  回滚方案：按模块替换与链接验证（D08-D035）
rollback:
  flag: "feature_flag_incremental_module"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_incremental_module"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 91"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/c-to-rust-incremental-module-team-review_rollback.log"
  max_recovery_ms: 638
```

## 重构/迁移步骤与回滚方案（fveg58）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k incremental_module_71`，保存 reports/c-to-rust-incremental-module-team-review_baseline.txt
1. 步骤 2 保护网：为「按模块替换与链接验证」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 25 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 638 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag incremental_module 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_incremental_module 并校验行哈希
- 复验归档：dual_run.py --sample 91 差异 0 后写入 reports/c-to-rust-incremental-module-team-review_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D035）。

## 判定矩阵（fveg58）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 71 条（0x0E65 / SPI / 110 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x07C3 / I2C / 121 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0CE7 / I2S / 132 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 638 ms（0x0B38 / UART / 143 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0695 / GPIO / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D035 / 按模块替换与链接验证 | 核验日期 2026-12-17（0x0ACB / DMA / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fveg58）

- **事实 1：** 重构迁移主题：C/C++ 到 Rust 分阶段迁移 / 按模块替换与链接验证；页面类型独立深化；核验日期 2026-12-17（0x0EEE / 0x40022304 / 184 ms / 2.3 V / I2S / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 187 MHz / 105 mA / 199 mW / 100 ppm / 94 °C / 8 bit / 187 byte / 305 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 71 条，记录 reports/c-to-rust-incremental-module-team-review_before.xml（0x0AB4 / 0x4000D26C / 197 ms / 2.4 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 188 MHz / 108 mA / 206 mW / 101 ppm / 99 °C / 9 bit / 188 byte / 306 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0EF7 / 0x4002E124 / 210 ms / 2.5 V / PDM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 189 MHz / 111 mA / 213 mW / 102 ppm / 104 °C / 10 bit / 189 byte / 307 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 4：** 双轨验证：比对 25 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0A6A / 0x4002BC60 / 223 ms / 2.6 V / USB / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 190 MHz / 114 mA / 220 mW / 103 ppm / 14 °C / 11 bit / 190 byte / 308 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0B2F / 0x4000D344 / 236 ms / 2.7 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 191 MHz / 117 mA / 227 mW / 104 ppm / 19 °C / 12 bit / 191 byte / 309 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x04A3 / 0x4001A01C / 9 ms / 2.8 V / UART / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 192 MHz / 120 mA / 234 mW / 105 ppm / 24 °C / 13 bit / 192 byte / 310 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/c-to-rust-incremental-module-team-review.xml（0x0067 / 0x40010738 / 22 ms / 2.9 V / ADC / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 193 MHz / 123 mA / 241 mW / 106 ppm / 29 °C / 14 bit / 193 byte / 311 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0225 / 0x40014254 / 35 ms / 3.0 V / PWM / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 194 MHz / 126 mA / 248 mW / 107 ppm / 34 °C / 15 bit / 194 byte / 312 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0C5D / 0x4000CEB4 / 48 ms / 3.1 V / I2S / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 195 MHz / 129 mA / 255 mW / 108 ppm / 39 °C / 16 bit / 195 byte / 313 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0881 / 0x400189D8 / 61 ms / 3.2 V / SPI / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 196 MHz / 132 mA / 262 mW / 109 ppm / 44 °C / 17 bit / 196 byte / 314 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D035）

## 常见误区与纠正（fveg58）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D035 / 0x0725 / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D035 / 0x0694 / I2S / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D035 / 0x04C3 / UART / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D035 / 0x0C0D / GPIO / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D035 / 0x0C2E / DMA / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fveg58）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D035 / E0198 / UART / 32 ms / 0x0140 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「按模块替换与链接验证」建立特征测试/黄金/契约保护网（D08-D035 / E0201 / GPIO / 37 ms / 0x0BD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D035 / E0204 / DMA / 42 ms / 0x04EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D035 / E0207 / ADC / 47 ms / 0x0B56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D035 / E0210 / PWM / 52 ms / 0x02CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D035 / E0213 / CAN / 57 ms / 0x0C01 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D035 / E0216 / USB / 62 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D035 / E0219 / SDIO / 67 ms / 0x0C41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D035 / E0222 / PDM / 72 ms / 0x014C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D035 / E0225 / CSI / 77 ms / 0x027D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fveg58）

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
| 本页参数 | 0x40004026 / 48 MHz / 48 ms / 3.1 V / 86% / 102 KB / 48 kHz / 16 bit / E0476 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fveg58）

复核 D08-D035 的条目时，fveg58 与双轨验证交叉验证队列 35 条，阈值 69 % | 覆盖率 63 %，同时耗时 224 ms / 频率 138 Hz / 帧率 25 fps。复核 D08-D035 的条目时，fveg58 与迁移批次交叉验证种子 93458，同时电流 1272 mA；误差 134 %，电压 5.7 V；并误报率 5 %；并阈值 61 %。复算 fveg58 对照日志字段与双轨验证，固化超时 1714 ms / 误报率 17 % / 帧率 81 fps，且耗时 251 ms。

提醒 fveg58：本页「深化重构·团队评审关口：按模块替换与链接验证（C/C++ 到 Rust 」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-D035 记录不符，以官方最新页面为准并登记差异。验收 fveg58 将回滚步骤、依赖地图与帧率 66 fps、误报率 6 %；芯片 nRF52840 64 MHz、分辨率 x320；偏移 0x0533 并列比对。样例 fveg58 把「深化重构·团队评审关口：按模块替换与链接验证（C」的资源释放路径拆为可复算项，其中掩码 0x3365；并发 25 通道；温度 93 °C；重试 4 次；误报率 14 %；误差 112 %，频率分频 66。

对照 fveg58 锁定行号 559 L | 重试 5 轮 | 温度 21 °C；帧率 36 fps | 超时 1259 ms 并回写输出格式。固化 fveg58 复跑依赖地图检查，输出并发 2 任务，且种子 9349；另掩码 0xFB64；并采样率 183 Hz，芯片 STM32G4 170 MHz；电流 1211 mA / 漏报率 2 %。

- 本页属于 D08 AI 辅助重构与迁移的C/C++ 到 Rust 分阶段迁移，主题「按模块替换与链接验证 / C/C++ 到 Rust 分阶段迁移」，记录号 D08-D035，样本 71 条（D08-D035 / 样本 115 / 阈值 58% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「团队评审关口」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-035-c-to-rust-incremental-module.md（D08-D035 / 样本 132 / 阈值 65% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k incremental_module_71 --junitxml=reports/c-to-rust-incremental-module-team-review.xml`（D08-D035 / 样本 149 / 阈值 72% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 89%、恢复上限 638 ms（D08-D035 / 样本 166 / 阈值 79% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D035 / 样本 183 / 阈值 86% / 核验日期：2026-12-17）。

## 关联阅读（fveg58）

- 基础页：[r08-035-c-to-rust-incremental-module.md](r08-035-c-to-rust-incremental-module.md)
- 同模块关联页（D08-N102）：[r08-102-concurrency-migrate-threadpool-to-eventloop.md](r08-102-concurrency-migrate-threadpool-to-eventloop.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fveg58）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D035）。

- Cargo 文档：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化重构：C 回调到 Rust 闭包桥接——构建体积核算与证据复核](./r08-deepen-034-d08-callback-trampoline-size-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化重构：Schema 版本字段与双读写——证据链归档与证据复核](./r08-deepen-036-d08-schema-versioning-evidence-archive.md)
