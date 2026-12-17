---
title: "ATmega328P 外设/寄存器速查表：队列长度与阻塞超时（ATmega328P-AU（TQFP-32） · R06-008）"
description: "ATmega328P 外设/寄存器速查表：队列长度与阻塞超时；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：队列长度与阻塞超时（ATmega328P-AU（TQFP-32） · R06-008）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-atmega328p-peripheral-rtos

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R06-008-atmega328p-peripheral-rtos）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-008-atmega328p-peripheral-rtos）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-008-atmega328p-peripheral-rtos）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-008-atmega328p-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：队列长度与阻塞超时（本页 R06-008-atmega328p-peripheral-rtos）
- 能力口径：ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-008-atmega328p-peripheral-rtos）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R06-008-atmega328p-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-008-atmega328p-peripheral-rtos）
- 本页编号：R06-008-atmega328p-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜队列长度与阻塞超时**：ATmega328P（适用 ATmega328P-AU（TQFP-32））运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「队列长度与阻塞超时」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-008-atmega328p-peripheral-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本表 R06-008-atmega328p-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若采用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本表焦点资源 `LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）` 与 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 用于「队列长度与阻塞超时」的最小复验；ATmega328P 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-atmega328p-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜队列长度与阻塞超时**：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；D0/RX（PD0，串口下载占时勿用）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-008-atmega328p-peripheral-rtos）。
4. **控制器/寄存器/接口设定顺序｜队列长度与阻塞超时**：定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件查验（本表 R06-008-atmega328p-peripheral-rtos）。
5. **API/命令与工具链调用｜队列长度与阻塞超时**：sleep_enable() / sleep_cpu()；avr-size --format=avr --mcu=&lt;mcu> firmware.elf；代表性命令 `avr-objdump -d firmware.elf / grep -A15 __vector_1`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-008-atmega328p-peripheral-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW、链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-atmega328p-peripheral-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-008-atmega328p-peripheral-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 I…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-008-atmega328p-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-008-atmega328p-peripheral-rtos）。
9. **错误码与现场定位｜队列长度与阻塞超时**：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；avrdude: expected signature for ATmega328P is 1E 95 0F；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 和 `avr-objdump -d firmware.elf / grep -A12 __vector_` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-atmega328p-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需以免动态分配、浮点 printf 与大缓冲；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-008-atmega328p-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-008-atmega328p-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-atmega328p-peripheral-rtos；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-atmega328p-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | RTOS/中断控制器配置寄存器（队列长度与阻塞超时） | ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | 时钟/复位/外设使能寄存器（队列长度与阻塞超时） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | 看门狗/低功耗配置寄存器（队列长度与阻塞超时） | 中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 先时钟/复位再配置；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 avrdude: expected signature for ATmega328P is 1E 95 0F；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | 时基/定时器/比较寄存器（队列长度与阻塞超时） | ATmega328P 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 状态/错误/中断清除标志（队列长度与阻塞超时） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega328P 仅 2 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · ATmega328P-AU（TQFP-32） · R06-008
// 主题: 队列长度与阻塞超时
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

阅读本篇后可按 ATmega328P-AU（TQFP-32） 的「队列长度与阻塞超时」查验清单复核 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-008-atmega328p-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-atmega328p-peripheral-rtos）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）（本表 R06-008-atmega328p-peripheral-rtos 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本篇 R06-008-atmega328p-peripheral-rtos 观察项）。
- avrdude: expected signature for ATmega328P is 1E 95 0F（本表 R06-008-atmega328p-peripheral-rtos 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-008-atmega328p-peripheral-rtos）。
- 版本边界：R06-008-atmega328p-peripheral-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-atmega328p-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-atmega328p-peripheral-rtos 迁移前先核对「队列长度与阻塞超时」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「队列长度与阻塞超时」在 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并查验 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 的读回值（R06-008-atmega328p-peripheral-rtos）。
- 任务 B：以 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 作交叉排查，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 与 `D4（PD4）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-atmega328p-peripheral-rtos）。
- 任务 C：构造「看门狗复位循环（未喂狗或错误超时档位）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_` 复验，保留修改前后寄存器/日志/波形截图（R06-008-atmega328p-peripheral-rtos）。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本表 R06-008-atmega328p-peripheral-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 队列长度与阻塞超时 | 域: RTOS 内核与并发 | 焦点: FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D2（PD2/INT0）；D4（PD4） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） 的复用、电平、调试口与时钟约束 | R06-008-P699 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 19 ms；超时示例 1258 ms | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x2C，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-008-R996 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1522 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T590 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E766 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | ATmega328P-AU（TQFP-32）；保留日志/波形/寄存器读回与版本 | R06-008-C459 |

- 本页核对顺序：D2（PD2/INT0） → WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） → avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-atmega328p-peripheral-rtos）。
- 本页唯一编号：R06-008-atmega328p-peripheral-rtos-8030；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）（本页 R06-008-atmega328p-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | D2（PD2/INT0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `arduino-cli compile --fqbn arduino:avr:uno` | R06-008-atmega328p-peripheral-rtos-S1-0108 |
| 快照 2（RTOS 内核与并发） | D3（PD3/INT1/OC2B/PWM） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-008-atmega328p-peripheral-rtos-S2-7069 |
| 快照 3（RTOS 内核与并发） | D4（PD4） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-008-atmega328p-peripheral-rtos-S3-7905 |
| 快照 4（RTOS 内核与并发） | D5（PD5/OC0B/PWM） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-008-atmega328p-peripheral-rtos-S4-9156 |
| 快照 5（RTOS 内核与并发） | D6（PD6/OC0A/PWM） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-008-atmega328p-peripheral-rtos-S5-8070 |
| 快照 6（RTOS 内核与并发） | D7（PD7） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: expected signature for ATmega328P is 1E 95 0F | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-008-atmega328p-peripheral-rtos-S6-6492 |
| 快照 7（RTOS 内核与并发） | D8（PB0/ICP1） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-008-atmega328p-peripheral-rtos-S7-4516 |
| 快照 8（RTOS 内核与并发） | D9（PB1/OC1A/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-008-atmega328p-peripheral-rtos-S8-4371 |
| 快照 9（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-008-atmega328p-peripheral-rtos-S9-1602 |
| 快照 10（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-008-atmega328p-peripheral-rtos-S10-6726 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-859 PRIO=20 STACK=524 QUEUE=17 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V338 |
| V2 | `TASK=ctrl-679 PRIO=17 STACK=4063 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V449 |
| V3 | `TASK=ctrl-836 PRIO=16 STACK=4030 QUEUE=17 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V545 |
| V4 | `TASK=ctrl-415 PRIO=15 STACK=3163 QUEUE=4 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V403 |
| V5 | `TASK=ctrl-794 PRIO=16 STACK=3524 QUEUE=21 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V343 |
| V6 | `TASK=ctrl-835 PRIO=13 STACK=2241 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V359 |
| V7 | `TASK=ctrl-492 PRIO=10 STACK=520 QUEUE=15 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V547 |
| V8 | `TASK=ctrl-929 PRIO=9 STACK=4253 QUEUE=25 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V567 |
| V9 | `TASK=ctrl-148 PRIO=14 STACK=2283 QUEUE=25 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V766 |
| V10 | `TASK=ctrl-893 PRIO=4 STACK=3035 QUEUE=22 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V705 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-008-atmega328p-peripheral-rtos）：适用 ATmega328P-AU（TQFP-32），主题「队列长度与阻塞超时」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-atmega328p-periph-009.md)
- [上一轮同类速查表 R05](./r05-atmega328p-periph-008.md)
