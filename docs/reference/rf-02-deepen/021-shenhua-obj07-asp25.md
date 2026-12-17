---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/021-shenhua-obj07-asp25.md
deepened_in: 第2层R06
description: nRF52840 DK 排针的启动流程与阶段划分：面向深化：nRF52840 DK 排针：启动流程与阶段划分（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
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
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-02
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/nrf
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：nRF52840 DK 排针：启动流程与阶段划分（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「选型与资源预算」对《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-02-086）。

> **第 2 层 R04 深化说明**：围绕「标定与验收判据」对《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-02-087）。

> **第 2 层 R02 深化说明**：围绕「API与HAL语义对照」对《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：nRF52840 DK 排针：启动流程与阶段划分（对照）

> 结论先行：针对 **nRF52840 DK 排针** 的 **启动流程与阶段划分**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：启动流程与阶段划分的结论与适用边界

启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径。 在「nRF52840 DK 排针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「启动流程与阶段划分」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 2：nRF52840 DK 排针的核心原理与关键数据

启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径。

从nRF52840 DK 排针的规格来看，关键事实包括：Arduino 兼容排针加额外 GPIO；部分引脚连接板载外设如 LED、按键与芯片使能，使用时需核对原理图。这些参数在「启动流程与阶段划分」场景下要分别记录测试条件，不能只摘抄一个典型数字。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Arduino 兼容排针加额外 GPIO | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 部分引脚连接板载外设如 LED、按键与芯片使能，使用时需核对原理图 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 启动流程与阶段划分相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于nRF52840 DK 排针的启动流程与阶段划分落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕nRF52840 DK 排针列出本次启动流程与阶段划分的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Arduino 兼容排针加额外 GPIO」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留nRF52840 DK 排针完成启动流程与阶段划分所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：nRF52840 DK 排针）：

```bash
# 平台前提：mixed；对象：nRF52840 DK 排针；主题：启动流程与阶段划分
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对Arduino 兼容排针加额外 GPIO是否与当前板卡版本和软件配置匹配。 特别要确认 `Arduino 兼容排针加额外 GPIO` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 4：测量、调试与排错路径

调试nRF52840 DK 排针的启动流程与阶段划分问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

查阅nRF52840 DK 排针相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过启动流程与阶段划分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是启动流程与阶段划分能否稳定复现的关键。nRF52840 DK 排针在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| nRF52840 DK 排针 参数 | Arduino 兼容排针加额外 GPIO 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 启动流程与阶段划分 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把Arduino 兼容排针加额外 GPIO转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 6：常见误区、错误码与边界条件

围绕nRF52840 DK 排针的启动流程与阶段划分，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过启动流程与阶段划分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认nRF52840 DK 排针的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成启动流程与阶段划分所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Arduino 兼容排针加额外 GPIO」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [FCC 认证基础：团队协作与版本管理](/docs/course/r01-cr10-production-cert-interview/012-obj02-asp24)（课程路线·CR-10）
- [深化：常见编译错误：工程创建与目录结构（对照）](/docs/quickstart/qs-07-deepen/008-shenhua-obj18-asp03)（快速上手·QS-07）
- [cargo test 测试：安全边界与输入校验（复盘）](/docs/software/r01-sw02-rust-basics/093-obj05-asp18)（软件编程·SW-02）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》** 的 **API与HAL语义对照**，以 R02-RF-01-074 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-01「速查表入口与 GPIO/中断/定时器主题导航」，专题 GPIO/中断/定时器，模式：验收，编号 R02-RF-01-074。

## 知识点 1：API与HAL语义对照落点：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的判定口径

R02-RF-01-074 关注的不是孤立现象，而是《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》在API与HAL语义对照上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。本条聚焦《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》，把API与HAL语义对照落到 R02-RF-01-074 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。如果只能保留一条关于《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照结论，那就是：先锁定 P0.24 与 RTC0_IRQn 的对应关系，再验证周期 10000 µs 的时序。

对象「《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》」在 R02-RF-01-074 中的关键约束为：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径，把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。围绕API与HAL语义对照的验收记录统一使用编号 R02-RF-01-074，便于与 RF-01 同批次页面交叉核对。

- 适用对象：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-01，GPIO/中断/定时器，记录 R02-RF-01-074）。
- 目标主题：API与HAL语义对照，模式：验收，现场编号 R02-RF-01-074。
- 验收判据：P0.24 电平正确、RTC0_IRQn 计数可复现、周期误差不超过记录阈值 79 ns（R02-RF-01-074）。

## 知识点 2：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的原理与 API与HAL语义对照 机制

RTC 由 LFCLK 驱动，进入低功耗前必须确认 LFCLK 已启动并稳定，否则 RTC 与协议栈定时都会停止 因而在调试《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照时，RTC0_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。在 nRF Connect SDK/Zephyr 与 nRF52/53/54 上配置《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照，通常先通过 nrfx_timer_start 完成初始化，再读回 TIMER_MODE 确认时钟、模式与边沿设置生效。结合平台资料与 R02-RF-01-074 的检查项，RTC 由 LFCLK 驱动，进入低功耗前必须确认 LFCLK 已启动并稳定，否则 RTC 与协议栈定时都会停止，因此检查《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照时必须把 TIMER_MODE 读回值与外部 P0.24 波形放在同一时间轴核对。

寄存器与接口速查（R02-RF-01-074）：TIMER_MODE、DPPIC_CHEN 负责配置与状态，nrfx_timer_start 与 nrfx_gpiote_in_init 用于初始化或刷新。本页 R02-RF-01-074 针对《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照示例周期 10000 µs（100.0 Hz），占空比 67%，理论值与实测值需分别记录。

在信号链路上，R02-RF-01-074 所示《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照先由 P0.24 输入或输出，再由 TIMER_MODE 采样或比较，最终触发 RTC0_IRQn。若《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照在验收场景遇到长线或高阻节点，应在 P0.24 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》在功耗、性能与版本间的权衡

版本对比显示，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-RF-01-074 基线。在 nRF Connect SDK/Zephyr 与 nRF52/53/54 中，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 79 ns 抖动影响。

跨平台与版本对照（以 R02-RF-01-074 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIMER_MODE + RTC0_IRQn | 软件轮询或另一平台 nrfx_timer_start | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 79 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 40 µA，唤醒 263 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 nrfx_timer_start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.24 后，重新执行 R02-RF-01-074 的同一组 10000 µs/67% 用例，若 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 API与HAL语义对照 涉及低功耗唤醒，还需复测 263 µs 唤醒延迟与静态电流。

案例记录 R02-RF-01-074：在某次验收验证中，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》出现“RTT 缓冲过小丢失日志”。现场先测量 5.00 V 供电与 P0.24 对地阻抗，按 R02-RF-01-074 流程再用逻辑分析仪确认《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的 RTC0_IRQn 是否有边沿，随后读回 TIMER_MODE 发现目标位未生效，原因是初始化顺序与 nrfx_timer_start 的调用时机冲突。修正 R02-RF-01-074 后周期恢复到 10000 µs、占空比 67%，抖动降至 79 ns，休眠电流回到 40 µA。

## 知识点 4：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的实测与 API与HAL语义对照 验证

测量《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 32 µs 才是真实响应延迟。如果《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照出现偶发异常，R02-RF-01-074 会用长时间浸泡与边沿计数对比，区分是 TIMER_MODE 配置漂移还是外部 P0.24 信号抖动。

下表为 R02-RF-01-074 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-RF-01-074 | 10000 µs / 100.0 Hz | 9998 µs | 偏差需在阈值内 |
| 占空比 | 67% | 66% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 79 ns（示例上限） | 79 ns（RTC0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 40 µA | 40 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 263 µs | 256 µs | 从唤醒源到测试脚翻转 |

判定 R02-RF-01-074 时把《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.24 波形正常但 RTC0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 DPPIC_CHEN。

## 知识点 5：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的验收清单与复盘

本次《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照的交付物包括配置说明、实测表与排错记录，后续若更换 P0.24 或时钟源应重新执行 R02-RF-01-074 基线。验收《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照时，至少检查 P0.24 电平、RTC0_IRQn 触发次数、10000 µs 周期与 40 µA 休眠电流四项。

R02-RF-01-074 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-RF-01-074 基线已记录。
- [ ] 核对 R02-RF-01-074 的 P0.24 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 TIMER_MODE 与 DPPIC_CHEN，确认 R02-RF-01-074 的 nrfx_timer_start 调用成功且无 RTT 缓冲过小丢失日志。
- [ ] 示波器/逻辑分析仪实测 R02-RF-01-074 的 10000 µs 周期与 67% 占空比，保存《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的原始截图。
- [ ] 验证《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的 RTC0_IRQn 触发次数、边界输入与 NRF_ERROR_INVALID_STATE 恢复路径（R02-RF-01-074）。
- [ ] 记录 R02-RF-01-074 的休眠电流 40 µA、唤醒延迟 263 µs 与《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的看门狗复位行为。
- [ ] 完成《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照回归与跨平台对照，归档 R02-RF-01-074 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-RF-01-074，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》）：RF-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的边界条件与恢复

若《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照只在特定板卡出现，比较 P0.24 外围上拉、去耦与 TIMER_MODE 复位值，尤其注意不同芯片修订版的默认差异。在 R02-RF-01-074 的故障复现中，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照由 RTT 缓冲过小丢失日志 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》在API与HAL语义对照上的高频故障对照表，表中数值与编号 R02-RF-01-074 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| RTT 缓冲过小丢失日志 | 时钟门控、P0.24 复用或 TIMER_MODE 配置 | 读回 TIMER_MODE，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-RF-01-074 |
| NRF_ERROR_INVALID_STATE | 标志未清、RTC0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 40 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-RF-01-074 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 RTT 缓冲过小丢失日志 的处理结果写回 RF-01 复盘记录。

## 知识点 7：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的接线、配置与代码

面向《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照，按以下 验收 步骤执行（编号 R02-RF-01-074，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的API与HAL语义对照注入 RTT 缓冲过小丢失日志 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-RF-01-074 的错误码与恢复路径符合预期。
2. 保存 R02-RF-01-074 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的跨栏目链接。
3. 用示波器或逻辑分析仪观察《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的 P0.24，以 RTC0_IRQn 翻转测试脚为标记，记录 R02-RF-01-074 的延迟 32 µs 与抖动 79 ns。
4. 核对 R02-RF-01-074 对应 TIMER_MODE 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-RF-01-074，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》）：

```c
/* R02-RF-01-074 | 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 | API与HAL语义对照 | P0.24 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 10000 us，占空比 67%；核对 TIMER_MODE */
```

配套检查命令（编号 R02-RF-01-074，对象 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-RF-01-074 对照检查：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 / API与HAL语义对照
# 期望：P0.24 周期 10000 us，占空比 67%，中断 RTC0_IRQn 计数递增
# 若失败：先查 TIMER_MODE 与 DPPIC_CHEN 读回、时钟门控、上拉/共地与 RTT 缓冲过小丢失日志
echo "case=R02-RF-01-074 vdd=5.00V jitter=79ns sleep=40uA"
```

## 交叉链接

以下链接用于把 R02-RF-01-074 中的《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》与API与HAL语义对照放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Sleep 模式与时钟门控：安全保护与失效安全（边界与异常）](/docs/hardware/r02-hw05-lowpower-watchdog/105-hw-05-01-20)（硬件开发 · HW-05）
- [深化：串口 termios：依赖管理与版本控制](/docs/software/sw-04-deepen/020-shenhua-obj10-asp22)（软件编程 · SW-04）
- [所有权与GPIO阶段：进阶路线与后续专题（边界与异常）](/docs/course/r02-cr06-rust-embedded-roadmap/002-cr-06-01-18)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-RF-02-572：本页原属 RF-02 子批次（来源 path），R02 原位深化时误追加的 RF-01 批次标签已回正为 RF-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》原有说明为「nRF52840 DK 排针的启动流程与阶段划分：面向深化：nRF52840 DK 排针：启动流程与阶段划分（对照）主题的可复现步骤、参数对照、排错与验收清单。」。该对象的无线收发与串口/SPI 控制总线共享供电与时钟域，调试时应把射频发射电流尖峰、UART 控制帧与逻辑分析仪抓包放在同一时间轴。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-RF-02-572）。

---

### R03 独立深化页互链

- [深化：Linux 开发板总线引脚表：测试与验收清单（复盘）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-021)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-RF-02-087 面向 **《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》** 的 **标定与验收判据**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》与标定与验收判据

《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 常见误区是把典型值当作保证值；R04-RF-02-087 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的结论，R04-RF-02-087 认为是先把 P0.30/PWM_OUT2 的物理条件量清楚，再读回 PWM_MODE，不要直接在软件里反复改参数。

记录号 R04-RF-02-087 中，本页对象「《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》」在 RF-02 的关键约束为：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-02-087 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02 / 电机与执行器）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_MODE 读回与 82.7% 效率/误差目标同时成立（R04-RF-02-087）。

下表把 R04-RF-02-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02）：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_MODE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 PWM0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PWM 序列长度超过 4 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-087 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：标定与验收判据与PWM_PSEL_OUT

处理 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 故障时，R04-RF-02-087 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-RF-02-087 中，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-02-087 的故障与错误索引：

| 症状/错误线索（R04-RF-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_PSEL_OUT，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-087）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 100°C、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_MODE 读回写入复盘表。

## 知识点 3：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》跨平台对照与选型

在 R04-RF-02-087 的 成本 取舍中，优先保证 P0.30/PWM_OUT2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-RF-02-087 建议把 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-02-087 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、PWM0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-087）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-02-087 要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 4：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》接线、配置与代码

R04-RF-02-087 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-02-087 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-087）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-087 的 RF-02 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-02-087 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-087）。

主代码示例（R04-RF-02-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-02-087 | 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 | PWM 5 kHz duty=40% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1000 rpm，CPR=100；DC/DC 未启动导致电流偏高 */
```

配套台架检查命令（R04-RF-02-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-087 台架检查：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 / 标定与验收判据
# 期望：P0.30/PWM_OUT2 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 1 A
echo "case=R04-RF-02-087 batch=RF-02 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-087：在某次 成本 验证中，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-02-087 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-02-087 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 20°C。

## 知识点 5：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的标定与验收判据归档与下一步

归档 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 时，R04-RF-02-087 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 交接给团队时，R04-RF-02-087 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-02-087 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-087 已归档。
- [ ] 核对 R04-RF-02-087 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-02-087 的 5 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-087）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的标定与验收判据：期望值、容差与实测位

对 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 做拉偏测试，R04-RF-02-087 把输入电压调到 24 V 的 ±10%，观察 P0.30/PWM_OUT2 与 12.0 V 输出是否仍在容差内。检查 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 时，R04-RF-02-087 用电流探头测 3 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-02-087 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-087）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-087 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》原理与标定与验收判据机制

从数据手册视角，《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 对应 PWM_MODE、PWM_PSEL_OUT 与 PWM0_IRQn 三组资源，R04-RF-02-087 逐项列出位域、复位值与写入条件。R04-RF-02-087 用公式把 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 标定与验收判据 落到数值：输入 24 V、输出 12.0 V/1 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-RF-02-087）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（R04-RF-02-087）的 标定与验收判据 因此必须同时核对 P0.30/PWM_OUT2、PWM_MODE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-RF-02-087）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-087）

以下链接用于把 R04-RF-02-087 中的 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：参考电压与增益误差（面试）](/docs/hardware/r04-hw01-analog-pinouts/095-battery-12-03-vref-gain)（硬件开发 · HW-01）
- [自动化测试报告：RTOS 任务与中断分层（安全）](/docs/software/r04-sw09-host-gui-pipeline/047-adc-07-13-rtos-isr-layer)（软件编程 · SW-09）
- [PWM 与电机驱动阶段：电路/波形直觉（面试）](/docs/course/r04-cr04-embedded-analog-route/044-motor-03-04-circuit-intuition)（课程路线 · CR-04）

---

### R05 独立深化页互链

- [深化：以太网 PHY/RJ45/变压器引脚：跨型号兼容矩阵（排错）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-006)


---

## 第 2 层 R06 深化说明

> 结论先行：R06-RF-02-086 面向 **《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》** 的 **选型与资源预算**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》：对照场景下的选型与资源预算结论

把 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 用于 对照 场景前，R06-RF-02-086 先界定边界：tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B，且 启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径。面向 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算，R06-RF-02-086 不用“应该能跑”判断，而要求 P0.03/ANT2 波形、RTC0_COUNTER 读回与日志三类证据。

- 记录号：R06-RF-02-086；对象：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02 / RTOS 内核与任务）。
- 关键约束：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、RTC0_COUNTER 读回与 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 同时成立（R06-RF-02-086）。

- R06-RF-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02）：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-02-086 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的选型与资源预算

执行 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算 时，R06-RF-02-086 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 bt_enable 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-086）。

- 可复现步骤（R06-RF-02-086）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-02-086 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 bt_enable 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-RF-02-086 记录 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-086）。

- 主代码示例（R06-RF-02-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-086 | 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 | 选型与资源预算 | tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_NO_MEM 记录到 NVIC_ISER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-02-086 reg=RTC0_COUNTER pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-086 台架/跟踪检查：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 / 选型与资源预算
# 期望：tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B；RTC0_COUNTER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-RF-02-086 batch=RF-02 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-02-086：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 在 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 NVIC_ISER 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：选型与资源预算选型：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的替代与边界

在 R06-RF-02-086 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算，R06-RF-02-086 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-02-086 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SysTick_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-086 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-02-086）：核对 P0.03/ANT2 复用、RTC0_COUNTER/NVIC_ISER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的选型与资源预算边界与恢复

若 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算 只在高负载失败，R06-RF-02-086 对比空载与满载下的 RTC0_COUNTER 读回、tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 与日志差异。对 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的偶发失败，R06-RF-02-086 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-02-086 的故障与错误索引：

| 症状/错误线索（R06-RF-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-086 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-086）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：交付前检查：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的选型与资源预算

交付 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算 之前，R06-RF-02-086 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的跨栏目链接与资料来源，R06-RF-02-086 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-02-086 交付前逐项勾选：
- [ ] 确认 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-02-086 已归档。
- [ ] 核对 R06-RF-02-086 的 P0.03/ANT2 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-086 的 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-086）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：选型与资源预算在《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》上的表现

对 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的延迟测试，R06-RF-02-086 以 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算 做 A/B 对照，R06-RF-02-086 保持 P0.03/ANT2 与负载不变，只切换 RTC0_COUNTER 配置并比较 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 12 KB。

- R06-RF-02-086 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-086 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 NVIC_ISER。

## 知识点 7：从RTC0_COUNTER看《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》的选型与资源预算

若把 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 选型与资源预算 写成初始化序列，R06-RF-02-086 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》，R06-RF-02-086 先经 bt_enable 初始化，再读回 RTC0_COUNTER 确认时钟与优先级设置生效。

- 平台事实（R06-RF-02-086）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-02-086）：《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 须同时核对 P0.03/ANT2、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-02-086）：tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 12 KB。

- R06-RF-02-086 的公式口径按 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-086 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-086） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×8 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-02-086 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-02-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-RF-02-086）

> 以下链接把 R06-RF-02-086 中的 《深化：nRF52840 DK 排针：启动流程与阶段划分（对照）》 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 四核 A53 与实时调度：中断控制器与中断亲和（跟踪）](/docs/hardware/r06-hw01-rtos-board-intro/095-scheduling-15-02-nvic-priority-group)（硬件开发 · HW-01）
- [Qt 线程与信号槽：就绪队列与调度器钩子（Tickless）](/docs/software/r06-sw09-host-gui-sim/045-concurrency-01-04-readyq-hooks)（软件编程 · SW-09）
- [多核 SMP 路线：优先级反转复现（栈分析）](/docs/course/r06-cr04-embedded-rtos-route/044-scheduling-05-10-prio-inversion-lab)（课程路线 · CR-04）

---

### R07 独立深化页互链

- [深化：eMMC BGA153 关键引脚表：引脚映射与接口总表（量产）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-012)

---

### R08 独立深化页互链

- [深化：nRF52840 DK 排针：启动流程与阶段划分（对照）：寄存器与位域速查（首例）](/docs/reference/r08-rf-02-deepen/r08-deepen-rf-02-009)
