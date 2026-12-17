---
title: "ATtiny 模块接线速查表：RTOS 运行统计与追踪（ATtiny84A · R06-005）"
description: "ATtiny 模块接线速查表：RTOS 运行统计与追踪；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：RTOS 运行统计与追踪（ATtiny84A · R06-005）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-attiny-wiring-rtos

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R06-005-attiny-wiring-rtos）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-005-attiny-wiring-rtos）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-005-attiny-wiring-rtos）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-005-attiny-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-005-attiny-wiring-rtos）
- 能力口径：ATtiny 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-005-attiny-wiring-rtos）
- 表型/平台组：模块接线（avr / attiny）（本页 R06-005-attiny-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-005-attiny-wiring-rtos）
- 本页编号：R06-005-attiny-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 运行统计与追踪**：ATtiny（适用 ATtiny84A）采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「RTOS 运行统计与追踪」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-005-attiny-wiring-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本表 R06-005-attiny-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或运用前后台协作式状态机；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若运用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本表焦点资源 `ATtiny85 PB2（SCK/SCL/INT0）` 与 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）` 用于「RTOS 运行统计与追踪」的最小复验；ATtiny 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-attiny-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 运行统计与追踪**：ATtiny85 PB2（SCK/SCL/INT0）；ATtiny85 PB3（XTAL1/普通 IO）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-attiny-wiring-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTOS 运行统计与追踪**：FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）；定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件查验（本篇 R06-005-attiny-wiring-rtos）。
5. **API/命令与工具链调用｜RTOS 运行统计与追踪**：xTaskCreate() / vTaskDelay()；xQueueCreate() / xSemaphoreCreateBinary()；代表性命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-005-attiny-wiring-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 ATtiny85 PB3（XTAL1/普通 IO）、avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-attiny-wiring-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-attiny-wiring-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，ATtiny84：INT0（PB2）/PCINT，tinyA…；时钟树与定时源（时钟）：时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-attiny-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-attiny-wiring-rtos）。
9. **错误码与现场定位｜RTOS 运行统计与追踪**：Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；看门狗复位循环（未喂狗或错误超时档位）；fuse 写错导致外部晶振不起振或 ISP 失效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 和 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-attiny-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需以免动态分配、浮点 printf 与大缓冲；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 ATtiny85 PB3（XTAL1/普通 IO） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本篇 R06-005-attiny-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-attiny-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-attiny-wiring-rtos；根据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-attiny-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡） | 调试探针/共地接线：ATtiny85 PB2（SCK/SCL/INT0） | ATtiny（8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列））运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或使用前后台协作式状态机；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先断电量线再上电；Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；适配 ATtiny84A 电平与调试接口 |
| USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地） | 中断按键/GPIO 测试点：ATtiny85 PB3（XTAL1/普通 IO） | 任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲 | 先断电量线再上电；看门狗复位循环（未喂狗或错误超时档位）；适配 ATtiny84A 电平与调试接口 |
| 逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间） | 逻辑分析仪/示波器探头：ATtiny85 PB4（XTAL2/普通 IO） | 若使用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 先断电量线再上电；fuse 写错导致外部晶振不起振或 ISP 失效；适配 ATtiny84A 电平与调试接口 |
| 按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚） | 供电/去耦/电平转换：ATtiny85 PB5（RESET/普通 IO，fuse 可改） | ATtiny（8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列））运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或使用前后台协作式状态机；ATtiny 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先断电量线再上电；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；适配 ATtiny84A 电平与调试接口 |
| 5V 电源与 100nF 去耦（3.3V 模块需电平转换） | 看门狗/复位/心跳监测接线：ATtiny84 PA0–PA7（ADC/普通 IO） | 任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATtiny 512 B–1 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲 | 先断电量线再上电；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）；适配 ATtiny84A 电平与调试接口 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny84A · R06-005
// 主题: RTOS 运行统计与追踪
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

本表面向 ATtiny（ATtiny84A）的「RTOS 运行统计与追踪」场景，先锁定焦点接口 ATtiny85 PB3（XTAL1/普通 IO） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-005-attiny-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-attiny-wiring-rtos）。

## 易错点与边界条件

- Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准（本表 R06-005-attiny-wiring-rtos 观察项）。
- 看门狗复位循环（未喂狗或错误超时档位）（本篇 R06-005-attiny-wiring-rtos 观察项）。
- fuse 写错导致外部晶振不起振或 ISP 失效（本篇 R06-005-attiny-wiring-rtos 观察项）。
- 设定边界：ATtiny85 PB3（XTAL1/普通 IO） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R06-005-attiny-wiring-rtos）。
- 版本边界：R06-005-attiny-wiring-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-attiny-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-attiny-wiring-rtos 迁移前先核对「RTOS 运行统计与追踪」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB3（XTAL1/普通 IO） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ATtiny84A）：围绕「RTOS 运行统计与追踪」在 ATtiny85 PB3（XTAL1/普通 IO） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 的读回值（R06-005-attiny-wiring-rtos）。
- 任务 B：以 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 作交叉核对，对照 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 与 `ATtiny84 PB0–PB3（INT0/PCINT）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-attiny-wiring-rtos）。
- 任务 C：构造「链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-005-attiny-wiring-rtos）。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-attiny-wiring-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ATtiny | ATtiny84A
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: ATtiny85 PB3（XTAL1/普通 IO）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB5（RESET/普通 IO，fuse 可改）；ATtiny84 PB0–PB3（INT0/PCINT） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / ATtiny85 PB2（SCK/SCL/INT0） 的复用、电平、调试口与时钟约束 | R06-005-P470 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 1 ms；超时示例 2323 ms | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；示例位域 0x3A，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-005-R895 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1396 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T558 |
| 保护/恢复与错误项 | 错误示例：看门狗复位循环（未喂狗或错误超时档位）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E280 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATtiny84A；保留日志/波形/寄存器读回与版本 | R06-005-C409 |

- 本页核对顺序：ATtiny85 PB5（RESET/普通 IO，fuse 可改） → SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） → 看门狗复位循环（未喂狗或错误超时档位） → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-attiny-wiring-rtos）。
- 本页唯一编号：R06-005-attiny-wiring-rtos-0173；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB2（SCK/SCL/INT0）（本页 R06-005-attiny-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-005-attiny-wiring-rtos-S1-8965 |
| 快照 2（RTOS 内核与并发） | ATtiny84 PA0–PA7（ADC/普通 IO） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R06-005-attiny-wiring-rtos-S2-9572 |
| 快照 3（RTOS 内核与并发） | ATtiny84 PB0–PB3（INT0/PCINT） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R06-005-attiny-wiring-rtos-S3-1152 |
| 快照 4（RTOS 内核与并发） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-attiny-wiring-rtos-S4-1151 |
| 快照 5（RTOS 内核与并发） | ATtiny1616 PB0–PB5（PWM/串口） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-005-attiny-wiring-rtos-S5-7212 |
| 快照 6（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-005-attiny-wiring-rtos-S6-4197 |
| 快照 7（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-005-attiny-wiring-rtos-S7-6714 |
| 快照 8（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-attiny-wiring-rtos-S8-1362 |
| 快照 9（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-005-attiny-wiring-rtos-S9-1120 |
| 快照 10（RTOS 内核与并发） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-005-attiny-wiring-rtos-S10-9603 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-480 PRIO=7 STACK=517 QUEUE=15 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V840 |
| V2 | `TASK=ctrl-566 PRIO=10 STACK=3231 QUEUE=5 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V507 |
| V3 | `TASK=ctrl-509 PRIO=4 STACK=4351 QUEUE=30 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V525 |
| V4 | `TASK=ctrl-203 PRIO=4 STACK=3664 QUEUE=6 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V608 |
| V5 | `TASK=ctrl-943 PRIO=9 STACK=1202 QUEUE=30 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V971 |
| V6 | `TASK=ctrl-128 PRIO=15 STACK=380 QUEUE=27 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V088 |
| V7 | `TASK=ctrl-194 PRIO=9 STACK=2993 QUEUE=21 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V618 |
| V8 | `TASK=ctrl-608 PRIO=6 STACK=4153 QUEUE=2 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V652 |
| V9 | `TASK=ctrl-245 PRIO=10 STACK=3246 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V635 |
| V10 | `TASK=ctrl-629 PRIO=11 STACK=3503 QUEUE=23 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V483 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-005-attiny-wiring-rtos）：适用 ATtiny84A，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-attiny-wiring-001.md)
- [上一轮同类速查表 R05](./r05-attiny-wiring-005.md)
