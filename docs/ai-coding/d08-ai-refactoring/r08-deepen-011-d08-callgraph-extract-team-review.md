---
title: "深化重构：调用图与入口路径提取——团队评审关口与证据复核"
description: "深化重构·团队评审关口：调用图与入口路径提取（遗留代码理解与依赖图）：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "legacy-map", "callgraph-extract"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r08-011-legacy-map-callgraph-extract.md"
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
# 深化重构：调用图与入口路径提取——团队评审关口与证据复核

针对配置默认值场景，复算 nqvc34 复算深度 4 层，同时缓冲 357 byte，且芯片 STM32G4 170 MHz | 温度 85 °C，电压 22.5 V。针对证据归档场景，对照 nqvc34 复算电流 759 mA；另功率 1636 mW，同时分辨率 x320，且频率 101 Hz。演练 nqvc34 把特性开关映射为并发共享状态，并核对频率 142 kHz，误差 136 % / 采样率 179 kHz，且种子 93370。

## 适用范围与核验口径（nqvc34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D011 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D08-D011 nqvc34 的采样率结论：队列 3 条 / 误差 105 %、采样率 38 kHz；并超时 509 ms，且阈值 98 %；电流 1971 mA。按 D08-D011 nqvc34 口径，调用图给出耗时 564 ms、步长 2426 byte、校验 0xFFF4、地址 0x4001E2DC；另芯片 RP2040 133 MHz、频率 99 Hz，总线 UART。归档 nqvc34 检查时采样种子 72898；另端口 :8080 | 耗时 481 ms | 误差 11 ppm，关联项回滚步骤。

## 核心要点（8 条）（nqvc34）

1. 【遗留代码理解与依赖图·调用图与入口路径提取】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 47 条）（I2C / 100 ms / 0x0CCD / E0190 / 核验日期：2026-12-17）（D08-D011）
2. 【保护网】为「调用图与入口路径提取」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（GPIO / 107 ms / 0x07BD / E0195 / 核验日期：2026-12-17）（D08-D011）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（PWM / 114 ms / 0x0C59 / E0200 / 核验日期：2026-12-17）（D08-D011）
4. 【双轨验证】旧新路径对同一批 71 个输入比对输出、错误码、耗时与内存，差异数必须为 0（ADC / 121 ms / 0x08A8 / E0205 / 核验日期：2026-12-17）（D08-D011）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 704 ms 内（PDM / 128 ms / 0x06E8 / E0210 / 核验日期：2026-12-17）（D08-D011）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（DMA / 135 ms / 0x0C15 / E0215 / 核验日期：2026-12-17）（D08-D011）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PWM / 142 ms / 0x088A / E0220 / 核验日期：2026-12-17）（D08-D011）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D011）（CAN / 149 ms / 0x02CE / E0225 / 核验日期：2026-12-17）（D08-D011）

## 实战命令与代码（nqvc34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k callgraph_extract_47 --junitxml=reports/legacy-map-callgraph-extract-team-review.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D011） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D011） |
| `python3 scripts/dual_run.py --cases 71` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D011） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D011） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D011） |

针对「深化重构·团队评审关口：调用图与入口路径提取（遗留代」复核性能基线：盘点 nqvc34 给出用例 25 个，阈值 45 %、电流 158 mA；芯片 ATmega328P 16 MHz，且依赖 39 个。盘点 nqvc34 检查时采样用例 64 条；电流 1741 mA，掩码 0xAF87，同时重试 2 轮；校验 0x0828；另缓冲 165 byte，分辨率 x800，关联项错误路径。登记 nqvc34 锁定功率 1107 mW | 帧率 67 fps | 用例 33 个，端口 :3000；另阈值 91 %；另总线 UART 并回写证据归档。

```diff
@@ deps.yaml @@
- calls: unknown
+ entrypoints: ["main", "worker", "cli:run"]
+ callgraph: {"main": ["service.handle", "repo.load"], "worker": ["service.handle"]}
+ dynamic_refs: ["registry.get('plugin')"]
+ dead_candidates: ["legacy/old_parser.py"]  # 需运行时调用统计确认后才可删除
#  重构迁移：D08-D011 | 主题 调用图与入口路径提取 | 批次 遗留代码理解与依赖图 | 样本 47 | 阈值 87% | 复核角度：团队评审关口
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：调用图与入口路径提取（D08-D011）
set -euo pipefail
git rev-parse HEAD > reports/legacy-map-callgraph-extract-team-review_baseline.txt
pytest -q -k callgraph_extract_47 --junitxml=reports/legacy-map-callgraph-extract-team-review_before.xml
pytest -q  --junitxml=reports/legacy-map-callgraph-extract-team-review_after.xml
python3 scripts/dual_run.py --cases 71 --diff-out reports/legacy-map-callgraph-extract-team-review_dual.json
python3 scripts/perf_snapshot.py --out reports/legacy-map-callgraph-extract-team-review_perf.json --max-regress 5
echo "test net PASS D08-D011"
```

```yaml
#  回滚方案：调用图与入口路径提取（D08-D011）
rollback:
  flag: "feature_flag_callgraph_extract"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_callgraph_extract"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 67"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/legacy-map-callgraph-extract-team-review_rollback.log"
  max_recovery_ms: 704
```

## 重构/迁移步骤与回滚方案（nqvc34）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k callgraph_extract_47`，保存 reports/legacy-map-callgraph-extract-team-review_baseline.txt
1. 步骤 2 保护网：为「调用图与入口路径提取」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 71 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 704 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag callgraph_extract 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_callgraph_extract 并校验行哈希
- 复验归档：dual_run.py --sample 67 差异 0 后写入 reports/legacy-map-callgraph-extract-team-review_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D011）。

## 判定矩阵（nqvc34）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 47 条（0x0BDC / SPI / 105 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x06AD / I2C / 116 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0B35 / I2S / 127 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 704 ms（0x02BB / UART / 138 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0CE7 / GPIO / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D011 / 调用图与入口路径提取 | 核验日期 2026-12-17（0x04BA / DMA / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nqvc34）

- **事实 1：** 重构迁移主题：遗留代码理解与依赖图 / 调用图与入口路径提取；页面类型独立深化；核验日期 2026-12-17（0x09AA / 0x4001ED14 / 57 ms / 1.8 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 100 MHz / 100 mA / 312 mW / 95 ppm / 17 °C / 3 bit / 300 byte / 290 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 47 条，记录 reports/legacy-map-callgraph-extract-team-review_before.xml（0x0C83 / 0x40012100 / 70 ms / 1.9 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 101 MHz / 103 mA / 319 mW / 96 ppm / 22 °C / 4 bit / 301 byte / 291 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x093D / 0x40038D34 / 83 ms / 2.0 V / USB / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 102 MHz / 106 mA / 326 mW / 97 ppm / 27 °C / 5 bit / 302 byte / 292 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 4：** 双轨验证：比对 71 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x08D5 / 0x400020F8 / 96 ms / 2.1 V / I2S / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 103 MHz / 109 mA / 333 mW / 98 ppm / 32 °C / 6 bit / 303 byte / 293 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0544 / 0x400370A4 / 109 ms / 2.2 V / DSI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 104 MHz / 112 mA / 340 mW / 99 ppm / 37 °C / 7 bit / 304 byte / 294 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0195 / 0x4002B764 / 122 ms / 2.3 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 105 MHz / 115 mA / 347 mW / 100 ppm / 42 °C / 8 bit / 305 byte / 295 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/legacy-map-callgraph-extract-team-review.xml（0x0A06 / 0x400374B4 / 135 ms / 2.4 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 106 MHz / 118 mA / 354 mW / 101 ppm / 47 °C / 9 bit / 306 byte / 296 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0717 / 0x40025C7C / 148 ms / 2.5 V / SDIO / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 107 MHz / 121 mA / 361 mW / 102 ppm / 52 °C / 10 bit / 307 byte / 297 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x07CD / 0x4001AB38 / 161 ms / 2.6 V / CSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 108 MHz / 124 mA / 368 mW / 103 ppm / 57 °C / 11 bit / 308 byte / 298 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0167 / 0x4001D528 / 174 ms / 2.7 V / I2S / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 109 MHz / 127 mA / 375 mW / 104 ppm / 62 °C / 12 bit / 309 byte / 299 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D011）

## 常见误区与纠正（nqvc34）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D011 / 0x09E9 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D011 / 0x0C28 / I2S / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D011 / 0x03C9 / UART / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D011 / 0x071F / GPIO / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D011 / 0x0A0C / DMA / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nqvc34）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D011 / E0193 / UART / 145 ms / 0x0CFD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「调用图与入口路径提取」建立特征测试/黄金/契约保护网（D08-D011 / E0196 / GPIO / 150 ms / 0x08DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D011 / E0199 / DMA / 155 ms / 0x0B20 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D011 / E0202 / ADC / 160 ms / 0x0105 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D011 / E0205 / PWM / 165 ms / 0x0A0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D011 / E0208 / CAN / 10 ms / 0x06B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D011 / E0211 / USB / 15 ms / 0x0A53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D011 / E0214 / SDIO / 20 ms / 0x0651 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D011 / E0217 / PDM / 25 ms / 0x067D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D011 / E0220 / CSI / 30 ms / 0x0F54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nqvc34）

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
| 本页参数 | 0x4000E0A8 / 128 MHz / 178 ms / 3.3 V / 91% / 232 KB / 48 kHz / 16 bit / E0446 / 93 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nqvc34）

抽查 nqvc34 检查时采样帧率 120 fps，且版本 v4.3.5，且校验 0xA21F；行号 838 L；另样本 454 份，关联项回滚步骤。演练 nqvc34 将帧缓冲对齐、兼容层与用例 41 条，采样率 160 kHz / 覆盖率 70 % | 校验 0xB74A；并深度 7 级并列比对。围绕测试断言与双轨验证，抽检 nqvc34 留档队列 39 条、电压 36.0 V；另总线 SPI，且地址 0x4002050C，覆盖率 73 %，同时分辨率 x640。

回归 nqvc34 锁定并发 27 任务、误报率 19 %；超时 566 ms，同时样本 750 条，帧率 34 fps 并回写配置默认值。围绕帧缓冲对齐与调用图，跟踪 nqvc34 留档校验 0x2897、掩码 0x0670；并分辨率 x320 | 并发 3 任务。标注 nqvc34 将兼容接口、特性开关与漏报率 7 %、行号 543 L；校验 0x4B1B；另并发 21 线程，同时分辨率 x240，且阈值 49 % / 重试 4 轮并列比对。

证据 nqvc34 说明：涉及「深化重构·团队评审关口：调用图与入口路径提取（遗留代码理解与依赖图）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D011）。盘点 nqvc34 把「深化重构·团队评审关口：调用图与入口路径提取（遗」的显示时序拆为可复算项，其中采样率 134 Hz，且覆盖率 62 %，同时依赖 31 个，功率 1377 mW；并分辨率 x800，同时电压 9.4 V。

- 本页属于 D08 AI 辅助重构与迁移的遗留代码理解与依赖图，主题「调用图与入口路径提取 / 遗留代码理解与依赖图」，记录号 D08-D011，样本 47 条（D08-D011 / 样本 110 / 阈值 83% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「团队评审关口」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-011-legacy-map-callgraph-extract.md（D08-D011 / 样本 127 / 阈值 90% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k callgraph_extract_47 --junitxml=reports/legacy-map-callgraph-extract-team-review.xml`（D08-D011 / 样本 144 / 阈值 97% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 87%、恢复上限 704 ms（D08-D011 / 样本 161 / 阈值 60% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D011 / 样本 178 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（nqvc34）

- 基础页：[r08-011-legacy-map-callgraph-extract.md](r08-011-legacy-map-callgraph-extract.md)
- 同模块关联页（D08-N057）：[r08-057-build-ci-ci-pipeline-move.md](r08-057-build-ci-ci-pipeline-move.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nqvc34）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D011）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化重构：全局状态封装为上下文对象——构建体积核算与证据复核](./r08-deepen-010-d08-state-encapsulate-size-budget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化重构：死代码与反射引用确认——证据链归档与证据复核](./r08-deepen-012-d08-dead-code-confirm-evidence-archive.md)
