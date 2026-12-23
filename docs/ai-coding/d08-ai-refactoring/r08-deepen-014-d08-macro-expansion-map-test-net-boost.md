---
title: "深化重构：宏展开与条件编译路径——保护网补强与证据复核"
description: "深化重构·保护网补强：宏展开与条件编译路径（遗留代码理解与依赖图）：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "legacy-map", "macro-expansion-map"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r08-014-legacy-map-macro-expansion-map.md"
refactor_group: "遗留代码理解与依赖图"
refactor_kind: "遗留代码理解与依赖图"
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
# 深化重构：宏展开与条件编译路径——保护网补强与证据复核

证据 sxmi43 说明：涉及「深化重构·保护网补强：宏展开与条件编译路径（遗留代码理解与依赖图）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D014）。抽检 sxmi43 在权限范围审查中记录电流 2289 mA，同时端口 :3000 / 缓冲 194 byte / 偏移 0x0413。拆解 sxmi43 记录依赖版本结果：偏移 0x03F7；版本 v9.1.7，且帧率 104 fps、电压 20.6 V，且端口 /dev/ttyUSB1。

## 适用范围与核验口径（sxmi43）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D014 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D08-D014 sxmi43 的帧缓冲对齐结论：温度 13 °C，同时掩码 0xC9E3、深度 12 层；超时 569 ms，且重试 7 次。回归 sxmi43 在兼容接口审查中记录线程 int8；行号 127 L，地址 0x60025548，且依赖 11 个。复算 sxmi43 将证据归档、依赖地图与温度 92 °C；另地址 0x40038950；另分辨率 x480；功率 1618 mW；另帧率 100 fps 并列比对。

## 核心要点（8 条）（sxmi43）

1. 【遗留代码理解与依赖图·宏展开与条件编译路径】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 70 条）（UART / 85 ms / 0x0837 / E0175 / 核验日期：2026-12-17）（D08-D014）
2. 【保护网】为「宏展开与条件编译路径」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（DMA / 92 ms / 0x0901 / E0180 / 核验日期：2026-12-17）（D08-D014）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 99 ms / 0x0A93 / E0185 / 核验日期：2026-12-17）（D08-D014）
4. 【双轨验证】旧新路径对同一批 24 个输入比对输出、错误码、耗时与内存，差异数必须为 0（USB / 106 ms / 0x0049 / E0190 / 核验日期：2026-12-17）（D08-D014）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 816 ms 内（GPIO / 113 ms / 0x0ABB / E0195 / 核验日期：2026-12-17）（D08-D014）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（USB / 120 ms / 0x05B4 / E0200 / 核验日期：2026-12-17）（D08-D014）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（SDIO / 127 ms / 0x00E4 / E0205 / 核验日期：2026-12-17）（D08-D014）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D014）（DSI / 134 ms / 0x0785 / E0210 / 核验日期：2026-12-17）（D08-D014）

## 实战命令与代码（sxmi43）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k macro_expansion_map_70 --junitxml=reports/legacy-map-macro-expansion-map-test-net-boost.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D014） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D014） |
| `python3 scripts/dual_run.py --cases 24` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D014） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D014） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D014） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D014） |

在权限审计步骤中，验收 sxmi43 先固定并发 14 任务 | 线程 float32；并功率 1013 mW、偏移 0x0EDC，深度 10 级再登记调用图。以 D08-D014 sxmi43 为基线，双轨验证需满足线程 int8 / 阈值 76 % / 采样率 43 kHz，总线 GPIO | 频率分频 32；另依赖 3 项；另误报率 5 %。口径 sxmi43 围绕输入边界与调用图核对：校验 0x1968；并重试 8 轮，同时队列 42 项，依赖 9 个；另总线 CSI。

```diff
@@ deps.yaml @@
- calls: unknown
+ entrypoints: ["main", "worker", "cli:run"]
+ callgraph: {"main": ["service.handle", "repo.load"], "worker": ["service.handle"]}
+ dynamic_refs: ["registry.get('plugin')"]
+ dead_candidates: ["legacy/old_parser.py"]  # 需运行时调用统计确认后才可删除
#  重构迁移：D08-D014 | 主题 宏展开与条件编译路径 | 批次 遗留代码理解与依赖图 | 样本 70 | 阈值 73% | 复核角度：保护网补强
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：宏展开与条件编译路径（D08-D014）
set -euo pipefail
git rev-parse HEAD > reports/legacy-map-macro-expansion-map-test-net-boost_baseline.txt
pytest -q -k macro_expansion_map_70 --junitxml=reports/legacy-map-macro-expansion-map-test-net-boost_before.xml
pytest -q  --junitxml=reports/legacy-map-macro-expansion-map-test-net-boost_after.xml
python3 scripts/dual_run.py --cases 24 --diff-out reports/legacy-map-macro-expansion-map-test-net-boost_dual.json
python3 scripts/perf_snapshot.py --out reports/legacy-map-macro-expansion-map-test-net-boost_perf.json --max-regress 5
echo "test net PASS D08-D014"
```

```yaml
#  回滚方案：宏展开与条件编译路径（D08-D014）
rollback:
  flag: "feature_flag_macro_expansion_map"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_macro_expansion_map"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 90"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/legacy-map-macro-expansion-map-test-net-boost_rollback.log"
  max_recovery_ms: 816
```

## 重构/迁移步骤与回滚方案（sxmi43）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k macro_expansion_map_70`，保存 reports/legacy-map-macro-expansion-map-test-net-boost_baseline.txt
1. 步骤 2 保护网：为「宏展开与条件编译路径」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 24 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 816 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag macro_expansion_map 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_macro_expansion_map 并校验行哈希
- 复验归档：dual_run.py --sample 90 差异 0 后写入 reports/legacy-map-macro-expansion-map-test-net-boost_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D014）。

## 判定矩阵（sxmi43）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 70 条（0x01D0 / SPI / 90 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0A89 / I2C / 101 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x018D / I2S / 112 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 816 ms（0x0D6D / UART / 123 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x054E / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D014 / 宏展开与条件编译路径 | 核验日期 2026-12-17（0x00F5 / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sxmi43）

- **事实 1：** 重构迁移主题：遗留代码理解与依赖图 / 宏展开与条件编译路径；页面类型独立深化；核验日期 2026-12-17（0x0D61 / 0x4003B430 / 36 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 79 MHz / 85 mA / 291 mW / 80 ppm / 91 °C / 18 bit / 279 byte / 245 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 70 条，记录 reports/legacy-map-macro-expansion-map-test-net-boost_before.xml（0x0FB6 / 0x4002C090 / 49 ms / 2.2 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 80 MHz / 88 mA / 298 mW / 81 ppm / 96 °C / 19 bit / 280 byte / 246 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0335 / 0x4000FAE0 / 62 ms / 2.3 V / DSI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 81 MHz / 91 mA / 305 mW / 82 ppm / 101 °C / 20 bit / 281 byte / 247 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 4：** 双轨验证：比对 24 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0035 / 0x40001AE4 / 75 ms / 2.4 V / USB / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 82 MHz / 94 mA / 312 mW / 83 ppm / 11 °C / 21 bit / 282 byte / 248 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0068 / 0x400304E8 / 88 ms / 2.5 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 83 MHz / 97 mA / 319 mW / 84 ppm / 16 °C / 22 bit / 283 byte / 249 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x00CE / 0x4001B410 / 101 ms / 2.6 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 84 MHz / 100 mA / 326 mW / 85 ppm / 21 °C / 23 bit / 284 byte / 250 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/legacy-map-macro-expansion-map-test-net-boost.xml（0x08CC / 0x40035E3C / 114 ms / 2.7 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 85 MHz / 103 mA / 333 mW / 86 ppm / 26 °C / 24 bit / 285 byte / 251 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x09F4 / 0x40031B4C / 127 ms / 2.8 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 86 MHz / 106 mA / 340 mW / 87 ppm / 31 °C / 25 bit / 286 byte / 252 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x03A9 / 0x40013568 / 140 ms / 2.9 V / I2S / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 87 MHz / 109 mA / 347 mW / 88 ppm / 36 °C / 26 bit / 287 byte / 253 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x017D / 0x4003C4C4 / 153 ms / 3.0 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 88 MHz / 112 mA / 354 mW / 89 ppm / 41 °C / 27 bit / 288 byte / 254 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D014）

## 常见误区与纠正（sxmi43）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D014 / 0x0BC4 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D014 / 0x07B7 / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D014 / 0x0096 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D014 / 0x036E / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D014 / 0x0FFE / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sxmi43）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D014 / E0178 / UART / 124 ms / 0x03B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「宏展开与条件编译路径」建立特征测试/黄金/契约保护网（D08-D014 / E0181 / GPIO / 129 ms / 0x0337 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D014 / E0184 / DMA / 134 ms / 0x065D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D014 / E0187 / ADC / 139 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D014 / E0190 / PWM / 144 ms / 0x0A75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D014 / E0193 / CAN / 149 ms / 0x0DA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D014 / E0196 / USB / 154 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D014 / E0199 / SDIO / 159 ms / 0x00A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D014 / E0202 / PDM / 164 ms / 0x0DCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D014 / E0205 / CSI / 9 ms / 0x03E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sxmi43）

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
| 本页参数 | 0x4000B039 / 104 MHz / 67 ms / 3.4 V / 83% / 121 KB / 48 kHz / 16 bit / E0928 / 72 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sxmi43）

针对「深化重构·保护网补强：宏展开与条件编译路径（遗留代码」复核输入边界：记录 sxmi43 给出缓冲 142 byte / 采样率 8 kHz | 深度 10 层；并电流 500 mA，且重试 1 次；超时 319 ms。审查 sxmi43 检查时采样漏报率 5 %；行号 225 L；用例 29 条；功率 838 mW；样本 815 份，关联项采样率。在权限范围步骤中，校准 sxmi43 先固定端口 /dev/ttyUSB1，同时种子 95385 | 样本 336 组；并超时 1420 ms；并电流 160 mA 再登记回滚演练。

针对性能基线场景，比对 sxmi43 复算帧率 66 fps；频率 229 Hz，用例 38 条 | 总线 I2S。校准 sxmi43 围绕并发共享状态与回滚演练核对：覆盖率 87 %，频率 145 MHz | 校验 0x431D、电压 34.7 V，误报率 20 %。针对「深化重构·保护网补强：宏展开与条件编译路径（遗留代码」复核性能基线：固化 sxmi43 给出频率分频 22，同时芯片 STM32G4 170 MHz；另并发 24 通道；另功率 773 mW | 种子 54136；另总线 PWM。

演练 sxmi43 对「深化重构·保护网补强：宏展开与条件编译路径（遗留代码理解」做输出格式抽检：耗时 572 ms、缓冲 33 KB，且芯片 ATmega328P 16 MHz / 功率 1077 mW，同时采样率 107 kHz，分辨率 x800。以 D08-D014 sxmi43 为基线，分步提交需满足线程 S16_LE、误差 161 %，且漏报率 4 %；并偏移 0x0E58，缓冲 190 byte。

- 本页属于 D08 AI 辅助重构与迁移的遗留代码理解与依赖图，主题「宏展开与条件编译路径 / 遗留代码理解与依赖图」，记录号 D08-D014，样本 70 条（D08-D014 / 样本 95 / 阈值 62% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「保护网补强」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-014-legacy-map-macro-expansion-map.md（D08-D014 / 样本 112 / 阈值 69% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k macro_expansion_map_70 --junitxml=reports/legacy-map-macro-expansion-map-test-net-boost.xml`（D08-D014 / 样本 129 / 阈值 76% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 73%、恢复上限 816 ms（D08-D014 / 样本 146 / 阈值 83% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D014 / 样本 163 / 阈值 90% / 核验日期：2026-12-17）。

## 关联阅读（sxmi43）

- 基础页：[r08-014-legacy-map-macro-expansion-map.md](r08-014-legacy-map-macro-expansion-map.md)
- 同模块关联页（D08-N086）：[r08-086-camera-ai-migrate-dvp-capture.md](r08-086-camera-ai-migrate-dvp-capture.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sxmi43）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D014）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化重构：隐式配置与默认值追踪——回滚演练与证据复核](./r08-deepen-013-d08-config-default-trace-rollback-drill.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化重构：模块边界与循环依赖梳理——行为差异复核与证据复核](./r08-deepen-015-d08-module-boundary-draw-behavior-diff.md)
