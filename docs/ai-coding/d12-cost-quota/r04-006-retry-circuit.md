---
title: "重试熔断与预算刹车：电源保护 R04 实战"
description: "设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r04", "成本与配额管理", "新写", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 重试熔断与预算刹车：电源保护 R04 实战

围绕「重试熔断与预算刹车：电源保护 R04 实战」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机（STM32G4…」。 本页记录 D12-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：重试熔断与预算刹车：电源保护 R04…（D12-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D12-new-006 |
| 主题焦点 | 设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板… · 记录 D12-new-006 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D12-new-006 · 记录 D12-new-006 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D12-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-006 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D12-new-006） · 记录 D12-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D12-new-006…；核验日期：2026-12-16 · 记录 D12-new-006 |

## 数据与来源事实（D12-new-006）

- **事实 1：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 2：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 4：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 5：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 7：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 8：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2717/4095、Vref 3300 mV 换算约 2189 mV；PWM 周期 3717 tick、占空比 414‰ 对应比较值 1539（D12-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）

## 场景拆解与适用边界：重试熔断与预算刹车：电源保护 R04…（D12-new-006）

「重试熔断与预算刹车：电源保护 R04 实战」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…、关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与如何证明结果正确。

本页 retry-circuit 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D12-new-006）。

场景补充（retry-circuit）：对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，当前核验版本与日期是 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D12-new-006） 记录（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。

## 方法要点（8 条）（D12-new-006）

1. **范围与完成定义。** 「重试熔断与预算刹车：电源保护 R04 实战」的第一项约束是写清目标与禁止项：只围绕 设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D12-new-006 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为 过流/过温保护状态机 的规格、实现、测试与验收证据（D12-new-006）。
2. **输入证据与上下文。** 整理「重试熔断与预算刹车：电源保护 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…，按需层只给与 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 retry-circuit，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「重试熔断与预算刹车：电源保护 R04 实战」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D12-new-006：参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「重试熔断与预算刹车：电源保护 R04 实战」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D12-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「重试熔断与预算刹车：电源保护 R04 实战」的验收把 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）。 通过标准（D12-new-006）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。
6. **失败模式与纠偏。** 重点检查 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。 反例记录（D12-new-006）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。 边界记录（D12-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。 复查安排（D12-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）。

### 预算计算与门禁（D12-new-006）

```python
# R04 Token/成本预算（D12-new-006）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1017
output_tokens = 217
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print("est_cost_usd=", round(cost, 6))
# 门禁：超过任务审批预算先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值（D12-new-006） | 超限动作 |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1017 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 217 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面 |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 风险与证据矩阵：重试熔断与预算刹车：电源保护 R04…（D12-new-006）

| 检查维度 | 「重试熔断与预算刹车：电源保护 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-006） |
| 风险样例 | 是否覆盖 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D12-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-006 |

## 失败样例（D12-new-006）

1. **误区（D12-new-006）：** 在「重试熔断与预算刹车：电源保护 R04 实战」中把「设置最大重试、指数退避与预算耗尽熔断；结合 过流/过温保护状态机…」当口号，没有写成可执行验收标准（D12-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D12-new-006）：** 处理「重试熔断与预算刹车：电源保护 R04 实战」时忽略 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D12-new-006）；**纠正：** 为 D12-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-006）：** 撰写「重试熔断与预算刹车：电源保护 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D12-new-006）；**纠正：** 回到 D12-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D12-new-006）：** 推进「重试熔断与预算刹车：电源保护 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-006）；**纠正：** 对 D12-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-006）：** 交付「重试熔断与预算刹车：电源保护 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-006）；**纠正：** 为 D12-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D12-new-006）

- [ ] 已写明「重试熔断与预算刹车：电源保护 R04 实战」的范围、禁止项与完成定义（D12-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已确认关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已为 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）

## 关联阅读（D12-new-006）

- R04 配套深化页：[r04-deepen-006-retry-circuit-checklist.md](r04-deepen-006-retry-circuit-checklist.md)
- 同模块关联：[r04-003-prefix-cache.md](r04-003-prefix-cache.md)（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- 跨模块阅读 D15：[r04-001-firmware-brief.md](../d15-embedded-hardware/r04-001-firmware-brief.md)（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）

## 来源与核验日期（D12-new-006）

以下来源用于「重试熔断与预算刹车：电源保护 R04 实战」口径核对（记录 D12-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-006）（补充：见「重试熔断与预算刹车：电源保护 R04 实战」）
