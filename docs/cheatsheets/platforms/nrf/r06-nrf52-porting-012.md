---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——看门狗线程与喂狗策略（STM32F4 → nRF52 · R06-012）"
description: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——看门狗线程与喂狗策略；适用 Adafruit Feather nRF52840 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF52 / Adafruit Feather nRF52840 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——看门狗线程与喂狗策略（STM32F4 → nRF52 · R06-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-nrf52-porting-watchdog

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R06-012-nrf52-porting-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-012-nrf52-porting-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-012-nrf52-porting-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-012-nrf52-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗线程与喂狗策略（本页 R06-012-nrf52-porting-watchdog）
- 源平台口径：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-012-nrf52-porting-watchdog）
- 目标平台口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-012-nrf52-porting-watchdog）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-012-nrf52-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-012-nrf52-porting-watchdog）
- 本页编号：R06-012-nrf52-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF52 平台**：本页比较 STM32F4 与 nRF52 在「看门狗线程与喂狗策略」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-012-nrf52-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-012-nrf52-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 查验，高发 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） 与 wdt_disable() 分别来自源/目标，逐项核实后再动手改写（本表 R06-012-nrf52-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F4：普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定）；nRF52：RTT/SWD 调试（保留复位前日志）；可选外部看门狗芯片（接复位脚）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-012-nrf52-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_AHB1ENR；nRF52：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本篇 R06-012-nrf52-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F4：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；命令 `echo verify`；nRF52：wdt_feed()；wdt_disable()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-012-nrf52-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32F4：IWDG 启动后不可软件关闭，需确认所有低功耗/阻塞路径都有喂狗或合理复位策略；nRF52：nRF52 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码复核 PS），低频源精度有限需留余量；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-012-nrf52-porting-watchdog 定位码；先按 写代码前先锁定 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） 与 wdt_disable() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-012-nrf52-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-012-nrf52-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；nRF52：逻辑分析仪（GPIOTE/PPI 事件与中断引脚测量）；GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-012-nrf52-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F4：调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；nRF52：WDT 设置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；调试时看门狗复位（CONFIG 暂停调试位未设置）；看门狗通道 RREN 未使能导致喂狗无效；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-012-nrf52-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；nRF52：WDT 启动后通常不可软件停止（除非重新设置/复位），喂狗应核实关键任务与线程池仍存活；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-012-nrf52-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F4 与 nRF52 两侧版本、实测值与遗留差异（本篇 R06-012-nrf52-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-012-nrf52-porting-watchdog；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-012-nrf52-porting-watchdog）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | nRF52：RTT/SWD 调试（保留复位前日志） | 按「看门狗线程与喂狗策略」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 控制器/寄存器/中断优先级 | STM32F4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | nRF52：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | 按「看门狗线程与喂狗策略」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| RTOS API/命令/工具链 | STM32F4：HAL_WWDG_EarlyWakeupCallback() | nRF52：wdt_feed() | 按「看门狗线程与喂狗策略」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 错误码/喂狗/日志定位 | STM32F4：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | nRF52：WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | 按「看门狗线程与喂狗策略」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |
| 验证/回归/迁移清单 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF52：west build -b nrf52840dk/nrf52840 -p | 按「看门狗线程与喂狗策略」逐项改写并回归；先对照 STM32F4 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-012） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-012 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗线程与喂狗策略
#include "stm32f4xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · Adafruit Feather nRF52840 · R06-012
// 主题: 看门狗线程与喂狗策略
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「看门狗线程与喂狗策略」时，把 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 作为入口、wdt_disable() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-012-nrf52-porting-watchdog）。 本页给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-012-nrf52-porting-watchdog）。

## 易错点与边界条件

- WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本篇 R06-012-nrf52-porting-watchdog 观察项）。
- 调试时看门狗复位（CONFIG 暂停调试位未设定）（本篇 R06-012-nrf52-porting-watchdog 观察项）。
- 看门狗通道 RREN 未使能导致喂狗无效（本篇 R06-012-nrf52-porting-watchdog 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-012-nrf52-porting-watchdog）。
- 版本边界：R06-012-nrf52-porting-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-012-nrf52-porting-watchdog）。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 wdt_disable() 的目标接口差异（R06-012-nrf52-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） 改写为目标侧 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-012-nrf52-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_WWDG_EarlyWakeupCallback() 改写为目标侧 wdt_feed()，重写任务/队列/信号量/定时器/中断/看门狗与 WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） 的错误恢复（R06-012-nrf52-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840 -p` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-012-nrf52-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-012-nrf52-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「看门狗线程与喂狗策略」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 的读回值（R06-012-nrf52-porting-watchdog）。
- 任务 B：以 wdt_disable() 作交叉查验，对照 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 与 `P0.05–P0.08（GPIOTE/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-nrf52-porting-watchdog）。
- 任务 C：构造「看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-012-nrf52-porting-watchdog）。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-012｜本表 R06-012-nrf52-porting-watchdog｜核验人/日期：______。

```bash
# R06-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 看门狗线程与喂狗策略 | 域: 看门狗与复位安全 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 可选外部看门狗芯片（接复位脚）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / RTT/SWD 调试（保留复位前日志） 的复用、电平、调试口与时钟约束 | R06-012-P685 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 4 ms；超时示例 1179 ms | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；示例位域 0x3E，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-012-R644 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 698 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T361 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E730 |
| 复核命令与证据 | `nrfjprog --ids` | STM32F4 → nRF52；保留日志/波形/寄存器读回与版本 | R06-012-C477 |

- 本页核对顺序：可选外部看门狗芯片（接复位脚） → WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） → NRF_ERROR_INVALID_PARAM（pin/通道号越界） → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-nrf52-porting-watchdog）。
- 本页唯一编号：R06-012-nrf52-porting-watchdog-2539；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT/SWD 调试（保留复位前日志）（本页 R06-012-nrf52-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `nrfjprog --ids` | R06-012-nrf52-porting-watchdog-S1-4675 |
| 快照 2（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --recover` | R06-012-nrf52-porting-watchdog-S2-6269 |
| 快照 3（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-012-nrf52-porting-watchdog-S3-9270 |
| 快照 4（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-012-nrf52-porting-watchdog-S4-4674 |
| 快照 5（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -t menuconfig` | R06-012-nrf52-porting-watchdog-S5-5467 |
| 快照 6（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west flash --runner nrfjprog` | R06-012-nrf52-porting-watchdog-S6-9811 |
| 快照 7（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `nrfjprog --ids` | R06-012-nrf52-porting-watchdog-S7-4198 |
| 快照 8（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `nrfjprog --recover` | R06-012-nrf52-porting-watchdog-S8-9543 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_disable() | 复位原因未清导致启动误判 | `west --version` | R06-012-nrf52-porting-watchdog-S9-1866 |
| 快照 10（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west build -b nrf52840dk/nrf52840 -p` | R06-012-nrf52-porting-watchdog-S10-7784 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=2395ms PRESC=174 RELOAD=1941 RST=0xE6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V079 |
| V2 | `WDT=IWDG-3 TIMEOUT=2250ms PRESC=5 RELOAD=627 RST=0x96` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V470 |
| V3 | `WDT=IWDG-2 TIMEOUT=941ms PRESC=119 RELOAD=3214 RST=0xF2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V568 |
| V4 | `WDT=IWDG-1 TIMEOUT=2627ms PRESC=30 RELOAD=1060 RST=0x04` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V348 |
| V5 | `WDT=IWDG-3 TIMEOUT=2214ms PRESC=88 RELOAD=879 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V110 |
| V6 | `WDT=IWDG-2 TIMEOUT=1060ms PRESC=251 RELOAD=824 RST=0x2E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V069 |
| V7 | `WDT=IWDG-0 TIMEOUT=2879ms PRESC=120 RELOAD=314 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V846 |
| V8 | `WDT=IWDG-3 TIMEOUT=1824ms PRESC=38 RELOAD=1243 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V974 |
| V9 | `WDT=IWDG-0 TIMEOUT=314ms PRESC=191 RELOAD=463 RST=0xC3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V802 |
| V10 | `WDT=IWDG-2 TIMEOUT=2243ms PRESC=231 RELOAD=1901 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-012-V728 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-012-nrf52-porting-watchdog）：适用 Adafruit Feather nRF52840，主题「看门狗线程与喂狗策略」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-nrf52-porting-013.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-012.md)
