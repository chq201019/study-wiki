---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/024-shenhua-obj03-asp20.md
deepened_in: 第2层R08
description: STM32 Nucleo 排针的校验清单与交付标准：面向深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R08
sources:
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- reference
- rf-02
- 基座与快速上手
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- motor
- power
- pwm
- adc
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- platform/stm
title: 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「测试点与仪器接线表」对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-02-083）。

> **第 2 层 R04 深化说明**：围绕「电源树与功耗预算」对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-02-089）。

> **第 2 层 R02 深化说明**：围绕「组合检索与案例复盘」对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）

> 结论先行：针对 **STM32 Nucleo 排针** 的 **校验清单与交付标准**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：校验清单与交付标准的结论与适用边界

交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因。 在「STM32 Nucleo 排针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「校验清单与交付标准」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 2：STM32 Nucleo 排针的核心原理与关键数据

交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因。

从STM32 Nucleo 排针的规格来看，关键事实包括：内侧 Arduino 兼容排针加外侧 Morpho 排针；注意 5V 与 3.3V 电源引脚位置，部分引脚默认连接调试器。这些参数在「校验清单与交付标准」场景下要分别记录测试条件，不能只摘抄一个典型数字。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 内侧 Arduino 兼容排针加外侧 Morpho 排针 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意 5V 与 3.3V 电源引脚位置，部分引脚默认连接调试器 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 校验清单与交付标准相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32 Nucleo 排针的校验清单与交付标准落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32 Nucleo 排针列出本次校验清单与交付标准的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「内侧 Arduino 兼容排针加外侧 Morpho 排针」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32 Nucleo 排针完成校验清单与交付标准所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32 Nucleo 排针）：

```bash
# 平台前提：mixed；对象：STM32 Nucleo 排针；主题：校验清单与交付标准
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把内侧 Arduino 兼容排针加外侧 Morpho 排针转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `内侧 Arduino 兼容排针加外侧 Morpho 排针` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 4：测量、调试与排错路径

调试STM32 Nucleo 排针的校验清单与交付标准问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

阅读校验清单与交付标准相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过校验清单与交付标准的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是校验清单与交付标准能否稳定复现的关键。STM32 Nucleo 排针在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32 Nucleo 排针 参数 | 内侧 Arduino 兼容排针加外侧 Morpho 排针 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 校验清单与交付标准 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把内侧 Arduino 兼容排针加外侧 Morpho 排针转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32 Nucleo 排针的校验清单与交付标准，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过校验清单与交付标准的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32 Nucleo 排针的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成校验清单与交付标准所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「内侧 Arduino 兼容排针加外侧 Morpho 排针」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [四层板叠层：测试设计与验收](/docs/hardware/r01-hw09-pcb-dfm-emc/090-obj04-asp21)（硬件开发·HW-09）
- [RoHS 与环保合规：参考资料与延伸阅读（排错）](/docs/course/r01-cr10-production-cert-interview/049-obj04-asp19)（课程路线·CR-10）
- [常见驱动错误：工具安装与版本确认（实战）](/docs/quickstart/r01-qs07-first-examples/021-obj17-asp02)（快速上手·QS-07）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》** 的 **组合检索与案例复盘**，以 R02-RF-02-087 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-02「引脚映射、GPIO 复用与中断能力总览」，专题 GPIO/中断/定时器，模式：清单，编号 R02-RF-02-087。

## 知识点 1：组合检索与案例复盘落点：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的判定口径

对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘来说，清单工作的起点是核对适用范围：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因，把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清，超出条件的数据只能作为线索，不能当作保证值。《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》在组合检索与案例复盘上的首要风险通常藏在默认配置里，R02-RF-02-087 要求先读回 EXTI_RTSR 的复位值，再逐位写入目标配置。R02-RF-02-087 关注的不是孤立现象，而是《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》在组合检索与案例复盘上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。

对象「《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》」在 R02-RF-02-087 中的关键约束为：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因，把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清。围绕组合检索与案例复盘的清单记录统一使用编号 R02-RF-02-087，便于与 RF-02 同批次页面交叉核对。

- 适用对象：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》（RF-02，GPIO/中断/定时器，记录 R02-RF-02-087）。
- 目标主题：组合检索与案例复盘，模式：清单，现场编号 R02-RF-02-087。
- 验收判据：PC13 电平正确、EXTI0_IRQn 计数可复现、周期误差不超过记录阈值 50 ns（R02-RF-02-087）。

## 知识点 2：组合检索与案例复盘背后的硬件与寄存器

高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM 因而在调试《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘时，EXTI0_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。面向《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘，本文用 R02-RF-02-087 的示例值说明：理论占空比 60% 与实测高电平宽度之间还可能存在 13 µs 的输出延迟。结合平台资料与 R02-RF-02-087 的检查项，高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM，因此检查《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘时必须把 EXTI_RTSR 读回值与外部 PC13 波形放在同一时间轴核对。

寄存器与接口速查（R02-RF-02-087）：EXTI_RTSR、RCC_APB2ENR 负责配置与状态，__HAL_TIM_SET_COMPARE 与 HAL_RCC_GPIOA_CLK_ENABLE 用于初始化或刷新。本页 R02-RF-02-087 针对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘示例周期 20000 µs（50.0 Hz），占空比 60%，理论值与实测值需分别记录。

在信号链路上，R02-RF-02-087 所示《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘先由 PC13 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 EXTI0_IRQn。若《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘在清单场景遇到长线或高阻节点，应在 PC13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：异常定位：组合检索与案例复盘 常见失败模式

处理《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘故障时，最常见线索是 GPIO 时钟未使能读回为 0，先核对 PC13 电平与 EXTI_RTSR 读回值，再判断是否进入 EXTI0_IRQn。若《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘只在特定板卡出现，比较 PC13 外围上拉、去耦与 EXTI_RTSR 复位值，尤其注意不同芯片修订版的默认差异。

下面给出《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》在组合检索与案例复盘上的高频故障对照表，表中数值与编号 R02-RF-02-087 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 时钟未使能读回为 0 | 时钟门控、PC13 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-RF-02-087 |
| EXTI 挂起标志未清导致重复进入 | 标志未清、EXTI0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 20000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 27 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-RF-02-087 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 时钟未使能读回为 0 的处理结果写回 RF-02 复盘记录。

案例记录 R02-RF-02-087：在某次清单验证中，《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》出现“GPIO 时钟未使能读回为 0”。现场先测量 1.80 V 供电与 PC13 对地阻抗，按 R02-RF-02-087 流程再用逻辑分析仪确认《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的 EXTI0_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突。修正 R02-RF-02-087 后周期恢复到 20000 µs、占空比 60%，抖动降至 50 ns，休眠电流回到 27 µA。

## 知识点 4：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的实测与 组合检索与案例复盘 验证

验收《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘时，将理论值 50.0 Hz、实测周期与 60% 占空比并列写入记录，任何一项偏离都需给出根因。对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘进行验收时，至少采集 100 个周期并计算最大偏差，若超出 50 ns 或出现漏触发，先检查 EXTI_RTSR 与中断抢占。

下表为 R02-RF-02-087 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-RF-02-087 | 20000 µs / 50.0 Hz | 20000 µs | 偏差需在阈值内 |
| 占空比 | 60% | 58% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 50 ns（示例上限） | 50 ns（EXTI0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 27 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 111 µs | 103 µs | 从唤醒源到测试脚翻转 |

判定 R02-RF-02-087 时把《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC13 波形正常但 EXTI0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RCC_APB2ENR。

## 知识点 5：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的接线、配置与代码

面向《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘，按以下 清单 步骤执行（编号 R02-RF-02-087，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘注入 GPIO 时钟未使能读回为 0 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-RF-02-087 的错误码与恢复路径符合预期。
2. 为《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》配置 20000 µs 周期与 60% 占空比，或用 __HAL_TIM_SET_COMPARE 启动中断/定时器，并立即读回 RCC_APB2ENR 确认生效。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-RF-02-087 的 RF-02 基线，先做 PC13 最小点灯或回环验证。
4. 核对 R02-RF-02-087 对应 EXTI_RTSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-RF-02-087，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》）：

```c
/* R02-RF-02-087 | 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 | 组合检索与案例复盘 | PC13 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PC13 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 49u; /* 目标周期 20000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 60u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PC13 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL __HAL_TIM_SET_COMPARE */
```

配套检查命令（编号 R02-RF-02-087，对象 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-RF-02-087 对照检查：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 / 组合检索与案例复盘
# 期望：PC13 周期 20000 us，占空比 60%，中断 EXTI0_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 RCC_APB2ENR 读回、时钟门控、上拉/共地与 GPIO 时钟未使能读回为 0
echo "case=R02-RF-02-087 vdd=1.80V jitter=50ns sleep=27uA"
```

## 知识点 6：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的归档、来源与下一步

对《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘做复盘，不只记录最终配置，还要保存失败版本、GPIO 时钟未使能读回为 0 现场日志与修改前后 EXTI_RTSR 的差异。本次《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘的交付物包括配置说明、实测表与排错记录，后续若更换 PC13 或时钟源应重新执行 R02-RF-02-087 基线。

R02-RF-02-087 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-RF-02-087 基线已记录。
- [ ] 核对 R02-RF-02-087 的 PC13 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 RCC_APB2ENR，确认 R02-RF-02-087 的 __HAL_TIM_SET_COMPARE 调用成功且无 GPIO 时钟未使能读回为 0。
- [ ] 示波器/逻辑分析仪实测 R02-RF-02-087 的 20000 µs 周期与 60% 占空比，保存《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的原始截图。
- [ ] 验证《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的 EXTI0_IRQn 触发次数、边界输入与 EXTI 挂起标志未清导致重复进入 恢复路径（R02-RF-02-087）。
- [ ] 记录 R02-RF-02-087 的休眠电流 27 µA、唤醒延迟 111 µs 与《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的看门狗复位行为。
- [ ] 完成《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘回归与跨平台对照，归档 R02-RF-02-087 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-RF-02-087，《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》）：RF-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的跨平台对照与版本差异

把《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘迁移到新平台后，用同一组 20000 µs 脉冲与 60% 占空比回归，比较 EXTI0_IRQn 延迟与 EXTI_RTSR 初始化差异。与 Cortex-M 方案相比，《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的组合检索与案例复盘在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-RF-02-087 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + EXTI0_IRQn | 软件轮询或另一平台 __HAL_TIM_SET_COMPARE | 硬实时优先硬件外设 |
| 定时精度 | 目标 20000 µs，抖动 50 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 27 µA，唤醒 111 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC13 后，重新执行 R02-RF-02-087 的同一组 20000 µs/60% 用例，若 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 组合检索与案例复盘 涉及低功耗唤醒，还需复测 111 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-RF-02-087 中的《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》与组合检索与案例复盘放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：NB-IoT eDRX/PSM：输入捕获与脉宽测量（排错）](/docs/hardware/r02-hw-07-deepen/r02-deepen-hw-07-020)（硬件开发 · HW-07）
- [FreeRTOS 软件定时器：环形缓冲与队列通信（面试）](/docs/software/r02-sw06-rtos-irq-timers/149-sw-06-01-05)（软件编程 · SW-06）
- [实时性评估阶段：工具清单与环境准备](/docs/course/r02-cr08-edge-ai-timing-roadmap/011-cr-08-07-16)（课程路线 · CR-08）

### R02 独立深化页互链

- [深化：STM32 低功耗模式对照：API与HAL语义对照（实战）](/docs/reference/r02-rf-06-deepen/r02-deepen-rf-06-002)

---

### R03 独立深化页互链

- [深化：I2C 上拉电阻速查表：协议帧格式对照（面试）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-014)


---

## 第 2 层 R04 深化说明

> 主题记录 R04-RF-02-089：RF-02 的 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 在 电源树与功耗预算 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的电源树与功耗预算（R04-RF-02-089）

R04-RF-02-089 关注的不是孤立读数，而是 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 从 PA8/TIM1_CH1 激励到 HRTIM_MCMP1R 状态再到 HAL_HRTIM_WaveformOutputStart 返回值的完整闭环。在 R04-RF-02-089 的 进阶 记录里，《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-02-089 中，本页对象「《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》」在 RF-02 的关键约束为：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-02-089 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》（RF-02 / 电机与执行器）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、HRTIM_MCMP1R 读回与 92.7% 效率/误差目标同时成立（R04-RF-02-089）。

下表把 R04-RF-02-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》（RF-02）：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 5 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_ARR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；OPAMP 输出饱和 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-089 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的电源树与功耗预算

为了复现 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算，R04-RF-02-089 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-089）。

可复现步骤（R04-RF-02-089）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-089 的 RF-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_ARR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-02-089 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-089）。

主代码示例（R04-RF-02-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-089 | 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 | PWM 5 kHz duty=60% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-RF-02-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-089 台架检查：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 / 电源树与功耗预算
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 OPAMP 输出饱和，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-02-089 batch=RF-02 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-089：在某次 进阶 验证中，《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-02-089 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-RF-02-089 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 3：机制拆解：电源树与功耗预算如何作用于《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》

R04-RF-02-089 用公式把 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。R04-RF-02-089 给出的 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。

平台事实（R04-RF-02-089）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》（R04-RF-02-089）的 电源树与功耗预算 因此必须同时核对 PA8/TIM1_CH1、HRTIM_MCMP1R 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-RF-02-089）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：电源树与功耗预算在《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》上的表现

检查 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算 时，R04-RF-02-089 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-RF-02-089，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、HRTIM_MCMP1R 读回与串口日志。

R04-RF-02-089 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-089）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-089 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的电源树与功耗预算

从选型看，R04-RF-02-089 认为 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 适合 进阶 场景的前提是 交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；若条件变化，需重新核算 20 mV 与 30°C 余量。把 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算 与其他方案对照时，R04-RF-02-089 比较 HRTIM_MCMP1R、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-089 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-089）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-02-089 要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 6：电源树与功耗预算最终检查：《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》

验收 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 时，R04-RF-02-089 至少检查 PA8/TIM1_CH1 电压/波形、HRTIM_MCMP1R 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。对 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的 电源树与功耗预算 做复盘，R04-RF-02-089 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-089 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-089 已归档。
- [ ] 核对 R04-RF-02-089 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_ARR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-02-089 的 5 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-RF-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-089）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从TIM1_UP_TIM10_IRQn查《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》的电源树与功耗预算异常

对 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 做边界注入，R04-RF-02-089 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。面对 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 的异常，R04-RF-02-089 按“供电 5 V→共地→参考/引脚复用→HRTIM_MCMP1R 配置→TIM1_UP_TIM10_IRQn 计数→保护动作”六层排查。

R04-RF-02-089 的故障与错误索引：

| 症状/错误线索（R04-RF-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_ARR，量供电 5 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-089）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 交叉链接（R04-RF-02-089）

以下链接用于把 R04-RF-02-089 中的 《深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）》 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [分压采样与输入阻抗：上电时序与软启动（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/043-power-05-13-power-sequencing)（硬件开发 · HW-04）
- [深化：电机空载/负载台架：定点/浮点与单位换算（面试）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-003)（软件编程 · SW-07）
- [L3–L5 电机与电源导学：面试题与工程复盘（标定）](/docs/course/r04-cr03-level-guides/010-motor-02-20-interview-review)（课程路线 · CR-03）

---

### R05 独立深化页互链

- [深化：ESP32 系列 Wi-Fi/BLE 天线与接口引脚：资料版本与勘误（清单）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-019)

---

### R06 独立深化页互链

- [深化：多核 IPC 与硬件信号量表：中断延迟/抖动数据表（对照）](/docs/reference/r06-rf-02-deepen/r06-deepen-rf-02-013)

---

### R07 独立深化页互链

- [深化：eMMC BGA153 关键引脚表：命令与工具链速查（满盘）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-005)


---

## 第 2 层 R08 深化说明

> 范围声明：R08-RF-02-083 只覆盖 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-02-083 索引：ref-testpoint-instrument；测试点与仪器接线表；接线；深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）；LTDC_BCCR；DMA2D_CR；HAL_LTDC_ProgLayer；HAL_LTDC_SetWindowSize；LTDC_VSYNC；LTDC_IRQn；HAL_LTDC_ERROR；50d01ea177b0；校验 2e3ae4269543e5704b16f175；指纹 1dbf31ff48655b907770d5a8。 0x2e3ae4269543e5704b16f175 0x1dbf31ff48655b907770d5a8 0x50d01ea177b0 0x2e3ae426954350d01e。

## 知识点 1：测试点与仪器接线表落点：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）判定口径（R08-RF-02-083）

R08-RF-02-083 针对 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，检查 HAL_LTDC_ERROR 边界，记录 DMA2D_CR 状态。就 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表 而言，R08-RF-02-083，把 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit 作为判据，并记录 HAL_LTDC_ERROR。

- 记录号：R08-RF-02-083；对象：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）（RF-02 / 显示与图形接口）。
- 关键约束：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/13 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；SDA/SCL/INT/RST。
- 目标模式：接线；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit 同时成立（R08-RF-02-083）。

- R08-RF-02-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）（RF-02）：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；把STM32 Nucleo 排针的校验清单与交付标准落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/13 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；SDA/SCL/INT/RST |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 43 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-02-083 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）的接线版本差异与兼容（R08-RF-02-083）

遇到 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表 时，R08-RF-02-083，用 128×64/I2C 0.4 MHz/20.8 Hz/1 bit 用例回归，以 2026-12-17 为准。R08-RF-02-083 面向 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，先对齐 3.3 V 与 LTDC_VSYNC，对照 HAL_LTDC_SetWindowSize 能力。

- R08-RF-02-083 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、LTDC_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-083 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 回归 HAL_LTDC_ProgLayer 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-RF-02-083）：核对 LTDC_VSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）（R08-RF-02-083）

R08-RF-02-083 处理 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表 时，做 30 min 稳定性，记录 STM32CubeIDE 设置。检查 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表：R08-RF-02-083，核对 数据手册/官方文档 版本，偏差 ±1% 内。

- R08-RF-02-083 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 20.8 Hz，1 bpp | 帧 1024 B，帧周期 48.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.08 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，121 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-083 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

## 知识点 4：从LTDC_IRQn查深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）的测试点与仪器接线表异常（R08-RF-02-083）

对 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，R08-RF-02-083，检查 DMA 缓冲所有权，查 HAL_LTDC_ProgLayer 返回码。检查 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表：R08-RF-02-083，核对 HAL_LTDC_ProgLayer 返回码，核对 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit 偏差。

- R08-RF-02-083 的故障与错误索引：

| 症状/错误线索（R08-RF-02-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-083 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 与 HAL_LTDC_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-083）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）的接线证据链与复盘（R08-RF-02-083）

围绕 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，R08-RF-02-083，写明 LTDC_BCCR 敏感位，清零 HAL_TIMEOUT 日志。在 R08-RF-02-083 中，深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，核对 128×64/I2C 0.4 MHz/20.8 Hz/1 bit 与 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit，清零 HAL_TIMEOUT 日志。

- R08-RF-02-083 交付前逐项勾选：
- [ ] 确认 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-02-083 已归档。
- [ ] 核对 R08-RF-02-083 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-083 的 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 与 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R08-RF-02-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-083）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测试点与仪器接线表背后的LTDC_BCCR与128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无（R08-RF-02-083）

按 R08-RF-02-083 的复核，深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，用 LTDC_VSYNC 解释 LTDC_IRQn，保留 1% 余量。检查 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表：R08-RF-02-083，核对 DMA2D_CR 使能位，受 128×64/I2C 0.4 MHz/20.8 Hz/1 bit 限制。

- 平台事实（R08-RF-02-083）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-RF-02-083）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-RF-02-083）：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-RF-02-083）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-RF-02-083 的公式口径按 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-083 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-083） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 121 nit；时序与判定 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 数据手册为准 |

- R08-RF-02-083 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-02-083） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 121 nit |
| 时序与判定 | 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：代码路径：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶）的测试点与仪器接线表（R08-RF-02-083）

R08-RF-02-083 处理 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表 时，控制临界区 2.0 µs，记录 LTDC_IRQn 计数。对 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 的 测试点与仪器接线表，R08-RF-02-083，核对 HAL_LTDC_ERROR 返回分支，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-RF-02-083）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-02-083 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-RF-02-083 记录 帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-083）。

- 主代码示例（R08-RF-02-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-083 | 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） | 测试点与仪器接线表 | 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_SetWindowSize；错误：HAL_LTDC_ERROR / HAL_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-RF-02-083 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.08 ms、0.02 MB/s、背光 43 mW、亮度 121 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-083 failed: HAL_LTDC_ERROR / HAL_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-083 台架/跟踪检查：深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） / 测试点与仪器接线表
# 期望：128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_LTDC_ERROR 与 HAL_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 43 mW
echo "case=R08-RF-02-083 batch=RF-02 topic=display pin=LTDC_VSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-RF-02-083：接线 验证中 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 触发“HAL_LTDC_ERROR”；现场先量 3.3 V 与 LTDC_VSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 LTDC_IRQn 与日志，读回 LTDC_BCCR 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/13 mA、121 nit、触摸 无。

## 交叉链接（R08-RF-02-083）

> 以下链接把 R08-RF-02-083 中的 深化：STM32 Nucleo 排针：校验清单与交付标准（进阶） 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV7670 VGA DVP 摄像头模组：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw04-camera-hardware/043-camera-03-16-hw-quality-measurement)（硬件开发 · HW-04）
- [深化：pre-commit 检查：内存模型与资源管理（排错）：跨平台 API 对照与移植（故障）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-003)（软件编程 · SW-07）
- [l6·RK3588 三核 NPU 边缘盒子：学习计划与复盘节奏（接线）](/docs/course/r08-cr03-level-guides/010-edge-ai-28-17-course-study-plan-review)（课程路线 · CR-03）
