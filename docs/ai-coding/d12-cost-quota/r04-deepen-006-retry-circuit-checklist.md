---
title: "深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「重试熔断与预算刹车：电源保护 R04 实战」补充 过流/过温保护状态机 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r04", "成本与配额管理", "深化", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d12-cost-quota/r04-006-retry-circuit.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁

「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」的讨论对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D12-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 本页事实锚点：深化：重试熔断与预算刹车：电源保护…（D12-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D12-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「重试熔断与预算刹车：电源保护 R04 实战」补充 过流/过温保护状态机 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D12-deepen-006 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D12-deepen-006 · 记录 D12-deepen-006 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D12-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-deepen-006 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D12-deepen-006） · 记录 D12-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D12-deepen-006 |

## 可核验事实清单（D12-deepen-006）

- **事实 1：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 2：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 4：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 5：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 6：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 7：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 8：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2730/4095、Vref 3300 mV 换算约 2200 mV；PWM 周期 3730 tick、占空比 427‰ 对应比较值 1593（D12-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：重试熔断与预算刹车：电源保护…（D12-deepen-006）

这是一页可以照着执行的「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

从风险控制看，仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。

页面 D12-deepen-006 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2730/4095、Vref 3300 mV → 2200 mV；周期 3730 tick、占空比 427‰ → 比较值 1593；2930 mA 经 40 mΩ 检流 → 1172 mV；输入 1030 token、输出 230 token 按 0.30/1.20 美元每百万 token 估算 $0.000585。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。

## 核心操作要点（D12-deepen-006）

1. **范围与完成定义。** 在「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」开始前固定范围：对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，验收以「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」为唯一完成定义，超出部分记录到后续清单。 记录 D12-deepen-006 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为 过流/过温保护状态机 的规格、实现、测试与验收证据（D12-deepen-006）。
2. **输入证据与上下文。** 整理「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…，按需层只给与 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 retry-circuit-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」涉及的核心事实包括 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D12-deepen-006：参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 检查清单与验收门禁：围绕「重试熔断与预算刹车：电源保护 R04 实战」补充 过流… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D12-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 COMP+ADC+BKIN / ESP32-S3…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。 通过标准（D12-deepen-006）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 最常见失误是把 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 当成小问题跳过，结果在 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。 反例记录（D12-deepen-006）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D12-deepen-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。 边界记录（D12-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。 复查安排（D12-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）。

### 预算计算与门禁（D12-deepen-006）

```python
# R04 Token/成本预算（D12-deepen-006）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1030
output_tokens = 230
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print("est_cost_usd=", round(cost, 6))
# 门禁：超过任务审批预算先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值（D12-deepen-006） | 超限动作 |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1030 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 230 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面 |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 判定矩阵与证据：深化：重试熔断与预算刹车：电源保护…（D12-deepen-006）

| 检查维度 | 「深化：重试熔断与预算刹车：电源保护 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-deepen-006） |
| 风险样例 | 是否覆盖 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D12-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-deepen-006 |

## 反模式提醒（D12-deepen-006）

1. **误区（D12-deepen-006）：** 在「深化：重试熔断与预算刹车：电源保护 R04…」中把「检查清单与验收门禁：围绕「重试熔断与预算刹车：电源保护 R04 实战」补充…」当口号，没有写成可执行验收标准（D12-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D12-deepen-006）：** 处理「深化：重试熔断与预算刹车：电源保护 R04…」时忽略 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D12-deepen-006）；**纠正：** 为 D12-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-deepen-006）：** 撰写「深化：重试熔断与预算刹车：电源保护 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D12-deepen-006）；**纠正：** 回到 D12-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D12-deepen-006）：** 推进「深化：重试熔断与预算刹车：电源保护 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-deepen-006）；**纠正：** 对 D12-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-deepen-006）：** 交付「深化：重试熔断与预算刹车：电源保护 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-deepen-006）；**纠正：** 为 D12-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D12-deepen-006）

- [ ] 已写明「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」的范围、禁止项与完成定义（D12-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已为 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）

## 关联页面（D12-deepen-006）

- R04 基础页：[r04-006-retry-circuit.md](r04-006-retry-circuit.md)
- 同模块关联：[r04-deepen-007-billing-attribution-cost.md](r04-deepen-007-billing-attribution-cost.md)（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- 跨模块阅读 D15：[r04-001-firmware-brief.md](../d15-embedded-hardware/r04-001-firmware-brief.md)（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D12-deepen-006）

以下来源用于「深化：重试熔断与预算刹车：电源保护 R04…」口径核对（记录 D12-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-deepen-006）（补充：见「深化：重试熔断与预算刹车：电源保护 R04 实战——检查清单与验收门禁」）
