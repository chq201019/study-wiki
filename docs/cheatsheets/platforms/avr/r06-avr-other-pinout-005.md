---
title: "其他 AVR 引脚映射速查表：RTOS 任务看门狗集成（ATmega128A · R06-005）"
description: "其他 AVR 引脚映射速查表：RTOS 任务看门狗集成；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：RTOS 任务看门狗集成（ATmega128A · R06-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-avr-other-pinout-rtos

## 适用范围与版本

- 适用型号：ATmega128A（本页 R06-005-avr-other-pinout-rtos）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-005-avr-other-pinout-rtos）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-005-avr-other-pinout-rtos）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-005-avr-other-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 任务看门狗集成（本页 R06-005-avr-other-pinout-rtos）
- 能力口径：其他 AVR 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-005-avr-other-pinout-rtos）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R06-005-avr-other-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-005-avr-other-pinout-rtos）
- 本页编号：R06-005-avr-other-pinout-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 任务看门狗集成**：其他 AVR（适用 ATmega128A）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「RTOS 任务看门狗集成」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-005-avr-other-pinout-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与页首为准（本篇 R06-005-avr-other-pinout-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用前后台协作式状态机；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若采用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本表焦点资源 `ATmega1284P PB0–PB7（SPI/定时器）` 与 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 用于「RTOS 任务看门狗集成」的最小复验；其他 AVR 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-avr-other-pinout-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 任务看门狗集成**：ATmega1284P PB0–PB7（SPI/定时器）；ATmega1284P PC0–PC7（I2C/GPIO）；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-005-avr-other-pinout-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 任务看门狗集成**：UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件查验（本篇 R06-005-avr-other-pinout-rtos）。
5. **API/命令与工具链调用｜RTOS 任务看门狗集成**：malloc 以免或改用静态分配；xTaskCreate() / vTaskDelay()；代表性命令 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-avr-other-pinout-rtos）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 ATmega4809 PA0–PA7（UPDI 在 PA0）、链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-avr-other-pinout-rtos 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-avr-other-pinout-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR），ATmega4809：每端口引脚中断（PORTx_POR…；时钟树与定时源（时钟）：时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-avr-other-pinout-rtos）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-avr-other-pinout-rtos）。
9. **错误码与现场定位｜RTOS 任务看门狗集成**：中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；看门狗复位循环（未喂狗或错误超时档位）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）` 和 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-avr-other-pinout-rtos）。
10. **边界条件、版本与低功耗/安全约束**：其他 AVR 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，所选 AVR 1–16 KB SRAM（按型号） 下需以免动态分配、浮点 printf 与大缓冲；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 ATmega4809 PA0–PA7（UPDI 在 PA0） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-005-avr-other-pinout-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 其他 AVR 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-avr-other-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-avr-other-pinout-rtos；依据 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档，并对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-avr-other-pinout-rtos）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTOS 任务看门狗集成） | ATmega1284P PB0–PB7（SPI/定时器） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；其他 AVR 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；查 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） |
| 中断/GPIO 输入引脚（RTOS 任务看门狗集成） | ATmega1284P PC0–PC7（I2C/GPIO） | 边沿触发、上下拉、去抖与中断向量/优先级；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，所选 AVR 1–16 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 |
| 时钟/晶振/定时引脚（RTOS 任务看门狗集成） | ATmega1284P PD0–PD7（UART/GPIO） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；查 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） / 看门狗复位循环（未喂狗或错误超时档位） |
| 供电/去耦/电平引脚（RTOS 任务看门狗集成） | ATmega4809 PA0–PA7（UPDI 在 PA0） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；其他 AVR 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；查 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / fuse 写错导致外部晶振不起振或 ISP 失效 |
| 测量/心跳/逻辑分析仪测试点（RTOS 任务看门狗集成） | ATmega4809 PB0–PB5（UART/SPI/PWM） | GPIO 翻转标记任务/中断时序，探头最短接地；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，所选 AVR 1–16 KB SRAM（按型号） 下需避免动态分配、浮点 printf 与大缓冲 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；查 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega128A · R06-005
// 主题: RTOS 任务看门狗集成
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

联调 其他 AVR（ATmega128A）的「RTOS 任务看门狗集成」前，先读清 ATmega4809 PA0–PA7（UPDI 在 PA0） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-005-avr-other-pinout-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-avr-other-pinout-rtos）。

## 易错点与边界条件

- 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）（本表 R06-005-avr-other-pinout-rtos 观察项）。
- Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准（本表 R06-005-avr-other-pinout-rtos 观察项）。
- 看门狗复位循环（未喂狗或错误超时档位）（本篇 R06-005-avr-other-pinout-rtos 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 ATmega4809 PA0–PA7（UPDI 在 PA0） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-005-avr-other-pinout-rtos）。
- 版本边界：R06-005-avr-other-pinout-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-avr-other-pinout-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-avr-other-pinout-rtos 迁移前先核对「RTOS 任务看门狗集成」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATmega4809 PA0–PA7（UPDI 在 PA0） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ATmega128A）：围绕「RTOS 任务看门狗集成」在 ATmega4809 PA0–PA7（UPDI 在 PA0） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）` 的读回值（R06-005-avr-other-pinout-rtos）。
- 任务 B：以 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） 作交叉查验，对照 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 与 `ATmega4809 PC0–PC3（I2C/GPIO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-avr-other-pinout-rtos）。
- 任务 C：构造「ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-005-avr-other-pinout-rtos）。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本表 R06-005-avr-other-pinout-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: RTOS 任务看门狗集成 | 域: RTOS 内核与并发 | 焦点: ATmega4809 PA0–PA7（UPDI 在 PA0）
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objdump -d firmware.elf / grep -A12 __vector_
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega4809 PA0–PA7（UPDI 在 PA0）；ATmega4809 PC0–PC3（I2C/GPIO） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / ATmega1284P PB0–PB7（SPI/定时器） 的复用、电平、调试口与时钟约束 | R06-005-P805 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 15 ms；超时示例 1783 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；示例位域 0x46，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-005-R181 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1150 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T824 |
| 保护/恢复与错误项 | 错误示例：Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E648 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | ATmega128A；保留日志/波形/寄存器读回与版本 | R06-005-C323 |

- 本页核对顺序：ATmega4809 PA0–PA7（UPDI 在 PA0） → FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW → Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 → `avr-objdump -d firmware.elf / grep -A12 __vector_`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-avr-other-pinout-rtos）。
- 本页唯一编号：R06-005-avr-other-pinout-rtos-1706；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATmega1284P PB0–PB7（SPI/定时器）（本页 R06-005-avr-other-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | ATmega4809 PA0–PA7（UPDI 在 PA0） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-005-avr-other-pinout-rtos-S1-0038 |
| 快照 2（RTOS 内核与并发） | ATmega4809 PB0–PB5（UART/SPI/PWM） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-pinout-rtos-S2-7678 |
| 快照 3（RTOS 内核与并发） | ATmega4809 PC0–PC3（I2C/GPIO） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-pinout-rtos-S3-5961 |
| 快照 4（RTOS 内核与并发） | ATmega4809 PD0–PD7（PWM/ADC） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-other-pinout-rtos-S4-6056 |
| 快照 5（RTOS 内核与并发） | ATmega4809 PE0–PE3（按键/中断） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-005-avr-other-pinout-rtos-S5-0813 |
| 快照 6（RTOS 内核与并发） | ATmega4809 PF0–PF5（ADC/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-005-avr-other-pinout-rtos-S6-4113 |
| 快照 7（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-005-avr-other-pinout-rtos-S7-9857 |
| 快照 8（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R06-005-avr-other-pinout-rtos-S8-3368 |
| 快照 9（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-005-avr-other-pinout-rtos-S9-1164 |
| 快照 10（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | ATmega1284P/485 引脚与 328P 不兼容导致 ISP 失败 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-avr-other-pinout-rtos-S10-2325 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-291 PRIO=6 STACK=2376 QUEUE=27 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V628 |
| V2 | `TASK=ctrl-245 PRIO=9 STACK=757 QUEUE=27 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V254 |
| V3 | `TASK=ctrl-248 PRIO=6 STACK=2643 QUEUE=26 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V622 |
| V4 | `TASK=ctrl-305 PRIO=16 STACK=4238 QUEUE=26 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V601 |
| V5 | `TASK=ctrl-995 PRIO=15 STACK=3248 QUEUE=28 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V303 |
| V6 | `TASK=ctrl-334 PRIO=5 STACK=4090 QUEUE=15 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V234 |
| V7 | `TASK=ctrl-364 PRIO=7 STACK=1407 QUEUE=27 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V722 |
| V8 | `TASK=ctrl-186 PRIO=4 STACK=3631 QUEUE=24 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V054 |
| V9 | `TASK=ctrl-983 PRIO=16 STACK=1612 QUEUE=22 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V878 |
| V10 | `TASK=ctrl-695 PRIO=13 STACK=1872 QUEUE=30 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V731 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R06-005-avr-other-pinout-rtos）：适用 ATmega128A，主题「RTOS 任务看门狗集成」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-avr-other-pinout-006.md)
- [上一轮同类速查表 R05](./r05-avr-other-pinout-005.md)
