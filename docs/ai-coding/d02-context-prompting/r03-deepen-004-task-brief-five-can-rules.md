---
title: "深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移"
description: "跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书五件套：CAN 总线通信 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "CAN 总线通信"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-004-task-brief-five-can.md"
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移

面对「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」展开。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D02-deepen-004）。

## 输入与约束锚点（D02-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D02-deepen-004 |
| 主题焦点 | 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书五件套：CAN 总线通信 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-004 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录… · 记录 D02-deepen-004 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D02-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-004 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D02-deepen-004） · 记录 D02-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-004 |

## 场景拆解与适用边界（D02-deepen-004）

这条 R03 页面的唯一标识是 task-brief-five-can-rules，主题为「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」。它强调先写清范围与禁止项，再用 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突… 驱动实现，避免把 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 的未验证假设写成既成事实（记录 D02-deepen-004）。

从风险控制看，掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D02-deepen-004）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D02-deepen-004）。

记录 D02-deepen-004 的复核提示：把 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 task-brief-five-can-rules。

## 核心结论（D02-deepen-004）

1. **目标与边界。** 围绕「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」，本页把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D02-deepen-004），不顺手改写无关模块。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，先对照 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 确认前提，再决定采用哪条命令、模板或规格（记录 D02-deepen-004）。 在 D02-deepen-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
2. **输入与上下文。** 为「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 TWAI(CAN) 文档 为主来源，STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」直接相关的片段（记录 D02-deepen-004）。 围绕 D02-deepen-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-004）。
3. **事实与参数。** 关键事实以 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-deepen-004）。 在本页场景下，先确认 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 与硬件/仓库实际版本一致，再引用 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D02-deepen-004）。 本页记录 D02-deepen-004 要求把「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D02-deepen-004）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的结果。 围绕 D02-deepen-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-004）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-deepen-004）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D02-deepen-004 要求把「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-004）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」补一条回归用例（记录 D02-deepen-004）。 本页记录 D02-deepen-004 要求把「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录（记录 D02-deepen-004）。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-004）。 本页记录 D02-deepen-004 要求把「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D02-deepen-004）。 本页结论只适用于已核验的 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-deepen-004）。 对于 D02-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。

## 任务书五件套模板（D02-deepen-004）

```markdown
# R03 任务书模板：深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移（记录 D02-deepen-004）
## 1. 目标（唯一可验收目标）
- 焦点：跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「任务书五件套：CAN 总线通信…
- 对象：STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器 / CAN 验收过滤器与接收队列；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地
- 寄存器/外设：STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以…
- 官方来源：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与…（2026-12-16 核对）
## 3. 约束与边界
- 时序：500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-004）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：任务书五件套：CAN 总线通信 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-004 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：STM32G4 FDCAN_RXGFC/RXESC… | D02-deepen-004 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-004 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 385 token |
| 任务书 | 五件套 + 验收命令 | 295 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1095 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 545 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 记录与判定表（D02-deepen-004）

| 检查维度 | 「深化：任务书五件套：CAN 总线通信 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-004） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D02-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-004 |

## 误区对照（D02-deepen-004）

1. **误区（D02-deepen-004）：** 在「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」中把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules…」当成口号，没有写成可执行验收标准（D02-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D02-deepen-004）：** 处理「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D02-deepen-004）；**纠正：** 为 D02-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-004）：** 撰写「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D02-deepen-004）；**纠正：** 回到 D02-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-004）：** 推进「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-004）；**纠正：** 对 D02-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-004）：** 交付「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-004）；**纠正：** 为 D02-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D02-deepen-004）

- [ ] 已写明「深化：任务书五件套：CAN 总线通信 R03 实战——跨工具规则迁移」的范围、禁止项与完成定义（D02-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-004）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D02-deepen-004）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-004）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D02-deepen-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-004）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-004）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-004）

## 延伸阅读（D02-deepen-004）

- R03 基础页：[r03-004-task-brief-five-can.md](r03-004-task-brief-five-can.md)
- 同模块关联：[r03-deepen-006-context-layers-i2c-injection.md](r03-deepen-006-context-layers-i2c-injection.md)（记录 D02-deepen-004）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-004）

## 来源（D02-deepen-004）

以下来源用于「深化：任务书五件套：CAN 总线通信 R03…」口径核对（记录 D02-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-004）
