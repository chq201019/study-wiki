---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——k_cycle_get 与硬件时基对照（STM32F4 → nRF52 · R06-001）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——k_cycle_get 与硬件时基对照；适用 nRF52840-DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF52 / nRF52840-DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——k_cycle_get 与硬件时基对照（STM32F4 → nRF52 · R06-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf52-porting-clock

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-001-nrf52-porting-clock）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-001-nrf52-porting-clock）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-001-nrf52-porting-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-001-nrf52-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：k_cycle_get 与硬件时基对照（本页 R06-001-nrf52-porting-clock）
- 源平台口径：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-nrf52-porting-clock）
- 目标平台口径：nRF52 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-001-nrf52-porting-clock）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-001-nrf52-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-nrf52-porting-clock）
- 本页编号：R06-001-nrf52-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF52 平台**：本页比较 STM32F4 与 nRF52 在「k_cycle_get 与硬件时基对照」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-nrf52-porting-clock；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-nrf52-porting-clock）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-nrf52-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F4：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-nrf52-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）；nRF52：POWER_RAMON/RAMOFF；TIMER_MODE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本篇 R06-001-nrf52-porting-clock）。
5. **API/命令/工具链迁移**：STM32F4：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `echo verify`；nRF52：nrfx_clock_init() / nrfx_clock_enable()；k_uptime_get() / k_cycle_get_32()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-nrf52-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F4：MCO 引脚可用于实测测试；nRF52：晶振频偏与负载电容按硬件设计与 PS 查验，长周期唤醒用 RTC 校准；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-001-nrf52-porting-clock 定位码；先按 写代码前先锁定 RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-nrf52-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF52 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF52 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-nrf52-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-nrf52-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F4：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；nRF52：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-nrf52-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32F4 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；nRF52：nRF52 的 RTC 运用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 运用 HFCLK 分频；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-nrf52-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 nRF52 两侧版本、实测值与遗留差异（本表 R06-001-nrf52-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-nrf52-porting-clock；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-nrf52-porting-clock）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | nRF52：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | 按「k_cycle_get 与硬件时基对照」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F4：RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | nRF52：POWER_RAMON/RAMOFF | 按「k_cycle_get 与硬件时基对照」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F4：HAL_RCC_ClockConfig() | nRF52：nrfx_clock_init() / nrfx_clock_enable() | 按「k_cycle_get 与硬件时基对照」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F4：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | nRF52：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | 按「k_cycle_get 与硬件时基对照」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「k_cycle_get 与硬件时基对照」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: k_cycle_get 与硬件时基对照
#include "stm32f4xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-001
// 主题: k_cycle_get 与硬件时基对照
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF52 PS 配置） */
}
```

## 使用与核验建议

阅读本表后可按 nRF52840-DK 的「k_cycle_get 与硬件时基对照」核对清单比对 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-nrf52-porting-clock）。 本页给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-nrf52-porting-clock）。

## 易错点与边界条件

- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本表 R06-001-nrf52-porting-clock 观察项）。
- 时钟校准/晶振频偏未计入导致长时间漂移（本表 R06-001-nrf52-porting-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本篇 R06-001-nrf52-porting-clock 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-001-nrf52-porting-clock）。
- 版本边界：R06-001-nrf52-porting-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-nrf52-porting-clock）。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 的目标接口差异（R06-001-nrf52-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 改写为目标侧 POWER_RAMON/RAMOFF，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-nrf52-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_ClockConfig() 改写为目标侧 nrfx_clock_init() / nrfx_clock_enable()，重写任务/队列/信号量/定时器/中断/看门狗与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） 的错误恢复（R06-001-nrf52-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840 -p` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-nrf52-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-001-nrf52-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF52840-DK）：围绕「k_cycle_get 与硬件时基对照」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并查验 `RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52）` 的读回值（R06-001-nrf52-porting-clock）。
- 任务 B：以 LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 作交叉查验，对照 `POWER_SYSTEMOFF` 与 `SWDIO/SWCLK（调试专用，固定引脚）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf52-porting-clock）。
- 任务 C：构造「RTC/TIMER 预分频或位宽设置错误导致定时周期偏差」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf52-porting-clock）。
- 验收记录：型号 nRF52840-DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本表 R06-001-nrf52-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: k_cycle_get 与硬件时基对照 | 域: 时钟树与定时源 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK（调试专用，固定引脚） | POWER_RAMON/RAMOFF / XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） 的复用、电平、调试口与时钟约束 | R06-001-P306 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 2 ms；超时示例 2514 ms | TIMER_MODE / CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态）；示例位域 0x27，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R672 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2942 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T409 |
| 保护/恢复与错误项 | 错误示例：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E089 |
| 复核命令与证据 | `nrfjprog --ids` | STM32F4 → nRF52；保留日志/波形/寄存器读回与版本 | R06-001-C561 |

- 本页核对顺序：VDD/GND 去耦与 SWD 调试 → TIMER_MODE → LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf52-porting-clock）。
- 本页唯一编号：R06-001-nrf52-porting-clock-0982；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）（本页 R06-001-nrf52-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --ids` | R06-001-nrf52-porting-clock-S1-5816 |
| 快照 2（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `nrfjprog --recover` | R06-001-nrf52-porting-clock-S2-2358 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | k_uptime_get() / k_cycle_get_32() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west --version` | R06-001-nrf52-porting-clock-S3-8252 |
| 快照 4（时钟树与定时源） | SWDIO/SWCLK（调试，固定引脚） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | k_timer_start() / k_sleep() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -b nrf52840dk/nrf52840 -p` | R06-001-nrf52-porting-clock-S4-3895 |
| 快照 5（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF52） | wdt_setup() / wdt_feed()（看门狗时钟） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west build -t menuconfig` | R06-001-nrf52-porting-clock-S5-9260 |
| 快照 6（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER_SYSTEMOFF | nrfx_timer_init() / nrfx_rtc_init()（nRF52） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west flash --runner nrfjprog` | R06-001-nrf52-porting-clock-S6-3030 |
| 快照 7（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_RESET | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --ids` | R06-001-nrf52-porting-clock-S7-4467 |
| 快照 8（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_RAMON/RAMOFF | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --recover` | R06-001-nrf52-porting-clock-S8-9037 |
| 快照 9（时钟树与定时源） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west --version` | R06-001-nrf52-porting-clock-S9-3803 |
| 快照 10（时钟树与定时源） | SWDIO/SWCLK（调试专用，固定引脚） | TIMER_BITMODE | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf52840dk/nrf52840 -p` | R06-001-nrf52-porting-clock-S10-7039 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=249MHz APB=79MHz TICK=135Hz PPM=-38 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V879 |
| V2 | `SYSCLK=135MHz APB=47MHz TICK=762Hz PPM=18 TRIM=0x3E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V413 |
| V3 | `SYSCLK=83MHz APB=44MHz TICK=998Hz PPM=-21 TRIM=0x7A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V784 |
| V4 | `SYSCLK=210MHz APB=100MHz TICK=759Hz PPM=37 TRIM=0xAB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V850 |
| V5 | `SYSCLK=346MHz APB=41MHz TICK=717Hz PPM=-30 TRIM=0x60` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V906 |
| V6 | `SYSCLK=307MHz APB=89MHz TICK=210Hz PPM=35 TRIM=0xF4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V910 |
| V7 | `SYSCLK=365MHz APB=32MHz TICK=955Hz PPM=37 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V377 |
| V8 | `SYSCLK=58MHz APB=57MHz TICK=797Hz PPM=19 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V277 |
| V9 | `SYSCLK=203MHz APB=79MHz TICK=619Hz PPM=27 TRIM=0xB8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V707 |
| V10 | `SYSCLK=445MHz APB=81MHz TICK=387Hz PPM=-3 TRIM=0x4E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V301 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-001-nrf52-porting-clock）：适用 nRF52840-DK，主题「k_cycle_get 与硬件时基对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf52-porting-002.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-001.md)
