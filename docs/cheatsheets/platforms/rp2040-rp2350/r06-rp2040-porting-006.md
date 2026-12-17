---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——看门狗状态查询与复位原因（STM32F4 → RP2040 · R06-006）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——看门狗状态查询与复位原因；适用 Adafruit Feather RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2040 / Adafruit Feather RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——看门狗状态查询与复位原因（STM32F4 → RP2040 · R06-006）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rp2040-porting-watchdog

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R06-006-rp2040-porting-watchdog）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-006-rp2040-porting-watchdog）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-006-rp2040-porting-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-006-rp2040-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗状态查询与复位原因（本页 R06-006-rp2040-porting-watchdog）
- 源平台口径：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-006-rp2040-porting-watchdog）
- 目标平台口径：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-006-rp2040-porting-watchdog）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R06-006-rp2040-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-006-rp2040-porting-watchdog）
- 本页编号：R06-006-rp2040-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RP2040 平台**：本页比较 STM32F4 与 RP2040 在「看门狗状态查询与复位原因」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-006-rp2040-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-006-rp2040-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 RCC_APB1ENR 与 panic: ...（assert/内存越界） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-006-rp2040-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；RP2040：SWDIO/SWCLK（SWD 调试）；3V3/VSYS/VBUS/GND（电源）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-006-rp2040-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；RP2040：WATCHDOG->LOAD（重载值，24-bit 递减）；WATCHDOG->REASON（上次复位原因位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-006-rp2040-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；__HAL_RCC_CLEAR_RESET_FLAGS()；命令 `echo verify`；RP2040：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）；watchdog_reboot()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-006-rp2040-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；RP2040：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必测试不冻结场景；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-006-rp2040-porting-watchdog 定位码；先按 评审与测试时重点看 RCC_APB1ENR 与 panic: ...（assert/内存越界） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-006-rp2040-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-006-rp2040-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-006-rp2040-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）；看门狗重载值/时钟分频算错导致超时偏离预期；看门狗复位后未读出/清除 REASON 导致误判启动原因；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-006-rp2040-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：复位后读出 RCC->CSR 标志并清除，记录复位原因；RP2040：复位后读出 WATCHDOG->REASON 并记录；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-006-rp2040-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-006-rp2040-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-006-rp2040-porting-watchdog；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-006-rp2040-porting-watchdog）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | RP2040：SWDIO/SWCLK（SWD 调试） | 按「看门狗状态查询与复位原因」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | STM32F4：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | RP2040：WATCHDOG->LOAD（重载值，24-bit 递减） | 按「看门狗状态查询与复位原因」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | RP2040：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 按「看门狗状态查询与复位原因」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | 按「看门狗状态查询与复位原因」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | STM32F4：cmake --build build --target firmware | RP2040：picotool info -a build/blink.uf2 | 按「看门狗状态查询与复位原因」逐项改写并回归；先对照 STM32F4 与 RP2040 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-006 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗状态查询与复位原因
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Adafruit Feather RP2040 · R06-006
// 主题: 看门狗状态查询与复位原因
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2040 的「看门狗状态查询与复位原因」核对清单查验 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 panic: ...（assert/内存越界），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-006-rp2040-porting-watchdog）。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-rp2040-porting-watchdog）。

## 易错点与边界条件

- 调试时看门狗仍复位（PAUSE_DBG0/1 未设定或调试器不暂停）（本表 R06-006-rp2040-porting-watchdog 观察项）。
- 看门狗重载值/时钟分频算错导致超时偏离预期（本篇 R06-006-rp2040-porting-watchdog 观察项）。
- 看门狗复位后未读出/清除 REASON 导致误判启动原因（本表 R06-006-rp2040-porting-watchdog 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗状态查询与复位原因」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-006-rp2040-porting-watchdog）。
- 版本边界：R06-006-rp2040-porting-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-rp2040-porting-watchdog）。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 panic: ...（assert/内存越界） 的目标接口差异（R06-006-rp2040-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 改写为目标侧 WATCHDOG->LOAD（重载值，24-bit 递减），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-rp2040-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) 改写为目标侧 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问），重写任务/队列/信号量/定时器/中断/看门狗与 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） 的错误恢复（R06-006-rp2040-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-rp2040-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-006-rp2040-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Adafruit Feather RP2040）：围绕「看门狗状态查询与复位原因」在 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `WATCHDOG->LOAD（重载值，24-bit 递减）` 的读回值（R06-006-rp2040-porting-watchdog）。
- 任务 B：以 panic: ...（assert/内存越界） 作交叉排查，对照 `WATCHDOG->REASON（上次复位原因位）` 与 `外部看门狗芯片（可选，接 RUN/复位脚）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rp2040-porting-watchdog）。
- 任务 C：构造「看门狗复位（喂狗任务被高优先级任务饿死或阻塞）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rp2040-porting-watchdog）。
- 验收记录：型号 Adafruit Feather RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-006｜本表 R06-006-rp2040-porting-watchdog｜核验人/日期：______。

```bash
# R06-006 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 看门狗状态查询与复位原因 | 域: 看门狗与复位安全 | 焦点: WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留看门狗复位前的日志）；外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） / SWDIO/SWCLK（SWD 调试） 的复用、电平、调试口与时钟约束 | R06-006-P440 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 12 ms；超时示例 1497 ms | WATCHDOG->LOAD（重载值，24-bit 递减） / WATCHDOG->TICK（tick 生成与分频）；示例位域 0x31，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-006-R819 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 327 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T250 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E944 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | STM32F4 → RP2040；保留日志/波形/寄存器读回与版本 | R06-006-C947 |

- 本页核对顺序：调试串口/USB（保留看门狗复位前的日志） → WATCHDOG->LOAD（重载值，24-bit 递减） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rp2040-porting-watchdog）。
- 本页唯一编号：R06-006-rp2040-porting-watchdog-8269；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK（SWD 调试）（本页 R06-006-rp2040-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-rp2040-porting-watchdog-S1-0338 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-rp2040-porting-watchdog-S2-7600 |
| 快照 3（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-006-rp2040-porting-watchdog-S3-0969 |
| 快照 4（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-006-rp2040-porting-watchdog-S4-2464 |
| 快照 5（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-006-rp2040-porting-watchdog-S5-3298 |
| 快照 6（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-006-rp2040-porting-watchdog-S6-5250 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-006-rp2040-porting-watchdog-S7-5531 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-rp2040-porting-watchdog-S8-3082 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_reboot() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `ninja -C build` | R06-006-rp2040-porting-watchdog-S9-5296 |
| 快照 10（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_get_reason() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-006-rp2040-porting-watchdog-S10-2326 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1607ms PRESC=67 RELOAD=3150 RST=0x51` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V028 |
| V2 | `WDT=IWDG-3 TIMEOUT=3079ms PRESC=174 RELOAD=3235 RST=0x06` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V501 |
| V3 | `WDT=IWDG-3 TIMEOUT=150ms PRESC=59 RELOAD=2198 RST=0xE1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V081 |
| V4 | `WDT=IWDG-2 TIMEOUT=1235ms PRESC=110 RELOAD=136 RST=0x5E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V844 |
| V5 | `WDT=IWDG-3 TIMEOUT=2198ms PRESC=196 RELOAD=3090 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V295 |
| V6 | `WDT=IWDG-2 TIMEOUT=136ms PRESC=62 RELOAD=3378 RST=0x90` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V766 |
| V7 | `WDT=IWDG-0 TIMEOUT=2090ms PRESC=106 RELOAD=184 RST=0xFD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V353 |
| V8 | `WDT=IWDG-2 TIMEOUT=1378ms PRESC=156 RELOAD=1534 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V047 |
| V9 | `WDT=IWDG-2 TIMEOUT=2184ms PRESC=230 RELOAD=838 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V504 |
| V10 | `WDT=IWDG-0 TIMEOUT=2534ms PRESC=118 RELOAD=3279 RST=0x38` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V823 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-006-rp2040-porting-watchdog）：适用 Adafruit Feather RP2040，主题「看门狗状态查询与复位原因」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rp2040-porting-007.md)
- [上一轮同类速查表 R05](./r05-rp2040-porting-006.md)
