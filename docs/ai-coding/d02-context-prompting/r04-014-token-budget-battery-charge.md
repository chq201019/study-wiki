---
title: "从token 预算测算到电池充电验收：锂电池充电与保护示例"
description: "按输入输出与工具返回估算 token 并预留重试余量；以锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从token 预算测算到电池充电验收：锂电池充电与保护示例

「从token 预算测算到电池充电验收：锂电池充电与保护示例」面向需要交付结果的读者：读完应能说清对象 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…、关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节… 与如何证明结果正确。本页记录 D02-new-014：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 输入与约束锚点：从token 预算测算到电池充电验收…（D02-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D02-new-014 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）为场景，给出任务书五件套、模板… · 记录 D02-new-014 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D02-new-014 · 记录 D02-new-014 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D02-new-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-014 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D02-new-014） · 记录 D02-new-014 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-014 |

## 事实与参数记录（D02-new-014）

- **事实 1：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 2：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 3：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 5：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 6：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 7：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 8：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3376/4095、Vref 3300 mV 换算约 2720 mV；PWM 周期 4376 tick、占空比 272‰ 对应比较值 1190（D02-new-014）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）

## 场景拆解与适用边界：从token 预算测算到电池充电验收…（D02-new-014）

围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「按输入输出与工具返回估算 token 并预留重试余量；以锂电池充电与保护（STM32G4…」。

若要把本页 token-budget-battery-charge 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D02-new-014）。

场景补充（token-budget-battery-charge）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D02-new-014） 记录（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。

## 操作要点（8 条）（D02-new-014）

1. **范围与完成定义。** 处理「从token 预算测算到电池充电验收：锂电池充电与保护示例」时先把完成定义落成可执行条件：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；改动范围限定在锂电池充电与保护的规格、实现、测试与验收证据（D02-new-014），不顺手重构无关模块。记录 D02-new-014 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D02-new-014）。
2. **输入证据与上下文。** 为「从token 预算测算到电池充电验收：锂电池充电与保护示例」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 token-budget-battery-charge，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。核验口径 D02-new-014：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。步骤记录 D02-new-014：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。通过标准（D02-new-014）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限做一次故障注入，确认失败可复现且修复真实生效（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。反例记录（D02-new-014）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。边界记录（D02-new-014）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。复查安排（D02-new-014）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）。

### 任务书五件套与预算测算：电池充电（D02-new-014）

```markdown
#  任务书模板（D02-new-014）：从token 预算测算到电池充电验收：锂电池充电与保护示例
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…
- 对象：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC / 锂电池充电与保护；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器
- 寄存器/外设：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置
- 手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-014）

| 预算项 | 估算方式 | D02-new-014 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 276 token |
| 任务书 | 五件套 + 验收命令 | 346 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 812 token |
| 输出预算 | diff + 测试摘要 | 440 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把从token 预算测算到电池充电验收… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-014 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：ADC 采样与阈值比较、I2C/SMBus 充电 IC… | D02-new-014 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路… | 失败日志原样保留 |

## 记录与判定表：从token 预算测算到电池充电验收…（D02-new-014）

| 检查维度 | 「从token 预算测算到电池充电验收…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-014） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-014） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-014） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D02-new-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-014 |

## 易错点对照（D02-new-014）

1. **误区（D02-new-014）：** 在「从token 预算测算到电池充电验收：锂电池充电与保护示例」中把「按输入输出与工具返回估算 token 并预留重试余量；以锂电池充电与保护…」当口号，没有写成可执行验收标准（D02-new-014）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D02-new-014）：** 处理「从token 预算测算到电池充电验收：锂电池充电与保护示例」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D02-new-014）；**纠正：** 为 D02-new-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-014）：** 撰写「从token 预算测算到电池充电验收：锂电池充电与保护示例」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-014）；**纠正：** 回到 D02-new-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-014）：** 推进「从token 预算测算到电池充电验收：锂电池充电与保护示例」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-014）；**纠正：** 对 D02-new-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-014）：** 交付「从token 预算测算到电池充电验收：锂电池充电与保护示例」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-014）；**纠正：** 为 D02-new-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D02-new-014）

- [ ] 已写明「从token 预算测算到电池充电验收：锂电池充电与保护示例」的范围、禁止项与完成定义（D02-new-014）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）

## 相关条目（D02-new-014）

- 配套深化页：[r04-deepen-014-token-budget-battery-charge-multifile-constraint.md](r04-deepen-014-token-budget-battery-charge-multifile-constraint.md)
- 同模块关联：[r04-024-structured-output-battery-charge.md](r04-024-structured-output-battery-charge.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）

## 来源与核验日期（D02-new-014）

以下来源用于「从token 预算测算到电池充电验收：锂电池充电与保护示例」口径核对（记录 D02-new-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-014）（补充：见「从token 预算测算到电池充电验收：锂电池充电与保护示例」）

---

**上一篇**：[Buck/LDO 电源树与纹波场景的token 预算测算核对表](./r04-013-token-budget-buck-power.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[token 预算测算：电机编码器与速度环场景实战](./r04-015-token-budget-motor-encoder.md)
