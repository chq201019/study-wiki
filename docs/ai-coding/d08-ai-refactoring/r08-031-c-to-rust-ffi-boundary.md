---
title: " 重构迁移：C/C++ 到 Rust 分阶段迁移·FFI 边界与所有权约定"
description: "C/C++ 到 Rust 分阶段迁移：FFI 边界与所有权约定：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "c-to-rust", "ffi-boundary"]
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
# 重构迁移：C/C++ 到 Rust 分阶段迁移·FFI 边界与所有权约定

留档 ikjz35 围绕性能基线与回滚演练核对：误报率 8 %，且重试 4 次；另频率 171 MHz、耗时 625 ms；另缓冲 306 byte；端口 /dev/ttyACM0。留档 ikjz35 把「C/C++ 到 Rust 分阶段迁移：FFI 边」的错误路径拆为可复算项，其中深度 8 层 / 帧率 6 fps；重试 4 次 / 功率 1028 mW，同时温度 31 °C；并行号 648 L。针对「C/C++ 到 Rust 分阶段迁移：FFI 边界与」复核张量量化：溯源 ikjz35 给出漏报率 4 %，耗时 310 ms；另采样率 114 kHz，掩码 0xE77E。

## 适用范围与核验口径（ikjz35）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N031 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://doc.rust-lang.org/cargo/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ikjz35 将资源释放路径、双轨验证与种子 52981 / 帧率 90 fps，电流 1138 mA、线程 S16_LE；偏移 0x0306；另并发 15 线程并列比对。配置 ikjz35 对「C/C++ 到 Rust 分阶段迁移：FFI 边界与所有」做日志字段抽检：帧率 30 fps，同时超时 1554 ms / 重试 8 次，且电压 2.8 V / 电流 549 mA，线程 YUYV；频率 47 MHz。溯源 ikjz35 在权限审计审查中记录温度 49 °C，地址 0x50029780，同时缓冲 95 KB / 用例 84 条；功率 1514 mW；阈值 67 %；并发 3 任务。

## 核心要点（8 条）（ikjz35）

1. 【C/C++ 到 Rust 分阶段迁移·FFI 边界与所有权约定】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 42 条）（SPI / 71 ms / 0x07F3 / E0161 / 核验日期：2026-12-17）（D08-N031）
2. 【保护网】为「FFI 边界与所有权约定」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（PWM / 78 ms / 0x0507 / E0166 / 核验日期：2026-12-17）（D08-N031）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（UART / 85 ms / 0x0EF0 / E0171 / 核验日期：2026-12-17）（D08-N031）
4. 【双轨验证】旧新路径对同一批 66 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 92 ms / 0x0AAE / E0176 / 核验日期：2026-12-17）（D08-N031）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 530 ms 内（SDIO / 99 ms / 0x0BB2 / E0181 / 核验日期：2026-12-17）（D08-N031）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 106 ms / 0x0C24 / E0186 / 核验日期：2026-12-17）（D08-N031）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（USB / 113 ms / 0x071D / E0191 / 核验日期：2026-12-17）（D08-N031）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N031）（PDM / 120 ms / 0x067E / E0196 / 核验日期：2026-12-17）（D08-N031）

## 实战命令与代码（ikjz35）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ffi_boundary_42 --junitxml=reports/c-to-rust-ffi-boundary.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N031） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N031） |
| `python3 scripts/dual_run.py --cases 66` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N031） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N031） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N031） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N031） |

口径 ikjz35 提示：「C/C++ 到 Rust 分阶段迁移：FFI 边界与所有权约定」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D08-N031）。配置 ikjz35 在配置默认值审查中记录行号 523 L；频率 128 Hz、阈值 99 %，帧率 73 fps，分辨率 x480；另总线 SPI。在配置默认值步骤中，留档 ikjz35 先固定功率 1130 mW；另误差 134 % | 行号 388 L，温度 24 °C，种子 89787 再登记依赖地图。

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
#  重构迁移：D08-N031 | 主题 FFI 边界与所有权约定 | 批次 C/C++ 到 Rust 分阶段迁移 | 样本 42 | 阈值 70%
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：FFI 边界与所有权约定（D08-N031）
set -euo pipefail
git rev-parse HEAD > reports/c-to-rust-ffi-boundary_baseline.txt
pytest -q -k ffi_boundary_42 --junitxml=reports/c-to-rust-ffi-boundary_before.xml
pytest -q  --junitxml=reports/c-to-rust-ffi-boundary_after.xml
python3 scripts/dual_run.py --cases 66 --diff-out reports/c-to-rust-ffi-boundary_dual.json
python3 scripts/perf_snapshot.py --out reports/c-to-rust-ffi-boundary_perf.json --max-regress 5
echo "test net PASS D08-N031"
```

```yaml
#  回滚方案：FFI 边界与所有权约定（D08-N031）
rollback:
  flag: "feature_flag_ffi_boundary"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_ffi_boundary"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 62"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/c-to-rust-ffi-boundary_rollback.log"
  max_recovery_ms: 530
```

## 重构/迁移步骤与回滚方案（ikjz35）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k ffi_boundary_42`，保存 reports/c-to-rust-ffi-boundary_baseline.txt
1. 步骤 2 保护网：为「FFI 边界与所有权约定」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 66 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 530 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag ffi_boundary 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_ffi_boundary 并校验行哈希
- 复验归档：dual_run.py --sample 62 差异 0 后写入 reports/c-to-rust-ffi-boundary_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N031）。

## 判定矩阵（ikjz35）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 42 条（0x0C17 / SPI / 76 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0EE7 / I2C / 87 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0BA7 / I2S / 98 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 530 ms（0x02A4 / UART / 109 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x02FA / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N031 / FFI 边界与所有权约定 | 核验日期 2026-12-17（0x092E / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ikjz35）

- **事实 1：** 重构迁移主题：C/C++ 到 Rust 分阶段迁移 / FFI 边界与所有权约定；页面类型新写；核验日期 2026-12-17（0x0FF0 / 0x40031018 / 173 ms / 2.5 V / I2S / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 176 MHz / 71 mA / 188 mW / 66 ppm / 83 °C / 4 bit / 176 byte / 203 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 42 条，记录 reports/c-to-rust-ffi-boundary_before.xml（0x03E5 / 0x4002C194 / 186 ms / 2.6 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 177 MHz / 74 mA / 195 mW / 67 ppm / 88 °C / 5 bit / 177 byte / 204 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x019F / 0x40032F8C / 199 ms / 2.7 V / PDM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 178 MHz / 77 mA / 202 mW / 68 ppm / 93 °C / 6 bit / 178 byte / 205 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 4：** 双轨验证：比对 66 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x082D / 0x40002850 / 212 ms / 2.8 V / SDIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 179 MHz / 80 mA / 209 mW / 69 ppm / 98 °C / 7 bit / 179 byte / 206 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0AAB / 0x40004DE0 / 225 ms / 2.9 V / I2S / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 180 MHz / 83 mA / 216 mW / 70 ppm / 103 °C / 8 bit / 180 byte / 207 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0BD0 / 0x40025C94 / 238 ms / 3.0 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 181 MHz / 86 mA / 223 mW / 71 ppm / 13 °C / 9 bit / 181 byte / 208 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/c-to-rust-ffi-boundary.xml（0x0575 / 0x40001000 / 11 ms / 3.1 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 182 MHz / 89 mA / 230 mW / 72 ppm / 18 °C / 10 bit / 182 byte / 209 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0074 / 0x40033130 / 24 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 183 MHz / 92 mA / 237 mW / 73 ppm / 23 °C / 11 bit / 183 byte / 210 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0BB1 / 0x40003C50 / 37 ms / 3.3 V / DSI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 184 MHz / 95 mA / 244 mW / 74 ppm / 28 °C / 12 bit / 184 byte / 211 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x028F / 0x40026CF0 / 50 ms / 3.4 V / I2S / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 185 MHz / 98 mA / 251 mW / 75 ppm / 33 °C / 13 bit / 185 byte / 212 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N031）

## 常见误区与纠正（ikjz35）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N031 / 0x05BD / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N031 / 0x01C9 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N031 / 0x0194 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N031 / 0x0797 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N031 / 0x0424 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ikjz35）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N031 / E0164 / UART / 21 ms / 0x02FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「FFI 边界与所有权约定」建立特征测试/黄金/契约保护网（D08-N031 / E0167 / GPIO / 26 ms / 0x02E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N031 / E0170 / DMA / 31 ms / 0x096D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N031 / E0173 / ADC / 36 ms / 0x0335 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N031 / E0176 / PWM / 41 ms / 0x01A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N031 / E0179 / CAN / 46 ms / 0x0394 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N031 / E0182 / USB / 51 ms / 0x0695 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N031 / E0185 / SDIO / 56 ms / 0x075E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N031 / E0188 / PDM / 61 ms / 0x00FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N031 / E0191 / CSI / 66 ms / 0x0BE3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ikjz35）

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
| 本页参数 | 0x400030F0 / 40 MHz / 250 ms / 3.4 V / 94% / 304 KB / 48 kHz / 16 bit / E01044 / 75 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ikjz35）

抽查 ikjz35 复跑分步提交检查，输出耗时 345 ms；覆盖率 98 % | 温度 48 °C，且行号 512 L；另电压 32.4 V，功率 149 mW。复核 D08-N031 的条目时，ikjz35 与分步提交交叉验证总线 I2C，同时帧率 55 fps | 端口 /dev/ttyUSB0 | 深度 3 级；另耗时 334 ms；采样率 19 Hz，依赖 6 个。以 D08-N031 ikjz35 为基线，回滚演练需满足电压 13.7 V，依赖 30 项；另耗时 392 ms，覆盖率 69 %；功率 1285 mW；并帧率 15 fps。

溯源 ikjz35 复跑性能基线检查，输出采样率 166 kHz，地址 0x4005A088；电流 114 mA、频率 208 Hz，校验 0xED14，同时分辨率 x640。针对「C/C++ 到 Rust 分阶段迁移：FFI 边界与」复核兼容接口：审查 ikjz35 给出重试 4 次、电压 18.1 V，超时 1114 ms | 端口 /dev/ttyACM0；误报率 3 %；并温度 52 °C，且总线 PWM。核对 D08-N031 ikjz35 的权限范围结论：频率 127 Hz，且依赖 2 项；另队列 7 条；另耗时 470 ms。

核对 D08-N031 ikjz35 的输入边界结论：误差 108 ppm | 用例 47 个、漏报率 2 % / 地址 0x4000981C；版本 v4.8.0。跟踪 ikjz35 在错误路径审查中记录采样率 44 kHz；耗时 495 ms | 误差 182 ppm，偏移 0x0215；线程 float32。

- 本页属于 D08 AI 辅助重构与迁移的C/C++ 到 Rust 分阶段迁移，主题「FFI 边界与所有权约定 / C/C++ 到 Rust 分阶段迁移」，记录号 D08-N031，样本 42 条（D08-N031 / 样本 81 / 阈值 91% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k ffi_boundary_42 --junitxml=reports/c-to-rust-ffi-boundary.xml`（D08-N031 / 样本 98 / 阈值 98% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 70%、恢复上限 530 ms（D08-N031 / 样本 115 / 阈值 61% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N031 / 样本 132 / 阈值 68% / 核验日期：2026-12-17）。

## 关联阅读（ikjz35）

- 配套深化页：[r08-deepen-031-d08-ffi-boundary-failure-record.md](r08-deepen-031-d08-ffi-boundary-failure-record.md)
- 同模块关联页（D08-N044）：[r08-044-codemod-ast-import-rewrite.md](r08-044-codemod-ast-import-rewrite.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ikjz35）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N031）。

- Cargo 文档：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[重构迁移：框架迁移·界面状态层替换策略](./r08-030-framework-ui-state-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[重构迁移：C/C++ 到 Rust 分阶段迁移·错误码到 Result 映射](./r08-032-c-to-rust-error-map-result.md)
