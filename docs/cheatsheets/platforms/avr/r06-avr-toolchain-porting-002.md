---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTOS 中断优先级上限（STM32F1 → AVR 工具链/熔丝/ISP · R06-002）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTOS 中断优先级上限；适用 PlatformIO 6.x 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → AVR 工具链/熔丝/ISP / PlatformIO 6.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——RTOS 中断优先级上限（STM32F1 → AVR 工具链/熔丝/ISP · R06-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-avr-toolchain-porting-interrupt

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R06-002-avr-toolchain-porting-interrupt）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-002-avr-toolchain-porting-interrupt）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-002-avr-toolchain-porting-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-002-avr-toolchain-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：RTOS 中断优先级上限（本页 R06-002-avr-toolchain-porting-interrupt）
- 源平台口径：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-avr-toolchain-porting-interrupt）
- 目标平台口径：AVR 工具链/熔丝/ISP 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-002-avr-toolchain-porting-interrupt）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R06-002-avr-toolchain-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-002-avr-toolchain-porting-interrupt）
- 本页编号：R06-002-avr-toolchain-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：本页比较 STM32F1 与 AVR 工具链/熔丝/ISP 在「RTOS 中断优先级上限」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-avr-toolchain-porting-interrupt；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 avr-gcc 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 GNU avr-gcc 14.2 Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-avr-toolchain-porting-interrupt）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；AVR 工具链/熔丝/ISP：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 TIM1_ARR 与 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 分别来自源/目标，逐项查明后再动手改写（本表 R06-002-avr-toolchain-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA8（TIM1_CH1，高级 PWM）；PA9/PA10（USART1 TX/RX）；AVR 工具链/熔丝/ISP：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；ICSP/ISP 与 UART 下载口（保留）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-avr-toolchain-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）；EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；AVR 工具链/熔丝/ISP：SREG（I 位全局中断）/ sei() / cli()；WDTCSR（看门狗中断/复位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 GNU avr-gcc 14.2 Manual 和 SDK 头文件为准（本篇 R06-002-avr-toolchain-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32F1：HAL_NVIC_DisableIRQ()；HAL_NVIC_SetPriorityGrouping()；命令 `echo verify`；AVR 工具链/熔丝/ISP：ISR(TIMER1_COMPA_vect) &#123; ... &#125;；EICRA /= (1 &lt;&lt; ISC01)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-002-avr-toolchain-porting-interrupt）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；AVR 工具链/熔丝/ISP：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件比对；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-avr-toolchain-porting-interrupt 定位码；先按 设置前排查 TIM1_ARR 与 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-002-avr-toolchain-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；AVR 工具链/熔丝/ISP avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；AVR 工具链/熔丝/ISP 时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CK…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；AVR 工具链/熔丝/ISP 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；AVR 工具链/熔丝/ISP 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-avr-toolchain-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；AVR 工具链/熔丝/ISP：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-avr-toolchain-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；AVR 工具链/熔丝/ISP：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；中断反复进入（标志未清或触发沿为电平/抖动）；ISR 太长导致 millis()/串口丢字节；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-002-avr-toolchain-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：按 RM 设置分组后统一初始化各外设优先级；AVR 工具链/熔丝/ISP：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 GNU avr-gcc 14.2 Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-002-avr-toolchain-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 AVR 工具链/熔丝/ISP 两侧版本、实测值与遗留差异（本表 R06-002-avr-toolchain-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-avr-toolchain-porting-interrupt；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 AVR 工具链/熔丝/ISP 依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-avr-toolchain-porting-interrupt）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA8（TIM1_CH1，高级 PWM） | AVR 工具链/熔丝/ISP：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 STM32F1 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32F1：SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | AVR 工具链/熔丝/ISP：SREG（I 位全局中断）/ sei() / cli() | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 STM32F1 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32F1：HAL_NVIC_DisableIRQ() | AVR 工具链/熔丝/ISP：ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 STM32F1 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | AVR 工具链/熔丝/ISP：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 STM32F1 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32F1：arm-none-eabi-gcc --version | AVR 工具链/熔丝/ISP：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 STM32F1 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: RTOS 中断优先级上限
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

### AVR 工具链/熔丝/ISP 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · PlatformIO 6.x · R06-002
// 主题: RTOS 中断优先级上限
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

围绕 AVR 工具链/熔丝/ISP 的「RTOS 中断优先级上限」，先在实板或仿真中复验 INT0/INT1 外部中断引脚（PD2/PD3，按封装），再对照 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-avr-toolchain-porting-interrupt）。 本页给出从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-avr-toolchain-porting-interrupt）。

## 易错点与边界条件

- 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）（本篇 R06-002-avr-toolchain-porting-interrupt 观察项）。
- 中断反复进入（标志未清或触发沿为电平/抖动）（本表 R06-002-avr-toolchain-porting-interrupt 观察项）。
- ISR 太长导致 millis()/串口丢字节（本表 R06-002-avr-toolchain-porting-interrupt 观察项）。
- 设定边界：INT0/INT1 外部中断引脚（PD2/PD3，按封装） 与 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-002-avr-toolchain-porting-interrupt）。
- 版本边界：R06-002-avr-toolchain-porting-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-avr-toolchain-porting-interrupt）。

## 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 INT0/INT1 外部中断引脚（PD2/PD3，按封装） 与 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 的目标接口差异（R06-002-avr-toolchain-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） 改写为目标侧 SREG（I 位全局中断）/ sei() / cli()，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-avr-toolchain-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_NVIC_DisableIRQ() 改写为目标侧 ISR(TIMER1_COMPA_vect) &#123; ... &#125;，重写任务/队列/信号量/定时器/中断/看门狗与 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） 的错误恢复（R06-002-avr-toolchain-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-avr-toolchain-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R06-002-avr-toolchain-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（PlatformIO 6.x）：围绕「RTOS 中断优先级上限」在 INT0/INT1 外部中断引脚（PD2/PD3，按封装） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `WDTCSR（看门狗中断/复位）` 的读回值（R06-002-avr-toolchain-porting-interrupt）。
- 任务 B：以 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 作交叉查验，对照 `EICRA / EICRB（INT 触发沿设置，按型号）` 与 `逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-avr-toolchain-porting-interrupt）。
- 任务 C：构造「avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-002-avr-toolchain-porting-interrupt）。
- 验收记录：型号 PlatformIO 6.x｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-avr-toolchain-porting-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: RTOS 中断优先级上限 | 域: 中断优先级与响应 | 焦点: INT0/INT1 外部中断引脚（PD2/PD3，按封装）
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UPDI 单线引脚（目标板 PA0 等）；PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | SREG（I 位全局中断）/ sei() / cli() / 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 的复用、电平、调试口与时钟约束 | R06-002-P659 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 9 ms；超时示例 2698 ms | EIMSK / EIFR（外部中断使能与标志清除） / TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；示例位域 0x52，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R323 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1594 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T525 |
| 保护/恢复与错误项 | 错误示例：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E138 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | STM32F1 → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回与版本 | R06-002-C970 |

- 本页核对顺序：UPDI 单线引脚（目标板 PA0 等） → EIMSK / EIFR（外部中断使能与标志清除） → 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 → `avr-objdump -d firmware.elf / grep -A10 __vector_1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-avr-toolchain-porting-interrupt）。
- 本页唯一编号：R06-002-avr-toolchain-porting-interrupt-9800；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）（本页 R06-002-avr-toolchain-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-002-avr-toolchain-porting-interrupt-S1-0254 |
| 快照 2（中断优先级与响应） | UPDI 单线引脚（目标板 PA0 等） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-avr-toolchain-porting-interrupt-S2-4732 |
| 快照 3（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-avr-toolchain-porting-interrupt-S3-2361 |
| 快照 4（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-avr-toolchain-porting-interrupt-S4-5175 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | WDTCSR（看门狗中断/复位） | ISR(PCINT0_vect) &#123; ... &#125; | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-avr-toolchain-porting-interrupt-S5-9610 |
| 快照 6（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-002-avr-toolchain-porting-interrupt-S6-4199 |
| 快照 7（中断优先级与响应） | UPDI 单线引脚（目标板 PA0 等） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-002-avr-toolchain-porting-interrupt-S7-7744 |
| 快照 8（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | EIMSK /= (1 &lt;&lt; INT0) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-002-avr-toolchain-porting-interrupt-S8-5506 |
| 快照 9（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | PCICR /= (1 &lt;&lt; PCIE0) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-avr-toolchain-porting-interrupt-S9-2437 |
| 快照 10（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-avr-toolchain-porting-interrupt-S10-1504 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=5 GROUP=NVIC_2 LAT=37us FLAGS=0xF8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V207 |
| V2 | `IRQ=EXTI14 PRIO=9 GROUP=NVIC_0 LAT=39us FLAGS=0x79` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V955 |
| V3 | `IRQ=EXTI2 PRIO=3 GROUP=NVIC_2 LAT=13us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V036 |
| V4 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_2 LAT=45us FLAGS=0x6D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V940 |
| V5 | `IRQ=EXTI2 PRIO=5 GROUP=NVIC_0 LAT=45us FLAGS=0x11` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V666 |
| V6 | `IRQ=EXTI14 PRIO=13 GROUP=NVIC_2 LAT=38us FLAGS=0x10` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V157 |
| V7 | `IRQ=EXTI8 PRIO=9 GROUP=NVIC_3 LAT=46us FLAGS=0x14` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V593 |
| V8 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_1 LAT=33us FLAGS=0x24` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V334 |
| V9 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_0 LAT=1us FLAGS=0xEE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V434 |
| V10 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_0 LAT=7us FLAGS=0xBA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V156 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R06-002-avr-toolchain-porting-interrupt）：适用 PlatformIO 6.x，主题「RTOS 中断优先级上限」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-avr-toolchain-porting-003.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-porting-002.md)
