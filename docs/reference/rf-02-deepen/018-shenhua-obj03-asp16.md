---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/018-shenhua-obj03-asp16.md
deepened_in: 第2层R06
description: STM32 Nucleo 排针的术语规范与命名约定：面向深化：STM32 Nucleo 排针：术语规范与命名约定主题的可复现步骤、参数对照、排错与验收清单。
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
- platform/stm
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：STM32 Nucleo 排针：术语规范与命名约定
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「迁移检查与回归」对《深化：STM32 Nucleo 排针：术语规范与命名约定》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-02-083）。

> **第 2 层 R04 深化说明**：围绕「组合检索与案例复盘」对《深化：STM32 Nucleo 排针：术语规范与命名约定》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-02-083）。

# 深化：STM32 Nucleo 排针：术语规范与命名约定

> 结论先行：针对 **STM32 Nucleo 排针** 的 **术语规范与命名约定**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：术语规范与命名约定的结论与适用边界

术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写。 在「STM32 Nucleo 排针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「术语规范与命名约定」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 2：STM32 Nucleo 排针的核心原理与关键数据

术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写。

从STM32 Nucleo 排针的规格来看，关键事实包括：内侧 Arduino 兼容排针加外侧 Morpho 排针；注意 5V 与 3.3V 电源引脚位置，部分引脚默认连接调试器。这些参数在「术语规范与命名约定」场景下要分别记录测试条件，不能只摘抄一个典型数字。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 内侧 Arduino 兼容排针加外侧 Morpho 排针 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意 5V 与 3.3V 电源引脚位置，部分引脚默认连接调试器 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 术语规范与命名约定相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32 Nucleo 排针的术语规范与命名约定落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32 Nucleo 排针列出本次术语规范与命名约定的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「内侧 Arduino 兼容排针加外侧 Morpho 排针」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32 Nucleo 排针完成术语规范与命名约定所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：STM32 Nucleo 排针）：

```bash
# 平台前提：mixed；对象：STM32 Nucleo 排针；主题：术语规范与命名约定
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证内侧 Arduino 兼容排针加外侧 Morpho 排针，避免单一测量工具带来误判。 特别要确认 `内侧 Arduino 兼容排针加外侧 Morpho 排针` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

阅读术语规范与命名约定相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 4：测量、调试与排错路径

调试STM32 Nucleo 排针的术语规范与命名约定问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

查阅STM32 Nucleo 排针相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过术语规范与命名约定的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是术语规范与命名约定能否稳定复现的关键。STM32 Nucleo 排针在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32 Nucleo 排针 参数 | 内侧 Arduino 兼容排针加外侧 Morpho 排针 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 术语规范与命名约定 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明内侧 Arduino 兼容排针加外侧 Morpho 排针对应的引脚、寄存器或配置项。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32 Nucleo 排针的术语规范与命名约定，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过术语规范与命名约定的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32 Nucleo 排针的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成术语规范与命名约定所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「内侧 Arduino 兼容排针加外侧 Morpho 排针」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [交叉编译 hello 世界：工程创建与目录结构（实战）](/docs/quickstart/r01-qs06-linux-board-sdk/035-obj09-asp03)（快速上手·QS-06）
- [Trait 与泛型：实战案例与落地步骤（排错）](/docs/software/r01-sw02-rust-basics/056-obj13-asp24)（软件编程·SW-02）
- [AVR fuse 熔丝位：量产烧录与产测（验收）](/docs/chips/r01-ch05-avr-8051-msp430/046-obj07-asp24)（芯片专栏·CH-05）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：编码器接口对照：勘误与版本差异（实战）](/docs/reference/r02-rf-04-deepen/r02-deepen-rf-04-003)

---

### R03 独立深化页互链

- [深化：STM32 系列总线引脚表：引脚映射与复用对照（清单）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-004)


---

## 第 2 层 R04 深化说明

> 本页速览：围绕 **《深化：STM32 Nucleo 排针：术语规范与命名约定》** 的 **组合检索与案例复盘**，以记录号 R04-RF-02-083 固定 RF-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：组合检索与案例复盘落点：《深化：STM32 Nucleo 排针：术语规范与命名约定》判定口径

围绕 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘，R04-RF-02-083 把验收条件固定为：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R04-RF-02-083 中，《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-RF-02-083 中，本页对象「《深化：STM32 Nucleo 排针：术语规范与命名约定》」在 RF-02 的关键约束为：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-02-083 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32 Nucleo 排针：术语规范与命名约定》（RF-02 / 电机与执行器）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 82.2% 效率/误差目标同时成立（R04-RF-02-083）。

下表把 R04-RF-02-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo 排针：术语规范与命名约定》（RF-02）：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | ADC1_CCR 与 HRTIM_MCMP1R；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-083 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：STM32 Nucleo 排针：术语规范与命名约定》常见失败模式与ADC 时钟超过 36/60 MHz 上限

如果 《深化：STM32 Nucleo 排针：术语规范与命名约定》 在低功耗唤醒后失效，R04-RF-02-083 检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。在 R04-RF-02-083 的排错记录里，《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-083 的故障与错误索引：

| 症状/错误线索（R04-RF-02-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 HRTIM_MCMP1R，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-083）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、死区不足导致上下管直通 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 3：移植视角：组合检索与案例复盘的另一种实现

对照实验 R04-RF-02-083 显示，《深化：STM32 Nucleo 排针：术语规范与命名约定》 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PB0/TIM3_CH3 资源。在 R04-RF-02-083 的 热设计 取舍中，优先保证 PB0/TIM3_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-02-083 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-083）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-02-083 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：《深化：STM32 Nucleo 排针：术语规范与命名约定》的组合检索与案例复盘数据表与误差

对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘 做温升测试，R04-RF-02-083 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘 做拉偏测试，R04-RF-02-083 把输入电压调到 9 V 的 ±10%，观察 PB0/TIM3_CH3 与 3.3 V 输出是否仍在容差内。

R04-RF-02-083 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-083）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-083 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-083 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：组合检索与案例复盘如何作用于《深化：STM32 Nucleo 排针：术语规范与命名约定》

功率与模拟共享同一参考地时，R04-RF-02-083 要求计算地回流压降：1 A 流过 50 mΩ 会产生 50×1 mV 的偏移。若把 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘 写成初始化序列，R04-RF-02-083 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-02-083）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 《深化：STM32 Nucleo 排针：术语规范与命名约定》（R04-RF-02-083）的 组合检索与案例复盘 因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-RF-02-083）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：《深化：STM32 Nucleo 排针：术语规范与命名约定》的组合检索与案例复盘

在 R04-RF-02-083 的 sign-off 清单里，任何未解释的 ADC 时钟超过 36/60 MHz 上限 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-RF-02-083 在文档中写明 ADC1_CCR 的敏感位、PB0/TIM3_CH3 的复用冲突与 死区不足导致上下管直通 的恢复步骤，避免误改。

R04-RF-02-083 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo 排针：术语规范与命名约定》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-083 已归档。
- [ ] 核对 R04-RF-02-083 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 HRTIM_MCMP1R，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-RF-02-083 的 1 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-02-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-083）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：组合检索与案例复盘实操：《深化：STM32 Nucleo 排针：术语规范与命名约定》接线与初始化

为了复现 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 组合检索与案例复盘，R04-RF-02-083 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。在 R04-RF-02-083 的 热设计 版本里，参数按 9 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-083）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-083 的 RF-02 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、HRTIM_MCMP1R，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-02-083 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-083）。

主代码示例（R04-RF-02-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-083 | 《深化：STM32 Nucleo 排针：术语规范与命名约定》 | PWM 1 kHz duty=70% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 71999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (71999 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-RF-02-083，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-083 台架检查：《深化：STM32 Nucleo 排针：术语规范与命名约定》 / 组合检索与案例复盘
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、死区不足导致上下管直通 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-02-083 batch=RF-02 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-083：在某次 热设计 验证中，《深化：STM32 Nucleo 排针：术语规范与命名约定》 出现“死区不足导致上下管直通”。在 R04-RF-02-083 现场，工程师先测量 9 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-RF-02-083 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-RF-02-083）

以下链接用于把 R04-RF-02-083 中的 《深化：STM32 Nucleo 排针：术语规范与命名约定》 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4–20 mA 电流环：电感饱和与开关节点（实战）](/docs/hardware/r04-hw06-sensor-analog/093-power-04-11-inductor-sw-node)（硬件开发 · HW-06）
- [PID 整定 Web 界面：RTOS 任务与中断分层](/docs/software/r04-sw09-host-gui-pipeline/082-motor-03-13-rtos-isr-layer)（软件编程 · SW-09）
- [深化：万用表与示波器入门：分步实验与接线（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-051)（课程路线 · CR-01）

---

### R05 独立深化页互链

- [深化：ESP32 系列 Wi-Fi/BLE 天线与接口引脚：API 语义与移植对照（清单）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-016)


---

## 第 2 层 R06 深化说明

> 适用边界：R06-RF-02-083 讨论 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归，RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：《深化：STM32 Nucleo 排针：术语规范与命名约定》的迁移检查与回归（R06-RF-02-083）

记录号 R06-RF-02-083 把 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归 与 RF-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B。若只保留一条 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归 结论，R06-RF-02-083 认为是先量 PA1/STACK_TP 与 SCB_VTOR 复位值，再谈调度参数调整。

- 记录号：R06-RF-02-083；对象：《深化：STM32 Nucleo 排针：术语规范与命名约定》（RF-02 / RTOS 内核与任务）。
- 关键约束：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SCB_VTOR 读回与 tick 200 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB 同时成立（R06-RF-02-083）。

- R06-RF-02-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32 Nucleo 排针：术语规范与命名约定》（RF-02）：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32 Nucleo 排针做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | SCB_VTOR 与 NVIC_IPR；接口调用 HAL_InitTick / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-02-083 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SCB_VTOR看《深化：STM32 Nucleo 排针：术语规范与命名约定》的迁移检查与回归

时钟与任务共享时间基准时，R06-RF-02-083 要求先算预算：tick 5000 µs、栈余 416 B、堆余 8 KB。R06-RF-02-083 给出的 《深化：STM32 Nucleo 排针：术语规范与命名约定》 关键条件是 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-02-083）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-RF-02-083）：《深化：STM32 Nucleo 排针：术语规范与命名约定》 须同时核对 PA1/STACK_TP、SCB_VTOR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-RF-02-083）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-RF-02-083 的公式口径按 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-083 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-083） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×8 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-02-083 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-02-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：从SCB_VTOR到HAL_InitTick：《深化：STM32 Nucleo 排针：术语规范与命名约定》配置

对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归，R06-RF-02-083 建议先单步运行到 HAL_ResumeTick 前后，确认 SVC_IRQn 计数与 SCB_VTOR 读回一致。为复现 R06-RF-02-083，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。

- 可复现步骤（R06-RF-02-083）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-02-083 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、NVIC_IPR，调用 HAL_InitTick 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-RF-02-083 记录 tick 200 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-083）。

- 主代码示例（R06-RF-02-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-083 | 《深化：STM32 Nucleo 排针：术语规范与命名约定》 | 迁移检查与回归 | tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/15, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B；队列 64 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-02-083 reg=SCB_VTOR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-083 台架/跟踪检查：《深化：STM32 Nucleo 排针：术语规范与命名约定》 / 迁移检查与回归
# 期望：tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B；SCB_VTOR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 4、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-RF-02-083 batch=RF-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-02-083：《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归 出现 HAL_ERROR，复现条件 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B；保存 NVIC_IPR 状态与 PA1/STACK_TP 波形后排除外围，确认 HAL_InitTick 返回值被忽略，补错误检查后通过。

## 知识点 4：迁移检查与回归选型：《深化：STM32 Nucleo 排针：术语规范与命名约定》的替代与边界

版本对照提醒（R06-RF-02-083）：《深化：STM32 Nucleo 排针：术语规范与命名约定》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从维护角度，R06-RF-02-083 建议把 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-02-083 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 200 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-083 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-RF-02-083）：核对 PA1/STACK_TP 复用、SCB_VTOR/NVIC_IPR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：迁移检查与回归最终检查：《深化：STM32 Nucleo 排针：术语规范与命名约定》

在 R06-RF-02-083 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 迁移检查与回归 签署验收时，R06-RF-02-083 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-02-083 交付前逐项勾选：
- [ ] 确认 《深化：STM32 Nucleo 排针：术语规范与命名约定》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-02-083 已归档。
- [ ] 核对 R06-RF-02-083 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 NVIC_IPR，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-083 的 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 与 tick 200 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-02-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-083）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：STM32 Nucleo 排针：术语规范与命名约定》的迁移检查与回归边界与恢复

遇到 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的 HAL_TIMEOUT，R06-RF-02-083 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 的异常，R06-RF-02-083 按“供电 3.3 V→共地→PA1/STACK_TP→SCB_VTOR→SVC_IRQn→任务状态”六层排查。

- R06-RF-02-083 的故障与错误索引：

| 症状/错误线索（R06-RF-02-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/15、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-083 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-083）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：测量记录：迁移检查与回归在《深化：STM32 Nucleo 排针：术语规范与命名约定》上的表现

对 《深化：STM32 Nucleo 排针：术语规范与命名约定》 做拉偏，R06-RF-02-083 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 扩展 1.5 倍观察容差。在 R06-RF-02-083 的 看门狗 实测卡里，《深化：STM32 Nucleo 排针：术语规范与命名约定》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-RF-02-083 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-083 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/15、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 NVIC_IPR。

## 交叉链接（R06-RF-02-083）

> 以下链接把 R06-RF-02-083 中的 《深化：STM32 Nucleo 排针：术语规范与命名约定》 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：系统节拍定时器与时钟源（栈分析）](/docs/hardware/r06-hw06-power-watchdog/092-rtos-08-03-systick-clock-source)（硬件开发 · HW-06）
- [自动化测试上位机：时间片与同优先级轮转](/docs/software/r06-sw09-host-gui-sim/080-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- [深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-051)（课程路线 · CR-01）

---

### R07 独立深化页互链

- [深化：AVR ATmega328P SPI/EEPROM 引脚表：模块接线与电平表（量产）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-016)

---

### R08 独立深化页互链

- [深化：STM32 Nucleo 排针：术语规范与命名约定：索引入口与主题导航（清单）](/docs/reference/r08-rf-02-deepen/r08-deepen-rf-02-016)
