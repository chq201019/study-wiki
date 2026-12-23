---
title: "团队评测 SOP 与角色分工"
description: "谁出题、谁执行、谁评分、谁归档与评审节奏（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 团队评测 SOP 与角色分工

把「团队评测 SOP 与角色分工」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：SCL/SDA 各 4.7 kΩ 上拉到 3.3 V，注明 7 位地址（如…；标准模式 100 kHz /…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「用总线抓包验证 START/ADDR/REG/DATA/STOP…」为准（核验日期 2026-12-16）（记录 D19-new-008）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 I2C / STM32G4 I2C / nRF52840 TWIM（I2C 传感器驱动与总线恢复） · 记录 D19-new-008 |
| 主题焦点 | 谁出题、谁执行、谁评分、谁归档与评审节奏 · 记录 D19-new-008 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉到 3.3 V，注明 7 位地址（如…；标准模式 100 kHz / 快速模式 400 kHz，单次读超时 10 ms，NACK… · 记录 D19-new-008 |
| 寄存器/事实/环境 | I2C_CR1/CR2/ISR/RXDR/TXDR、TWIM_TASKS/EVENTS、I2C_SCL/SDA 复用寄存器 · 记录 D19-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-008 |
| 验收指标 | 用总线抓包验证 START/ADDR/REG/DATA/STOP，注入 NACK… 可重复执行且输出/证据归档 · 记录 D19-new-008 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D19-new-008 |

## 方法要点（8 条）

1. **目标与边界。** 处理「团队评测 SOP 与角色分工」时先把「谁出题、谁执行、谁评分、谁归档与评审节奏」的完成定义写清：用总线抓包验证 START/ADDR/REG/DATA/STOP，注入…；范围之外的优化另开任务。在 ESP32-S3 I2C / STM32G4 I2C /… 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉到 3.3 V，注明 7 位地址（如…；标准模式…，并在任务卡写明退出条件与回滚方式（记录 D19-new-008）。若过程涉及地址左移/右移混淆、无上拉或电平不匹配… 或谁出题、谁执行、谁评分、谁归档与评审节奏…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 ESP-IDF 文档的版本/章节或访问记录，以及 I2C_CR1/CR2/ISR/RXDR/TXDR、TWIM_TASKS… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D19-new-008）。与本页无关的内容如无关的整仓粘贴、未裁剪长日志与历史会话寒暄应裁剪或摘要成带路径的索引；长材料只保留与「谁出题、谁执行、谁评分、谁归档与评审节奏」直接相关的片段。这些输入共同服务于 ESP32-S3 I2C / STM32G4 I2C /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D19-new-008）。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉到 3.3 V，注明 7 位地址（如…；标准模式 100… 与 I2C_CR1/CR2/ISR/RXDR/TXDR、TWIM_TASKS…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D19-new-008）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本官方文档/SDK 当前稳定版；核验日期… 与复查日期，不把某一时点信息当永久结论（记录 D19-new-008）。把「谁出题、谁执行、谁评分、谁归档与评审节奏」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「谁出题、谁执行、谁评分、谁归档与评审节奏」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「团队评测 SOP 与角色分工」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「团队评测 SOP 与角色分工的落地流程…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「团队评测 SOP 与角色分工」的验收要把用总线抓包验证 START/ADDR/REG/DATA/STOP，注入 NACK… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 diff、命令输出、测试结果/日志与来源记录（I2C…。复验时对照用总线抓包验证 START/ADDR/REG/DATA/STOP，注入 NACK……；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D19-new-008）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「团队评测 SOP 与角色分工」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查地址左移/右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复与谁出题、谁执行、谁评分、谁归档与评审节奏中未定义边界…：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「谁出题、谁执行、谁评分、谁归档与评审节奏」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「团队评测 SOP 与角色分工」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「谁出题、谁执行、谁评分、谁归档与评审节奏」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D19-new-008）。成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D19-new-008）。
8. **复盘与迁移。** 复盘「谁出题、谁执行、谁评分、谁归档与评审节奏」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比用总线抓包验证 START/ADDR/REG/DATA/STOP… 是否退化，再决定是否迁移并更新来源日期（记录 D19-new-008）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「团队评测 SOP 与角色分工的落地流程…」时直接复用而不是重新摸索。

## 落地模板

```yaml
# 评测任务样例（团队评测 SOP 与角色分工， D19-008）
eval_id: 
task: "谁出题、谁执行、谁评分、谁归档与评审节奏"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: "build_passes"
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: "evidence_complete"
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "安全与正确性：地址左移/右移混淆、无上拉或电平不匹配… 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: "rollback_model_or_prompt_version"
```

- 以上命令/模板针对 ESP32-S3 I2C / STM32G4 I2C /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D19-new-008）。
- 执行顺序建议（记录 D19-new-008）：先核对 ESP-IDF 文档的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D19-new-008）。

## 风险与证据矩阵

| 检查维度 | 「团队评测 SOP 与角色分工」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖地址左移/右移混淆、无上拉或电平不匹配… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「团队评测 SOP 与角色分工」中把「谁出题、谁执行、谁评分、谁归档与评审节奏」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过用总线抓包验证 START/ADDR/REG/DATA/STOP…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「团队评测 SOP 与角色分工」时忽略地址左移/右移混淆、无上拉或电平不匹配… 的触发条件，只按顺利路径测试；**纠正：** 为「团队评测 SOP 与角色分工」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「团队评测 SOP 与角色分工」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「团队评测 SOP 与角色分工」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「团队评测 SOP 与角色分工」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「团队评测 SOP 与角色分工」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「团队评测 SOP 与角色分工」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 I2C / STM32G4 I2C…）；**纠正：** 为「团队评测 SOP 与角色分工」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「团队评测 SOP 与角色分工」的范围、禁止项与完成定义
- [ ] 已核对「团队评测 SOP 与角色分工」所用 ESP-IDF 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「团队评测 SOP 与角色分工」关键参数 SCL/SDA 各 4.7 kΩ 上拉到 3.3 V… 与 ESP32-S3 I2C / STM32G4 I2C / nRF52840 TWIM（I2C 传感器驱动与总线恢复） 实际版本一致
- [ ] 已运行「团队评测 SOP 与角色分工」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「团队评测 SOP 与角色分工」的地址左移/右移混淆、无上拉或电平不匹配… 准备失败注入或反例检查
- [ ] 已确认「团队评测 SOP 与角色分工」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「团队评测 SOP 与角色分工」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「团队评测 SOP 与角色分工」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 配套深化页：[r02-deepen-008-team-sop-team-rollout.md](r02-deepen-008-team-sop-team-rollout.md)
- 同模块关联：[r02-001-evalset-design.md](r02-001-evalset-design.md)（记录 D19-new-008）
- 跨模块阅读 D01：[r02-001-claude-code.md](../d01-overview-tools/r02-001-claude-code.md)（记录 D19-new-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D19-new-008）

## 资料来源

以下来源用于「团队评测 SOP 与角色分工」口径核对（记录 D19-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-008）

---

**上一篇**：[评测数据隔离与污染控制](./r02-007-data-hygiene.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[改进项跟踪与闭环](./r02-009-improve-tracking.md)
