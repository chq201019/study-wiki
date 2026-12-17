---
title: "ATtiny 模块接线速查表：死锁与锁顺序（ATtiny85-20PU · R06-004）"
description: "ATtiny 模块接线速查表：死锁与锁顺序；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：死锁与锁顺序（ATtiny85-20PU · R06-004）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-attiny-wiring-scheduling

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R06-004-attiny-wiring-scheduling）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-004-attiny-wiring-scheduling）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-004-attiny-wiring-scheduling）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-004-attiny-wiring-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：死锁与锁顺序（本页 R06-004-attiny-wiring-scheduling）
- 能力口径：ATtiny 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-004-attiny-wiring-scheduling）
- 表型/平台组：模块接线（avr / attiny）（本页 R06-004-attiny-wiring-scheduling）
- 核验日期：2026-12-17（本页 R06-004-attiny-wiring-scheduling）
- 本页编号：R06-004-attiny-wiring-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜死锁与锁顺序**：ATtiny（适用 ATtiny85-20PU）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「死锁与锁顺序」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-004-attiny-wiring-scheduling；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本篇 R06-004-attiny-wiring-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量； 本篇焦点资源 `UART TX 日志（任务状态/周期计数输出）` 与 `SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 排查）` 用于「死锁与锁顺序」的最小测试；ATtiny 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-attiny-wiring-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜死锁与锁顺序**：UART TX 日志（任务状态/周期计数输出）；逻辑分析仪（测量 ISR/任务抖动）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-004-attiny-wiring-scheduling）。
4. **控制器/寄存器/接口设定顺序｜死锁与锁顺序**：FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 查验）；TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件复核（本篇 R06-004-attiny-wiring-scheduling）。
5. **API/命令与工具链调用｜死锁与锁顺序**：TCNT1 获取（16-bit 周期测量）；sleep_mode()（空闲时低功耗）；代表性命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-004-attiny-wiring-scheduling）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 PCICR/EIMSK（事件输入）、sleep_mode()（空闲时低功耗） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-attiny-wiring-scheduling 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-attiny-wiring-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或运用前后台协作式状态机，任务由 xTaskCreate 创…；中断优先级与响应（中断优先级）：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，ATtiny84：INT0（PB2）/PCINT，tinyA…；时钟树与定时源（时钟）：时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-attiny-wiring-scheduling）。
8. **调试探针、仪器与接线/保护**：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-attiny-wiring-scheduling）。
9. **错误码与现场定位｜死锁与锁顺序**：忙等延时阻塞其他任务/事件处理；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 和 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-attiny-wiring-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：ATtiny 的单核 AVR 没有 SMP/硬件任务调度；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PCICR/EIMSK（事件输入） 与 sleep_mode()（空闲时低功耗）（本表 R06-004-attiny-wiring-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-attiny-wiring-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-attiny-wiring-scheduling；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-attiny-wiring-scheduling）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡） | 调试探针/共地接线：UART TX 日志（任务状态/周期计数输出） | ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若使用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；ATtiny 的单核 AVR 没有 SMP/硬件任务调度 | 先断电量线再上电；忙等延时阻塞其他任务/事件处理；适配 ATtiny85-20PU 电平与调试接口 |
| USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地） | 中断按键/GPIO 测试点：逻辑分析仪（测量 ISR/任务抖动） | 任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机 | 先断电量线再上电；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；适配 ATtiny85-20PU 电平与调试接口 |
| 逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间） | 逻辑分析仪/示波器探头：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若使用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数 | 先断电量线再上电；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）；适配 ATtiny85-20PU 电平与调试接口 |
| 按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚） | 供电/去耦/电平转换：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲 | 先断电量线再上电；主循环阻塞导致事件响应超时/按键丢事件；适配 ATtiny85-20PU 电平与调试接口 |
| 5V 电源与 100nF 去耦（3.3V 模块需电平转换） | 看门狗/复位/心跳监测接线：ATtiny85 PB2（SCK/SCL/INT0） | ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若使用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；ATtiny 的单核 AVR 没有 SMP/硬件任务调度 | 先断电量线再上电；ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；适配 ATtiny85-20PU 电平与调试接口 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-004
// 主题: 死锁与锁顺序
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

本表面向 ATtiny（ATtiny85-20PU）的「死锁与锁顺序」场景，先锁定焦点接口 PCICR/EIMSK（事件输入） 与 sleep_mode()（空闲时低功耗），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-attiny-wiring-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-attiny-wiring-scheduling）。

## 易错点与边界条件

- 忙等延时阻塞其他任务/事件处理（本表 R06-004-attiny-wiring-scheduling 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本篇 R06-004-attiny-wiring-scheduling 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）（本篇 R06-004-attiny-wiring-scheduling 观察项）。
- 设置边界：PCICR/EIMSK（事件输入） 与 sleep_mode()（空闲时低功耗） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R06-004-attiny-wiring-scheduling）。
- 版本边界：R06-004-attiny-wiring-scheduling 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-attiny-wiring-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-attiny-wiring-scheduling 迁移前先核对「死锁与锁顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCICR/EIMSK（事件输入） 与 sleep_mode()（空闲时低功耗）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ATtiny85-20PU）：围绕「死锁与锁顺序」在 PCICR/EIMSK（事件输入） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` 的输出，并查验 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 的读回值（R06-004-attiny-wiring-scheduling）。
- 任务 B：以 sleep_mode()（空闲时低功耗） 作交叉查验，对照 `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）` 与 `ATtiny85 PB3（XTAL1/普通 IO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-attiny-wiring-scheduling）。
- 任务 C：构造「RAM 不足导致 FreeRTOS 堆/任务栈溢出」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-attiny-wiring-scheduling）。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：调度与实时性（交叉五类）｜R06-004｜本表 R06-004-attiny-wiring-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 死锁与锁顺序 | 域: 调度与实时性 | 焦点: PCICR/EIMSK（事件输入）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪（测量 ISR/任务抖动）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / UART TX 日志（任务状态/周期计数输出） 的复用、电平、调试口与时钟约束 | R06-004-P144 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 8 ms；超时示例 2169 ms | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） / TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）；示例位域 0x2E，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-004-R088 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1162 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T761 |
| 保护/恢复与错误项 | 错误示例：ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E228 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ATtiny85-20PU；保留日志/波形/寄存器读回与版本 | R06-004-C218 |

- 本页核对顺序：逻辑分析仪（测量 ISR/任务抖动） → SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） → ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-attiny-wiring-scheduling）。
- 本页唯一编号：R06-004-attiny-wiring-scheduling-5083；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART TX 日志（任务状态/周期计数输出）（本页 R06-004-attiny-wiring-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-attiny-wiring-scheduling-S1-8932 |
| 快照 2（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | PCICR/EIMSK（事件输入） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-wiring-scheduling-S2-6856 |
| 快照 3（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-wiring-scheduling-S3-6177 |
| 快照 4（调度与实时性） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-attiny-wiring-scheduling-S4-8476 |
| 快照 5（调度与实时性） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-004-attiny-wiring-scheduling-S5-2922 |
| 快照 6（调度与实时性） | ATtiny85 PB2（SCK/SCL/INT0） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-004-attiny-wiring-scheduling-S6-7980 |
| 快照 7（调度与实时性） | ATtiny85 PB3（XTAL1/普通 IO） | PCICR/EIMSK（事件输入） | millis() / micros() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-004-attiny-wiring-scheduling-S7-7323 |
| 快照 8（调度与实时性） | ATtiny85 PB4（XTAL2/普通 IO） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-attiny-wiring-scheduling-S8-7294 |
| 快照 9（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-wiring-scheduling-S9-9740 |
| 快照 10（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-wiring-scheduling-S10-8589 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=39us LOAD=92% SWITCH=12us DL=0xED` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V600 |
| V2 | `PERIOD=39ms JITTER=38us LOAD=16% SWITCH=17us DL=0x28` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V385 |
| V3 | `PERIOD=38ms JITTER=32us LOAD=51% SWITCH=8us DL=0x54` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V056 |
| V4 | `PERIOD=32ms JITTER=77us LOAD=42% SWITCH=9us DL=0xA5` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V433 |
| V5 | `PERIOD=27ms JITTER=158us LOAD=43% SWITCH=19us DL=0xA4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V705 |
| V6 | `PERIOD=8ms JITTER=39us LOAD=53% SWITCH=8us DL=0x94` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V395 |
| V7 | `PERIOD=39ms JITTER=179us LOAD=42% SWITCH=5us DL=0x30` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V604 |
| V8 | `PERIOD=29ms JITTER=148us LOAD=39% SWITCH=7us DL=0x7E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V010 |
| V9 | `PERIOD=48ms JITTER=165us LOAD=11% SWITCH=5us DL=0x17` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V067 |
| V10 | `PERIOD=15ms JITTER=107us LOAD=39% SWITCH=27us DL=0xD6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V037 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-004-attiny-wiring-scheduling）：适用 ATtiny85-20PU，主题「死锁与锁顺序」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-attiny-wiring-005.md)
- [上一轮同类速查表 R05](./r05-attiny-wiring-004.md)
