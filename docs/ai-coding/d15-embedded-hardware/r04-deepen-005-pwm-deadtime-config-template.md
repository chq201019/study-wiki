---
title: "深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「电源保护项目PWM 死区、互补与故障封波配置指南」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r04-005-pwm-deadtime-config.md"
manual_ref: "STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南

本页处理「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」中的具体环节——「模板改写与迁移指南：围绕「电源保护项目PWM 死区、互补与故障封波配置指南」补充过流/过温保护状态机…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D15-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：电源保护项目PWM 死区…（D15-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D15-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「电源保护项目PWM 死区、互补与故障封波配置指南」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-005 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D15-deepen-005 · 记录 D15-deepen-005 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D15-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-005 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D15-deepen-005） · 记录 D15-deepen-005 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-005 |

## 事实与参数记录（D15-deepen-005）

- **事实 1：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 2：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 4：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 5：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 6：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 7：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 8：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1564/4095、Vref 3300 mV 换算约 1260 mV；PWM 周期 2660 tick、占空比 153‰ 对应比较值 407（D15-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）

## 场景拆解与适用边界：深化：电源保护项目PWM 死区…（D15-deepen-005）

「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」不假设读者已记住手册细节，因此把对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 的关键寄存器/命令、来源版本与失败样例都写在本页。

团队复用时，把 pwm-deadtime-config-template 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-005），避免同类问题在 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 上重复出现。

场景补充（pwm-deadtime-config-template）：对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，当前核验版本与日期是 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-005） 记录（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。

## 操作要点（8 条）（D15-deepen-005）

1. **范围与完成定义。** 把「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D15-deepen-005 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D15-deepen-005）。
2. **输入证据与上下文。** 整理「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…，按需层只给与分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 pwm-deadtime-config-template，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」涉及的核心事实包括分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D15-deepen-005：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」时先把模板改写与迁移指南：围绕「电源保护项目PWM 死区、互补与故障封波配置指南」补充过流… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D15-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。通过标准（D15-deepen-005）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。反例记录（D15-deepen-005）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D15-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 COMP+ADC+BKIN / ESP32-S3… 未退化后再切换并保留回滚路径（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。复查安排（D15-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）。

### 数据手册协作任务书与硬件核对（D15-deepen-005）

```markdown
#  嵌入式任务书（D15-deepen-005）
- 芯片/封装/版本：STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节
- 引脚与复用：分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位/使能脚
- 寄存器/地址/位域：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置
- 时序/电气约束：硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C 并延时
- 任务：模板改写与迁移指南：围绕「电源保护项目PWM 死区、互补与故障封波配置指南」补充 过流/过温保护状态机 场景的失败证据…
- 验收证据：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-005） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 原理图+寄存器读回 | 记录 D15-deepen-005 |
| 寄存器/位域 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C 并延时 | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 | 反例与故障注入 | 记录 D15-deepen-005 |

## 记录与判定表：深化：电源保护项目PWM 死区…（D15-deepen-005）

| 检查维度 | 「深化：电源保护项目PWM 死区、互补与故障封波配置指南—…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-005） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D15-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-005 |

## 易错点对照（D15-deepen-005）

1. **误区（D15-deepen-005）：** 在「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改…」中把「模板改写与迁移指南：围绕「电源保护项目PWM 死区…」当口号，没有写成可执行验收标准（D15-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D15-deepen-005）：** 处理「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改…」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D15-deepen-005）；**纠正：** 为 D15-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-005）：** 撰写「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-005）；**纠正：** 回到 D15-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-005）：** 推进「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-005）；**纠正：** 对 D15-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-005）：** 交付「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-005）；**纠正：** 为 D15-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D15-deepen-005）

- [ ] 已写明「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」的范围、禁止项与完成定义（D15-deepen-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）

## 相关条目（D15-deepen-005）

- 基础页：[r04-005-pwm-deadtime-config.md](r04-005-pwm-deadtime-config.md)
- 同模块关联：[r04-deepen-006-power-rail-design-checklist.md](r04-deepen-006-power-rail-design-checklist.md)（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）

## 来源与核验日期（D15-deepen-005）

以下来源用于「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模…」口径核对（记录 D15-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-005）（补充：见「深化：电源保护项目PWM 死区、互补与故障封波配置指南——模板改写与迁移指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-005）

---

**上一篇**：[专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录](./r04-deepen-004-adc-calibration-measured-note.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck/LDO 电源树与上电时序核对：ADC 采样校准实战——检查清单与验收门](./r04-deepen-006-power-rail-design-checklist.md)
