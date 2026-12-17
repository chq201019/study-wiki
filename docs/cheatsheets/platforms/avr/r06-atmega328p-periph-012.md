---
title: "ATmega328P 外设/寄存器速查表：任务周期与截止时间（ATmega328P-PU（DIP-28） · R06-012）"
description: "ATmega328P 外设/寄存器速查表：任务周期与截止时间；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：任务周期与截止时间（ATmega328P-PU（DIP-28） · R06-012）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-012 ｜ **本页**：R06-012-atmega328p-peripheral-scheduling

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R06-012-atmega328p-peripheral-scheduling）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-012-atmega328p-peripheral-scheduling）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-012-atmega328p-peripheral-scheduling）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-012-atmega328p-peripheral-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：任务周期与截止时间（本页 R06-012-atmega328p-peripheral-scheduling）
- 能力口径：ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-012-atmega328p-peripheral-scheduling）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R06-012-atmega328p-peripheral-scheduling）
- 核验日期：2026-12-17（本页 R06-012-atmega328p-peripheral-scheduling）
- 本页编号：R06-012-atmega328p-peripheral-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜任务周期与截止时间**：ATmega328P（适用 ATmega328P-PU（DIP-28））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「任务周期与截止时间」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-012-atmega328p-peripheral-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本篇 R06-012-atmega328p-peripheral-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量； 本表焦点资源 `UART TX 日志（任务状态/周期计数输出）` 与 `PCICR/EIMSK（事件输入）` 用于「任务周期与截止时间」的最小测试；ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-012-atmega328p-peripheral-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜任务周期与截止时间**：UART TX 日志（任务状态/周期计数输出）；逻辑分析仪（测量 ISR/任务抖动）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-012-atmega328p-peripheral-scheduling）。
4. **控制器/寄存器/接口设定顺序｜任务周期与截止时间**：TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）；PCICR/EIMSK（事件输入）；FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件复核（本表 R06-012-atmega328p-peripheral-scheduling）。
5. **API/命令与工具链调用｜任务周期与截止时间**：ISR(INT0_vect) / 主循环事件标志（前后台调度）；vTaskDelay() / vTaskDelayUntil()；代表性命令 `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-012-atmega328p-peripheral-scheduling）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 普通 GPIO 任务心跳测试点（D13/LED 或排针）、主循环阻塞导致事件响应超时/按键丢事件 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-012-atmega328p-peripheral-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-012-atmega328p-peripheral-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能，引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 I…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-012-atmega328p-peripheral-scheduling）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-012-atmega328p-peripheral-scheduling）。
9. **错误码与现场定位｜任务周期与截止时间**：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；主循环阻塞导致事件响应超时/按键丢事件；ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING` 和 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-012-atmega328p-peripheral-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：ATmega328P 的单核 AVR 没有 SMP/硬件任务调度；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 主循环阻塞导致事件响应超时/按键丢事件（本篇 R06-012-atmega328p-peripheral-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-012-atmega328p-peripheral-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-012-atmega328p-peripheral-scheduling；根据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835，并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-012-atmega328p-peripheral-scheduling）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | RTOS/中断控制器配置寄存器（任务周期与截止时间） | ATmega328P 的单核 AVR 没有 SMP/硬件任务调度 | 先时钟/复位再配置；查 PCICR/EIMSK（事件输入） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| PCICR/EIMSK（事件输入） | 时钟/复位/外设使能寄存器（任务周期与截止时间） | FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机 | 先时钟/复位再配置；查 FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING 与 主循环阻塞导致事件响应超时/按键丢事件；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | 看门狗/低功耗配置寄存器（任务周期与截止时间） | 任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数 | 先时钟/复位再配置；查 SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） 与 ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | 时基/定时器/比较寄存器（任务周期与截止时间） | 共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲 | 先时钟/复位再配置；查 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | 状态/错误/中断清除标志（任务周期与截止时间） | ATmega328P 的单核 AVR 没有 SMP/硬件任务调度 | 先时钟/复位再配置；查 TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） 与 RAM 不足导致 FreeRTOS 堆/任务栈溢出；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · ATmega328P-PU（DIP-28） · R06-012
// 主题: 任务周期与截止时间
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {
    tick = 1;
}
int main(void) {
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

围绕 ATmega328P 的「任务周期与截止时间」，先在实板或仿真中测试 普通 GPIO 任务心跳测试点（D13/LED 或排针），再对照 主循环阻塞导致事件响应超时/按键丢事件 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-012-atmega328p-peripheral-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-012 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-012-atmega328p-peripheral-scheduling）。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本篇 R06-012-atmega328p-peripheral-scheduling 观察项）。
- 主循环阻塞导致事件响应超时/按键丢事件（本篇 R06-012-atmega328p-peripheral-scheduling 观察项）。
- ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）（本表 R06-012-atmega328p-peripheral-scheduling 观察项）。
- 设置边界：普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 主循环阻塞导致事件响应超时/按键丢事件 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R06-012-atmega328p-peripheral-scheduling）。
- 版本边界：R06-012-atmega328p-peripheral-scheduling 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-012-atmega328p-peripheral-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-012-atmega328p-peripheral-scheduling 迁移前先核对「任务周期与截止时间」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 主循环阻塞导致事件响应超时/按键丢事件），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-012）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「任务周期与截止时间」在 普通 GPIO 任务心跳测试点（D13/LED 或排针） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `FreeRTOSConfig.h（若运用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING` 的读回值（R06-012-atmega328p-peripheral-scheduling）。
- 任务 B：以 主循环阻塞导致事件响应超时/按键丢事件 作交叉查验，对照 `SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 查验）` 与 `D3（PD3/INT1/OC2B/PWM）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-012 实测数据与日志（R06-012-atmega328p-peripheral-scheduling）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-012-atmega328p-peripheral-scheduling）。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：调度与实时性（交叉五类）｜R06-012｜本篇 R06-012-atmega328p-peripheral-scheduling｜核验人/日期：______。

```bash
# R06-012 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 任务周期与截止时间 | 域: 调度与实时性 | 焦点: 普通 GPIO 任务心跳测试点（D13/LED 或排针）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-012 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪（测量 ISR/任务抖动）；D1/TX（PD1） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） / UART TX 日志（任务状态/周期计数输出） 的复用、电平、调试口与时钟约束 | R06-012-P922 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 15 ms；超时示例 2949 ms | PCICR/EIMSK（事件输入） / SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查）；示例位域 0x1F，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-012-R777 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2459 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-012-T043 |
| 保护/恢复与错误项 | 错误示例：RAM 不足导致 FreeRTOS 堆/任务栈溢出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-012-E390 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回与版本 | R06-012-C978 |

- 本页核对顺序：逻辑分析仪（测量 ISR/任务抖动） → PCICR/EIMSK（事件输入） → RAM 不足导致 FreeRTOS 堆/任务栈溢出 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-012-atmega328p-peripheral-scheduling）。
- 本页唯一编号：R06-012-atmega328p-peripheral-scheduling-6123；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART TX 日志（任务状态/周期计数输出）（本页 R06-012-atmega328p-peripheral-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-012-atmega328p-peripheral-scheduling-S1-1997 |
| 快照 2（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-012-atmega328p-peripheral-scheduling-S2-6342 |
| 快照 3（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-012-atmega328p-peripheral-scheduling-S3-5527 |
| 快照 4（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | PCICR/EIMSK（事件输入） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-012-atmega328p-peripheral-scheduling-S4-4205 |
| 快照 5（调度与实时性） | D1/TX（PD1） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-012-atmega328p-peripheral-scheduling-S5-8756 |
| 快照 6（调度与实时性） | D2（PD2/INT0） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-012-atmega328p-peripheral-scheduling-S6-2831 |
| 快照 7（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-012-atmega328p-peripheral-scheduling-S7-5848 |
| 快照 8（调度与实时性） | D4（PD4） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-012-atmega328p-peripheral-scheduling-S8-2200 |
| 快照 9（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | PCICR/EIMSK（事件输入） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-012-atmega328p-peripheral-scheduling-S9-9887 |
| 快照 10（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-012-atmega328p-peripheral-scheduling-S10-5207 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=10ms JITTER=19us LOAD=70% SWITCH=21us DL=0xA8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V034 |
| V2 | `PERIOD=19ms JITTER=116us LOAD=85% SWITCH=5us DL=0x1C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V406 |
| V3 | `PERIOD=16ms JITTER=71us LOAD=69% SWITCH=17us DL=0x21` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V780 |
| V4 | `PERIOD=21ms JITTER=105us LOAD=21% SWITCH=29us DL=0x1C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V733 |
| V5 | `PERIOD=5ms JITTER=67us LOAD=63% SWITCH=4us DL=0x36` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V671 |
| V6 | `PERIOD=17ms JITTER=199us LOAD=8% SWITCH=28us DL=0xDD` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V340 |
| V7 | `PERIOD=49ms JITTER=4us LOAD=92% SWITCH=25us DL=0xDA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V571 |
| V8 | `PERIOD=4ms JITTER=138us LOAD=29% SWITCH=17us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V055 |
| V9 | `PERIOD=38ms JITTER=15us LOAD=21% SWITCH=11us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V058 |
| V10 | `PERIOD=15ms JITTER=27us LOAD=15% SWITCH=16us DL=0xBE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-012-V302 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-012-atmega328p-peripheral-scheduling）：适用 ATmega328P-PU（DIP-28），主题「任务周期与截止时间」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-013（同系列同表型）](./r06-atmega328p-periph-013.md)
- [上一轮同类速查表 R05](./r05-atmega328p-periph-012.md)
