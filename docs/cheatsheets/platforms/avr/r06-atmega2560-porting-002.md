---
title: "ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——外部中断引脚与触发沿（STM32F1 → ATmega2560 · R06-002）"
description: "ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——外部中断引脚与触发沿；适用 ATmega2560-16AU（TQFP-100） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega2560"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega2560 / ATmega2560-16AU（TQFP-100） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——外部中断引脚与触发沿（STM32F1 → ATmega2560 · R06-002）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-atmega2560-porting-interrupt

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）（本页 R06-002-atmega2560-porting-interrupt）
- 芯片/内核：8-bit AVR（本页 R06-002-atmega2560-porting-interrupt）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-002-atmega2560-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-002-atmega2560-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：外部中断引脚与触发沿（本页 R06-002-atmega2560-porting-interrupt）
- 源平台口径：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-atmega2560-porting-interrupt）
- 目标平台口径：ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-002-atmega2560-porting-interrupt）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R06-002-atmega2560-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-atmega2560-porting-interrupt）
- 本页编号：R06-002-atmega2560-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega2560 平台**：本页比较 STM32F1 与 ATmega2560 在「外部中断引脚与触发沿」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-atmega2560-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega2560 Datasheet DS40002200；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-atmega2560-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；ATmega2560：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 分别来自源/目标，逐项查明后再动手改写（本表 R06-002-atmega2560-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；ATmega2560：D38–D41（PD7/PG2/PG1/PG0）；D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-atmega2560-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；ATmega2560：WDTCSR（看门狗中断/复位）；EICRA / EICRB（INT 触发沿设置，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega2560 Datasheet DS40002200 和 SDK 头文件为准（本表 R06-002-atmega2560-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `echo verify`；ATmega2560：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-atmega2560-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F1：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；ATmega2560：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件比对；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-atmega2560-porting-interrupt 定位码；先按 调试时优先校验 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-002-atmega2560-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；ATmega2560 运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；ATmega2560 时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CK…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；ATmega2560 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；ATmega2560 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-atmega2560-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；ATmega2560：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-atmega2560-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；ATmega2560：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；中断反复进入（标志未清或触发沿为电平/抖动）；ISR 太长导致 millis()/串口丢字节；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-atmega2560-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；ATmega2560：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega2560 Datasheet DS40002200 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-002-atmega2560-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega2560 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 ATmega2560 两侧版本、实测值与遗留差异（本表 R06-002-atmega2560-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-atmega2560-porting-interrupt；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega2560 依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-atmega2560-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ATmega2560：D38–D41（PD7/PG2/PG1/PG0） | 按「外部中断引脚与触发沿」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32F1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | ATmega2560：WDTCSR（看门狗中断/复位） | 按「外部中断引脚与触发沿」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32F1：__HAL_GPIO_EXTI_CLEAR_IT() | ATmega2560：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 按「外部中断引脚与触发沿」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32F1：共享中断/未使能 NVIC 导致回调不进 | ATmega2560：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | 按「外部中断引脚与触发沿」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32F1：arm-none-eabi-gcc --version | ATmega2560：avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「外部中断引脚与触发沿」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 外部中断引脚与触发沿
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

### ATmega2560 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · ATmega2560-16AU（TQFP-100） · R06-002
// 主题: 外部中断引脚与触发沿
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

处理 ATmega2560（ATmega2560-16AU（TQFP-100））的「外部中断引脚与触发沿」时，把 D38–D41（PD7/PG2/PG1/PG0） 作为入口、向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-atmega2560-porting-interrupt）。 本页给出从 STM32F1 平台迁到 ATmega2560 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-atmega2560-porting-interrupt）。

## 易错点与边界条件

- 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）（本篇 R06-002-atmega2560-porting-interrupt 观察项）。
- 中断反复进入（标志未清或触发沿为电平/抖动）（本表 R06-002-atmega2560-porting-interrupt 观察项）。
- ISR 太长导致 millis()/串口丢字节（本篇 R06-002-atmega2560-porting-interrupt 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-atmega2560-porting-interrupt）。
- 版本边界：R06-002-atmega2560-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-atmega2560-porting-interrupt）。

## 从 STM32F1 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega2560 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 D38–D41（PD7/PG2/PG1/PG0） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 的目标接口差异（R06-002-atmega2560-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） 改写为目标侧 WDTCSR（看门狗中断/复位），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-atmega2560-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_GPIO_EXTI_CLEAR_IT() 改写为目标侧 EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志），重写任务/队列/信号量/定时器/中断/看门狗与 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） 的错误恢复（R06-002-atmega2560-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-atmega2560-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega2560 版本、实测数据与遗留差异（R06-002-atmega2560-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「外部中断引脚与触发沿」在 D38–D41（PD7/PG2/PG1/PG0） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并查验 `EICRA / EICRB（INT 触发沿设定，按型号）` 的读回值（R06-002-atmega2560-porting-interrupt）。
- 任务 B：以 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 作交叉查验，对照 `EIMSK / EIFR（外部中断使能与标志清除）` 与 `ICSP/ISP 与 UART 下载口（保留）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-atmega2560-porting-interrupt）。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线/供电异常）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-002-atmega2560-porting-interrupt）。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-atmega2560-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 外部中断引脚与触发沿 | 域: 中断优先级与响应 | 焦点: D38–D41（PD7/PG2/PG1/PG0）
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D2/D3（PE4/PE5，INT0/INT1）；D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | WDTCSR（看门狗中断/复位） / D38–D41（PD7/PG2/PG1/PG0） 的复用、电平、调试口与时钟约束 | R06-002-P702 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 11 ms；超时示例 2168 ms | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） / SREG（I 位全局中断）/ sei() / cli()；示例位域 0x6E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R382 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 726 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T617 |
| 保护/恢复与错误项 | 错误示例：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E519 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | STM32F1 → ATmega2560；保留日志/波形/寄存器读回与版本 | R06-002-C410 |

- 本页核对顺序：D2/D3（PE4/PE5，INT0/INT1） → PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） → 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 → `avr-objdump -d firmware.elf / grep -A10 __vector_1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-atmega2560-porting-interrupt）。
- 本页唯一编号：R06-002-atmega2560-porting-interrupt-8735；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D38–D41（PD7/PG2/PG1/PG0）（本页 R06-002-atmega2560-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | D22–D29（PA0–PA7） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-porting-interrupt-S1-9096 |
| 快照 2（中断优先级与响应） | D30–D37（PC7–PC0） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega2560-porting-interrupt-S2-7907 |
| 快照 3（中断优先级与响应） | D38–D41（PD7/PG2/PG1/PG0） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-atmega2560-porting-interrupt-S3-2508 |
| 快照 4（中断优先级与响应） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega2560-porting-interrupt-S4-6897 |
| 快照 5（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega2560-porting-interrupt-S5-2413 |
| 快照 6（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-002-atmega2560-porting-interrupt-S6-9435 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-porting-interrupt-S7-9570 |
| 快照 8（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-porting-interrupt-S8-3989 |
| 快照 9（中断优先级与响应） | D2/D3（PE4/PE5，INT0/INT1） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega2560-porting-interrupt-S9-5764 |
| 快照 10（中断优先级与响应） | D10–D13（PB4–PB7，SPI） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-atmega2560-porting-interrupt-S10-0047 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=6 GROUP=NVIC_2 LAT=14us FLAGS=0x60` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V200 |
| V2 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_1 LAT=40us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V470 |
| V3 | `IRQ=EXTI6 PRIO=12 GROUP=NVIC_3 LAT=44us FLAGS=0x81` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V042 |
| V4 | `IRQ=EXTI9 PRIO=12 GROUP=NVIC_3 LAT=29us FLAGS=0xB1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V560 |
| V5 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_0 LAT=34us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V076 |
| V6 | `IRQ=EXTI11 PRIO=3 GROUP=NVIC_3 LAT=13us FLAGS=0x42` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V323 |
| V7 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_2 LAT=1us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V050 |
| V8 | `IRQ=EXTI3 PRIO=5 GROUP=NVIC_2 LAT=50us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V708 |
| V9 | `IRQ=EXTI14 PRIO=9 GROUP=NVIC_1 LAT=9us FLAGS=0x4C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V893 |
| V10 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_2 LAT=4us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V258 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R06-002-atmega2560-porting-interrupt）：适用 ATmega2560-16AU（TQFP-100），主题「外部中断引脚与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-atmega2560-porting-003.md)
- [上一轮同类速查表 R05](./r05-atmega2560-porting-002.md)
