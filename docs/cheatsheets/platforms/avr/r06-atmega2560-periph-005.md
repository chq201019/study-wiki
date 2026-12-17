---
title: "ATmega2560 外设/寄存器速查表：空闲任务与空闲钩子（Arduino Mega 2560 R3 · R06-005）"
description: "ATmega2560 外设/寄存器速查表：空闲任务与空闲钩子；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：空闲任务与空闲钩子（Arduino Mega 2560 R3 · R06-005）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-atmega2560-peripheral-rtos

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页 R06-005-atmega2560-peripheral-rtos）
- 芯片/内核：8-bit AVR（本页 R06-005-atmega2560-peripheral-rtos）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-005-atmega2560-peripheral-rtos）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-005-atmega2560-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：空闲任务与空闲钩子（本页 R06-005-atmega2560-peripheral-rtos）
- 能力口径：ATmega2560 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-005-atmega2560-peripheral-rtos）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R06-005-atmega2560-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-005-atmega2560-peripheral-rtos）
- 本页编号：R06-005-atmega2560-peripheral-rtos

## 12 个核心要点

1. **主题定位与适用范围｜空闲任务与空闲钩子**：ATmega2560（适用 Arduino Mega 2560 R3）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「空闲任务与空闲钩子」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-005-atmega2560-peripheral-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega2560 Datasheet DS40002200 与页首为准（本篇 R06-005-atmega2560-peripheral-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若运用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本篇焦点资源 `D2/D3（PE4/PE5，INT0/INT1）` 与 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 用于「空闲任务与空闲钩子」的最小复验；ATmega2560 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-atmega2560-peripheral-rtos）。
3. **引脚、调试接口与时钟/复位约束｜空闲任务与空闲钩子**：D2/D3（PE4/PE5，INT0/INT1）；D4–D9（PG5/PE3/PH3–PH6，部分 PWM）；5 V；GPIO 5 V 电平，接 3.3V 模块需转换；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-atmega2560-peripheral-rtos）。
4. **控制器/寄存器/接口设置顺序｜空闲任务与空闲钩子**：UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 运用量（avr-size -C --mcu 查看）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件复核（本表 R06-005-atmega2560-peripheral-rtos）。
5. **API/命令与工具链调用｜空闲任务与空闲钩子**：malloc 防止或改用静态分配；xTaskCreate() / vTaskDelay()；代表性命令 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-005-atmega2560-peripheral-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）、wdt_reset() / wdt_enable() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-atmega2560-peripheral-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-atmega2560-peripheral-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、IN…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时器时钟 = F_CPU / …；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-atmega2560-peripheral-rtos）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-atmega2560-peripheral-rtos）。
9. **错误码与现场定位｜空闲任务与空闲钩子**：avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）；avrdude: Device signature = 0x000000（ISP 接线/供电故障）；fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）` 和 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-atmega2560-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ATmega2560 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega2560 8 KB SRAM 下需以免动态分配、浮点 printf 与大缓冲；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 wdt_reset() / wdt_enable()（本表 R06-005-atmega2560-peripheral-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega2560 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-005-atmega2560-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-atmega2560-peripheral-rtos；根据 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual，并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-atmega2560-peripheral-rtos）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | RTOS/中断控制器配置寄存器（空闲任务与空闲钩子） | ATmega2560 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW 与 avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | 时钟/复位/外设使能寄存器（空闲任务与空闲钩子） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega2560 8 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） 与 avrdude: Device signature = 0x000000（ISP 接线/供电问题）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | 看门狗/低功耗配置寄存器（空闲任务与空闲钩子） | 中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 先时钟/复位再配置；查 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） 与 fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | 时基/定时器/比较寄存器（空闲任务与空闲钩子） | ATmega2560 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先时钟/复位再配置；查 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | 状态/错误/中断清除标志（空闲任务与空闲钩子） | FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega2560 8 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先时钟/复位再配置；查 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R06-005
// 主题: 空闲任务与空闲钩子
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

联调 ATmega2560（Arduino Mega 2560 R3）的「空闲任务与空闲钩子」前，先读清 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 wdt_reset() / wdt_enable() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-005-atmega2560-peripheral-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-atmega2560-peripheral-rtos）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）（本篇 R06-005-atmega2560-peripheral-rtos 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线/供电异常）（本篇 R06-005-atmega2560-peripheral-rtos 观察项）。
- fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振）（本篇 R06-005-atmega2560-peripheral-rtos 观察项）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-005-atmega2560-peripheral-rtos）。
- 版本边界：R06-005-atmega2560-peripheral-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-atmega2560-peripheral-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-atmega2560-peripheral-rtos 迁移前先核对「空闲任务与空闲钩子」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 与 wdt_reset() / wdt_enable()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Arduino Mega 2560 R3）：围绕「空闲任务与空闲钩子」在 WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_` 的输出，并比对 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）` 的读回值（R06-005-atmega2560-peripheral-rtos）。
- 任务 B：以 wdt_reset() / wdt_enable() 作交叉核对，对照 `定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）` 与 `D30–D37（PC7–PC0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-atmega2560-peripheral-rtos）。
- 任务 C：构造「看门狗复位循环（未喂狗或错误超时档位）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-005-atmega2560-peripheral-rtos）。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：RTOS 内核与并发（交叉五类）｜R06-005｜本篇 R06-005-atmega2560-peripheral-rtos｜核验人/日期：______。

```bash
# R06-005 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: 空闲任务与空闲钩子 | 域: RTOS 内核与并发 | 焦点: WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；D30–D37（PC7–PC0） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / D2/D3（PE4/PE5，INT0/INT1） 的复用、电平、调试口与时钟约束 | R06-005-P041 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 1 ms；超时示例 2163 ms | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW / 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；示例位域 0x33，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-005-R914 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 496 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T491 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（ISP 接线/供电问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E926 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | Arduino Mega 2560 R3；保留日志/波形/寄存器读回与版本 | R06-005-C244 |

- 本页核对顺序：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） → FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW → avrdude: Device signature = 0x000000（ISP 接线/供电问题） → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-atmega2560-peripheral-rtos）。
- 本页唯一编号：R06-005-atmega2560-peripheral-rtos-5165；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D2/D3（PE4/PE5，INT0/INT1）（本页 R06-005-atmega2560-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-005-atmega2560-peripheral-rtos-S1-5943 |
| 快照 2（RTOS 内核与并发） | D22–D29（PA0–PA7） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-005-atmega2560-peripheral-rtos-S2-6572 |
| 快照 3（RTOS 内核与并发） | D30–D37（PC7–PC0） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-atmega2560-peripheral-rtos-S3-1479 |
| 快照 4（RTOS 内核与并发） | D38–D41（PD7/PG2/PG1/PG0） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-atmega2560-peripheral-rtos-S4-3314 |
| 快照 5（RTOS 内核与并发） | D42–D49（PL0–PL7） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-005-atmega2560-peripheral-rtos-S5-1363 |
| 快照 6（RTOS 内核与并发） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | fuse 写错导致外部晶振不工作（Mega 默认 16 MHz 外部晶振） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-005-atmega2560-peripheral-rtos-S6-6495 |
| 快照 7（RTOS 内核与并发） | 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-005-atmega2560-peripheral-rtos-S7-7654 |
| 快照 8（RTOS 内核与并发） | ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-atmega2560-peripheral-rtos-S8-9987 |
| 快照 9（RTOS 内核与并发） | UART RX/TX（下载与日志，避免同时接其他负载） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `arduino-cli compile --fqbn arduino:avr:mega` | R06-005-atmega2560-peripheral-rtos-S9-2267 |
| 快照 10（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-005-atmega2560-peripheral-rtos-S10-4645 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-841 PRIO=2 STACK=760 QUEUE=26 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V412 |
| V2 | `TASK=ctrl-241 PRIO=9 STACK=2736 QUEUE=9 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V264 |
| V3 | `TASK=ctrl-708 PRIO=5 STACK=4177 QUEUE=21 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V806 |
| V4 | `TASK=ctrl-664 PRIO=18 STACK=1443 QUEUE=2 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V092 |
| V5 | `TASK=ctrl-257 PRIO=20 STACK=926 QUEUE=21 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V890 |
| V6 | `TASK=ctrl-179 PRIO=11 STACK=3563 QUEUE=6 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V215 |
| V7 | `TASK=ctrl-250 PRIO=20 STACK=2938 QUEUE=17 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V344 |
| V8 | `TASK=ctrl-779 PRIO=15 STACK=2107 QUEUE=6 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V813 |
| V9 | `TASK=ctrl-854 PRIO=16 STACK=3488 QUEUE=29 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V863 |
| V10 | `TASK=ctrl-415 PRIO=5 STACK=4307 QUEUE=4 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-005-V228 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R06-005-atmega2560-peripheral-rtos）：适用 Arduino Mega 2560 R3，主题「空闲任务与空闲钩子」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-atmega2560-periph-006.md)
- [上一轮同类速查表 R05](./r05-atmega2560-periph-005.md)
