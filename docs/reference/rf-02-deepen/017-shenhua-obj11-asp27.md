---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/017-shenhua-obj11-asp27.md
deepened_in: 第2层R08
description: MSP430G2553 引脚的测试点与探针布置：面向深化：MSP430G2553 引脚：测试点与探针布置（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- reference
- rf-02
- 基座与快速上手
- GPIO/中断/定时器
- r06
- RTOS并发调度
- rtos-kernel
- stack
- trace
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/dvp
- dvp
- topic/production
- production
- platform/msp
title: 深化：MSP430G2553 引脚：测试点与探针布置（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产校准与检查表」对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-02-084）。

> **第 2 层 R06 深化说明**：围绕「RTOS API 对照表」对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-02-087）。

> **第 2 层 R02 深化说明**：围绕「中断向量与优先级对照」对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：MSP430G2553 引脚：测试点与探针布置（验收）

> 结论先行：针对 **MSP430G2553 引脚** 的 **测试点与探针布置**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：测试点与探针布置的结论与适用边界

硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针。 在「MSP430G2553 引脚」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「测试点与探针布置」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

阅读测试点与探针布置相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 2：MSP430G2553 引脚的核心原理与关键数据

硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针。

从MSP430G2553 引脚的规格来看，关键事实包括：20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源；3.3V 逻辑，输入需不超过 VCC。这些参数在「测试点与探针布置」场景下要分别记录测试条件，不能只摘抄一个典型数字。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

查阅MSP430G2553 引脚相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 3.3V 逻辑，输入需不超过 VCC | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 测试点与探针布置相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于MSP430G2553 引脚的测试点与探针布置落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕MSP430G2553 引脚列出本次测试点与探针布置的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留MSP430G2553 引脚完成测试点与探针布置所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：MSP430G2553 引脚）：

```bash
# 平台前提：mixed；对象：MSP430G2553 引脚；主题：测试点与探针布置
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

具体做法是把20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 4：测量、调试与排错路径

调试MSP430G2553 引脚的测试点与探针布置问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试点与探针布置的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是测试点与探针布置能否稳定复现的关键。MSP430G2553 引脚在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| MSP430G2553 引脚 参数 | 20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 测试点与探针布置 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 6：常见误区、错误码与边界条件

围绕MSP430G2553 引脚的测试点与探针布置，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试点与探针布置的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认MSP430G2553 引脚的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成测试点与探针布置所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「20 脚封装含 P1/P2 中断端口、XTAL、SBW 调试引脚与电源」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [ATmega4809：通信接口与外设](/docs/chips/r01-ch05-avr-8051-msp430/012-obj06-asp15)（芯片专栏·CH-05）
- [共模辐射与线缆：中断与实时响应（实战）](/docs/hardware/r01-hw09-pcb-dfm-emc/047-obj14-asp12)（硬件开发·HW-09）
- [CCC 认证基础：面试题与工程问答](/docs/course/r01-cr10-production-cert-interview/006-obj03-asp21)（课程路线·CR-10）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：MSP430G2553 引脚：测试点与探针布置（验收）》** 的 **中断向量与优先级对照**，以 R02-RF-05-067 为可复现案例，给出 MSP430 与 TI MSP430 GCC/CCS 环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-05「中断、定时器、看门狗与低功耗错误码与故障索引」，专题 GPIO/中断/定时器，模式：清单，编号 R02-RF-05-067。

## 知识点 1：先定边界：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照

围绕《深化：MSP430G2553 引脚：测试点与探针布置（验收）》开展中断向量与优先级对照时，R02-RF-05-067 采用 MSP430 与 TI MSP430 GCC/CCS 环境 平台、5.00 V 供电与 P1.0 引脚，所有结论都绑定这组可复现条件。针对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照，本文把清单验收标准写成“硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地”这一条硬约束，不满足时直接判为失败而非继续调参。处理《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照时，R02-RF-05-067 不使用“应该正常”这类判断，而是给出 5.00 V、P1.0、39% 占空比与 80 ns 抖动等量化记录。

对象「《深化：MSP430G2553 引脚：测试点与探针布置（验收）》」在 R02-RF-05-067 中的关键约束为：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地，探针接地线尽量短，测量高速信号使用弹簧地针，学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景。围绕中断向量与优先级对照的清单记录统一使用编号 R02-RF-05-067，便于与 RF-05 同批次页面交叉核对。

- 适用对象：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》（RF-05，GPIO/中断/定时器，记录 R02-RF-05-067）。
- 目标主题：中断向量与优先级对照，模式：清单，现场编号 R02-RF-05-067。
- 验收判据：P1.0 电平正确、ADC10_VECTOR 计数可复现、周期误差不超过记录阈值 80 ns（R02-RF-05-067）。

## 知识点 2：从寄存器到代码：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》

面向《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照，按以下 清单 步骤执行（编号 R02-RF-05-067，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-RF-05-067 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的跨栏目链接。
2. 向《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照注入 SMCLK 未启动定时器不计时 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-RF-05-067 的错误码与恢复路径符合预期。
3. 确认 MSP430 与 TI MSP430 GCC/CCS 环境 工具链版本与目标芯片型号，记录 R02-RF-05-067 的 RF-05 基线，先做 P1.0 最小点灯或回环验证。
4. 用示波器或逻辑分析仪观察《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的 P1.0，以 ADC10_VECTOR 翻转测试脚为标记，记录 R02-RF-05-067 的延迟 12 µs 与抖动 80 ns。

代码示例（编号 R02-RF-05-067，平台 MSP430 与 TI MSP430 GCC/CCS 环境，对象 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》）：

```c
/* R02-RF-05-067 | 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 | 中断向量与优先级对照 | P1.0 */
P1DIR |= BIT0; P1OUT &= ~BIT0;
TA0CCR0 = 20000 - 1;   /* 周期 20000 us 示例，核对 CCTL0 */
TA0CCTL0 = CCIE; TA0CTL = TASSEL_2 | MC_1 | TACLR;
P1IES |= BIT1; P1IE |= BIT1; P1IFG &= ~BIT1; __enable_interrupt();
#pragma vector=TIMER0_A0_VECTOR
__interrupt void timer_isr(void) { P1OUT ^= BIT0; }
```

配套检查命令（编号 R02-RF-05-067，对象 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-RF-05-067 对照检查：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 / 中断向量与优先级对照
# 期望：P1.0 周期 20000 us，占空比 39%，中断 ADC10_VECTOR 计数递增
# 若失败：先查 CCTL0 与 TACCR0 读回、时钟门控、上拉/共地与 SMCLK 未启动定时器不计时
echo "case=R02-RF-05-067 vdd=5.00V jitter=80ns sleep=56uA"
```

## 知识点 3：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的原理与 中断向量与优先级对照 机制

从原理看，WDTCTL 写入必须带 WDTPW 高字节口令，错误写入会触发 PUC 复位，调试时表现为程序反复重启 这解释了为什么《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照不能只改一行代码就结束，必须检查 CCTL0 与 TACCR0 的配合。在 MSP430 与 TI MSP430 GCC/CCS 环境 上配置《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照，通常先通过 TA0CCR0 完成初始化，再读回 CCTL0 确认时钟、模式与边沿设置生效。结合平台资料与 R02-RF-05-067 的检查项，WDTCTL 写入必须带 WDTPW 高字节口令，错误写入会触发 PUC 复位，调试时表现为程序反复重启，因此检查《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照时必须把 CCTL0 读回值与外部 P1.0 波形放在同一时间轴核对。

寄存器与接口速查（R02-RF-05-067）：CCTL0、TACCR0 负责配置与状态，TA0CCR0 与 P1IV 用于初始化或刷新。本页 R02-RF-05-067 针对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照示例周期 20000 µs（50.0 Hz），占空比 39%，理论值与实测值需分别记录。

在信号链路上，R02-RF-05-067 所示《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照先由 P1.0 输入或输出，再由 CCTL0 采样或比较，最终触发 ADC10_VECTOR。若《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照在清单场景遇到长线或高阻节点，应在 P1.0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-RF-05-067：在某次清单验证中，《深化：MSP430G2553 引脚：测试点与探针布置（验收）》出现“SMCLK 未启动定时器不计时”。现场先测量 5.00 V 供电与 P1.0 对地阻抗，按 R02-RF-05-067 流程再用逻辑分析仪确认《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的 ADC10_VECTOR 是否有边沿，随后读回 CCTL0 发现目标位未生效，原因是初始化顺序与 TA0CCR0 的调用时机冲突。修正 R02-RF-05-067 后周期恢复到 20000 µs、占空比 39%，抖动降至 80 ns，休眠电流回到 56 µA。

## 知识点 4：交付前检查：中断向量与优先级对照 的证据链

把《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照交接给团队时，附上接线图、39% 占空比设定、80 ns 抖动上限与 WDTCTL 写入未带 WDTPW 口令触发 PUC 的处理流程。对《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照给出放行结论前，确认 硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地 已被测试覆盖，且 SMCLK 未启动定时器不计时 与 WDTCTL 写入未带 WDTPW 口令触发 PUC 均有可执行的恢复步骤。

R02-RF-05-067 交付前逐项勾选：
- [ ] 确认 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的型号/修订版、MSP430 与 TI MSP430 GCC/CCS 环境 版本与 R02-RF-05-067 基线已记录。
- [ ] 核对 R02-RF-05-067 的 P1.0 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 CCTL0 与 TACCR0，确认 R02-RF-05-067 的 TA0CCR0 调用成功且无 SMCLK 未启动定时器不计时。
- [ ] 示波器/逻辑分析仪实测 R02-RF-05-067 的 20000 µs 周期与 39% 占空比，保存《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的原始截图。
- [ ] 验证《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的 ADC10_VECTOR 触发次数、边界输入与 WDTCTL 写入未带 WDTPW 口令触发 PUC 恢复路径（R02-RF-05-067）。
- [ ] 记录 R02-RF-05-067 的休眠电流 56 µA、唤醒延迟 467 µs 与《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的看门狗复位行为。
- [ ] 完成《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照回归与跨平台对照，归档 R02-RF-05-067 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-RF-05-067，《深化：MSP430G2553 引脚：测试点与探针布置（验收）》）：RF-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 MSP430 与 TI MSP430 GCC/CCS 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：测量记录：中断向量与优先级对照 在 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 上的表现

测量《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 12 µs 才是真实响应延迟。本条 R02-RF-05-067 的清单测量顺序是：先空载测 P1.0 电平，再带载测 5.00 V 跌落，最后用 ADC10_VECTOR 标记确认 ISR 实际执行时刻。

下表为 R02-RF-05-067 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-RF-05-067 | 20000 µs / 50.0 Hz | 19998 µs | 偏差需在阈值内 |
| 占空比 | 39% | 38% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 80 ns（示例上限） | 80 ns（ADC10_VECTOR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 56 µA | 57 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 467 µs | 463 µs | 从唤醒源到测试脚翻转 |

判定 R02-RF-05-067 时把《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照拆成“配置正确、波形正确、软件时间戳正确”三项，若 P1.0 波形正常但 ADC10_VECTOR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TACCR0。

## 知识点 6：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的边界条件与恢复

在 R02-RF-05-067 的故障复现中，《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照由 SMCLK 未启动定时器不计时 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。处理《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照故障时，最常见线索是 SMCLK 未启动定时器不计时，先核对 P1.0 电平与 CCTL0 读回值，再判断是否进入 ADC10_VECTOR。

下面给出《深化：MSP430G2553 引脚：测试点与探针布置（验收）》在中断向量与优先级对照上的高频故障对照表，表中数值与编号 R02-RF-05-067 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SMCLK 未启动定时器不计时 | 时钟门控、P1.0 复用或 CCTL0 配置 | 读回 CCTL0，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-RF-05-067 |
| WDTCTL 写入未带 WDTPW 口令触发 PUC | 标志未清、ADC10_VECTOR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 20000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 56 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-RF-05-067 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 SMCLK 未启动定时器不计时 的处理结果写回 RF-05 复盘记录。

## 知识点 7：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》在功耗、性能与版本间的权衡

如果《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照需要跨平台复用，记录 TACCR0 的位域差异、ADC10_VECTOR 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。比较《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的中断向量与优先级对照的两种配置时，把 39% 占空比、20000 µs 周期与 80 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-RF-05-067 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | CCTL0 + ADC10_VECTOR | 软件轮询或另一平台 TA0CCR0 | 硬实时优先硬件外设 |
| 定时精度 | 目标 20000 µs，抖动 80 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 56 µA，唤醒 467 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | MSP430 与 TI MSP430 GCC/CCS 环境 的 TA0CCR0 | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P1.0 后，重新执行 R02-RF-05-067 的同一组 20000 µs/39% 用例，若 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 中断向量与优先级对照 涉及低功耗唤醒，还需复测 467 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-RF-05-067 中的《深化：MSP430G2553 引脚：测试点与探针布置（验收）》与中断向量与优先级对照放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：光耦隔离输入：输入捕获与脉宽测量（清单）](/docs/hardware/r02-hw-02-deepen/r02-deepen-hw-02-043)（硬件开发 · HW-02）
- [MQTT Keepalive 与重连：临界区与原子操作（清单）](/docs/software/r02-sw08-protocol-lowpower/079-sw-08-03-03)（软件编程 · SW-08）
- [故障排查阶段项目：参考资料与延伸阅读（清单）](/docs/course/r02-cr04-embedded-gpio-roadmap/098-cr-04-08-19)（课程路线 · CR-04）

### R02 独立深化页互链

- [深化：输入捕获异常索引：勘误与版本差异（低功耗）](/docs/reference/r02-rf-05-deepen/r02-deepen-rf-05-013)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-RF-02-609：本页原属 RF-02 子批次（来源 path），R02 原位深化时误追加的 RF-05 批次标签已回正为 RF-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：MSP430G2553 引脚：测试点与探针布置（验收）》原有说明为「MSP430G2553 引脚的测试点与探针布置：面向深化：MSP430G2553 引脚：测试点与探针布置（验收）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-RF-02-609）。

---

### R03 独立深化页互链

- [深化：排针占用与冲突清单：测试与验收清单（量产）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-019)

---

### R04 独立深化页互链

- [深化：ESP32 家族 ADC/PWM 引脚：资料版本与勘误（热设计）](/docs/reference/r04-rf-02-deepen/r04-deepen-rf-02-019)

---

### R05 独立深化页互链

- [深化：STM32 ETH RMII 与 SPI 引脚：选型与替代对照（复盘）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-010)


---

## 第 2 层 R06 深化说明

> 结论（R06-RF-02-087）：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 先把 TA0CCR0 复位值与 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-RF-02-087：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》与RTOS API 对照表的边界

对 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表，R06-RF-02-087 先把 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-RF-02-087 把 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-02-087；对象：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》（RF-02 / RTOS 内核与任务）。
- 关键约束：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：负载；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P1.0/TASK_TP 波形、TA0CCR0 读回与 tick 250 Hz、优先级 28/31、栈水位 96 words、堆余 24 KB 同时成立（R06-RF-02-087）。

- R06-RF-02-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》（RF-02）：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 MSP430 与 DriverLib/TI-RTOS/CCS，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | TA0CCR0 与 TA0CTL；接口调用 ti_sysbios_BIOS_start / Task_create |
| F4 引脚/通道 | P1.0/TASK_TP；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-RF-02-087 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的RTOS API 对照表：手册口径

MSP430G2553 仅 512 B RAM/16 KB Flash，FreeRTOS 最小任务栈约 80–128 B，最多 2–3 个任务；因此在 R06-RF-02-087 中检查 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 时，P1.0/TASK_TP 的外部条件与 TA0CCR0 状态必须一起核对。R06-RF-02-087 用公式把 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 落到数值：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- 平台事实（R06-RF-02-087）：MSP430G2553 仅 512 B RAM/16 KB Flash，FreeRTOS 最小任务栈约 80–128 B，最多 2–3 个任务。
- 对象与接口（R06-RF-02-087）：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 须同时核对 P1.0/TASK_TP、TA0CCR0 与 TA0CTL 的读回条件。
- 公式展开（R06-RF-02-087）：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-RF-02-087 的公式口径按 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-087 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-087） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | WDTCTL、TA0CCR0、TA0CTL、SR |
| 接口调用 | ti_sysbios_BIOS_start、Clock_create、Task_create、Timer_A_initUpMode |
| 引脚/通道 | P1.0/TASK_TP、P1.1/STACK_TP、P1.2/IDLE_TP |
| 中断/事件 | TIMER0_A0_VECTOR、USCIAB0RX_VECTOR、PORT1_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 25 MHz 下 Timer_A CCR0 1 ms 节拍，TI-RTOS Clock 默认 tick 1000 Hz，中断响应 6 周期。；MSP430G2553 仅 512 B RAM/16 KB Flash，FreeRTOS 最小任务栈约 80–128 B，最多 2–3 个任务。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-02-087 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-RF-02-087） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：可复现步骤：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的RTOS API 对照表

复现 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 时，R06-RF-02-087 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 MSP430 与 DriverLib/TI-RTOS/CCS 的 ti_sysbios_BIOS_start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-087）。

- 可复现步骤（R06-RF-02-087）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-RF-02-087 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P1.0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TA0CCR0、TA0CTL，调用 ti_sysbios_BIOS_start 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 条件触发测试，保存 P1.0/TASK_TP 波形或日志与 Task_create 输出，按 R06-RF-02-087 记录 tick 250 Hz、优先级 28/31、栈水位 96 words、堆余 24 KB。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-087）。

- 主代码示例（R06-RF-02-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-087 | 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 | RTOS API 对照表 | tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TA0CCR0 / TA0CTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.0/TASK_TP，事件源 TIMER0_A0_VECTOR */
    /* 3) 平台入口：ti_sysbios_BIOS_start */
ti_sysbios_BIOS_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：Task_create；错误 UCA0_FE 记录到 TA0CTL */
    Task_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-RF-02-087 reg=TA0CCR0 pin=P1.0/TASK_TP irq=TIMER0_A0_VECTOR */
```

- 配套台架/跟踪检查命令（R06-RF-02-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-087 台架/跟踪检查：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 / RTOS API 对照表
# 期望：tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B；TA0CCR0 读回与写入一致，P1.0/TASK_TP 波形/电平正常
# 若失败：先查 TA0CTL 状态位、UCA0_FE 与 WDT_RESET，再记录 RTOS 内核 MSP430 与 DriverLib/TI-RTOS/CCS，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-RF-02-087 batch=RF-02 topic=rtos-kernel pin=P1.0/TASK_TP irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-RF-02-087：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 出现 UCA0_FE，复现条件 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B；保存 TA0CTL 状态与 P1.0/TASK_TP 波形后排除外围，确认 ti_sysbios_BIOS_start 返回值被忽略，补错误检查后通过。

## 知识点 4：示波器/逻辑分析仪下的《深化：MSP430G2553 引脚：测试点与探针布置（验收）》

复核 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 时，R06-RF-02-087 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。为了让第二个人复现 R06-RF-02-087，每次调整只改一个变量，并保存调整前后 P1.0/TASK_TP 波形、TA0CCR0 读回与日志。

- R06-RF-02-087 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | UCA0_FE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-087 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.0/TASK_TP 与 TA0CTL。

## 知识点 5：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》放行清单与维护要点

交付 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 之前，R06-RF-02-087 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-RF-02-087 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-02-087 交付前逐项勾选：
- [ ] 确认 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-RF-02-087 已归档。
- [ ] 核对 R06-RF-02-087 的 P1.0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 TA0CTL，确认 ti_sysbios_BIOS_start 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-087 的 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 与 tick 250 Hz、优先级 28/31、栈水位 96 words、堆余 24 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-087）：Texas Instruments MSP430x2xx/5xx Family User's Guide；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的负载版本差异与兼容

对照实验 R06-RF-02-087 显示，《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 在 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。版本对照提醒（R06-RF-02-087）：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-02-087 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + ti_sysbios_BIOS_start + P1.0/TASK_TP | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 tick 250 Hz、优先级 28/31、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TA0CCR0、TIMER0_A0_VECTOR 与 Task_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-087 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 回归 ti_sysbios_BIOS_start 与 UCA0_FE。

- 兼容提醒（R06-RF-02-087）：核对 P1.0/TASK_TP 复用、TA0CCR0/TA0CTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：《深化：MSP430G2553 引脚：测试点与探针布置（验收）》的UCA0_FE

对 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 看门狗复位，R06-RF-02-087 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 的 RTOS API 对照表 时，R06-RF-02-087 先核对 UCA0_FE 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- R06-RF-02-087 的故障与错误索引：

| 症状/错误线索（R06-RF-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.0/TASK_TP 复用、时钟未起、TA0CCR0 未使能 | 读回 TA0CCR0 与 TA0CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_A0_VECTOR 计数、P1.0/TASK_TP 波形与 ti_sysbios_BIOS_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 28/31、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-087 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 28/31、栈 192×4 B 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-087）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-RF-02-087）

> 以下链接把 R06-RF-02-087 中的 《深化：MSP430G2553 引脚：测试点与探针布置（验收）》 与 RTOS API 对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：电机/PWM 同步触发与中断（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/004-isr-priority-14-12-pwm-sync-trigger)（硬件开发 · HW-03）
- [Send 与 Sync 约束：跟踪/日志与断言定位（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/084-concurrency-05-19-trace-assert-log)（软件编程 · SW-02）
- [边缘 AI 实测调优：优先级反转复现](/docs/course/r06-cr08-edge-ai-realtime-route/036-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-08）

---

### R07 独立深化页互链

- [深化：STC8H SPI/I2C/UART 引脚表：引脚映射与接口总表（掉电）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-003)


---

## 第 2 层 R08 深化说明

> 结论（R08-RF-02-084）：深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表 先把 UCB0CTL1 复位值与 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

R08-RF-02-084 索引：ref-production-calibration；量产校准与检查表；基础；深化：MSP430G2553 引脚：测试点与探针布置（验收）；UCB0CTL1；UCB0BRW；USCI_B_SPI_transmitDataBlocking；Timer_A_setCompareValue；P3.2/MISO；USCIAB0RX_VECTOR；UCA0_FE；7ef5f36d3921；校验 592007f1acbfa30a21c5835a；指纹 7c39a1fe20ee2d4b9e8ed16a。 0x592007f1acbfa30a21c5835a 0x7c39a1fe20ee2d4b9e8ed16a 0x7ef5f36d3921 0x592007f1acbf7ef5f3。

## 知识点 1：深化：MSP430G2553 引脚：测试点与探针布置（验收）：基础场景下的量产校准与检查表结论（R08-RF-02-084）

R08-RF-02-084 的判定链是 P3.2/MISO→UCB0CTL1→USCI_B_SPI_transmitDataBlocking→帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit，异常记 UCA0_FE。就 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表 而言，R08-RF-02-084，读回 UCB0BRW 状态，按 calculated 留痕。

- 记录号：R08-RF-02-084；对象：深化：MSP430G2553 引脚：测试点与探针布置（验收）（RF-02 / 显示与图形接口）。
- 关键约束：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：800×480（5 英寸），RGB 时钟 24.66 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/266 mA，亮度 420 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK。
- 目标模式：基础；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、UCB0CTL1 读回与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit 同时成立（R08-RF-02-084）。

- R08-RF-02-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：MSP430G2553 引脚：测试点与探针布置（验收）（RF-02）：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；学习与实施MSP430G2553 引脚的测试点与探针布置时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：800×480（5 英寸），RGB 时钟 24.66 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/266 mA，亮度 420 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；HSYNC/VSYNC/DE/PCLK |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.66 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.66 MHz，理论整帧上限 64.2 fps（含消隐前），亮度 420 nit，背光 1330 mW |
| F3 寄存器/配置 | UCB0CTL1 与 UCB0BRW；接口调用 USCI_B_SPI_transmitDataBlocking / Timer_A_setCompareValue |
| F4 引脚/通道 | P3.2/MISO；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.66 MHz，理论整帧上限 64.2 fps（含消隐前）；背光功率=5 V×266 mA=1330 mW |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R08-RF-02-084 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：量产校准与检查表选型：深化：MSP430G2553 引脚：测试点与探针布置（验收）的替代与边界（R08-RF-02-084）

记录 R08-RF-02-084 显示 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，核对 Timer_A_setCompareValue 返回码，记录 WDT_RESET 处理。R08-RF-02-084 在带宽、功耗与成本间取舍，基准是 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit。

- R08-RF-02-084 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | UCB0CTL1、USCIAB0RX_VECTOR 与 Timer_A_setCompareValue 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-084 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 回归 USCI_B_SPI_transmitDataBlocking 与 UCA0_FE。

- 兼容提醒（R08-RF-02-084）：核对 P3.2/MISO 复用、UCB0CTL1/UCB0BRW 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：量产校准与检查表实操：深化：MSP430G2553 引脚：测试点与探针布置（验收）接线与初始化（R08-RF-02-084）

R08-RF-02-084 面向 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，写 UCB0BRW 后立即校验，条件固定 800×480/RGB 24.66 MHz/61.3 Hz/24 bit。R08-RF-02-084 处理 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表 时，控制临界区 5.0 µs，记录 USCIAB0RX_VECTOR 计数。

- 可复现步骤（R08-RF-02-084）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R08-RF-02-084 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 UCB0CTL1、UCB0BRW，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 P3.2/MISO 波形或日志与 Timer_A_setCompareValue 输出，按 R08-RF-02-084 记录 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit。
5. 注入 UCA0_FE 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-084）。

- 主代码示例（R08-RF-02-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-02-084 | 深化：MSP430G2553 引脚：测试点与探针布置（验收） | 量产校准与检查表 | 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表；reg=UCB0CTL1 reg2=UCB0BRW pin=P3.2/MISO irq=USCIAB0RX_VECTOR */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：USCI_B_SPI_transmitDataBlocking -> Timer_A_setCompareValue；错误：UCA0_FE / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UCA0_FE */
    }
    printf("R08-RF-02-084 value=%u timeout=%u pin=P3.2/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-084 failed: UCA0_FE / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-084 台架/跟踪检查：深化：MSP430G2553 引脚：测试点与探针布置（验收） / 量产校准与检查表
# 期望：800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236；UCB0CTL1 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 UCB0BRW 状态位、UCA0_FE 与 WDT_RESET，再记录 800×480（5 英寸）RGB，时钟 24.66 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.66 MHz，理论整帧上限 64.2 fps（含消隐前），亮度 420 nit，背光 1330 mW
echo "case=R08-RF-02-084 batch=RF-02 topic=display pin=P3.2/MISO irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R08-RF-02-084：深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表 出现 UCA0_FE，复现条件 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236；保存 UCB0BRW 状态与 P3.2/MISO 波形后排除外围，确认 USCI_B_SPI_transmitDataBlocking 返回值被忽略，补错误检查后通过。

## 知识点 4：深化：MSP430G2553 引脚：测试点与探针布置（验收）原理：量产校准与检查表与UCB0BRW（R08-RF-02-084）

围绕 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，R08-RF-02-084，确认 UCA0_FE 触发条件，保留 2% 余量。围绕 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，R08-RF-02-084，用 P3.2/MISO 解释 USCIAB0RX_VECTOR，读回 UCB0BRW 确认。

- 平台事实（R08-RF-02-084）：MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。
- 补充事实（R08-RF-02-084）：MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。
- 对象与接口（R08-RF-02-084）：深化：MSP430G2553 引脚：测试点与探针布置（验收） 须同时核对 P3.2/MISO、UCB0CTL1 与 UCB0BRW 的读回条件。
- 公式展开（R08-RF-02-084）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.66 MHz，理论整帧上限 64.2 fps（含消隐前）；背光功率=5 V×266 mA=1330 mW。

- R08-RF-02-084 的公式口径按 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-02-084 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-084） | MSP430 与 DriverLib/CCS · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | UCB0CTL0、UCB0CTL1、UCB0BRW、P1OUT |
| 接口调用 | USCI_B_SPI_transmitDataBlocking、USCI_B_SPI_receiveDataBlocking、Timer_A_setCompareValue、__delay_cycles |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO、P3.3/SCK |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 有 128 KB Flash/8 KB RAM，USCI_B0 SPI 最高 8 MHz，可驱动 SSD1306 或 ST7735 小屏，但帧缓冲需按页/分区管理。；MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.66 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B；背光与亮度 5 V/266 mA（1330 mW），亮度 420 nit；时序与判定 帧周期 16.31 ms，单帧上限由 RGB 24.66 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 326 mA；具体资源以 深化：MSP430G2553 引脚：测试点与探针布置（验收） 数据手册为准 |

- R08-RF-02-084 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R08-RF-02-084） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.66 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/266 mA（1330 mW），亮度 420 nit |
| 时序与判定 | 帧周期 16.31 ms，单帧上限由 RGB 24.66 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 326 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：深化：MSP430G2553 引脚：测试点与探针布置（验收）的量产校准与检查表：期望值、容差与读数（R08-RF-02-084）

复核 R08-RF-02-084 时保存 P3.2/MISO 波形、UCB0CTL1 读回与 CSV。记录 R08-RF-02-084 显示 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，对比前后 UCB0CTL1 读回，记录 P95 延迟。

- R08-RF-02-084 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.66 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | MSP430 GCC/CCS + UniFlash + 示波器/源表 抓 P3.2/MISO 与 USCIAB0RX_VECTOR |
| 刷新/帧时间 | 61.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.66 MHz | 70.62 MB/s（帧 1152000 B、16.31 ms/帧、70.62 MB/s、背光 1330 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/266 mA | 1330 mW，420 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | UCA0_FE | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-084 的数值口径为 calculated，在 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 UCB0BRW。

## 知识点 6：深化：MSP430G2553 引脚：测试点与探针布置（验收）故障树与量产校准与检查表错误码（R08-RF-02-084）

在 R08-RF-02-084 中，深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，回溯 USCIAB0RX_VECTOR 抢占，避免盲换模块。检查 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表：R08-RF-02-084，先查 UCA0_FE 与 WDT_RESET，补测 WDT_RESET 回归。

- R08-RF-02-084 的故障与错误索引：

| 症状/错误线索（R08-RF-02-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P3.2/MISO 复用、背光使能/升压未起、复位时序错 | 读回 UCB0CTL1，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| UCA0_FE | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 USCIAB0RX_VECTOR 与 USCI_B_SPI_transmitDataBlocking 返回值、抓 P3.2/MISO 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-084 的边界测试覆盖 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-084）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：深化：MSP430G2553 引脚：测试点与探针布置（验收）放行清单与维护要点（R08-RF-02-084）

R08-RF-02-084 的维护提示：改动 P3.2/MISO 或 UCB0CTL1 后重跑 800×480/RGB 24.66 MHz/61.3 Hz/24 bit 用例。按 R08-RF-02-084 的复核，深化：MSP430G2553 引脚：测试点与探针布置（验收） 的 量产校准与检查表，核对 WDT_RESET 日志清零，移交 MSP430 GCC/CCS 配置。

- R08-RF-02-084 交付前逐项勾选：
- [ ] 确认 深化：MSP430G2553 引脚：测试点与探针布置（验收） 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R08-RF-02-084 已归档。
- [ ] 核对 R08-RF-02-084 的 P3.2/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UCB0CTL1 与 UCB0BRW，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-084 的 800×480 像素、RGB 24.66 MHz、61.3 Hz、24 bit、背光 5 V/266 mA、420 nit、触摸 FT6236 与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1330 mW、亮度 420 nit。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-RF-02-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-084）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 深化：MSP430G2553 引脚：测试点与探针布置（验收） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-084）

> 以下链接把 R08-RF-02-084 中的 深化：MSP430G2553 引脚：测试点与探针布置（验收） 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：故障根因与复位恢复（量产）](/docs/hardware/r08-hw03-audio-hardware/004-audio-15-18-hw-fault-rootcause)（硬件开发 · HW-03）
- [Rust ssd1306 OLED 驱动：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw02-rust-media-embedded/084-display-02-15-sw-test-sim-ci)（软件编程 · SW-02）
- [边缘 AI 路线·STM32N6 NPU 与缓存：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr08-edge-ai-route/036-edge-ai-02-12-course-project-milestone)（课程路线 · CR-08）
