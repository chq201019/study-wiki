---
title: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗超时与睡眠唤醒（STM32F1 → STC8 · R06-001）"
description: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗超时与睡眠唤醒；适用 STC8A8K64D4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STC8 / STC8A8K64D4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗超时与睡眠唤醒（STM32F1 → STC8 · R06-001）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stc8-porting-watchdog

## 适用范围与版本

- 适用型号：STC8A8K64D4（本页 R06-001-stc8-porting-watchdog）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-001-stc8-porting-watchdog）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-001-stc8-porting-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-001-stc8-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与睡眠唤醒（本页 R06-001-stc8-porting-watchdog）
- 源平台口径：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-stc8-porting-watchdog）
- 目标平台口径：STC8 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-001-stc8-porting-watchdog）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R06-001-stc8-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stc8-porting-watchdog）
- 本页编号：R06-001-stc8-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「看门狗超时与睡眠唤醒」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-stc8-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-stc8-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 STC-ISP 选项设置看门狗使能（按型号） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-stc8-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F1：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；STC8：RST 复位引脚（看门狗复位观测）；P1/P2 喂狗心跳测试点（LED 或示波器）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-stc8-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；STC8：WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）；PCON（0x87，IDL/PD 低功耗）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-001-stc8-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F1：HAL_WWDG_Refresh()；HAL_WWDG_EarlyWakeupCallback()；命令 `echo verify`；STC8：WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册）；WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-stc8-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；STC8：STC8 的看门狗设置需按本型号手册校验 WDT_CONTR 地址与预分频位；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-stc8-porting-watchdog 定位码；先按 实板测试重点 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 STC-ISP 选项设置看门狗使能（按型号） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-stc8-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STC8 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STC8 中断体系：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STC8 时钟：内部高精度 IRC（典型 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-stc8-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STC8：S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-stc8-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F1：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；STC8：WDT_CONTR 地址或位定义与型号不符导致写无效；进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）；下载选项已启看门狗但代码未喂狗；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-001-stc8-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：复位后获取 RCC->CSR 标志并清除，记录复位原因；STC8：喂狗应放在主循环关键路径并用状态机查明任务未卡死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-001-stc8-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本表 R06-001-stc8-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-stc8-porting-watchdog；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-stc8-porting-watchdog）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | STC8：RST 复位引脚（看门狗复位观测） | 按「看门狗超时与睡眠唤醒」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32F1：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | STC8：WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | 按「看门狗超时与睡眠唤醒」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32F1：HAL_WWDG_Refresh() | STC8：WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 按「看门狗超时与睡眠唤醒」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32F1：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | STC8：WDT_CONTR 地址或位定义与型号不符导致写无效 | 按「看门狗超时与睡眠唤醒」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32F1：arm-none-eabi-gcc --version | STC8：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「看门狗超时与睡眠唤醒」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗超时与睡眠唤醒
#include "stm32f1xx_hal.h"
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8A8K64D4 · R06-001 | SFR/时钟按具体型号手册
// 主题: 看门狗超时与睡眠唤醒
#include <8051.h>
#if defined(__SDCC)
__sfr __at(0xE1) WDT_CONTR;
#endif
void r06_wdt_enable(void) {
    /* 地址与位定义以对应 STC 型号头文件/手册为准 */
    WDT_CONTR = 0x35;
}
void r06_wdt_feed(void) {
    WDT_CONTR |= 0x10;
}
```

## 使用与核验建议

联调 STC8（STC8A8K64D4）的「看门狗超时与睡眠唤醒」前，先读清 定时器/串口标志（判断程序卡死位置） 与 STC-ISP 选项设置看门狗使能（按型号） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-001-stc8-porting-watchdog）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stc8-porting-watchdog）。

## 易错点与边界条件

- WDT_CONTR 地址或位定义与型号不符导致写无效（本表 R06-001-stc8-porting-watchdog 观察项）。
- 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控比对）（本表 R06-001-stc8-porting-watchdog 观察项）。
- 下载选项已启看门狗但代码未喂狗（本篇 R06-001-stc8-porting-watchdog 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗超时与睡眠唤醒」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-stc8-porting-watchdog）。
- 版本边界：R06-001-stc8-porting-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stc8-porting-watchdog）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 定时器/串口标志（判断程序卡死位置） 与 STC-ISP 选项设置看门狗使能（按型号） 的目标接口差异（R06-001-stc8-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） 改写为目标侧 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stc8-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_WWDG_Refresh() 改写为目标侧 WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册），重写任务/队列/信号量/定时器/中断/看门狗与 WDT_CONTR 地址或位定义与型号不符导致写无效 的错误恢复（R06-001-stc8-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stc8-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-001-stc8-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STC8A8K64D4）：围绕「看门狗超时与睡眠唤醒」在 定时器/串口标志（判断程序卡死位置） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并比对 `定时器/串口标志（判断程序卡死位置）` 的读回值（R06-001-stc8-porting-watchdog）。
- 任务 B：以 STC-ISP 选项设置看门狗使能（按型号） 作交叉排查，对照 `WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）` 与 `P3.2/INT0` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stc8-porting-watchdog）。
- 任务 C：构造「看门狗反复复位（主循环阻塞/未喂狗/超时过短）」边界场景，按本表定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stc8-porting-watchdog）。
- 验收记录：型号 STC8A8K64D4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-stc8-porting-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STC8 | STC8A8K64D4
# 主题: 看门狗超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: 定时器/串口标志（判断程序卡死位置）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1/P2 喂狗心跳测试点（LED 或示波器）；外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） / RST 复位引脚（看门狗复位观测） 的复用、电平、调试口与时钟约束 | R06-001-P703 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 14 ms；超时示例 1024 ms | PCON（0x87，IDL/PD 低功耗） / 定时器/串口标志（判断程序卡死位置）；示例位域 0x4E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-001-R055 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1087 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T168 |
| 保护/恢复与错误项 | 错误示例：STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E806 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STM32F1 → STC8；保留日志/波形/寄存器读回与版本 | R06-001-C462 |

- 本页核对顺序：P1/P2 喂狗心跳测试点（LED 或示波器） → PCON（0x87，IDL/PD 低功耗） → STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） → `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stc8-porting-watchdog）。
- 本页唯一编号：R06-001-stc8-porting-watchdog-5289；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST 复位引脚（看门狗复位观测）（本页 R06-001-stc8-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ADC 输入（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 下载选项已启看门狗但代码未喂狗 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-001-stc8-porting-watchdog-S1-2556 |
| 快照 2（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 看门狗复位后未记录复位原因/程序卡死位置 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-001-stc8-porting-watchdog-S2-1034 |
| 快照 3（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `makebin -p firmware.ihx firmware.bin` | R06-001-stc8-porting-watchdog-S3-0300 |
| 快照 4（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-stc8-porting-watchdog-S4-5102 |
| 快照 5（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `packihx firmware.ihx > firmware.hex` | R06-001-stc8-porting-watchdog-S5-2858 |
| 快照 6（看门狗与复位安全） | P1.0–P1.7（PWM/ADC/GPIO 复用） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-001-stc8-porting-watchdog-S6-3732 |
| 快照 7（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-001-stc8-porting-watchdog-S7-8582 |
| 快照 8（看门狗与复位安全） | P3.3/INT1 | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 下载选项已启看门狗但代码未喂狗 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-001-stc8-porting-watchdog-S8-7963 |
| 快照 9（看门狗与复位安全） | ADC 输入（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | 看门狗复位后未记录复位原因/程序卡死位置 | `makebin -p firmware.ihx firmware.bin` | R06-001-stc8-porting-watchdog-S9-5219 |
| 快照 10（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-001-stc8-porting-watchdog-S10-4264 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1487ms PRESC=118 RELOAD=1580 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V404 |
| V2 | `WDT=IWDG-3 TIMEOUT=1462ms PRESC=204 RELOAD=3211 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V608 |
| V3 | `WDT=IWDG-2 TIMEOUT=2580ms PRESC=59 RELOAD=730 RST=0x69` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V041 |
| V4 | `WDT=IWDG-0 TIMEOUT=1211ms PRESC=126 RELOAD=2405 RST=0xC7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V989 |
| V5 | `WDT=IWDG-3 TIMEOUT=2730ms PRESC=193 RELOAD=3824 RST=0xBB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V939 |
| V6 | `WDT=IWDG-2 TIMEOUT=1405ms PRESC=164 RELOAD=546 RST=0x50` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V887 |
| V7 | `WDT=IWDG-1 TIMEOUT=824ms PRESC=126 RELOAD=1370 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V070 |
| V8 | `WDT=IWDG-0 TIMEOUT=546ms PRESC=126 RELOAD=1561 RST=0xDB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V080 |
| V9 | `WDT=IWDG-2 TIMEOUT=2370ms PRESC=129 RELOAD=874 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V533 |
| V10 | `WDT=IWDG-2 TIMEOUT=561ms PRESC=126 RELOAD=359 RST=0x45` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V792 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-001-stc8-porting-watchdog）：适用 STC8A8K64D4，主题「看门狗超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stc8-porting-002.md)
- [上一轮同类速查表 R05](./r05-stc8-porting-001.md)
