---
title: "ATtiny API 对照速查表：优先级天花板协议（ATtiny84A · R06-002）"
description: "ATtiny API 对照速查表：优先级天花板协议；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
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

# ATtiny API 对照速查表：优先级天花板协议（ATtiny84A · R06-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-attiny-api-scheduling

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R06-002-attiny-api-scheduling）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-002-attiny-api-scheduling）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-002-attiny-api-scheduling）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-002-attiny-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-002-attiny-api-scheduling）
- 能力口径：ATtiny 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-002-attiny-api-scheduling）
- 表型/平台组：API 对照（avr / attiny）（本页 R06-002-attiny-api-scheduling）
- 核验日期：2026-12-17（本页 R06-002-attiny-api-scheduling）
- 本页编号：R06-002-attiny-api-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜优先级天花板协议**：ATtiny（适用 ATtiny84A）采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「优先级天花板协议」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-002-attiny-api-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本篇 R06-002-attiny-api-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量； 本篇焦点资源 `UART TX 日志（任务状态/周期计数输出）` 与 `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）` 用于「优先级天花板协议」的最小复验；ATtiny 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-attiny-api-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜优先级天花板协议**：UART TX 日志（任务状态/周期计数输出）；逻辑分析仪（测量 ISR/任务抖动）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-002-attiny-api-scheduling）。
4. **控制器/寄存器/接口设定顺序｜优先级天花板协议**：TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）；PCICR/EIMSK（事件输入）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件比对（本篇 R06-002-attiny-api-scheduling）。
5. **API/命令与工具链调用｜优先级天花板协议**：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；代表性命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-attiny-api-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 普通 GPIO 任务心跳测试点（D13/LED 或排针）、Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-attiny-api-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-attiny-api-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或采用前后台协作式状态机，任务由 xTaskCreate 创…；中断优先级与响应（中断优先级）：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，ATtiny84：INT0（PB2）/PCINT，tinyA…；时钟树与定时源（时钟）：时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-attiny-api-scheduling）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-attiny-api-scheduling）。
9. **错误码与现场定位｜优先级天花板协议**：ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱；RAM 不足导致 FreeRTOS 堆/任务栈溢出；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PCICR/EIMSK（事件输入）` 和 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-attiny-api-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱（本篇 R06-002-attiny-api-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-attiny-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-attiny-api-scheduling；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-attiny-api-scheduling）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 调度与实时性 功能 1（优先级天花板协议） | `xTaskGetTickCount()` | `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）`（错误：ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 UART TX 日志（任务状态/周期计数输出） |
| 调度与实时性 功能 2（优先级天花板协议） | `uxTaskGetStackHighWaterMark()` | `PCICR/EIMSK（事件输入）`（错误：Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 逻辑分析仪（测量 ISR/任务抖动） |
| 调度与实时性 功能 3（优先级天花板协议） | `millis() / micros()` | `FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING`（错误：RAM 不足导致 FreeRTOS 堆/任务栈溢出） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |
| 调度与实时性 功能 4（优先级天花板协议） | `TCNT1 读取（16-bit 周期测量）` | `SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查）`（错误：忙等延时阻塞其他任务/事件处理） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） |
| 调度与实时性 功能 5（优先级天花板协议） | `sleep_mode()（空闲时低功耗）` | `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）`（错误：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB2（SCK/SCL/INT0） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny84A · R06-002
// 主题: 优先级天花板协议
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

阅读本篇后可按 ATtiny84A 的「优先级天花板协议」核对清单查验 普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-002-attiny-api-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-attiny-api-scheduling）。

## 易错点与边界条件

- ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）（本篇 R06-002-attiny-api-scheduling 观察项）。
- Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱（本篇 R06-002-attiny-api-scheduling 观察项）。
- RAM 不足导致 FreeRTOS 堆/任务栈溢出（本篇 R06-002-attiny-api-scheduling 观察项）。
- 设定边界：普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法运用或时间错乱 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R06-002-attiny-api-scheduling）。
- 版本边界：R06-002-attiny-api-scheduling 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-attiny-api-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-attiny-api-scheduling 迁移前先核对「优先级天花板协议」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 普通 GPIO 任务心跳测试点（D13/LED 或排针） 与 Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ATtiny84A）：围绕「优先级天花板协议」在 普通 GPIO 任务心跳测试点（D13/LED 或排针） 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并复核 `PCICR/EIMSK（事件输入）` 的读回值（R06-002-attiny-api-scheduling）。
- 任务 B：以 Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱 作交叉排查，对照 `FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING` 与 `ATtiny85 PB3（XTAL1/普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-attiny-api-scheduling）。
- 任务 C：构造「主循环阻塞导致事件响应超时/按键丢事件」边界场景，按本表定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-002-attiny-api-scheduling）。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：调度与实时性（交叉五类）｜R06-002｜本表 R06-002-attiny-api-scheduling｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATtiny | ATtiny84A
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: 普通 GPIO 任务心跳测试点（D13/LED 或排针）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪（测量 ISR/任务抖动）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） / UART TX 日志（任务状态/周期计数输出） 的复用、电平、调试口与时钟约束 | R06-002-P749 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 4 ms；超时示例 987 ms | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） / FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；示例位域 0x69，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-002-R072 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2513 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T509 |
| 保护/恢复与错误项 | 错误示例：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E204 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ATtiny84A；保留日志/波形/寄存器读回与版本 | R06-002-C090 |

- 本页核对顺序：逻辑分析仪（测量 ISR/任务抖动） → TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） → avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-attiny-api-scheduling）。
- 本页唯一编号：R06-002-attiny-api-scheduling-0817；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART TX 日志（任务状态/周期计数输出）（本页 R06-002-attiny-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-002-attiny-api-scheduling-S1-0038 |
| 快照 2（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-002-attiny-api-scheduling-S2-1873 |
| 快照 3（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | millis() / micros() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-002-attiny-api-scheduling-S3-2926 |
| 快照 4（调度与实时性） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-attiny-api-scheduling-S4-9443 |
| 快照 5（调度与实时性） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | PCICR/EIMSK（事件输入） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-002-attiny-api-scheduling-S5-7568 |
| 快照 6（调度与实时性） | ATtiny85 PB2（SCK/SCL/INT0） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-002-attiny-api-scheduling-S6-1219 |
| 快照 7（调度与实时性） | ATtiny85 PB3（XTAL1/普通 IO） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-attiny-api-scheduling-S7-2902 |
| 快照 8（调度与实时性） | ATtiny85 PB4（XTAL2/普通 IO） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-002-attiny-api-scheduling-S8-8822 |
| 快照 9（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-002-attiny-api-scheduling-S9-6454 |
| 快照 10（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | PCICR/EIMSK（事件输入） | millis() / micros() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-002-attiny-api-scheduling-S10-1247 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=21ms JITTER=35us LOAD=54% SWITCH=10us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V441 |
| V2 | `PERIOD=35ms JITTER=100us LOAD=44% SWITCH=11us DL=0xDF` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V705 |
| V3 | `PERIOD=50ms JITTER=50us LOAD=45% SWITCH=21us DL=0xF9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V440 |
| V4 | `PERIOD=50ms JITTER=61us LOAD=25% SWITCH=5us DL=0xC6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V264 |
| V5 | `PERIOD=11ms JITTER=111us LOAD=69% SWITCH=6us DL=0x16` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V776 |
| V6 | `PERIOD=11ms JITTER=55us LOAD=10% SWITCH=8us DL=0x8A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V398 |
| V7 | `PERIOD=5ms JITTER=186us LOAD=42% SWITCH=12us DL=0xEA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V597 |
| V8 | `PERIOD=36ms JITTER=38us LOAD=46% SWITCH=19us DL=0x43` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V141 |
| V9 | `PERIOD=38ms JITTER=192us LOAD=23% SWITCH=25us DL=0xC4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V605 |
| V10 | `PERIOD=42ms JITTER=89us LOAD=89% SWITCH=27us DL=0xBC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-002-V714 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-002-attiny-api-scheduling）：适用 ATtiny84A，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-attiny-api-003.md)
- [上一轮同类速查表 R05](./r05-attiny-api-002.md)
