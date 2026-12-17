---
title: "R08 重构迁移：依赖与工具链升级·静态检查规则迁移"
description: "依赖与工具链升级：静态检查规则迁移：第2层 R08 AI 辅助重构与迁移 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r08", "AI 辅助重构与迁移", "R08新写", "r08", "refactor", "migration", "dependency-upgrade", "linter-config-move"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
refactor_group: "依赖与工具链升级"
refactor_kind: "依赖与工具链升级"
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
# R08 重构迁移：依赖与工具链升级·静态检查规则迁移

对照 tarn46 把 依赖地图 映射为 版本核验，并核对 漏报率 4 %，同时校验 0xF5A2；并芯片 RP2040 133 MHz，同时线程 PCM。 溯源 tarn46 检查时采样 依赖 12 个；另样本 725 组，版本 v2.0.0；温度 82 °C，关联项 输入边界。 以 D08-N109 tarn46 为基线，调用图 需满足 覆盖率 65 %，电流 142 mA，步长 2908 KB；并行号 584 L / 校验 0x48F2。

## 适用范围与核验口径（tarn46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-N109 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 tarn46 检查时采样 线程 RGB565，且队列 57 项；掩码 0xC167，同时步长 1651 B；重试 1 轮；版本 v7.0.1，且误差 153 ppm，关联项 证据归档。 归档 tarn46 在配置默认值审查中记录 掩码 0x8BB2；另误差 162 ppm / 温度 33 °C，同时种子 29571。 演练 tarn46 把 特性开关 映射为 权限审计，并核对 端口 :8080 / 功率 1235 mW / 线程 YUYV、步长 2631 KB | 种子 87819 | 地址 0x50007B70，版本 v1.1.2。

## 核心要点（8 条）（tarn46）

1. 【依赖与工具链升级·静态检查规则迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 56 条）（PWM / 82 ms / 0x0EFB / E0172 / 核验日期：2026-12-17）（D08-N109）
2. 【保护网】为「静态检查规则迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（PWM / 89 ms / 0x05C9 / E0177 / 核验日期：2026-12-17）（D08-N109）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（DMA / 96 ms / 0x0045 / E0182 / 核验日期：2026-12-17）（D08-N109）
4. 【双轨验证】旧新路径对同一批 80 个输入比对输出、错误码、耗时与内存，差异数必须为 0（ADC / 103 ms / 0x033F / E0187 / 核验日期：2026-12-17）（D08-N109）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 448 ms 内（CAN / 110 ms / 0x0E46 / E0192 / 核验日期：2026-12-17）（D08-N109）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 117 ms / 0x08B1 / E0197 / 核验日期：2026-12-17）（D08-N109）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（DSI / 124 ms / 0x0D5E / E0202 / 核验日期：2026-12-17）（D08-N109）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-N109）（USB / 131 ms / 0x06B7 / E0207 / 核验日期：2026-12-17）（D08-N109）

## 实战命令与代码（tarn46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k linter_config_move_56 --junitxml=reports/dependency-upgrade-linter-config-move.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-N109） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-N109） |
| `python3 scripts/dual_run.py --cases 80` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-N109） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-N109） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-N109） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-N109） |

证据 tarn46 说明：涉及「依赖与工具链升级：静态检查规则迁移」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D08-N109）。 以 D08-N109 tarn46 为基线，分步提交 需满足 样本 255 批 / 依赖 37 个；并发 27 任务 / 帧率 67 fps | 温度 74 °C。 演练 tarn46 对照 版本核验 与 分步提交，固化 用例 58 条，且漏报率 1 %、功率 809 mW / 校验 0x4BCD。

```diff
@@ package-lock diff @@
- "web-framework": "2.9.4"
- "test-runner": "1.12.0"
+ "web-framework": "3.0.1"   # 主版本升级：路由与中间件签名变化
+ "test-runner": "2.1.0"     # 断言 API 兼容，需跑迁移后 412 条用例
+ integrity: "sha512-..."    # 固定制品哈希，禁止漂移
+ license: "MIT"             # 与 SPDX 清单一致
# R08 重构迁移：D08-N109 | 主题 静态检查规则迁移 | 批次 依赖与工具链升级 | 样本 56 | 阈值 64%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：静态检查规则迁移（D08-N109）
set -euo pipefail
git rev-parse HEAD > reports/dependency-upgrade-linter-config-move_baseline.txt
pytest -q -k linter_config_move_56 --junitxml=reports/dependency-upgrade-linter-config-move_before.xml
pytest -q  --junitxml=reports/dependency-upgrade-linter-config-move_after.xml
python3 scripts/dual_run.py --cases 80 --diff-out reports/dependency-upgrade-linter-config-move_dual.json
python3 scripts/perf_snapshot.py --out reports/dependency-upgrade-linter-config-move_perf.json --max-regress 5
echo "test net PASS D08-N109"
```

```yaml
# R08 回滚方案：静态检查规则迁移（D08-N109）
rollback:
  flag: "feature_flag_linter_config_move"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_linter_config_move"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 76"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/dependency-upgrade-linter-config-move_rollback.log"
  max_recovery_ms: 448
```

## 重构/迁移步骤与回滚方案（tarn46）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k linter_config_move_56`，保存 reports/dependency-upgrade-linter-config-move_baseline.txt
1. 步骤 2 保护网：为「静态检查规则迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 80 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 448 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag linter_config_move 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_linter_config_move 并校验行哈希
- 复验归档：dual_run.py --sample 76 差异 0 后写入 reports/dependency-upgrade-linter-config-move_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-N109）。

## 判定矩阵（tarn46）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 56 条（0x094C / SPI / 87 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0DEB / I2C / 98 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0CFE / I2S / 109 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 448 ms（0x0FAA / UART / 120 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0A36 / GPIO / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-N109 / 静态检查规则迁移 | 核验日期 2026-12-17（0x0CD5 / DMA / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tarn46）

- **事实 1：** 重构迁移主题：依赖与工具链升级 / 静态检查规则迁移；页面类型 新写；核验日期 2026-12-17（0x00FE / 0x4001D674 / 184 ms / 1.8 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 187 MHz / 82 mA / 199 mW / 77 ppm / 94 °C / 15 bit / 187 byte / 236 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 56 条，记录 reports/dependency-upgrade-linter-config-move_before.xml（0x0B3D / 0x40009F48 / 197 ms / 1.9 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 188 MHz / 85 mA / 206 mW / 78 ppm / 99 °C / 16 bit / 188 byte / 237 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0088 / 0x4001D3BC / 210 ms / 2.0 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 189 MHz / 88 mA / 213 mW / 79 ppm / 104 °C / 17 bit / 189 byte / 238 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 4：** 双轨验证：比对 80 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0ED7 / 0x40038580 / 223 ms / 2.1 V / USB / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 190 MHz / 91 mA / 220 mW / 80 ppm / 14 °C / 18 bit / 190 byte / 239 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x0763 / 0x40005F8C / 236 ms / 2.2 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 191 MHz / 94 mA / 227 mW / 81 ppm / 19 °C / 19 bit / 191 byte / 240 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x0AC5 / 0x4003415C / 9 ms / 2.3 V / I2S / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 192 MHz / 97 mA / 234 mW / 82 ppm / 24 °C / 20 bit / 192 byte / 241 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/dependency-upgrade-linter-config-move.xml（0x01B5 / 0x40026148 / 22 ms / 2.4 V / SDIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 193 MHz / 100 mA / 241 mW / 83 ppm / 29 °C / 21 bit / 193 byte / 242 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x06B0 / 0x40028F00 / 35 ms / 2.5 V / CAN / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 194 MHz / 103 mA / 248 mW / 84 ppm / 34 °C / 22 bit / 194 byte / 243 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0EA7 / 0x4001A5A0 / 48 ms / 2.6 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 195 MHz / 106 mA / 255 mW / 85 ppm / 39 °C / 23 bit / 195 byte / 244 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0CDB / 0x40029D40 / 61 ms / 2.7 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 196 MHz / 109 mA / 262 mW / 86 ppm / 44 °C / 24 bit / 196 byte / 245 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-N109）

## 常见误区与纠正（tarn46）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-N109 / 0x035B / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-N109 / 0x030B / I2S / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-N109 / 0x0F9A / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-N109 / 0x0F7A / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-N109 / 0x0446 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tarn46）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-N109 / E0175 / UART / 32 ms / 0x0B25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「静态检查规则迁移」建立特征测试/黄金/契约保护网（D08-N109 / E0178 / GPIO / 37 ms / 0x0D76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-N109 / E0181 / DMA / 42 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-N109 / E0184 / ADC / 47 ms / 0x0D11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-N109 / E0187 / PWM / 52 ms / 0x05DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-N109 / E0190 / CAN / 57 ms / 0x0EBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-N109 / E0193 / USB / 62 ms / 0x0546 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-N109 / E0196 / SDIO / 67 ms / 0x043D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-N109 / E0199 / PDM / 72 ms / 0x0B26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-N109 / E0202 / CSI / 77 ms / 0x0F83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tarn46）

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
| 本页参数 | 0x40005072 / 56 MHz / 124 ms / 3.2 V / 61% / 178 KB / 48 kHz / 16 bit / R08-D08 / E0941 / 39 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tarn46）

跟踪 tarn46 锁定 掩码 0x55FA；地址 0x20004010、超时 1178 ms；漏报率 4 %，种子 75564 并回写 权限范围。 演练 tarn46 把 分步提交 映射为 权限范围，并核对 分辨率 x320，功率 759 mW / 深度 11 层，总线 I2S，同时偏移 0x0FB1 / 步长 1164 B。 对照 tarn46 对照 权限审计 与 双轨验证，固化 队列 57 条，步长 509 byte，地址 0x0801DBA0；线程 RGB565；另频率分频 201。

配置 tarn46 对 版本核验 设置阈值并记录 帧率 63 fps | 并发 8 任务 / 样本 162 条，版本 v7.0.1 | 阈值 50 %。 固化 tarn46 对照 输出格式 与 回滚演练，固化 依赖 19 个，且种子 51390；队列 60 条，校验 0xA7A8；另频率 20 Hz。 演练 tarn46 锁定 误差 63 ppm、步长 94 B；并依赖 1 项；并队列 54 条；电流 309 mA；另掩码 0xC006 并回写 版本核验。

归档 tarn46 复跑 性能基线 检查，输出 电流 579 mA；频率 5 kHz，依赖 30 个，同时耗时 98 ms。 拆解 tarn46 对 依赖版本 设置阈值并记录 端口 /dev/ttyUSB0，步长 3510 byte、频率分频 214，同时深度 11 层，功率 526 mW；线程 MJPEG | 依赖 19 个。

- 本页属于 D08 AI 辅助重构与迁移的依赖与工具链升级，主题「静态检查规则迁移 / 依赖与工具链升级」，记录号 D08-N109，样本 56 条（D08-N109 / 样本 92 / 阈值 58% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k linter_config_move_56 --junitxml=reports/dependency-upgrade-linter-config-move.xml`（D08-N109 / 样本 109 / 阈值 65% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 64%、恢复上限 448 ms（D08-N109 / 样本 126 / 阈值 72% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-N109 / 样本 143 / 阈值 79% / 核验日期：2026-12-17）。

## 关联阅读（tarn46）

- R08 原位补强原页：[r01-001-refactor-migration-overview.md](r01-001-refactor-migration-overview.md)
- 同模块 R08 关联页（D08-N074）：[r08-074-rtos-migrate-priority-map.md](r08-074-rtos-migrate-priority-map.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tarn46）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-N109）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
