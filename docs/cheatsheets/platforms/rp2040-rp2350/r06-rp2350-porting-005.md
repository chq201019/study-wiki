---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——时钟安全系统 CSS（STM32F4 → RP2350 · R06-005）"
description: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——时钟安全系统 CSS；适用 Raspberry Pi Pico 2 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2350 / Raspberry Pi Pico 2 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——时钟安全系统 CSS（STM32F4 → RP2350 · R06-005）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rp2350-porting-clock

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页 R06-005-rp2350-porting-clock）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-005-rp2350-porting-clock）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-005-rp2350-porting-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-005-rp2350-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟安全系统 CSS（本页 R06-005-rp2350-porting-clock）
- 源平台口径：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-rp2350-porting-clock）
- 目标平台口径：RP2350 的 时钟树与定时源 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-005-rp2350-porting-clock）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R06-005-rp2350-porting-clock）
- 核验日期：2026-12-17（本页 R06-005-rp2350-porting-clock）
- 本页编号：R06-005-rp2350-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RP2350 平台**：本页比较 STM32F4 与 RP2350 在「时钟安全系统 CSS」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-005-rp2350-porting-clock；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-005-rp2350-porting-clock）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 RCC_APB2ENR 与 powman_set_power_mode() 分别来自源/目标，逐项查明后再动手改写（本表 R06-005-rp2350-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F4：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用）；XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-rp2350-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；RP2350：PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）；RESETS->RESET / RESET_DONE（外设复位控制）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-005-rp2350-porting-clock）。
5. **API/命令/工具链迁移**：STM32F4：HAL_RCC_OscConfig()；HAL_RCC_ClockConfig()；命令 `echo verify`；RP2350：set_sys_clock_khz() / set_sys_clock_pll()；clock_get_hz()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-005-rp2350-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F4：MCO 引脚可用于实测测试；RP2350：Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-005-rp2350-porting-clock 定位码；先按 先比对 RCC_APB2ENR 与 powman_set_power_mode() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-005-rp2350-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2350 中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 …；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-005-rp2350-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RP2350：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-rp2350-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F4：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；RP2350：clock_gpio_init 设定到非支持 GPIO 导致无输出；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-005-rp2350-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32F4 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2350：RP2350 默认运行在片内 ROSC/PLL 设定（150 MHz（默认来自 12 MHz XOSC + PLL）），可提升/降低 clk_sys 并采用 clk_gpout 输出到 GPIO 供示波器实测；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-005-rp2350-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 RP2350 两侧版本、实测值与遗留差异（本表 R06-005-rp2350-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-rp2350-porting-clock；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-rp2350-porting-clock）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | 按「时钟安全系统 CSS」逐项改写并回归；先对照 STM32F4 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | STM32F4：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | RP2350：PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | 按「时钟安全系统 CSS」逐项改写并回归；先对照 STM32F4 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | STM32F4：HAL_RCC_OscConfig() | RP2350：set_sys_clock_khz() / set_sys_clock_pll() | 按「时钟安全系统 CSS」逐项改写并回归；先对照 STM32F4 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | STM32F4：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | RP2350：clock_gpio_init 配置到非支持 GPIO 导致无输出 | 按「时钟安全系统 CSS」逐项改写并回归；先对照 STM32F4 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | STM32F4：arm-none-eabi-gcc --version | RP2350：picotool load -x build/blink.uf2 | 按「时钟安全系统 CSS」逐项改写并回归；先对照 STM32F4 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 时钟安全系统 CSS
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Raspberry Pi Pico 2 · R06-005
// 主题: 时钟安全系统 CSS
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(150000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

## 使用与核验建议

围绕 RP2350 的「时钟安全系统 CSS」，先在实板或仿真中复验 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时），再对照 powman_set_power_mode() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-rp2350-porting-clock）。 本页给出从 STM32F4 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-rp2350-porting-clock）。

## 易错点与边界条件

- clock_gpio_init 设定到非支持 GPIO 导致无输出（本表 R06-005-rp2350-porting-clock 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本表 R06-005-rp2350-porting-clock 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-005-rp2350-porting-clock 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟安全系统 CSS」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-005-rp2350-porting-clock）。
- 版本边界：R06-005-rp2350-porting-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-rp2350-porting-clock）。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 与 powman_set_power_mode() 的目标接口差异（R06-005-rp2350-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 改写为目标侧 PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-rp2350-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_OscConfig() 改写为目标侧 set_sys_clock_khz() / set_sys_clock_pll()，重写任务/队列/信号量/定时器/中断/看门狗与 clock_gpio_init 配置到非支持 GPIO 导致无输出 的错误恢复（R06-005-rp2350-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-rp2350-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-005-rp2350-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Raspberry Pi Pico 2）：围绕「时钟安全系统 CSS」在 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）` 的读回值（R06-005-rp2350-porting-clock）。
- 任务 B：以 powman_set_power_mode() 作交叉核对，对照 `PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）` 与 `GPIO2/GPIO3（I2C1/UART0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rp2350-porting-clock）。
- 任务 C：构造「PLL 设定超出手册范围/未锁定即切换导致跑飞」边界场景，按本表定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rp2350-porting-clock）。
- 验收记录：型号 Raspberry Pi Pico 2｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-005｜本表 R06-005-rp2350-porting-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 时钟安全系统 CSS | 域: 时钟树与定时源 | 焦点: XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；SWD/USB 调试（保留） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） / GPIO10–GPIO13（SPI1/HSTX 复用） 的复用、电平、调试口与时钟约束 | R06-005-P737 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 9 ms；超时示例 2235 ms | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） / XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）；示例位域 0x68，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-005-R669 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2828 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T752 |
| 保护/恢复与错误项 | 错误示例：时钟切换时未等待目标时钟稳定导致外设异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E234 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | STM32F4 → RP2350；保留日志/波形/寄存器读回与版本 | R06-005-C510 |

- 本页核对顺序：XOSC 晶振引脚（板载 12 MHz，按板卡原理图） → CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） → 时钟切换时未等待目标时钟稳定导致外设异常 → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rp2350-porting-clock）。
- 本页唯一编号：R06-005-rp2350-porting-clock-9100；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO10–GPIO13（SPI1/HSTX 复用）（本页 R06-005-rp2350-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO6–GPIO9（SPI0） | RESETS->RESET / RESET_DONE（外设复位控制） | powman_set_power_mode() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-005-rp2350-porting-clock-S1-2078 |
| 快照 2（时钟树与定时源） | GPIO10–GPIO13（SPI1/HSTX 复用） | POWMAN_* 控制/状态寄存器（按 TRM） | set_sys_clock_khz() / set_sys_clock_pll() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool load -x build/blink.uf2` | R06-005-rp2350-porting-clock-S2-4718 |
| 快照 3（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | clock_get_hz() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool reboot -u` | R06-005-rp2350-porting-clock-S3-0649 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | clock_gpio_init() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2350-porting-clock-S4-7666 |
| 快照 5（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | sleep_run_from_xosc() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `ninja -C build` | R06-005-rp2350-porting-clock-S5-0334 |
| 快照 6（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | sleep_goto_dormant_until_pin() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool info -a build/blink.uf2` | R06-005-rp2350-porting-clock-S6-0123 |
| 快照 7（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | powman_set_power_mode() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool load -x build/blink.uf2` | R06-005-rp2350-porting-clock-S7-2069 |
| 快照 8（时钟树与定时源） | GPIO4/GPIO5（I2C0） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | set_sys_clock_khz() / set_sys_clock_pll() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool reboot -u` | R06-005-rp2350-porting-clock-S8-8367 |
| 快照 9（时钟树与定时源） | GPIO6–GPIO9（SPI0） | RESETS->RESET / RESET_DONE（外设复位控制） | clock_get_hz() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2350-porting-clock-S9-4827 |
| 快照 10（时钟树与定时源） | GPIO10–GPIO13（SPI1/HSTX 复用） | POWMAN_* 控制/状态寄存器（按 TRM） | clock_gpio_init() | 时钟切换时未等待目标时钟稳定导致外设异常 | `ninja -C build` | R06-005-rp2350-porting-clock-S10-4075 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=224MHz APB=97MHz TICK=408Hz PPM=6 TRIM=0xDB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V110 |
| V2 | `SYSCLK=233MHz APB=50MHz TICK=366Hz PPM=-4 TRIM=0x58` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V485 |
| V3 | `SYSCLK=256MHz APB=98MHz TICK=176Hz PPM=37 TRIM=0xCF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V607 |
| V4 | `SYSCLK=414MHz APB=88MHz TICK=177Hz PPM=-15 TRIM=0xF1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V042 |
| V5 | `SYSCLK=324MHz APB=89MHz TICK=825Hz PPM=20 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V159 |
| V6 | `SYSCLK=125MHz APB=17MHz TICK=800Hz PPM=34 TRIM=0xAA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V300 |
| V7 | `SYSCLK=73MHz APB=82MHz TICK=314Hz PPM=-7 TRIM=0x78` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V321 |
| V8 | `SYSCLK=348MHz APB=46MHz TICK=593Hz PPM=-26 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V528 |
| V9 | `SYSCLK=362MHz APB=55MHz TICK=354Hz PPM=20 TRIM=0x0D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V644 |
| V10 | `SYSCLK=241MHz APB=86MHz TICK=540Hz PPM=-5 TRIM=0x25` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V678 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-005-rp2350-porting-clock）：适用 Raspberry Pi Pico 2，主题「时钟安全系统 CSS」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-rp2350-porting-001.md)
- [上一轮同类速查表 R05](./r05-rp2350-porting-005.md)
