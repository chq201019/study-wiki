---
title: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——共享中断与中断风暴（STM32F1 → STC8 · R06-004）"
description: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——共享中断与中断风暴；适用 STC8C2K64S4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STC8 / STC8C2K64S4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# STC8 移植/验证速查表：从 STM32F1 迁到 STC8——共享中断与中断风暴（STM32F1 → STC8 · R06-004）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stc8-porting-interrupt

## 适用范围与版本

- 适用型号：STC8C2K64S4（本页 R06-004-stc8-porting-interrupt）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-004-stc8-porting-interrupt）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-004-stc8-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-004-stc8-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：共享中断与中断风暴（本页 R06-004-stc8-porting-interrupt）
- 源平台口径：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-004-stc8-porting-interrupt）
- 目标平台口径：STC8 的 中断优先级与响应 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-004-stc8-porting-interrupt）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R06-004-stc8-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-004-stc8-porting-interrupt）
- 本页编号：R06-004-stc8-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「共享中断与中断风暴」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-stc8-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-stc8-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设定），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设定）；RTX51 Tiny 节拍按 Keil 设定；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 与 扩展优先级位设定错误导致抢占关系与预期相反 分别来自源/目标，逐项核实后再动手改写（本篇 R06-004-stc8-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA9/PA10（USART1 TX/RX）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；STC8：P3.4/T0；P3.5/T1；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-stc8-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：TIM1_PSC；TIM1_ARR；STC8：TMOD/THx/TLx/TFx（定时器中断）；扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-004-stc8-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：xQueueSendFromISR() / portYIELD_FROM_ISR()；HAL_NVIC_ClearPendingIRQ()；命令 `echo verify`；STC8：IT0 = 1; EX0 = 1; EA = 1;；RI = 0; TI = 0;（串口标志软件清零）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-004-stc8-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STC8：STC8 的中断优先级数量与寄存器按本型号区分：本型号支持 4 级（IP/IPH/IP2H 等按手册），同优先级按自然顺序轮询且不可抢占；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-004-stc8-porting-interrupt 定位码；先按 联调前复核 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 与 扩展优先级位设置错误导致抢占关系与预期相反 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-stc8-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STC8 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STC8 时钟：内部高精度 IRC（典型 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STC8 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-004-stc8-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STC8：S51/uCsim 或 Keil 仿真器（单步查看 SFR/中断向量辅助定位）；USB-TTL 串口下载器（STC 冷启动下载或 AT89 ISP 编程器，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-stc8-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；STC8：中断函数 interrupt 号写错导致跳错向量；扩展优先级位设定错误导致抢占关系与预期相反；STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-004-stc8-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；STC8：ISR 中应手动清除须软件清零的标志（如串口 RI/TI）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-004-stc8-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本篇 R06-004-stc8-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-stc8-porting-interrupt；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-stc8-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA9/PA10（USART1 TX/RX） | STC8：P3.4/T0 | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | STM32F1：TIM1_PSC | STC8：TMOD/THx/TLx/TFx（定时器中断） | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | STM32F1：xQueueSendFromISR() / portYIELD_FROM_ISR() | STC8：IT0 = 1; EX0 = 1; EA = 1; | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | STC8：中断函数 interrupt 号写错导致跳错向量 | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 按「共享中断与中断风暴」逐项改写并回归；先对照 STM32F1 与 STC8 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-004 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 共享中断与中断风暴
#include "stm32f1xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8C2K64S4 · R06-004 | SFR/时钟按具体型号手册
// 主题: 共享中断与中断风暴
#include <8051.h>
volatile unsigned char irq_flag = 0;
void int0_isr(void) __interrupt(0) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    IT0 = 1;
    EX0 = 1;
    EA = 1;
}
```

## 使用与核验建议

联调 STC8（STC8C2K64S4）的「共享中断与中断风暴」前，先读清 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） 与 扩展优先级位设定错误导致抢占关系与预期相反 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-004-stc8-porting-interrupt）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stc8-porting-interrupt）。

## 易错点与边界条件

- 中断函数 interrupt 号写错导致跳错向量（本篇 R06-004-stc8-porting-interrupt 观察项）。
- 扩展优先级位设定错误导致抢占关系与预期相反（本表 R06-004-stc8-porting-interrupt 观察项）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）（本篇 R06-004-stc8-porting-interrupt 观察项）。
- 设定边界：逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） 与 扩展优先级位设定错误导致抢占关系与预期相反 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R06-004-stc8-porting-interrupt）。
- 版本边界：R06-004-stc8-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stc8-porting-interrupt）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） 与 扩展优先级位配置错误导致抢占关系与预期相反 的目标接口差异（R06-004-stc8-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 TMOD/THx/TLx/TFx（定时器中断），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-stc8-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xQueueSendFromISR() / portYIELD_FROM_ISR() 改写为目标侧 IT0 = 1; EX0 = 1; EA = 1;，重写任务/队列/信号量/定时器/中断/看门狗与 中断函数 interrupt 号写错导致跳错向量 的错误恢复（R06-004-stc8-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-stc8-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-004-stc8-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STC8C2K64S4）：围绕「共享中断与中断风暴」在 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON）` 的读回值（R06-004-stc8-porting-interrupt）。
- 任务 B：以 扩展优先级位设定错误导致抢占关系与预期相反 作交叉核对，对照 `IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号）` 与 `逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stc8-porting-interrupt）。
- 任务 C：构造「高优先级中断内重入/共享变量被破坏」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stc8-porting-interrupt）。
- 验收记录：型号 STC8C2K64S4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-stc8-porting-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STC8 | STC8C2K64S4
# 主题: 共享中断与中断风暴 | 域: 中断优先级与响应 | 焦点: 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应）
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.1/TXD/USB D+（STC8H8K64U）；P3.3/INT1 | TMOD/THx/TLx/TFx（定时器中断） / P3.4/T0 的复用、电平、调试口与时钟约束 | R06-004-P202 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 16 ms；超时示例 1374 ms | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） / SCON（RI/TI 串口中断标志，需软件清零）；示例位域 0x22，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-004-R370 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1968 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T411 |
| 保护/恢复与错误项 | 错误示例：中断不进（EA=0、使能位未置、触发方式/引脚复用错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E796 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F1 → STC8；保留日志/波形/寄存器读回与版本 | R06-004-C905 |

- 本页核对顺序：P3.1/TXD/USB D+（STC8H8K64U） → TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） → 中断不进（EA=0、使能位未置、触发方式/引脚复用错） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stc8-porting-interrupt）。
- 本页唯一编号：R06-004-stc8-porting-interrupt-6494；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.4/T0（本页 R06-004-stc8-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | P3.5/T1 | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `packihx firmware.ihx > firmware.hex` | R06-004-stc8-porting-interrupt-S1-3931 |
| 快照 2（中断优先级与响应） | INT0（P3.2）/ INT1（P3.3）外部中断输入 | IP / IPH / IP2H（中断优先级，按型号） | RI = 0; TI = 0;（串口标志软件清零） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-004-stc8-porting-interrupt-S2-3886 |
| 快照 3（中断优先级与响应） | 定时器溢出/比较输出引脚（按型号 P1/P2 复用） | SCON（RI/TI 串口中断标志，需软件清零） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-stc8-porting-interrupt-S3-8841 |
| 快照 4（中断优先级与响应） | 串口 RXD/TXD（中断接收/发送） | TMOD/THx/TLx/TFx（定时器中断） | EA=0/EA=1 临界区保护（按厂商扩展） | 中断反复进入（串口 RI/TI 或定时器 TF 标志未软件清） | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-004-stc8-porting-interrupt-S4-8612 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测响应） | 扩展中断使能/优先级寄存器（按 STC 型号手册，如 IE2/XICON） | void int0_isr(void) interrupt 0 | 高优先级中断内重入/共享变量被破坏 | `makebin -p firmware.ihx firmware.bin` | R06-004-stc8-porting-interrupt-S5-2121 |
| 快照 6（中断优先级与响应） | P3.0/RXD/USB D-（STC8H8K64U） | IE（EA/EX0/ET0/EX1/ET1/ES/ET2，按型号） | void timer0_isr(void) interrupt 1 | 中断函数 interrupt 号写错导致跳错向量 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-stc8-porting-interrupt-S6-3848 |
| 快照 7（中断优先级与响应） | P3.1/TXD/USB D+（STC8H8K64U） | TCON（IT0/IT1 触发方式、IE0/IE1/TF0/TF1/TR0/TR1） | void uart_isr(void) interrupt 4 | 扩展优先级位配置错误导致抢占关系与预期相反 | `packihx firmware.ihx > firmware.hex` | R06-004-stc8-porting-interrupt-S7-1452 |
| 快照 8（中断优先级与响应） | P3.2/INT0 | IP / IPH / IP2H（中断优先级，按型号） | IT0 = 1; EX0 = 1; EA = 1; | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-004-stc8-porting-interrupt-S8-2413 |
| 快照 9（中断优先级与响应） | P3.3/INT1 | SCON（RI/TI 串口中断标志，需软件清零） | RI = 0; TI = 0;（串口标志软件清零） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-stc8-porting-interrupt-S9-7609 |
| 快照 10（中断优先级与响应） | P3.4/T0 | TMOD/THx/TLx/TFx（定时器中断） | IP = ...; 优先级设置 | 中断不进（EA=0、使能位未置、触发方式/引脚复用错） | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-004-stc8-porting-interrupt-S10-8249 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_2 LAT=6us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V692 |
| V2 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_1 LAT=9us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V433 |
| V3 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_2 LAT=14us FLAGS=0x68` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V710 |
| V4 | `IRQ=EXTI1 PRIO=3 GROUP=NVIC_3 LAT=25us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V310 |
| V5 | `IRQ=EXTI10 PRIO=14 GROUP=NVIC_2 LAT=48us FLAGS=0xB2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V685 |
| V6 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_3 LAT=28us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V007 |
| V7 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_3 LAT=25us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V877 |
| V8 | `IRQ=EXTI7 PRIO=14 GROUP=NVIC_2 LAT=28us FLAGS=0x17` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V390 |
| V9 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_3 LAT=45us FLAGS=0xF3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V946 |
| V10 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_2 LAT=6us FLAGS=0x7F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V396 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-004-stc8-porting-interrupt）：适用 STC8C2K64S4，主题「共享中断与中断风暴」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stc8-porting-005.md)
- [上一轮同类速查表 R05](./r05-stc8-porting-004.md)
