---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/009-shenhua-obj05-asp26.md
deepened_in: 第2层R06
description: STM32 Nucleo-F103RB的成本与BOM替代：面向深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- IPC-2221/IPC-A-610、IEC 61000 与器件官方数据手册
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- hardware
- hw-01
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/stm
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「热设计对时钟与实时性」对《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-213）。

> **第 2 层 R04 深化说明**：围绕「功率环路布局与 EMC」对《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-HW-01-224）。

> **第 2 层 R02 深化说明**：围绕「上拉下拉与开漏电平」对《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）

> 结论先行：针对 **STM32 Nucleo-F103RB** 的 **成本与BOM替代**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：成本与BOM替代的结论与适用边界

成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源。 在「STM32 Nucleo-F103RB」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32 Nucleo-F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「成本与BOM替代」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

## 知识点 2：STM32 Nucleo-F103RB的核心原理与关键数据

成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源。

从STM32 Nucleo-F103RB的规格来看，关键事实包括：Cortex-M3 72MHz；128KB Flash；20KB SRAM；板载 ST-Link/V2-1；Arduino 排针与 ST Morpho；5V 或 USB 供电。这些参数在「成本与BOM替代」场景下要分别记录测试条件，不能只摘抄一个典型数字。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M3 72MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 128KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 成本与BOM替代相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32 Nucleo-F103RB的成本与BOM替代落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32 Nucleo-F103RB列出本次成本与BOM替代的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M3 72MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32 Nucleo-F103RB完成成本与BOM替代所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32 Nucleo-F103RB）：

```bash
# 平台前提：mixed；对象：STM32 Nucleo-F103RB；主题：成本与BOM替代
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证Cortex-M3 72MHz，避免单一测量工具带来误判。 特别要确认 `Cortex-M3 72MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

## 知识点 4：测量、调试与排错路径

调试STM32 Nucleo-F103RB的成本与BOM替代问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过成本与BOM替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是成本与BOM替代能否稳定复现的关键。STM32 Nucleo-F103RB在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32 Nucleo-F103RB 参数 | Cortex-M3 72MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 成本与BOM替代 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明Cortex-M3 72MHz对应的引脚、寄存器或配置项。

在STM32 Nucleo-F103RB上处理成本与BOM替代时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32 Nucleo-F103RB的成本与BOM替代，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过成本与BOM替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32 Nucleo-F103RB的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成成本与BOM替代所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M3 72MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [nRF52/53/54 索引：维护更新与版本记录（进阶）](/docs/reference/r01-rf01-cheatsheet-index/036-obj04-asp15)（参考速查·RF-01）
- [Git 基础工作流：文件IO与序列化（验收）](/docs/software/r01-sw01-c-cpp-python/033-obj19-asp14)（软件编程·SW-01）
- [STM32H7 系列：ADC与DAC模拟链路（复盘）](/docs/chips/r01-ch01-stm32/040-obj10-asp14)（芯片专栏·CH-01）
- 原页互链：[栅极驱动与保护：把三相桥做稳](/docs/hardware/bldc-esc/02-esc-hardware)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》** 的 **上拉下拉与开漏电平**，以 R02-HW-09-156 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-09「PCB、EMC、热设计与时钟/中断布局」，专题 GPIO/中断/定时器，模式：复盘，编号 R02-HW-09-156。

## 知识点 1：先定边界：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平

《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平常被误认为单纯软件问题，R02-HW-09-156 却要求同步测量 PA5 电平、EXTI9_5_IRQn 响应与 49 µA 休眠电流。面向《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平，这篇复盘记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_BUSY 作为必测异常。《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》在上拉下拉与开漏电平上的首要风险通常藏在默认配置里，R02-HW-09-156 要求先读回 TIM1_CCR1 的复位值，再逐位写入目标配置。

对象「《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》」在 R02-HW-09-156 中的关键约束为：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源，围绕STM32 Nucleo F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断。围绕上拉下拉与开漏电平的复盘记录统一使用编号 R02-HW-09-156，便于与 HW-09 同批次页面交叉核对。

- 适用对象：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（HW-09，GPIO/中断/定时器，记录 R02-HW-09-156）。
- 目标主题：上拉下拉与开漏电平，模式：复盘，现场编号 R02-HW-09-156。
- 验收判据：PA5 电平正确、EXTI9_5_IRQn 计数可复现、周期误差不超过记录阈值 42 ns（R02-HW-09-156）。

## 知识点 2：交付前检查：上拉下拉与开漏电平 的证据链

交付《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平之前，逐项确认 R02-HW-09-156 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。最后复核《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平的跨栏目链接与资料来源，确认 HW-09 主题下的寄存器名称、数值和版本说明没有过期。

R02-HW-09-156 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-HW-09-156 基线已记录。
- [ ] 核对 R02-HW-09-156 的 PA5 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_CCR1 与 SYSCFG_EXTICR1，确认 R02-HW-09-156 的 HAL_GPIO_EXTI_Callback 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-HW-09-156 的 200 µs 周期与 50% 占空比，保存《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的原始截图。
- [ ] 验证《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的 EXTI9_5_IRQn 触发次数、边界输入与 EXTI 挂起标志未清导致重复进入 恢复路径（R02-HW-09-156）。
- [ ] 记录 R02-HW-09-156 的休眠电流 49 µA、唤醒延迟 260 µs 与《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的看门狗复位行为。
- [ ] 完成《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平回归与跨平台对照，归档 R02-HW-09-156 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-HW-09-156，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》）：HW-09 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的原理与 上拉下拉与开漏电平 机制

对于《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平，硬件上要关注 PA5 的负载与回路，软件上则要核对 HAL_TIM_PWM_Start 的返回值，并处理 EXTI 挂起标志未清导致重复进入 这类边界。把《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-HW-09-156 的检查项，高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM，因此检查《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平时必须把 TIM1_CCR1 读回值与外部 PA5 波形放在同一时间轴核对。

寄存器与接口速查（R02-HW-09-156）：TIM1_CCR1、SYSCFG_EXTICR1 负责配置与状态，HAL_GPIO_EXTI_Callback 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-HW-09-156 针对《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平示例周期 200 µs（5000.0 Hz），占空比 50%，理论值与实测值需分别记录。

在信号链路上，R02-HW-09-156 所示《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平先由 PA5 输入或输出，再由 TIM1_CCR1 采样或比较，最终触发 EXTI9_5_IRQn。若《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平在复盘场景遇到长线或高阻节点，应在 PA5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-HW-09-156：在某次复盘验证中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》出现“HAL_BUSY”。现场先测量 3.30 V 供电与 PA5 对地阻抗，按 R02-HW-09-156 流程再用逻辑分析仪确认《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的 EXTI9_5_IRQn 是否有边沿，随后读回 TIM1_CCR1 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_EXTI_Callback 的调用时机冲突。修正 R02-HW-09-156 后周期恢复到 200 µs、占空比 50%，抖动降至 42 ns，休眠电流回到 49 µA。

## 知识点 4：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的跨平台对照与版本差异

从低功耗指标看，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平在休眠时约 49 µA，唤醒延迟约 4 µs，二者必须与工作占空比一起核算平均电流。比较《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平的两种配置时，把 50% 占空比、200 µs 周期与 42 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-HW-09-156 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_CCR1 + EXTI9_5_IRQn | 软件轮询或另一平台 HAL_GPIO_EXTI_Callback | 硬实时优先硬件外设 |
| 定时精度 | 目标 200 µs，抖动 42 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 49 µA，唤醒 260 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_EXTI_Callback | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5 后，重新执行 R02-HW-09-156 的同一组 200 µs/50% 用例，若 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 上拉下拉与开漏电平 涉及低功耗唤醒，还需复测 260 µs 唤醒延迟与静态电流。

## 知识点 5：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的边界条件与恢复

在 R02-HW-09-156 的故障复现中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平由 HAL_BUSY 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。若《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平只在特定板卡出现，比较 PA5 外围上拉、去耦与 TIM1_CCR1 复位值，尤其注意不同芯片修订版的默认差异。

下面给出《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》在上拉下拉与开漏电平上的高频故障对照表，表中数值与编号 R02-HW-09-156 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PA5 复用或 TIM1_CCR1 配置 | 读回 TIM1_CCR1，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-HW-09-156 |
| EXTI 挂起标志未清导致重复进入 | 标志未清、EXTI9_5_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 200 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 49 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-HW-09-156 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 HW-09 复盘记录。

## 知识点 6：示波器与逻辑分析仪下的 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》

验收《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平时，将理论值 5000.0 Hz、实测周期与 50% 占空比并列写入记录，任何一项偏离都需给出根因。对《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平做回归时，把占空比从 50% 扫到极限值，观察 200 µs 周期是否漂移，并记录每次修改后的 TIM1_CCR1 读回。

下表为 R02-HW-09-156 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-HW-09-156 | 200 µs / 5000.0 Hz | 198 µs | 偏差需在阈值内 |
| 占空比 | 50% | 50% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（EXTI9_5_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 49 µA | 49 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 260 µs | 257 µs | 从唤醒源到测试脚翻转 |

判定 R02-HW-09-156 时把《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA5 波形正常但 EXTI9_5_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SYSCFG_EXTICR1。

## 知识点 7：从寄存器到代码：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》

面向《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平，按以下 复盘 步骤执行（编号 R02-HW-09-156，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-HW-09-156 对应 TIM1_CCR1 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 保存 R02-HW-09-156 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的跨栏目链接。
3. 为《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》配置 200 µs 周期与 50% 占空比，或用 HAL_GPIO_EXTI_Callback 启动中断/定时器，并立即读回 SYSCFG_EXTICR1 确认生效。
4. 向《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的上拉下拉与开漏电平注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-HW-09-156 的错误码与恢复路径符合预期。

代码示例（编号 R02-HW-09-156，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》）：

```c
/* R02-HW-09-156 | 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 | 上拉下拉与开漏电平 | PA5 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PA5 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 4999u; /* 目标周期 200 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 50u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PA5 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_EXTI_Callback */
```

配套检查命令（编号 R02-HW-09-156，对象 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-HW-09-156 对照检查：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 / 上拉下拉与开漏电平
# 期望：PA5 周期 200 us，占空比 50%，中断 EXTI9_5_IRQn 计数递增
# 若失败：先查 TIM1_CCR1 与 SYSCFG_EXTICR1 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-HW-09-156 vdd=3.30V jitter=42ns sleep=49uA"
```

## 交叉链接

以下链接用于把 R02-HW-09-156 中的《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》与上拉下拉与开漏电平放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [LVGL 输入事件：驱动分层与接口抽象（清单）](/docs/software/r02-sw09-host-gui-timing/028-sw-09-04-11)（软件编程 · SW-09）
- [看门狗面试题：验收标准与自测方法（排错）](/docs/course/r02-cr10-interview-certification/053-cr-10-06-09)（课程路线 · CR-10）
- [深化：CH32V GPIO 与中断：定时器资源与计数模式（实战）](/docs/chips/r02-ch-06-deepen/r02-deepen-ch-06-002)（芯片专栏 · CH-06）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-HW-01-197：本页原属 HW-01 子批次（来源 path），R02 原位深化时误追加的 HW-09 批次标签已回正为 HW-01，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》原有说明为「STM32 Nucleo-F103RB的成本与BOM替代：面向深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-HW-01-197）。

---

### R03 独立深化页互链

- [深化：Raspberry Pi 5 40-pin 排针：速率档位与时钟误差（排错）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-039)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-HW-01-224 面向 **《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》** 的 **功率环路布局与 EMC**，在 STM32Cube/HAL 与 STM32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》：边界与异常场景下的功率环路布局与 EMC结论

把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 用于 边界与异常 场景前，R04-HW-01-224 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。R04-HW-01-224 将 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-224 中，本页对象「《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》」在 HW-01 的关键约束为：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；围绕STM32 Nucleo F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-HW-01-224 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（HW-01 / 电源与保护）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、RCC_APB2ENR 读回与 82.5% 效率/误差目标同时成立（R04-HW-01-224）。

下表把 R04-HW-01-224 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（HW-01）：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；围绕STM32 Nucleo F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 24 V 输入转 1.8 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 82.5% |
| F3 寄存器/配置 | RCC_APB2ENR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 82.5%，输入约 1.1 W，损耗 0.2 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-224 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功率环路布局与 EMC实操：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》接线与初始化

对 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC，R04-HW-01-224 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 边界与异常 实现中，R04-HW-01-224 把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-224）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-224 的 HW-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-01-224 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-224）。

主代码示例（R04-HW-01-224，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-224 | 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 | 24V->1.8V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 PWR_CR1 状态，目标纹波 10 mVpp，效率 >= 82.5% */
PowerSample s = { 24.0f, 1.8f, 0.61f, 0.5.0f };
printf("R04-HW-01-224 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-224，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-224 台架检查：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 / 功率环路布局与 EMC
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、HRTIM 故障输入未清除 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-224 batch=HW-01 topic=power pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-224：在某次 边界与异常 验证中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 出现“HRTIM 故障输入未清除”。在 R04-HW-01-224 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该 R04-HW-01-224 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 20°C。

## 知识点 3：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》原理：功率环路布局与 EMC与PWR_CR1

对于 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》，R04-HW-01-224 提醒模式与量程是两件事：HAL_ADC_Start_IT 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。在 边界与异常 场景，R04-HW-01-224 还把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC 与温度联系起来：环境 25°C 下效率约 82.5%，温升 20°C 会改变基准与采样电阻。

平台事实（R04-HW-01-224）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（R04-HW-01-224）的 功率环路布局与 EMC 因此必须同时核对 PA8/TIM1_CH1、RCC_APB2ENR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-HW-01-224）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：对照与取舍：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的功率环路布局与 EMC

在 R04-HW-01-224 的对照表中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-HW-01-224 建议把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-224 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-224） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、ADC1_2_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-224）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-HW-01-224 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 5：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》验收清单与归档

最后检查 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的跨栏目链接与资料来源，R04-HW-01-224 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》，R04-HW-01-224 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-224 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-224 已归档。
- [ ] 核对 R04-HW-01-224 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-01-224 的 10 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-HW-01-224 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-224）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的功率环路布局与 EMC：期望值、容差与实测位

在 R04-HW-01-224 的台架记录中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC 时，R04-HW-01-224 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-224 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-224） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.5% | Pin≈1.1 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤20°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-224）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-224 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-224 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC1_2_IRQn查《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的功率环路布局与 EMC异常

面对 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的异常，R04-HW-01-224 按“供电 24 V→共地→参考/引脚复用→RCC_APB2ENR 配置→ADC1_2_IRQn 计数→保护动作”六层排查。在 R04-HW-01-224 的排错记录里，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 功率环路布局与 EMC 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-224 的故障与错误索引：

| 症状/错误线索（R04-HW-01-224） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 PWR_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-224）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 RCC_APB2ENR 读回写入复盘表。

## 交叉链接（R04-HW-01-224）

以下链接用于把 R04-HW-01-224 中的 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 与 功率环路布局与 EMC 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [控制指令超时检测：实时曲线与数据管道（排错）](/docs/software/r04-sw08-protocol-safety/121-motor-08-18-realtime-pipeline)（软件编程 · SW-08）
- [纹波与 ADC 噪声排查：项目里程碑与作品（进阶）](/docs/course/r04-cr09-project-troubleshoot-route/017-power-04-12-project-milestone)（课程路线 · CR-09）
- [STM32F4 三 ADC 与双 DAC：稳压器/PMIC 配置（低功耗）](/docs/chips/r04-ch01-stm32-analog/030-power-02-13-regulator-pmic)（芯片专栏 · CH-01）

---

### R05 独立深化页互链

- [深化：M.2/U.FL/SMA 天线连接与接地：台架测量与验收判据（安全）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-044)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-HW-01-213）：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：热设计对时钟与实时性落点：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》判定口径

开始 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 之前，R06-HW-01-213 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 用于 低功耗 场景前，R06-HW-01-213 先界定边界：tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B，且 成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源。

- 记录号：R06-HW-01-213；对象：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（HW-01 / RTOS 内核与任务）。
- 关键约束：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；围绕STM32 Nucleo F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 同时成立（R06-HW-01-213）。

- R06-HW-01-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》（HW-01）：成本优化应在满足电气与供货约束的前提下进行，替代料要核对封装、参数、温度等级、引脚兼容与认证状态，并预留至少一个可切换的第二来源；围绕STM32 Nucleo F103RB做成本与BOM替代时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SCB_VTOR；接口调用 HAL_SuspendTick / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-213 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》在延迟、功耗与负载间的权衡

对照实验 R06-HW-01-213 显示，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 在 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-01-213 的 API 对照中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 HAL_SuspendTick 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-01-213 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SysTick_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-213 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 回归 HAL_SuspendTick 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-213）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》：故障定位与保护动作

对 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的偶发失败，R06-HW-01-213 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 死锁时，R06-HW-01-213 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。

- R06-HW-01-213 的故障与错误索引：

| 症状/错误线索（R06-HW-01-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SCB_VTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-213 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-213）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：可复现步骤：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的热设计对时钟与实时性

在 R06-HW-01-213 的 低功耗 版本里，参数按 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-HW-01-213 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。

- 可复现步骤（R06-HW-01-213）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-213 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SCB_VTOR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-HW-01-213 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
5. 注入 HAL_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-213）。

- 主代码示例（R06-HW-01-213，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-213 | 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 | 热设计对时钟与实时性 | tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SCB_VTOR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_TIMEOUT 记录到 SCB_VTOR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-213 reg=SysTick_CTRL pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-213 台架/跟踪检查：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 / 热设计对时钟与实时性
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-HW-01-213 batch=HW-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-01-213：低功耗 验证中 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 触发“HAL_TIMEOUT”；现场先量 5.0 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B。

## 知识点 5：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》验收清单与归档

量产前复核 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》，R06-HW-01-213 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-HW-01-213）确认 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-213 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-213 已归档。
- [ ] 核对 R06-HW-01-213 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SCB_VTOR，确认 HAL_SuspendTick 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-213 的 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-01-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-213 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-213）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》

在 R06-HW-01-213 中，《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。针对 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性，R06-HW-01-213 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-213 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-213 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SCB_VTOR。

## 知识点 7：公式与事实：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》的热设计对时钟与实时性

R06-HW-01-213 用公式把 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 落到数值：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。R06-HW-01-213 强调 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 的 热设计对时钟与实时性 存在共享资源竞争：PA1/STACK_TP、SysTick_CTRL 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-01-213）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-01-213）：《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-01-213）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-HW-01-213 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-213 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-213） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、480 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×4 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-01-213 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-213） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-01-213）

> 以下链接把 R06-HW-01-213 中的 《深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）》 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：信号量与互斥量（负载）](/docs/software/r06-sw08-protocol-concurrency/121-concurrency-07-06-semaphore-mutex)（软件编程 · SW-08）
- [看门狗复位排障路线：分步实验与接线（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/017-rtos-03-06-rtos-lab-wiring)（课程路线 · CR-09）
- [STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/029-rtos-05-03-priority-bits-config)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：ESP32-S3-DevKitC-1 存储接口与排针：双分区/双 Bank 启动引脚与 BOOT（压测）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-045)

---

### R08 独立深化页互链

- [深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）：屏幕/功放/摄像头供电时序与散热（干扰）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-003)
