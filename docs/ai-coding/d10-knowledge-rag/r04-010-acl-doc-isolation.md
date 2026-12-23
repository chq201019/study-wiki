---
title: "电源保护项目权限过滤与文档隔离指南"
description: "按项目与密级过滤检索结果并记录访问审计；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电源保护项目权限过滤与文档隔离指南

把「电源保护项目权限过滤与文档隔离指南」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D10-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 场景锚点与输入事实：电源保护项目权限过滤与文档隔离指南（D10-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D10-new-010 |
| 主题焦点 | 按项目与密级过滤检索结果并记录访问审计；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板… · 记录 D10-new-010 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D10-new-010 · 记录 D10-new-010 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D10-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-010 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D10-new-010） · 记录 D10-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D10-new-010…；核验日期：2026-12-16 · 记录 D10-new-010 |

## 具体事实（10 项）（D10-new-010）

- **事实 1：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 2：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 4：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 5：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 7：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 8：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1087/4095、Vref 3300 mV 换算约 875 mV；PWM 周期 2087 tick、占空比 386‰ 对应比较值 806（D10-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）

## 场景拆解与适用边界：电源保护项目权限过滤与文档隔离指南（D10-new-010）

「电源保护项目权限过滤与文档隔离指南」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…、关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与如何证明结果正确。

团队复用时，把 acl-doc-isolation 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-new-010），避免同类问题在 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 上重复出现。

记录 D10-new-010 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及按项目与密级过滤检索结果并记录访问审计；结合过流/过温保护状态机（STM32G4… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 acl-doc-isolation。

## 关键要点（8 条）（D10-new-010）

1. **范围与完成定义。** 面向「电源保护项目权限过滤与文档隔离指南」，先签任务卡再动手：完成条件为注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，禁止修改与过流/过温保护状态机的规格、实现、测试与验收证据（D10-new-010） 无关的文件、配置与依赖。记录 D10-new-010 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D10-new-010）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与按项目与密级过滤检索结果并记录访问审计；结合过流/过温保护状态机（STM32G4… 直接相关的行号窗口。本页输入标识 acl-doc-isolation，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「电源保护项目权限过滤与文档隔离指南」涉及的核心事实包括分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D10-new-010：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「电源保护项目权限过滤与文档隔离指南」）。步骤记录 D10-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 COMP+ADC+BKIN / ESP32-S3…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「电源保护项目权限过滤与文档隔离指南」）。通过标准（D10-new-010）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「电源保护项目权限过滤与文档隔离指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足做一次故障注入，确认失败可复现且修复真实生效（补充：见「电源保护项目权限过滤与文档隔离指南」）。反例记录（D10-new-010）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电源保护项目权限过滤与文档隔离指南」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「电源保护项目权限过滤与文档隔离指南」）。边界记录（D10-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「电源保护项目权限过滤与文档隔离指南」）。复查安排（D10-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「电源保护项目权限过滤与文档隔离指南」）。

### RAG 索引与引用策略（D10-new-010）

```yaml
#  RAG 配置（D10-new-010）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'power-protect' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-010） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-010） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 核对矩阵：电源保护项目权限过滤与文档隔离指南（D10-new-010）

| 检查维度 | 「电源保护项目权限过滤与文档隔离指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-010） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D10-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-010 |

## 反例与修正（D10-new-010）

1. **误区（D10-new-010）：** 在「电源保护项目权限过滤与文档隔离指南」中把「按项目与密级过滤检索结果并记录访问审计；结合过流/过温保护状态机…」当口号，没有写成可执行验收标准（D10-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D10-new-010）：** 处理「电源保护项目权限过滤与文档隔离指南」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D10-new-010）；**纠正：** 为 D10-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-010）：** 撰写「电源保护项目权限过滤与文档隔离指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-new-010）；**纠正：** 回到 D10-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-010）：** 推进「电源保护项目权限过滤与文档隔离指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-010）；**纠正：** 对 D10-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-010）：** 交付「电源保护项目权限过滤与文档隔离指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-010）；**纠正：** 为 D10-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D10-new-010）

- [ ] 已写明「电源保护项目权限过滤与文档隔离指南」的范围、禁止项与完成定义（D10-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）

## 延伸阅读（D10-new-010）

- 配套深化页：[r04-deepen-010-acl-doc-isolation-handoff.md](r04-deepen-010-acl-doc-isolation-handoff.md)
- 同模块关联：[r04-003-vector-store-filter.md](r04-003-vector-store-filter.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「电源保护项目权限过滤与文档隔离指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电源保护项目权限过滤与文档隔离指南」）

## 来源与核验日期（D10-new-010）

以下来源用于「电源保护项目权限过滤与文档隔离指南」口径核对（记录 D10-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-010）（补充：见「电源保护项目权限过滤与文档隔离指南」）

---

**上一篇**：[专题：RAG 评测集与指标（电量计均衡）](./r04-009-rag-eval-set.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[勘误表与版本元数据管理：ADC 采样校准实战](./r04-011-errata-version-meta.md)
