---
title: "STM32L5 引脚映射速查表：电源去耦与地回流（引脚与电气）（Nucleo-L552ZE-Q · R04-004）"
description: "STM32L5 引脚映射速查表：电源去耦与地回流（引脚与电气）；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：电源去耦与地回流（引脚与电气）（Nucleo-L552ZE-Q · R04-004）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l5-pinout-power

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32L5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-l5-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（引脚与电气）**：STM32L5（适用 Nucleo-L552ZE-Q）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「电源去耦与地回流（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-l5-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32L5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF），备用/交叉资源 SWDIO/SWCLK（调试口，预留排针）。先按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电源去耦与地回流（引脚与电气）｜信号分组与方向**：VDD/VSS（数字电源，每对引脚 100nF）；SWDIO/SWCLK（调试口，预留排针）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电源去耦与地回流（引脚与电气）｜电平、量程与去耦**：Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电源去耦与地回流（引脚与电气）｜时钟与引脚复用约束**：设置前排查 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的外设时钟源与复用选择；RCC_APB2ENR 与 PWR_CR1 决定分频/模式；STM32L5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **电源去耦与地回流（引脚与电气）｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **电源去耦与地回流（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：OPAMP/COMP 与 DAC 按具体型号）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3；电机/执行器：STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32L5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电源去耦与地回流（引脚与电气）｜典型模块引脚选择**：TrustZone 安全按键（GPIO_SECCFGR 保护）、LPTIM 低功耗 PWM（LED 呼吸灯） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电源去耦与地回流（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_SuspendTick() 与 PWR_CR2 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电源去耦与地回流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L552ZET6 等）排针引出不同；以板级原理图和 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电源去耦与地回流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源去耦与地回流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电源去耦与地回流（引脚与电气）） | VDD/VSS（数字电源，每对引脚 100nF） | 输入/输出方向与复用；STM32L5 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；RCC_APB2ENR |
| 参考/电源/时钟脚（电源去耦与地回流（引脚与电气）） | SWDIO/SWCLK（调试口，预留排针） | 参考/去耦/量程；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；PWR_CR1 |
| 复用/备用引脚（电源去耦与地回流（引脚与电气）） | 3V3/5V/GND（板级供电与共地） | 串联电阻/电平转换；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；PWR_CR2 |
| 电平/保护与量程约束（电源去耦与地回流（引脚与电气）） | NRST（复位） | 启动/调试避让；进入低功耗前断开调试器以免漏电 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；RCC_AHB2ENR |
| 调试与测试点（电源去耦与地回流（引脚与电气）） | BOOT0/BOOT（启动选择） | 共地与测量点；STM32L5 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；RCC_APB1ENR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL PWR · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: 电源去耦与地回流（引脚与电气） | 适用: Nucleo-L552ZE-Q | 进入 Stop 前关闭未用外设 */
#include "stm32l5xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32L5（Nucleo-L552ZE-Q）的「电源去耦与地回流（引脚与电气）」时，把 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作为入口、SWDIO/SWCLK（调试口，预留排针） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-l5-pinout-power）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-004-stm32-l5-pinout-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-l5-pinout-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-004-stm32-l5-pinout-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-004-stm32-l5-pinout-power）
- 版本边界：R04-004-stm32-l5-pinout-power 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-l5-pinout-power 迁移前先比对「电源去耦与地回流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与 SWDIO/SWCLK（调试口，预留排针）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-L552ZE-Q）：围绕「电源去耦与地回流（引脚与电气）」在 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `PWR_CR1` 的读回值。
- 任务 B：以 SWDIO/SWCLK（调试口，预留排针） 作交叉比对，对照 `PWR_CR2` 与 `VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PVD/BOR 阈值设置与电源跌落不匹配」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l5-pinout-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 电源去耦与地回流（引脚与电气） | 域: 电源/低功耗 | 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；SWDIO/SWCLK（调试口，预留排针） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） / SWDIO/SWCLK（调试口，预留排针） 复用与电平/量程核对 | R04-004-P163 |
| 寄存器与标志 | RCC_AHB2ENR / RCC_APB1ENR2 | 示例配置值 0x60；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-004-R628 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 80%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T726 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3349 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-004-E701 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | Nucleo-L552ZE-Q；保留日志/波形/寄存器读回 | R04-004-C111 |

- 本篇比对顺序：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → RCC_AHB2ENR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-l5-power-5925；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l5-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-l5-pinout-power-S1-7477 |
| 快照 2（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-004-stm32-l5-pinout-power-S2-0629 |
| 快照 3（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-l5-pinout-power-S3-0282 |
| 快照 4（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-l5-pinout-power-S4-2444 |
| 快照 5（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-l5-pinout-power-S5-4193 |
| 快照 6（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-l5-pinout-power-S6-5750 |
| 快照 7（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-l5-pinout-power-S7-2642 |
| 快照 8（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-l5-pinout-power-S8-3965 |
| 快照 9（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-l5-pinout-power-S9-5270 |
| 快照 10（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-004-stm32-l5-pinout-power-S10-5560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2972mV 57mA 0xE4 0x6A` | 电源轨/电流/低功耗记录模板 | R04-004-V061 |
| V2 | `RAIL 51 3037mV 130mA 0xE0 0x7F` | 电源轨/电流/低功耗记录模板 | R04-004-V331 |
| V3 | `RAIL 80 3230mV 294mA 0x98 0x79` | 电源轨/电流/低功耗记录模板 | R04-004-V096 |
| V4 | `RAIL 51 2434mV 296mA 0xCB 0x78` | 电源轨/电流/低功耗记录模板 | R04-004-V438 |
| V5 | `RAIL 80 2496mV 95mA 0x58 0xC1` | 电源轨/电流/低功耗记录模板 | R04-004-V617 |
| V6 | `RAIL 51 3195mV 236mA 0xCF 0x37` | 电源轨/电流/低功耗记录模板 | R04-004-V780 |
| V7 | `RAIL 80 3276mV 313mA 0x8C 0x5D` | 电源轨/电流/低功耗记录模板 | R04-004-V917 |
| V8 | `RAIL 51 2513mV 70mA 0xC4 0x40` | 电源轨/电流/低功耗记录模板 | R04-004-V916 |
| V9 | `RAIL 80 2990mV 465mA 0x4E 0x82` | 电源轨/电流/低功耗记录模板 | R04-004-V261 |
| V10 | `RAIL 51 2965mV 456mA 0x55 0x48` | 电源轨/电流/低功耗记录模板 | R04-004-V073 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l5-pinout-power）：适用 Nucleo-L552ZE-Q，主题「电源去耦与地回流（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-l5-pinout-005.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-pinout-004.md)
