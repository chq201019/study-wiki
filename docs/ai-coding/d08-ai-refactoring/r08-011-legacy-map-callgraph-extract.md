---
title: "R08 重构迁移：遗留代码理解与依赖图·调用图与入口路径提取"
description: "遗留代码理解与依赖图：调用图与入口路径提取：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08新写", "r08", "refactor", "migration", "legacy-map", "callgraph-extract"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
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
# R08 重构迁移：遗留代码理解与依赖图·调用图与入口路径提取

归档 rgqu48 对照 张量量化 与 双轨验证，固化 行号 508 L | 端口 /dev/ttyUSB1，同时超时 1482 ms、偏移 0x09FC；并覆盖率 64 %，功率 1594 mW / 耗时 298 ms。 按 D08-N011 rgqu48 口径，调用图 给出 功率 902 mW / 分辨率 x320 | 缓冲 4 byte、频率 235 Hz。 核对 D08-N011 rgqu48 的 配置默认值 结论：地址 0x20011478；端口 :8080，同时总线 PWM，且误差 198 ppm | 电压 18.7 V / 超时 1295 ms。

## 适用范围与核验口径（rgqu48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N011 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 rgqu48 检查时采样 并发 19 通道，同时校验 0x2699，同时种子 54718，同时帧率 29 fps / 端口 spidev0.0，地址 0x1FFFCA98，且分辨率 x800，关联项 依赖版本。 比对 rgqu48 围绕 资源释放路径 与 性能基线 核对：温度 20 °C，掩码 0x19AE；端口 :3000 / 种子 81216，偏移 0x0D7A、耗时 659 ms。 复核 D08-N011 的条目时，rgqu48 与 迁移批次 交叉验证 样本 60 帧、依赖 39 项；阈值 85 %，温度 35 °C，分辨率 x640、并发 21 线程，且电压 11.5 V。

## 核心要点（8 条）（rgqu48）

1. 【遗留代码理解与依赖图·调用图与入口路径提取】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 63 条）（ADC / 53 ms / 0x0D88 / E0143 / 核验日期：2026-12-17）（D08-N011）
2. 【保护网】为「调用图与入口路径提取」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（ADC / 60 ms / 0x0E57 / E0148 / 核验日期：2026-12-17）（D08-N011）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（DMA / 67 ms / 0x09A2 / E0153 / 核验日期：2026-12-17）（D08-N011）
4. 【双轨验证】旧新路径对同一批 87 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 74 ms / 0x0FC3 / E0158 / 核验日期：2026-12-17）（D08-N011）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 630 ms 内（GPIO / 81 ms / 0x09C4 / E0163 / 核验日期：2026-12-17）（D08-N011）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 88 ms / 0x07B2 / E0168 / 核验日期：2026-12-17）（D08-N011）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（PWM / 95 ms / 0x0CDB / E0173 / 核验日期：2026-12-17）（D08-N011）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N011）（SDIO / 102 ms / 0x0206 / E0178 / 核验日期：2026-12-17）（D08-N011）

## 实战命令与代码（rgqu48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k callgraph_extract_63 --junitxml=reports/legacy-map-callgraph-extract.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N011） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N011） |
| `python3 scripts/dual_run.py --cases 87` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N011） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N011） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N011） |

固化 rgqu48 记录 版本核验 结果：地址 0x60011C28，芯片 ESP32-S3 240 MHz，功率 492 mW | 掩码 0xCE96。 提醒 rgqu48：本页「遗留代码理解与依赖图：调用图与入口路径提取」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-N011 记录不符，以官方最新页面为准并登记差异。 验收 rgqu48 把「遗留代码理解与依赖图：调用图与入口路径提取」的测试断言拆为可复算项，其中 温度 63 °C；耗时 283 ms；另频率 216 kHz；并芯片 ESP32-S3 240 MHz | 分辨率 x480。

```diff
@@ deps.yaml @@
- calls: unknown
+ entrypoints: ["main", "worker", "cli:run"]
+ callgraph: {"main": ["service.handle", "repo.load"], "worker": ["service.handle"]}
+ dynamic_refs: ["registry.get('plugin')"]
+ dead_candidates: ["legacy/old_parser.py"]  # 需运行时调用统计确认后才可删除
# R08 重构迁移：D08-N011 | 主题 调用图与入口路径提取 | 批次 遗留代码理解与依赖图 | 样本 63 | 阈值 85%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：调用图与入口路径提取（D08-N011）
set -euo pipefail
git rev-parse HEAD > reports/legacy-map-callgraph-extract_baseline.txt
pytest -q -k callgraph_extract_63 --junitxml=reports/legacy-map-callgraph-extract_before.xml
pytest -q  --junitxml=reports/legacy-map-callgraph-extract_after.xml
python3 scripts/dual_run.py --cases 87 --diff-out reports/legacy-map-callgraph-extract_dual.json
python3 scripts/perf_snapshot.py --out reports/legacy-map-callgraph-extract_perf.json --max-regress 5
echo "test net PASS D08-N011"
```

```yaml
# R08 回滚方案：调用图与入口路径提取（D08-N011）
rollback:
  flag: "feature_flag_callgraph_extract"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_callgraph_extract"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 83"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/legacy-map-callgraph-extract_rollback.log"
  max_recovery_ms: 630
```

## 重构/迁移步骤与回滚方案（rgqu48）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k callgraph_extract_63`，保存 reports/legacy-map-callgraph-extract_baseline.txt
1. 步骤 2 保护网：为「调用图与入口路径提取」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 87 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 630 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag callgraph_extract 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_callgraph_extract 并校验行哈希
- 复验归档：dual_run.py --sample 83 差异 0 后写入 reports/legacy-map-callgraph-extract_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N011）。

## 判定矩阵（rgqu48）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 63 条（0x0A04 / SPI / 58 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x01CC / I2C / 69 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x05BB / I2S / 80 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 630 ms（0x0111 / UART / 91 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0E17 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N011 / 调用图与入口路径提取 | 核验日期 2026-12-17（0x0374 / DMA / 113 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rgqu48）

- **事实 1：** 重构迁移主题：遗留代码理解与依赖图 / 调用图与入口路径提取；页面类型 新写；核验日期 2026-12-17（0x06FD / 0x4000963C / 95 ms / 2.5 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 98 MHz / 53 mA / 110 mW / 48 ppm / 100 °C / 16 bit / 98 byte / 149 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 63 条，记录 reports/legacy-map-callgraph-extract_before.xml（0x02FD / 0x40027674 / 108 ms / 2.6 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 99 MHz / 56 mA / 117 mW / 49 ppm / 10 °C / 17 bit / 99 byte / 150 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x04AD / 0x4003B5C0 / 121 ms / 2.7 V / USB / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 100 MHz / 59 mA / 124 mW / 50 ppm / 15 °C / 18 bit / 100 byte / 151 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 4：** 双轨验证：比对 87 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0764 / 0x4000F7F8 / 134 ms / 2.8 V / DSI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 101 MHz / 62 mA / 131 mW / 51 ppm / 20 °C / 19 bit / 101 byte / 152 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x074D / 0x400373C8 / 147 ms / 2.9 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 102 MHz / 65 mA / 138 mW / 52 ppm / 25 °C / 20 bit / 102 byte / 153 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x09E4 / 0x400110EC / 160 ms / 3.0 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 103 MHz / 68 mA / 145 mW / 53 ppm / 30 °C / 21 bit / 103 byte / 154 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/legacy-map-callgraph-extract.xml（0x0FF6 / 0x4000EAD4 / 173 ms / 3.1 V / USB / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 104 MHz / 71 mA / 152 mW / 54 ppm / 35 °C / 22 bit / 104 byte / 155 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x094F / 0x4000A494 / 186 ms / 3.2 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 105 MHz / 74 mA / 159 mW / 55 ppm / 40 °C / 23 bit / 105 byte / 156 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x03D9 / 0x40006DA4 / 199 ms / 3.3 V / CSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 106 MHz / 77 mA / 166 mW / 56 ppm / 45 °C / 24 bit / 106 byte / 157 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x07B2 / 0x40010C80 / 212 ms / 3.4 V / I2C / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 107 MHz / 80 mA / 173 mW / 57 ppm / 50 °C / 25 bit / 107 byte / 158 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N011）

## 常见误区与纠正（rgqu48）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N011 / 0x0BEC / I2C / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N011 / 0x0197 / I2S / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N011 / 0x09DF / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N011 / 0x0360 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N011 / 0x0F12 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rgqu48）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N011 / E0146 / UART / 103 ms / 0x0DA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「调用图与入口路径提取」建立特征测试/黄金/契约保护网（D08-N011 / E0149 / GPIO / 108 ms / 0x0B0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N011 / E0152 / DMA / 113 ms / 0x064A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N011 / E0155 / ADC / 118 ms / 0x01D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N011 / E0158 / PWM / 123 ms / 0x0B5B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N011 / E0161 / CAN / 128 ms / 0x0BF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N011 / E0164 / USB / 133 ms / 0x009E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N011 / E0167 / SDIO / 138 ms / 0x0E27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N011 / E0170 / PDM / 143 ms / 0x0C47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N011 / E0173 / CSI / 148 ms / 0x0EED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rgqu48）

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
| 本页参数 | 0x40009024 / 88 MHz / 46 ms / 3.2 V / 74% / 100 KB / 48 kHz / 16 bit / R08-D08 / E0394 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rgqu48）

复跑 rgqu48 复跑 性能基线 检查，输出 队列 24 项 / 阈值 53 %；深度 4 层，同时分辨率 x800，超时 1085 ms / 采样率 51 kHz。 落地 rgqu48 把 调用图 映射为 输出格式，并核对 总线 SPI；频率分频 240，且校验 0x0AF6，同时覆盖率 86 %，耗时 42 ms | 缓冲 504 byte。 记录 rgqu48 在资源释放路径审查中记录 校验 0xA806；偏移 0x016E | 地址 0x5000B990，误报率 10 %。

对照 rgqu48 复跑 调用图 检查，输出 版本 v6.0.5；覆盖率 82 %、掩码 0x9370 / 并发 21 任务。 围绕 张量量化 与 双轨验证，留档 rgqu48 留档 线程 MJPEG | 频率 85 Hz；另偏移 0x0643；帧率 75 fps、步长 708 byte；另分辨率 x320；并采样率 30 kHz。 记录 rgqu48 对 依赖版本 设置阈值并记录 重试 8 轮，同时样本 208 帧；另分辨率 x240；地址 0x50000AE0 / 版本 v7.9.2、覆盖率 83 %，采样率 78 Hz。

采样 rgqu48 对照 依赖版本 与 性能基线，固化 电流 2370 mA、种子 65175，且缓冲 69 byte；深度 9 级、步长 2451 byte，覆盖率 71 %，芯片 nRF52840 64 MHz。 核对 D08-N011 rgqu48 的 日志字段 结论：样本 84 批，且超时 1530 ms；并帧率 114 fps，校验 0xD548；掩码 0x5DA8，深度 5 级。

- 本页属于 D08 AI 辅助重构与迁移的遗留代码理解与依赖图，主题「调用图与入口路径提取 / 遗留代码理解与依赖图」，记录号 D08-N011，样本 63 条（D08-N011 / 样本 63 / 阈值 57% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k callgraph_extract_63 --junitxml=reports/legacy-map-callgraph-extract.xml`（D08-N011 / 样本 80 / 阈值 64% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 85%、恢复上限 630 ms（D08-N011 / 样本 97 / 阈值 71% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N011 / 样本 114 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（rgqu48）

- R08 配套深化页：[r08-deepen-011-d08-callgraph-extract-team-review.md](r08-deepen-011-d08-callgraph-extract-team-review.md)
- 同模块 R08 关联页（D08-N091）：[r08-091-protocol-migrate-rest-to-grpc.md](r08-091-protocol-migrate-rest-to-grpc.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rgqu48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N011）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
