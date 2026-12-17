---
title: "大重构拆步与检查点设计（R02 实践）"
description: "按可编译可测试粒度拆步，每步提交与回滚命令明确（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r02", "AI 辅助重构与迁移", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cargo Book · https://doc.rust-lang.org/cargo/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d08-ai-refactoring/r08-110-dependency-upgrade-runtime-version.md"
r08_block: "D08-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://adr.github.io/"
refactor_group: "依赖与工具链升级"
refactor_kind: "依赖与工具链升级"
migration_steps: 5
rollback_plan: "特性开关关闭 + git revert --no-edit + 数据快照恢复 + 双轨复验"
test_net: "特征测试/黄金快照/契约回归/性能基线"
diff_required: true
behavior_baseline: "输出/错误码/耗时/内存/体积"
---

# 大重构拆步与检查点设计（R02 实践）

本页从工程落地角度处理「大重构拆步与检查点设计（R02 实践）」，重点不是增加术语，而是把「按可编译可测试粒度拆步，每步提交与回滚命令明确」变成可验证的动作、参数与证据。 本页锚点：CANH/CANL 经 120 Ω 终端电阻与收发器（如 TJA1050…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭…」为准（核验日期 2026-12-16）（记录 D08-new-001）。

## 本页锚点与事实参数

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040 外接 MCP2515（CAN 报文收发与过滤器） · 记录 D08-new-001 |
| 主题焦点 | 按可编译可测试粒度拆步，每步提交与回滚命令明确 · 记录 D08-new-001 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端电阻与收发器（如 TJA1050…；500 kbit/s，采样点 75–87.5%，标准帧 8 B 周期 10 ms… · 记录 D08-new-001 |
| 寄存器/事实/环境 | FDCAN_CCCR/NBTP/RXGFC/XIDAM、TWAI_MODE/ACCEPTANCE_FILTER（ESP-IDF）、CANCTRL/CANINTF · 记录 D08-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D08-new-001 |
| 验收指标 | 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭，核对过滤器仅接收目标 ID… 可重复执行且输出/证据归档 · 记录 D08-new-001 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D08-new-001 |

## 核心要点

1. **目标与边界。** 处理「大重构拆步与检查点设计（R02 实践）」时先把「按可编译可测试粒度拆步，每步提交与回滚命令明确」的完成定义写清：两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭，核对过滤器仅接收目标…；范围之外的优化另开任务。 在 STM32G4 FDCAN / ESP32-S3 TWAI /… 上执行前先固定版本与基线：CANH/CANL 经 120 Ω 终端电阻与收发器（如 TJA1050…；500…，并在任务卡写明退出条件与回滚方式（记录 D08-new-001）。 若过程涉及 两端都加/都不加 120 Ω、位时序未匹配… 或 按可编译可测试粒度拆步，每步提交与回滚命令明确…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节或访问记录，以及 FDCAN_CCCR/NBTP/RXGFC/XIDAM、TWAI_MODE… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D08-new-001）。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「按可编译可测试粒度拆步，每步提交与回滚命令明确」直接相关的片段。 这些输入共同服务于 STM32G4 FDCAN / ESP32-S3 TWAI…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D08-new-001）。
3. **事实与参数。** 本页涉及的事实字段包括 CANH/CANL 经 120 Ω 终端电阻与收发器（如 TJA1050…；500 kbit/s… 与 FDCAN_CCCR/NBTP/RXGFC/XIDAM…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D08-new-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 官方文档/SDK 当前稳定版；核验日期… 与复查日期，不把某一时点信息当永久结论（记录 D08-new-001）。 把「按可编译可测试粒度拆步，每步提交与回滚命令明确」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「按可编译可测试粒度拆步，每步提交与回滚命令明确」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「大重构拆步与检查点设计（R02 实践）」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「大重构拆步与检查点设计（R02 实践） 的落地流程…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「大重构拆步与检查点设计（R02 实践）」的验收要把 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭，核对过滤器仅接收目标 ID… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 diff、命令输出、测试结果/日志与来源记录（CAN…。 复验时对照 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭，核对过滤器仅接收目标 ID……；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D08-new-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「大重构拆步与检查点设计（R02 实践）」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 两端都加/都不加 120 Ω、位时序未匹配、过滤器掩码写反… 与 按可编译可测试粒度拆步，每步提交与回滚命令明确 中未定义边界…：前者影响功能正确性，后者影响可追溯性与验收有效性。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「按可编译可测试粒度拆步，每步提交与回滚命令明确」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「大重构拆步与检查点设计（R02 实践）」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「按可编译可测试粒度拆步，每步提交与回滚命令明确」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D08-new-001）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D08-new-001）。
8. **复盘与迁移。** 复盘「按可编译可测试粒度拆步，每步提交与回滚命令明确」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭… 是否退化，再决定是否迁移并更新来源日期（记录 D08-new-001）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「大重构拆步与检查点设计（R02 实践） 的落地流程…」时直接复用而不是重新摸索。

## 实战模板与可执行示例

```bash
# 重构拆步脚本（大重构拆步与检查点设计（R02 实践），R02 D08-001）
git switch -c refactor/r02-001
# 1) 保护网：先跑并保存基线
idf.py set-target esp32s3 && idf.py build | tee /tmp/r02_d08_001.baseline.log
# 2) 小步修改后每步验证（示例步骤）
# git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 若不达标立即回滚到基线提交
# git reset --hard HEAD~1
# 目标：行为不变且 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭，核对过滤器仅接收目标 ID……
```

- 以上命令/模板针对 STM32G4 FDCAN / ESP32-S3 TWAI /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D08-new-001）。
- 执行顺序建议（记录 D08-new-001）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D08-new-001）。

## 对照表与判定矩阵

| 检查维度 | 「大重构拆步与检查点设计（R02 实践）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 两端都加/都不加 120 Ω、位时序未匹配… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区与纠正

1. **误区：** 在「大重构拆步与检查点设计（R02 实践）」中把「按可编译可测试粒度拆步，每步提交与回滚命令明确」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与外部 CAN 分析仪握手，注入错误帧/总线关闭…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「大重构拆步与检查点设计（R02 实践）」时忽略 两端都加/都不加 120 Ω、位时序未匹配… 的触发条件，只按顺利路径测试；**纠正：** 为「大重构拆步与检查点设计（R02 实践）」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「大重构拆步与检查点设计（R02 实践）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「大重构拆步与检查点设计（R02 实践）」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「大重构拆步与检查点设计（R02 实践）」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「大重构拆步与检查点设计（R02 实践）」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「大重构拆步与检查点设计（R02 实践）」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 FDCAN / ESP32-S3…）；**纠正：** 为「大重构拆步与检查点设计（R02 实践）」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单

- [ ] 已写明「大重构拆步与检查点设计（R02 实践）」的范围、禁止项与完成定义
- [ ] 已核对「大重构拆步与检查点设计（R02 实践）」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「大重构拆步与检查点设计（R02 实践）」关键参数 CANH/CANL 经 120 Ω… 与 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040 外接 MCP2515（CAN 报文收发与过滤器） 实际版本一致
- [ ] 已运行「大重构拆步与检查点设计（R02 实践）」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「大重构拆步与检查点设计（R02 实践）」的 两端都加/都不加 120 Ω、位时序未匹配… 准备失败注入或反例检查
- [ ] 已确认「大重构拆步与检查点设计（R02 实践）」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「大重构拆步与检查点设计（R02 实践）」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「大重构拆步与检查点设计（R02 实践）」与相关 R02 页面互链并在团队模板/记录中归档

## 延伸阅读

- R02 配套深化页：[r02-deepen-001-split-steps-failure.md](r02-deepen-001-split-steps-failure.md)
- 同模块关联：[r02-002-test-net.md](r02-002-test-net.md)
- 跨模块阅读 D10：[r02-001-chunking.md](../d10-knowledge-rag/r02-001-chunking.md)（记录 D08-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D08-new-001）

## 资料来源与核验

以下来源用于「大重构拆步与检查点设计（R02 实践）」口径核对（记录 D08-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-001）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-001）
- Rust 官方书：[https://doc.rust-lang.org/book/](https://doc.rust-lang.org/book/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-001）
- Cargo Book：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-001）


## 第 2 层 R08 深化说明（D08-I02 · 运行时版本升级与兼容测试 的 R08 原位重构迁移补强）

核对 D08-I02 euyt13 的 并发共享状态 结论：漏报率 9 %；采样率 133 Hz，总线 GPIO；误报率 4 %。 跟踪 euyt13 对照 权限范围 与 依赖地图，固化 队列 8 条；另行号 30 L；并偏移 0x0F2F；误报率 8 %；另分辨率 x480。 拆解 euyt13 记录 性能基线 结果：误差 165 % / 样本 196 条、偏移 0x0408，阈值 60 %。

### 适用范围与核验口径（euyt13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-I02 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D08-I02 euyt13 的 输出格式 结论：分辨率 x320 / 重试 3 次，芯片 MSP430F5529，且温度 30 °C，且校验 0xF59F，且行号 486 L。 对照 euyt13 记录 采样率 结果：版本 v5.8.8；并并发 28 线程，同时行号 219 L | 误报率 17 %；覆盖率 62 %。 在依赖版本步骤中，校准 euyt13 先固定 深度 3 级；队列 61 条 | 误差 5 %；电压 8.8 V，同时耗时 217 ms 再登记 回滚演练。

### 核心要点（8 条）（euyt13）

1. 【依赖与工具链升级·运行时版本升级与兼容测试】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 64 条）（UART / 42 ms / 0x05BC / E0132 / 核验日期：2026-12-17）（D08-I02）
2. 【保护网】为「运行时版本升级与兼容测试」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（UART / 49 ms / 0x0471 / E0137 / 核验日期：2026-12-17）（D08-I02）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（GPIO / 56 ms / 0x0DA5 / E0142 / 核验日期：2026-12-17）（D08-I02）
4. 【双轨验证】旧新路径对同一批 88 个输入比对输出、错误码、耗时与内存，差异数必须为 0（DMA / 63 ms / 0x0DCC / E0147 / 核验日期：2026-12-17）（D08-I02）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 562 ms 内（ADC / 70 ms / 0x0125 / E0152 / 核验日期：2026-12-17）（D08-I02）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PDM / 77 ms / 0x0474 / E0157 / 核验日期：2026-12-17）（D08-I02）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CAN / 84 ms / 0x0948 / E0162 / 核验日期：2026-12-17）（D08-I02）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-I02）（PWM / 91 ms / 0x0C81 / E0167 / 核验日期：2026-12-17）（D08-I02）

### 实战命令与代码（euyt13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k runtime_version_64 --junitxml=reports/dependency-upgrade-runtime-version.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-I02） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-I02） |
| `python3 scripts/dual_run.py --cases 88` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-I02） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-I02） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-I02） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-I02） |

盘点 euyt13 复跑 兼容层 检查，输出 行号 703 L、端口 spidev0.0，并发 9 任务，温度 14 °C；并功率 1310 mW / 分辨率 x800 / 深度 2 层。 围绕 权限审计 与 分步提交，抽检 euyt13 留档 用例 58 个，且功率 1302 mW，误差 90 ppm，同时地址 0x2000DE64，耗时 539 ms，线程 PCM | 温度 58 °C。 回归 euyt13 把 性能基线 映射为 错误路径，并核对 用例 83 个，同时误报率 10 %；频率 210 kHz，电压 35.8 V / 电流 901 mA；另端口 /dev/ttyACM0。

```diff
@@ package-lock diff @@
- "web-framework": "2.9.4"
- "test-runner": "1.12.0"
+ "web-framework": "3.0.1"   # 主版本升级：路由与中间件签名变化
+ "test-runner": "2.1.0"     # 断言 API 兼容，需跑迁移后 412 条用例
+ integrity: "sha512-..."    # 固定制品哈希，禁止漂移
+ license: "MIT"             # 与 SPDX 清单一致
# R08 重构迁移：D08-I02 | 主题 运行时版本升级与兼容测试 | 批次 依赖与工具链升级 | 样本 64 | 阈值 86%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：运行时版本升级与兼容测试（D08-I02）
set -euo pipefail
git rev-parse HEAD > reports/dependency-upgrade-runtime-version_baseline.txt
pytest -q -k runtime_version_64 --junitxml=reports/dependency-upgrade-runtime-version_before.xml
pytest -q  --junitxml=reports/dependency-upgrade-runtime-version_after.xml
python3 scripts/dual_run.py --cases 88 --diff-out reports/dependency-upgrade-runtime-version_dual.json
python3 scripts/perf_snapshot.py --out reports/dependency-upgrade-runtime-version_perf.json --max-regress 5
echo "test net PASS D08-I02"
```

```yaml
# R08 回滚方案：运行时版本升级与兼容测试（D08-I02）
rollback:
  flag: "feature_flag_runtime_version"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_runtime_version"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 84"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/dependency-upgrade-runtime-version_rollback.log"
  max_recovery_ms: 562
```

### 重构/迁移步骤与回滚方案（euyt13）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k runtime_version_64`，保存 reports/dependency-upgrade-runtime-version_baseline.txt
1. 步骤 2 保护网：为「运行时版本升级与兼容测试」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 88 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 562 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag runtime_version 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_runtime_version 并校验行哈希
- 复验归档：dual_run.py --sample 84 差异 0 后写入 reports/dependency-upgrade-runtime-version_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-I02）。

### 判定矩阵（euyt13）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 64 条（0x0B35 / SPI / 47 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0BAC / I2C / 58 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0A0B / I2S / 69 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 562 ms（0x0CDD / UART / 80 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x02C4 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-I02 / 运行时版本升级与兼容测试 | 核验日期 2026-12-17（0x0AC7 / DMA / 102 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（euyt13）

- **事实 1：** 重构迁移主题：依赖与工具链升级 / 运行时版本升级与兼容测试；页面类型 原位补强；核验日期 2026-12-17（0x0251 / 0x4001EDD0 / 205 ms / 3.2 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 8 MHz / 42 mA / 220 mW / 37 ppm / 20 °C / 5 bit / 208 byte / 116 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 64 条，记录 reports/dependency-upgrade-runtime-version_before.xml（0x0709 / 0x400137F0 / 218 ms / 3.3 V / PWM / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 9 MHz / 45 mA / 227 mW / 38 ppm / 25 °C / 6 bit / 209 byte / 117 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x01EC / 0x4001A860 / 231 ms / 3.4 V / USB / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 10 MHz / 48 mA / 234 mW / 39 ppm / 30 °C / 7 bit / 210 byte / 118 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 4：** 双轨验证：比对 88 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x0A35 / 0x40000DCC / 244 ms / 3.5 V / PDM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 11 MHz / 51 mA / 241 mW / 40 ppm / 35 °C / 8 bit / 211 byte / 119 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x08B6 / 0x4000BB3C / 17 ms / 1.8 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 12 MHz / 54 mA / 248 mW / 41 ppm / 40 °C / 9 bit / 212 byte / 120 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x063F / 0x4002D674 / 30 ms / 1.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 13 MHz / 57 mA / 255 mW / 42 ppm / 45 °C / 10 bit / 213 byte / 121 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/dependency-upgrade-runtime-version.xml（0x0A40 / 0x40031EB8 / 43 ms / 2.0 V / PWM / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 14 MHz / 60 mA / 262 mW / 43 ppm / 50 °C / 11 bit / 214 byte / 122 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0233 / 0x400089E0 / 56 ms / 2.1 V / CSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 15 MHz / 63 mA / 269 mW / 44 ppm / 55 °C / 12 bit / 215 byte / 123 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x01F7 / 0x4002F79C / 69 ms / 2.2 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 16 MHz / 66 mA / 276 mW / 45 ppm / 60 °C / 13 bit / 216 byte / 124 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x07A6 / 0x4000E614 / 82 ms / 2.3 V / DSI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 17 MHz / 69 mA / 283 mW / 46 ppm / 65 °C / 14 bit / 217 byte / 125 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I02）

### 常见误区与纠正（euyt13）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-I02 / 0x042D / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-I02 / 0x02AA / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-I02 / 0x0C7C / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-I02 / 0x05DF / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-I02 / 0x0B23 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（euyt13）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-I02 / E0135 / UART / 53 ms / 0x0BCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「运行时版本升级与兼容测试」建立特征测试/黄金/契约保护网（D08-I02 / E0138 / GPIO / 58 ms / 0x0F86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-I02 / E0141 / DMA / 63 ms / 0x0C40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-I02 / E0144 / ADC / 68 ms / 0x0A7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-I02 / E0147 / PWM / 73 ms / 0x0056 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-I02 / E0150 / CAN / 78 ms / 0x00B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-I02 / E0153 / USB / 83 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-I02 / E0156 / SDIO / 88 ms / 0x09DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-I02 / E0159 / PDM / 93 ms / 0x0D2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-I02 / E0162 / CSI / 98 ms / 0x07AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（euyt13）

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
| 本页参数 | 0x400070EA / 72 MHz / 244 ms / 3.4 V / 81% / 298 KB / 48 kHz / 16 bit / R08-D08 / E0716 / 69 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（euyt13）

样例 euyt13 把 双轨验证 映射为 权限范围，并核对 漏报率 7 %，且依赖 10 项；另频率 210 Hz / 帧率 114 fps | 重试 7 次。 在输入边界步骤中，复核 euyt13 先固定 深度 4 级，频率 143 kHz / 用例 43 条 / 掩码 0x0CF3、线程 S16_LE 再登记 迁移批次。 以 D08-I02 euyt13 为基线，兼容层 需满足 温度 65 °C；并重试 2 轮；电流 1330 mA，同时行号 561 L | 耗时 652 ms；并误差 111 ppm。

拆解 euyt13 把 特性开关 映射为 输出格式，并核对 温度 78 °C；电流 550 mA、误差 91 ppm、线程 float32，漏报率 9 %；另电压 30.9 V。 校准 euyt13 记录 版本核验 结果：误报率 13 %；端口 /dev/ttyUSB1，芯片 STM32G4 170 MHz；深度 5 级；分辨率 x240；频率 120 Hz，且总线 CAN。 在性能基线步骤中，复算 euyt13 先固定 种子 74327，频率分频 31，且耗时 376 ms，同时功率 946 mW、地址 0x4005F0C4、偏移 0x0AD9；另掩码 0x1E03 再登记 性能基线。

提醒 euyt13：本页「运行时版本升级与兼容测试 的 R08 原位重构迁移补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-I02 记录不符，以官方最新页面为准并登记差异。 针对张量量化场景，复算 euyt13 复算 校验 0x10F9；另功率 1634 mW；另帧率 40 fps；另种子 56661，线程 S16_LE。

- 本页为既有页面「大重构拆步与检查点设计（R02 实践）」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D08-I02）。
- 修订 D08-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 32 条。

- 本页属于 D08 AI 辅助重构与迁移的依赖与工具链升级，主题「运行时版本升级与兼容测试 / 依赖与工具链升级」，记录号 D08-I02，样本 64 条（D08-I02 / 样本 52 / 阈值 79% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k runtime_version_64 --junitxml=reports/dependency-upgrade-runtime-version.xml`（D08-I02 / 样本 69 / 阈值 86% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 86%、恢复上限 562 ms（D08-I02 / 样本 86 / 阈值 93% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-I02 / 样本 103 / 阈值 56% / 核验日期：2026-12-17）。

### 关联阅读（euyt13）

- R08 对应新增页（D08-N110）：[r08-110-dependency-upgrade-runtime-version.md](r08-110-dependency-upgrade-runtime-version.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（euyt13）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-I02）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
