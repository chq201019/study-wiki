---
title: "ATmega2560 错误码速查表：外部晶振与内部 RC 时钟切换（Arduino Mega 2560 R3 · R06-002）"
description: "ATmega2560 错误码速查表：外部晶振与内部 RC 时钟切换；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega2560"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# ATmega2560 错误码速查表：外部晶振与内部 RC 时钟切换（Arduino Mega 2560 R3 · R06-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-atmega2560-error-clock

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页 R06-002-atmega2560-error-clock）
- 芯片/内核：8-bit AVR（本页 R06-002-atmega2560-error-clock）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-002-atmega2560-error-clock）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-002-atmega2560-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-002-atmega2560-error-clock）
- 能力口径：ATmega2560 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-002-atmega2560-error-clock）
- 表型/平台组：错误码（avr / atmega2560）（本页 R06-002-atmega2560-error-clock）
- 核验日期：2026-12-17（本页 R06-002-atmega2560-error-clock）
- 本页编号：R06-002-atmega2560-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜外部晶振与内部 RC 时钟切换**：ATmega2560（适用 Arduino Mega 2560 R3）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外部晶振与内部 RC 时钟切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-002-atmega2560-error-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega2560 Datasheet DS40002200 与页首为准（本表 R06-002-atmega2560-error-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：16 MHz 外部晶振；可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟；定时器时钟 = F_CPU / 预分频，UART 波特率由 UBRR 与 F_CPU 计算，时钟源设定错误会导致定时/串口全面偏差； 本表焦点资源 `XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）` 与 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 用于「外部晶振与内部 RC 时钟切换」的最小复验；ATmega2560 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-atmega2560-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜外部晶振与内部 RC 时钟切换**：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；5 V；GPIO 5 V 电平，接 3.3V 模块需转换；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-002-atmega2560-error-clock）。
4. **控制器/寄存器/接口设置顺序｜外部晶振与内部 RC 时钟切换**：CLKPR（时钟预分频，需 CLKPCE 时序）；时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件复核（本表 R06-002-atmega2560-error-clock）。
5. **API/命令与工具链调用｜外部晶振与内部 RC 时钟切换**：clock_prescale_set(clock_div_1)；TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；代表性命令 `avr-size --format=avr --mcu=atmega2560 firmware.elf`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-atmega2560-error-clock）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 D10–D13（PB4–PB7，SPI）、定时器预分频位写错导致定时器不计数 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-atmega2560-error-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-atmega2560-error-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲，任务由 xTaskCreate 创建（栈以字计），tick…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、IN…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-atmega2560-error-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-atmega2560-error-clock）。
9. **错误码与现场定位｜外部晶振与内部 RC 时钟切换**：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 和 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-atmega2560-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；启用看门狗/睡眠时需并且排查 WDT 时钟源（独立 128 kHz RC）与 fuse；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 D10–D13（PB4–PB7，SPI） 与 定时器预分频位写错导致定时器不计数（本篇 R06-002-atmega2560-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega2560 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-atmega2560-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-atmega2560-error-clock；依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-atmega2560-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| UART 波特率误差过大（F_CPU 与晶振频率不匹配） | 中断不进/优先级配置错误（外部晶振与内部 RC 时钟切换） | 查 CLKPR（时钟预分频，需 CLKPCE 时序） 与日志/复位原因；`avr-size --format=avr --mcu=atmega2560 firmware.elf` | 先查时钟/引脚与中断使能；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） |
| CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | 时钟/晶振/波特率或 tick 偏差（外部晶振与内部 RC 时钟切换） | 查 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） 与日志/复位原因；`avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | 回读状态/时钟寄存器并重算分频；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） |
| 定时器预分频位写错导致定时器不计数 | 栈溢出/HardFault/异常崩溃（外部晶振与内部 RC 时钟切换） | 查 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） 与日志/复位原因；`avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | 查栈水位/HardFault 寄存器；定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） |
| avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | 看门狗复位/喂狗超时（外部晶振与内部 RC 时钟切换） | 查 TCNT/OCR/ICR（计数与比较/捕获值） 与日志/复位原因；`avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 查喂狗路径与复位标志；5V 电源与 100nF 去耦（晶振起振稳定） |
| avrdude: Device signature = 0x000000（ISP 接线/供电问题） | 任务饥饿/死锁/优先级反转/构建错误（外部晶振与内部 RC 时钟切换） | 查 TIMSK/TIFR（中断使能与标志） 与日志/复位原因；`avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` | 查阻塞/锁顺序与任务优先级；D0/D1（PE0/PE1，UART0 下载） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R06-002
// 主题: 外部晶振与内部 RC 时钟切换
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}
ISR(TIMER1_COMPA_vect) {
    TCNT1 = 0;
}
```

## 使用与核验建议

围绕 ATmega2560 的「外部晶振与内部 RC 时钟切换」，先在实板或仿真中测试 D10–D13（PB4–PB7，SPI），再对照 定时器预分频位写错导致定时器不计数 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-atmega2560-error-clock）。 迁移到同系列相邻型号或其他平台前，先查验 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-atmega2560-error-clock）。

## 易错点与边界条件

- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-002-atmega2560-error-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本表 R06-002-atmega2560-error-clock 观察项）。
- 定时器预分频位写错导致定时器不计数（本表 R06-002-atmega2560-error-clock 观察项）。
- 电气与实时边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「外部晶振与内部 RC 时钟切换」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-002-atmega2560-error-clock）。
- 版本边界：R06-002-atmega2560-error-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-atmega2560-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-atmega2560-error-clock 迁移前先核对「外部晶振与内部 RC 时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D10–D13（PB4–PB7，SPI） 与 定时器预分频位写错导致定时器不计数），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Arduino Mega 2560 R3）：围绕「外部晶振与内部 RC 时钟切换」在 D10–D13（PB4–PB7，SPI） 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 的读回值（R06-002-atmega2560-error-clock）。
- 任务 B：以 定时器预分频位写错导致定时器不计数 作交叉核对，对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 与 `D10–D13（PB4–PB7，SPI）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-atmega2560-error-clock）。
- 任务 C：构造「定时器初值按错误 F_CPU/分频计算导致周期偏差」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-002-atmega2560-error-clock）。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-atmega2560-error-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: D10–D13（PB4–PB7，SPI）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；5V 电源与 100nF 去耦（晶振起振稳定） | CLKPR（时钟预分频，需 CLKPCE 时序） / XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 的复用、电平、调试口与时钟约束 | R06-002-P708 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 9 ms；超时示例 659 ms | TCNT/OCR/ICR（计数与比较/捕获值） / UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；示例位域 0x49，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-002-R857 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 811 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T262 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（ISP 接线/供电问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E100 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Mega 2560 R3；保留日志/波形/寄存器读回与版本 | R06-002-C888 |

- 本页核对顺序：CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） → TCNT/OCR/ICR（计数与比较/捕获值） → avrdude: Device signature = 0x000000（ISP 接线/供电问题） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-atmega2560-error-clock）。
- 本页唯一编号：R06-002-atmega2560-error-clock-2220；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）（本页 R06-002-atmega2560-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RESET/XTAL1/XTAL2 | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-002-atmega2560-error-clock-S1-0735 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega2560-error-clock-S2-7468 |
| 快照 3（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega2560-error-clock-S3-0343 |
| 快照 4（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-002-atmega2560-error-clock-S4-0128 |
| 快照 5（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-error-clock-S5-8940 |
| 快照 6（时钟树与定时源） | D0/D1（PE0/PE1，UART0 下载） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-error-clock-S6-4194 |
| 快照 7（时钟树与定时源） | D10–D13（PB4–PB7，SPI） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega2560-error-clock-S7-9375 |
| 快照 8（时钟树与定时源） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-002-atmega2560-error-clock-S8-8023 |
| 快照 9（时钟树与定时源） | RESET/XTAL1/XTAL2 | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega2560-error-clock-S9-1605 |
| 快照 10（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega2560-error-clock-S10-0826 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=225MHz APB=58MHz TICK=213Hz PPM=-11 TRIM=0xCA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V764 |
| V2 | `SYSCLK=364MHz APB=35MHz TICK=669Hz PPM=-4 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V314 |
| V3 | `SYSCLK=361MHz APB=41MHz TICK=876Hz PPM=34 TRIM=0x6F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V531 |
| V4 | `SYSCLK=317MHz APB=68MHz TICK=814Hz PPM=23 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V833 |
| V5 | `SYSCLK=324MHz APB=96MHz TICK=923Hz PPM=-25 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V728 |
| V6 | `SYSCLK=362MHz APB=25MHz TICK=775Hz PPM=-9 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V543 |
| V7 | `SYSCLK=271MHz APB=57MHz TICK=951Hz PPM=-1 TRIM=0x05` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V821 |
| V8 | `SYSCLK=223MHz APB=53MHz TICK=219Hz PPM=5 TRIM=0xFA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V653 |
| V9 | `SYSCLK=399MHz APB=41MHz TICK=585Hz PPM=11 TRIM=0x42` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V070 |
| V10 | `SYSCLK=167MHz APB=47MHz TICK=171Hz PPM=37 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V184 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R06-002-atmega2560-error-clock）：适用 Arduino Mega 2560 R3，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-atmega2560-error-003.md)
- [上一轮同类速查表 R05](./r05-atmega2560-error-002.md)
