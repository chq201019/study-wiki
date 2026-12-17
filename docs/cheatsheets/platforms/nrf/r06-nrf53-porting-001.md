---
title: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——独立看门狗 IWDG 超时计算（STM32F4 → nRF5340 · R06-001）"
description: "nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——独立看门狗 IWDG 超时计算；适用 nRF5340 Audio DK 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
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
series: "nrf53"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF5340 / nRF5340 Audio DK / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——独立看门狗 IWDG 超时计算（STM32F4 → nRF5340 · R06-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-nrf53-porting-watchdog

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R06-001-nrf53-porting-watchdog）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-001-nrf53-porting-watchdog）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-001-nrf53-porting-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-001-nrf53-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：独立看门狗 IWDG 超时计算（本页 R06-001-nrf53-porting-watchdog）
- 源平台口径：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-nrf53-porting-watchdog）
- 目标平台口径：nRF5340 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-001-nrf53-porting-watchdog）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R06-001-nrf53-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-001-nrf53-porting-watchdog）
- 本页编号：R06-001-nrf53-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF5340 平台**：本页比较 STM32F4 与 nRF5340 在「独立看门狗 IWDG 超时计算」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-nrf53-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-nrf53-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设定）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 nrf_power_resetreas_get() / clear()（复位原因） 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-nrf53-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F4：普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）；nRF5340：RTT/SWD 调试（保留复位前日志）；可选外部看门狗芯片（接复位脚）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-nrf53-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_AHB1ENR；nRF5340：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本表 R06-001-nrf53-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F4：HAL_WWDG_Refresh()；HAL_WWDG_EarlyWakeupCallback()；命令 `echo verify`；nRF5340：k_work_submit()（喂狗任务/延迟处理）；nrf_power_resetreas_get() / clear()（复位原因）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-001-nrf53-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；nRF5340：复位后获取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-001-nrf53-porting-watchdog 定位码；先按 实板复验重点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 nrf_power_resetreas_get() / clear()（复位原因） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-nrf53-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-nrf53-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；nRF5340：按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-nrf53-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F4：调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-001-nrf53-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：复位后获取 RCC->CSR 标志并清除，记录复位原因；nRF5340：nRF5340 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码复核 PS），低频源精度有限需留余量；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-nrf53-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 nRF5340 两侧版本、实测值与遗留差异（本表 R06-001-nrf53-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-nrf53-porting-watchdog；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-nrf53-porting-watchdog）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | nRF5340：RTT/SWD 调试（保留复位前日志） | 按「独立看门狗 IWDG 超时计算」逐项改写并回归；先对照 STM32F4 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | nRF5340：WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | 按「独立看门狗 IWDG 超时计算」逐项改写并回归；先对照 STM32F4 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F4：HAL_WWDG_Refresh() | nRF5340：k_work_submit()（喂狗任务/延迟处理） | 按「独立看门狗 IWDG 超时计算」逐项改写并回归；先对照 STM32F4 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F4：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | 按「独立看门狗 IWDG 超时计算」逐项改写并回归；先对照 STM32F4 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | nRF5340：west flash --runner nrfjprog | 按「独立看门狗 IWDG 超时计算」逐项改写并回归；先对照 STM32F4 与 nRF5340 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 独立看门狗 IWDG 超时计算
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340 Audio DK · R06-001
// 主题: 独立看门狗 IWDG 超时计算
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

围绕 nRF5340 的「独立看门狗 IWDG 超时计算」，先在实板或仿真中复验 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS），再对照 nrf_power_resetreas_get() / clear()（复位原因） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-001-nrf53-porting-watchdog）。 本页给出从 STM32F4 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-nrf53-porting-watchdog）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-001-nrf53-porting-watchdog 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-001-nrf53-porting-watchdog 观察项）。
- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本篇 R06-001-nrf53-porting-watchdog 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-001-nrf53-porting-watchdog）。
- 版本边界：R06-001-nrf53-porting-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-nrf53-porting-watchdog）。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） 与 nrf_power_resetreas_get() / clear()（复位原因） 的目标接口差异（R06-001-nrf53-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） 改写为目标侧 WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-nrf53-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_WWDG_Refresh() 改写为目标侧 k_work_submit()（喂狗任务/延迟处理），重写任务/队列/信号量/定时器/中断/看门狗与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 的错误恢复（R06-001-nrf53-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-nrf53-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-001-nrf53-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（nRF5340 Audio DK）：围绕「独立看门狗 IWDG 超时计算」在 WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） 上搭建最小测试，记录 `west --version` 的输出，并复核 `WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）` 的读回值（R06-001-nrf53-porting-watchdog）。
- 任务 B：以 nrf_power_resetreas_get() / clear()（复位原因） 作交叉排查，对照 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 与 `P0.09/P0.10（NFC 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-nrf53-porting-watchdog）。
- 任务 C：构造「复位原因未清导致启动误判」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-001-nrf53-porting-watchdog）。
- 验收记录：型号 nRF5340 Audio DK｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-nrf53-porting-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 独立看门狗 IWDG 超时计算 | 域: 看门狗与复位安全 | 焦点: WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 可选外部看门狗芯片（接复位脚）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） / RTT/SWD 调试（保留复位前日志） 的复用、电平、调试口与时钟约束 | R06-001-P009 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 3 ms；超时示例 2809 ms | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；示例位域 0x5F，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R518 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1929 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T490 |
| 保护/恢复与错误项 | 错误示例：调试时看门狗复位（CONFIG 暂停调试位未配置）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E726 |
| 复核命令与证据 | `west --version` | STM32F4 → nRF5340；保留日志/波形/寄存器读回与版本 | R06-001-C902 |

- 本页核对顺序：可选外部看门狗芯片（接复位脚） → WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） → 调试时看门狗复位（CONFIG 暂停调试位未配置） → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-nrf53-porting-watchdog）。
- 本页唯一编号：R06-001-nrf53-porting-watchdog-9161；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT/SWD 调试（保留复位前日志）（本页 R06-001-nrf53-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west --version` | R06-001-nrf53-porting-watchdog-S1-3720 |
| 快照 2（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf53-porting-watchdog-S2-8684 |
| 快照 3（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -t menuconfig` | R06-001-nrf53-porting-watchdog-S3-5736 |
| 快照 4（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west flash --runner nrfjprog` | R06-001-nrf53-porting-watchdog-S4-9826 |
| 快照 5（看门狗与复位安全） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --ids` | R06-001-nrf53-porting-watchdog-S5-8796 |
| 快照 6（看门狗与复位安全） | P0.04–P0.07（普通 IO/DK LED 按键） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-001-nrf53-porting-watchdog-S6-4588 |
| 快照 7（看门狗与复位安全） | P0.09/P0.10（NFC 复用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-001-nrf53-porting-watchdog-S7-0583 |
| 快照 8（看门狗与复位安全） | P0.11–P0.16（GPIOTE/普通 IO） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-nrf53-porting-watchdog-S8-0444 |
| 快照 9（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -t menuconfig` | R06-001-nrf53-porting-watchdog-S9-8697 |
| 快照 10（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west flash --runner nrfjprog` | R06-001-nrf53-porting-watchdog-S10-8141 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=219ms PRESC=56 RELOAD=1237 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V311 |
| V2 | `WDT=IWDG-3 TIMEOUT=2696ms PRESC=17 RELOAD=1951 RST=0x6E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V345 |
| V3 | `WDT=IWDG-0 TIMEOUT=2237ms PRESC=31 RELOAD=3817 RST=0xA0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V304 |
| V4 | `WDT=IWDG-1 TIMEOUT=1951ms PRESC=177 RELOAD=3406 RST=0x14` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V108 |
| V5 | `WDT=IWDG-3 TIMEOUT=2817ms PRESC=126 RELOAD=1459 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V953 |
| V6 | `WDT=IWDG-1 TIMEOUT=2406ms PRESC=223 RELOAD=1934 RST=0xD0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V407 |
| V7 | `WDT=IWDG-2 TIMEOUT=1459ms PRESC=90 RELOAD=1094 RST=0xE9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V783 |
| V8 | `WDT=IWDG-3 TIMEOUT=2934ms PRESC=242 RELOAD=3659 RST=0x9E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V423 |
| V9 | `WDT=IWDG-2 TIMEOUT=1094ms PRESC=63 RELOAD=2427 RST=0x04` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V944 |
| V10 | `WDT=IWDG-2 TIMEOUT=1659ms PRESC=43 RELOAD=1054 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V865 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-001-nrf53-porting-watchdog）：适用 nRF5340 Audio DK，主题「独立看门狗 IWDG 超时计算」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-nrf53-porting-002.md)
- [上一轮同类速查表 R05](./r05-nrf53-porting-001.md)
