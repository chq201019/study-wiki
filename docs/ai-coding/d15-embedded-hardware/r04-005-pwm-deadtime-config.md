---
title: "电源保护项目PWM 死区、互补与故障封波配置指南"
description: "核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电源保护项目PWM 死区、互补与故障封波配置指南

「电源保护项目PWM 死区、互补与故障封波配置指南」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…、关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…… 与如何证明结果正确。本页记录 D15-new-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 本页信息卡：电源保护项目PWM 死区…（D15-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D15-new-005 |
| 主题焦点 | 核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840… · 记录 D15-new-005 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D15-new-005 · 记录 D15-new-005 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D15-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-005 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D15-new-005） · 记录 D15-new-005 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D15-new-005…；核验日期：2026-12-16 · 记录 D15-new-005 |

## 可核验事实清单（10 项）（D15-new-005）

- **事实 1：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 2：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 4：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 5：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 7：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 8：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1551/4095、Vref 3300 mV 换算约 1249 mV；PWM 周期 2647 tick、占空比 140‰ 对应比较值 371（D15-new-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）

## 场景拆解与适用边界：电源保护项目PWM 死区…（D15-new-005）

面对「电源保护项目PWM 死区、互补与故障封波配置指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合过流…」展开。

记录 D15-new-005 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D15-new-005）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（pwm-deadtime-config）：对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，当前核验版本与日期是 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D15-new-005） 记录（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。

## 关键结论与口径（D15-new-005）

1. **范围与完成定义。** 处理「电源保护项目PWM 死区、互补与故障封波配置指南」时先把完成定义落成可执行条件：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；改动范围限定在过流/过温保护状态机的规格、实现、测试与验收证据（D15-new-005），不顺手重构无关模块。记录 D15-new-005 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D15-new-005）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合过流… 直接相关的行号窗口。本页输入标识 pwm-deadtime-config，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；寄存器/配置项按 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。核验口径 D15-new-005：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合过流… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D15-new-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「电源保护项目PWM 死区、互补与故障封波配置指南」的通过标准不是“能跑”，而是注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D15-new-005）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足做一次故障注入，确认失败可复现且修复真实生效（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。反例记录（D15-new-005）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。边界记录（D15-new-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。复查安排（D15-new-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）。

### 数据手册协作任务书与硬件核对（D15-new-005）

```markdown
#  嵌入式任务书（D15-new-005）
- 芯片/封装/版本：STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节
- 引脚与复用：分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位/使能脚
- 寄存器/地址/位域：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置
- 时序/电气约束：硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C 并延时
- 任务：核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合 过流/过温保护状态机（STM32G4…
- 验收证据：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-005） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 原理图+寄存器读回 | 记录 D15-new-005 |
| 寄存器/位域 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C 并延时 | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 | 反例与故障注入 | 记录 D15-new-005 |

## 检查维度对照：电源保护项目PWM 死区…（D15-new-005）

| 检查维度 | 「电源保护项目PWM 死区、互补与故障封波配置指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-005） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D15-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-005 |

## 反模式提醒（D15-new-005）

1. **误区（D15-new-005）：** 在「电源保护项目PWM 死区、互补与故障封波配置指南」中把「核对定时器通道、BDTR/MCPWM 死区、BKIN 与占空比边界；结合…」当口号，没有写成可执行验收标准（D15-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D15-new-005）：** 处理「电源保护项目PWM 死区、互补与故障封波配置指南」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D15-new-005）；**纠正：** 为 D15-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-005）：** 撰写「电源保护项目PWM 死区、互补与故障封波配置指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-new-005）；**纠正：** 回到 D15-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-005）：** 推进「电源保护项目PWM 死区、互补与故障封波配置指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-005）；**纠正：** 对 D15-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-005）：** 交付「电源保护项目PWM 死区、互补与故障封波配置指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-005）；**纠正：** 为 D15-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D15-new-005）

- [ ] 已写明「电源保护项目PWM 死区、互补与故障封波配置指南」的范围、禁止项与完成定义（D15-new-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）

## 深化与延伸（D15-new-005）

- 配套深化页：[r04-deepen-005-pwm-deadtime-config-template.md](r04-deepen-005-pwm-deadtime-config-template.md)
- 同模块关联：[r04-009-rtos-interrupt.md](r04-009-rtos-interrupt.md)（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）

## 来源与核验日期（D15-new-005）

以下来源用于「电源保护项目PWM 死区、互补与故障封波配置指南」口径核对（记录 D15-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）（补充：见「电源保护项目PWM 死区、互补与故障封波配置指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）

---

**上一篇**：[专题：ADC 采样、校准与滤波实现核对（电量计均衡）](./r04-004-adc-calibration.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck/LDO 电源树与上电时序核对：ADC 采样校准实战](./r04-006-power-rail-design.md)
