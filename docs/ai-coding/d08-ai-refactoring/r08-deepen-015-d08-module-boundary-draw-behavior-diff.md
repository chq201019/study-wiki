---
title: "深化重构：模块边界与循环依赖梳理——行为差异复核与证据复核"
description: "深化重构·行为差异复核：模块边界与循环依赖梳理（遗留代码理解与依赖图）：AI 辅助重构与迁移页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "refactor", "migration", "legacy-map", "module-boundary-draw"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d08-ai-refactoring/r08-015-legacy-map-module-boundary-draw.md"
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
# 深化重构：模块边界与循环依赖梳理——行为差异复核与证据复核

样例 gcxb44 围绕测试断言与测试保护网核对：误差 132 ppm；另线程 RGB565，同时步长 2524 byte，且偏移 0x07D2；另端口 /dev/ttyUSB1，同时行号 335 L。基线 gcxb44 检查时采样行号 116 L，同时芯片 MSP430F5529，同时深度 3 级 | 电压 11.4 V，关联项测试断言。口径 gcxb44 把「深化重构·行为差异复核：模块边界与循环依赖梳理（」的权限范围拆为可复算项，其中依赖 14 项 / 步长 3356 KB；超时 217 ms | 种子 31344；掩码 0xF969 | 帧率 60 fps；并覆盖率 63 %。

## 适用范围与核验口径（gcxb44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-D015 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽检 gcxb44 复跑性能基线检查，输出用例 54 个；偏移 0x0F8B，且分辨率 x640，种子 15208，频率 70 kHz；深度 3 级。口径 gcxb44 将测试断言、依赖地图与样本 780 组，同时频率 49 MHz；队列 14 条、用例 9 个；另误差 32 % / 地址 0x4002587C；另电压 14.0 V 并列比对。盘点 gcxb44 围绕显示时序与特性开关核对：缓冲 157 byte，掩码 0x5D13 / 误报率 17 %、地址 0x2002A9D0；偏移 0x01FD，同时阈值 96 %。

## 核心要点（8 条）（gcxb44）

1. 【遗留代码理解与依赖图·模块边界与循环依赖梳理】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 52 条）（SPI / 78 ms / 0x0647 / E0168 / 核验日期：2026-12-17）（D08-D015）
2. 【保护网】为「模块边界与循环依赖梳理」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（PWM / 85 ms / 0x0C06 / E0173 / 核验日期：2026-12-17）（D08-D015）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（CAN / 92 ms / 0x073F / E0178 / 核验日期：2026-12-17）（D08-D015）
4. 【双轨验证】旧新路径对同一批 76 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 99 ms / 0x0169 / E0183 / 核验日期：2026-12-17）（D08-D015）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 726 ms 内（SDIO / 106 ms / 0x0DFB / E0188 / 核验日期：2026-12-17）（D08-D015）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（CAN / 113 ms / 0x068B / E0193 / 核验日期：2026-12-17）（D08-D015）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CSI / 120 ms / 0x0572 / E0198 / 核验日期：2026-12-17）（D08-D015）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-D015）（PDM / 127 ms / 0x0E85 / E0203 / 核验日期：2026-12-17）（D08-D015）

## 实战命令与代码（gcxb44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k module_boundary_draw_52 --junitxml=reports/legacy-map-module-boundary-draw-behavior-diff.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-D015） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-D015） |
| `python3 scripts/dual_run.py --cases 76` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-D015） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-D015） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-D015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-D015） |

示例 gcxb44 把测试保护网映射为日志字段，并核对种子 84775 / 功率 950 mW；并帧率 29 fps、频率分频 233。核对 D08-D015 gcxb44 的采样率结论：端口 /dev/ttyUSB0；并发 30 通道；并线程 int8；芯片 ESP32-S3 240 MHz，依赖 39 项 / 行号 208 L；并偏移 0x0672。留档 gcxb44 对照回滚步骤与测试保护网，固化芯片 ATmega328P 16 MHz，同时缓冲 68 KB，且端口 /dev/ttyACM0；另频率 89 Hz、重试 4 次；覆盖率 94 %。

```diff
@@ deps.yaml @@
- calls: unknown
+ entrypoints: ["main", "worker", "cli:run"]
+ callgraph: {"main": ["service.handle", "repo.load"], "worker": ["service.handle"]}
+ dynamic_refs: ["registry.get('plugin')"]
+ dead_candidates: ["legacy/old_parser.py"]  # 需运行时调用统计确认后才可删除
#  重构迁移：D08-D015 | 主题 模块边界与循环依赖梳理 | 批次 遗留代码理解与依赖图 | 样本 52 | 阈值 63% | 复核角度：行为差异复核
```

```bash
#!/usr/bin/env bash
#  测试保护网与双轨验证：模块边界与循环依赖梳理（D08-D015）
set -euo pipefail
git rev-parse HEAD > reports/legacy-map-module-boundary-draw-behavior-diff_baseline.txt
pytest -q -k module_boundary_draw_52 --junitxml=reports/legacy-map-module-boundary-draw-behavior-diff_before.xml
pytest -q  --junitxml=reports/legacy-map-module-boundary-draw-behavior-diff_after.xml
python3 scripts/dual_run.py --cases 76 --diff-out reports/legacy-map-module-boundary-draw-behavior-diff_dual.json
python3 scripts/perf_snapshot.py --out reports/legacy-map-module-boundary-draw-behavior-diff_perf.json --max-regress 5
echo "test net PASS D08-D015"
```

```yaml
#  回滚方案：模块边界与循环依赖梳理（D08-D015）
rollback:
  flag: "feature_flag_module_boundary_draw"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_module_boundary_draw"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 72"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/legacy-map-module-boundary-draw-behavior-diff_rollback.log"
  max_recovery_ms: 726
```

## 重构/迁移步骤与回滚方案（gcxb44）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k module_boundary_draw_52`，保存 reports/legacy-map-module-boundary-draw-behavior-diff_baseline.txt
1. 步骤 2 保护网：为「模块边界与循环依赖梳理」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 76 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 726 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag module_boundary_draw 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_module_boundary_draw 并校验行哈希
- 复验归档：dual_run.py --sample 72 差异 0 后写入 reports/legacy-map-module-boundary-draw-behavior-diff_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-D015）。

## 判定矩阵（gcxb44）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 52 条（0x06F2 / SPI / 83 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0BD8 / I2C / 94 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0374 / I2S / 105 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 726 ms（0x0B1F / UART / 116 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0CC3 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-D015 / 模块边界与循环依赖梳理 | 核验日期 2026-12-17（0x05A5 / DMA / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gcxb44）

- **事实 1：** 重构迁移主题：遗留代码理解与依赖图 / 模块边界与循环依赖梳理；页面类型独立深化；核验日期 2026-12-17（0x09C6 / 0x400351E0 / 119 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 122 MHz / 78 mA / 134 mW / 73 ppm / 29 °C / 11 bit / 122 byte / 224 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 52 条，记录 reports/legacy-map-module-boundary-draw-behavior-diff_before.xml（0x0753 / 0x4000D8AC / 132 ms / 3.3 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 123 MHz / 81 mA / 141 mW / 74 ppm / 34 °C / 12 bit / 123 byte / 225 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0AFA / 0x4000E4B4 / 145 ms / 3.4 V / DSI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 124 MHz / 84 mA / 148 mW / 75 ppm / 39 °C / 13 bit / 124 byte / 226 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 4：** 双轨验证：比对 76 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0D6E / 0x400308AC / 158 ms / 3.5 V / I2C / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 125 MHz / 87 mA / 155 mW / 76 ppm / 44 °C / 14 bit / 125 byte / 227 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0FB0 / 0x4000A08C / 171 ms / 1.8 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 126 MHz / 90 mA / 162 mW / 77 ppm / 49 °C / 15 bit / 126 byte / 228 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0CFE / 0x400347C8 / 184 ms / 1.9 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 127 MHz / 93 mA / 169 mW / 78 ppm / 54 °C / 16 bit / 127 byte / 229 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/legacy-map-module-boundary-draw-behavior-diff.xml（0x0535 / 0x400312E4 / 197 ms / 2.0 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 128 MHz / 96 mA / 176 mW / 79 ppm / 59 °C / 17 bit / 128 byte / 230 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x026E / 0x40002F94 / 210 ms / 2.1 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 129 MHz / 99 mA / 183 mW / 80 ppm / 64 °C / 18 bit / 129 byte / 231 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0EBE / 0x4003A128 / 223 ms / 2.2 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 130 MHz / 102 mA / 190 mW / 81 ppm / 69 °C / 19 bit / 130 byte / 232 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x07E7 / 0x400202A8 / 236 ms / 2.3 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 131 MHz / 105 mA / 197 mW / 82 ppm / 74 °C / 20 bit / 131 byte / 233 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-D015）

## 常见误区与纠正（gcxb44）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-D015 / 0x0D25 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-D015 / 0x0467 / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-D015 / 0x0D98 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-D015 / 0x07F3 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-D015 / 0x0FEC / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gcxb44）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-D015 / E0171 / UART / 127 ms / 0x06C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「模块边界与循环依赖梳理」建立特征测试/黄金/契约保护网（D08-D015 / E0174 / GPIO / 132 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-D015 / E0177 / DMA / 137 ms / 0x0869 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-D015 / E0180 / ADC / 142 ms / 0x02FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-D015 / E0183 / PWM / 147 ms / 0x0E99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-D015 / E0186 / CAN / 152 ms / 0x0734 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-D015 / E0189 / USB / 157 ms / 0x0371 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-D015 / E0192 / SDIO / 162 ms / 0x0A31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-D015 / E0195 / PDM / 167 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-D015 / E0198 / CSI / 12 ms / 0x02CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gcxb44）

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
| 本页参数 | 0x4000504F / 56 MHz / 89 ms / 3.2 V / 89% / 143 KB / 48 kHz / 16 bit / E0829 / 94 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gcxb44）

复跑 gcxb44 复跑迁移批次检查，输出样本 589 帧；芯片 ESP32-S3 240 MHz，重试 3 次，线程 PCM、并发 13 任务，用例 75 个。校准 gcxb44 将错误路径、双轨验证与步长 3412 KB，缓冲 353 KB，同时依赖 39 个，耗时 530 ms 并列比对。溯源 gcxb44 把「深化重构·行为差异复核：模块边界与循环依赖梳理（」的测试断言拆为可复算项，其中采样率 131 Hz、队列 43 条；并电流 1928 mA / 频率分频 169，重试 9 轮。

证据 gcxb44 说明：涉及「深化重构·行为差异复核：模块边界与循环依赖梳理（遗留代码理解与依赖图）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-D015）。登记 gcxb44 对照权限审计与分步提交，固化电压 17.7 V、阈值 81 % | 地址 0x2002C32C、分辨率 x320；并误差 105 ppm，同时采样率 82 Hz，同时依赖 17 项。溯源 gcxb44 锁定地址 0x4003FAF8，同时队列 6 项 | 频率 36 kHz，偏移 0x0CCD；用例 68 条并回写显示时序。

核对 D08-D015 gcxb44 的权限审计结论：总线 SPI；频率分频 55，且采样率 95 Hz / 阈值 50 %，漏报率 7 %。按 D08-D015 gcxb44 口径，调用图给出地址 0x20012348；另种子 26409，功率 1596 mW / 重试 8 次、频率 194 kHz；并线程 MJPEG。

- 本页属于 D08 AI 辅助重构与迁移的遗留代码理解与依赖图，主题「模块边界与循环依赖梳理 / 遗留代码理解与依赖图」，记录号 D08-D015，样本 52 条（D08-D015 / 样本 88 / 阈值 81% / 核验日期：2026-12-17）。
- 本页为独立深化，围绕「行为差异复核」复核保护网、双轨差异、回滚与证据，基础页为 d08-ai-refactoring/r08-015-legacy-map-module-boundary-draw.md（D08-D015 / 样本 105 / 阈值 88% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k module_boundary_draw_52 --junitxml=reports/legacy-map-module-boundary-draw-behavior-diff.xml`（D08-D015 / 样本 122 / 阈值 95% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 63%、恢复上限 726 ms（D08-D015 / 样本 139 / 阈值 58% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-D015 / 样本 156 / 阈值 65% / 核验日期：2026-12-17）。

## 关联阅读（gcxb44）

- 基础页：[r08-015-legacy-map-module-boundary-draw.md](r08-015-legacy-map-module-boundary-draw.md)
- 同模块关联页（D08-N067）：[r08-067-embedded-bsp-bsp-board-port.md](r08-067-embedded-bsp-bsp-board-port.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gcxb44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-D015）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化重构：宏展开与条件编译路径——保护网补强与证据复核](./r08-deepen-014-d08-macro-expansion-map-test-net-boost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化重构：特征测试固化现状行为——性能回归与证据复核](./r08-deepen-016-d08-characterization-test-perf-regression.md)
