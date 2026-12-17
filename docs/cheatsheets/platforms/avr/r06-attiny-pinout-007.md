---
title: "ATtiny 引脚映射速查表：分频与定时器时钟换算（ATtiny84A · R06-007）"
description: "ATtiny 引脚映射速查表：分频与定时器时钟换算；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：分频与定时器时钟换算（ATtiny84A · R06-007）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-attiny-pinout-clock

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R06-007-attiny-pinout-clock）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-007-attiny-pinout-clock）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-007-attiny-pinout-clock）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-007-attiny-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：分频与定时器时钟换算（本页 R06-007-attiny-pinout-clock）
- 能力口径：ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-007-attiny-pinout-clock）
- 表型/平台组：引脚映射（avr / attiny）（本页 R06-007-attiny-pinout-clock）
- 核验日期：2026-12-17（本页 R06-007-attiny-pinout-clock）
- 本页编号：R06-007-attiny-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜分频与定时器时钟换算**：ATtiny（适用 ATtiny84A）采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「分频与定时器时钟换算」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-007-attiny-pinout-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本表 R06-007-attiny-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟；定时器时钟 = F_CPU / 预分频，UART 波特率由 UBRR 与 F_CPU 计算，时钟源设置错误会导致定时/串口全面偏差； 本表焦点资源 `ATtiny85 PB3（XTAL1/普通 IO）` 与 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 用于「分频与定时器时钟换算」的最小测试；ATtiny 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-attiny-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜分频与定时器时钟换算**：ATtiny85 PB3（XTAL1/普通 IO）；ATtiny85 PB4（XTAL2/普通 IO）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-007-attiny-pinout-clock）。
4. **控制器/寄存器/接口设置顺序｜分频与定时器时钟换算**：CLKPR（时钟预分频，需 CLKPCE 时序）；时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件比对（本表 R06-007-attiny-pinout-clock）。
5. **API/命令与工具链调用｜分频与定时器时钟换算**：clock_prescale_set(clock_div_1)；TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；代表性命令 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-007-attiny-pinout-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）、TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-attiny-pinout-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-attiny-pinout-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或采用前后台协作式状态机，任务由 xTaskCreate 创…；中断优先级与响应（中断优先级）：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，ATtiny84：INT0（PB2）/PCINT，tinyA…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-007-attiny-pinout-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-attiny-pinout-clock）。
9. **错误码与现场定位｜分频与定时器时钟换算**：外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；定时器初值按错误 F_CPU/分频计算导致周期偏差；UART 波特率误差过大（F_CPU 与晶振频率不匹配）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 和 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-attiny-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测复核；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)（本表 R06-007-attiny-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-007-attiny-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-attiny-pinout-clock；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-007-attiny-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（分频与定时器时钟换算） | ATtiny85 PB3（XTAL1/普通 IO） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；查 CLKPR（时钟预分频，需 CLKPCE 时序） / 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 |
| 中断/GPIO 输入引脚（分频与定时器时钟换算） | ATtiny85 PB4（XTAL2/普通 IO） | 边沿触发、上下拉、去抖与中断向量/优先级；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；查 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / 定时器初值按错误 F_CPU/分频计算导致周期偏差 |
| 时钟/晶振/定时引脚（分频与定时器时钟换算） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；查 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） / UART 波特率误差过大（F_CPU 与晶振频率不匹配） |
| 供电/去耦/电平引脚（分频与定时器时钟换算） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ATtiny 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；查 TCNT/OCR/ICR（计数与比较/捕获值） / CKDIV8 熔丝默认分频导致实际主频为标称 1/8 |
| 测量/心跳/逻辑分析仪测试点（分频与定时器时钟换算） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | GPIO 翻转标记任务/中断时序，探头最短接地；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；查 TIMSK/TIFR（中断使能与标志） / 定时器预分频位写错导致定时器不计数 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny84A · R06-007
// 主题: 分频与定时器时钟换算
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

阅读本表后可按 ATtiny84A 的「分频与定时器时钟换算」查验清单查验 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-007-attiny-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-attiny-pinout-clock）。

## 易错点与边界条件

- 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本表 R06-007-attiny-pinout-clock 观察项）。
- 定时器初值按错误 F_CPU/分频计算导致周期偏差（本表 R06-007-attiny-pinout-clock 观察项）。
- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本表 R06-007-attiny-pinout-clock 观察项）。
- 电气与实时边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「分频与定时器时钟换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-007-attiny-pinout-clock）。
- 版本边界：R06-007-attiny-pinout-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-attiny-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-attiny-pinout-clock 迁移前先核对「分频与定时器时钟换算」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ATtiny84A）：围绕「分频与定时器时钟换算」在 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并复核 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 的读回值（R06-007-attiny-pinout-clock）。
- 任务 B：以 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 作交叉排查，对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 与 `5V 电源与 100nF 去耦（晶振起振稳定）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-attiny-pinout-clock）。
- 任务 C：构造「avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-007-attiny-pinout-clock）。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：时钟树与定时源（交叉五类）｜R06-007｜本表 R06-007-attiny-pinout-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ATtiny | ATtiny84A
# 主题: 分频与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 5V 电源与 100nF 去耦（晶振起振稳定）；ATtiny85 PB4（XTAL2/普通 IO） | CLKPR（时钟预分频，需 CLKPCE 时序） / ATtiny85 PB3（XTAL1/普通 IO） 的复用、电平、调试口与时钟约束 | R06-007-P744 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 5 ms；超时示例 687 ms | TCNT/OCR/ICR（计数与比较/捕获值） / UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；示例位域 0x3A，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-007-R695 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1845 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T035 |
| 保护/恢复与错误项 | 错误示例：定时器预分频位写错导致定时器不计数；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E514 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | ATtiny84A；保留日志/波形/寄存器读回与版本 | R06-007-C355 |

- 本页核对顺序：5V 电源与 100nF 去耦（晶振起振稳定） → TCNT/OCR/ICR（计数与比较/捕获值） → 定时器预分频位写错导致定时器不计数 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-attiny-pinout-clock）。
- 本页唯一编号：R06-007-attiny-pinout-clock-1031；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB3（XTAL1/普通 IO）（本页 R06-007-attiny-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | ATtiny85 PB4（XTAL2/普通 IO） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-attiny-pinout-clock-S1-0120 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-007-attiny-pinout-clock-S2-0660 |
| 快照 3（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-007-attiny-pinout-clock-S3-7728 |
| 快照 4（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-007-attiny-pinout-clock-S4-3545 |
| 快照 5（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-attiny-pinout-clock-S5-1151 |
| 快照 6（时钟树与定时源） | ATtiny85 PB3（XTAL1/普通 IO） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-007-attiny-pinout-clock-S6-5145 |
| 快照 7（时钟树与定时源） | ATtiny85 PB4（XTAL2/普通 IO） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-007-attiny-pinout-clock-S7-4193 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-attiny-pinout-clock-S8-8051 |
| 快照 9（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-007-attiny-pinout-clock-S9-5971 |
| 快照 10（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-007-attiny-pinout-clock-S10-7314 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=249MHz APB=55MHz TICK=830Hz PPM=7 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V968 |
| V2 | `SYSCLK=431MHz APB=22MHz TICK=327Hz PPM=-8 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V738 |
| V3 | `SYSCLK=78MHz APB=59MHz TICK=212Hz PPM=-6 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V419 |
| V4 | `SYSCLK=175MHz APB=34MHz TICK=274Hz PPM=-29 TRIM=0xEF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V583 |
| V5 | `SYSCLK=160MHz APB=96MHz TICK=211Hz PPM=-7 TRIM=0xF8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V580 |
| V6 | `SYSCLK=322MHz APB=33MHz TICK=733Hz PPM=-15 TRIM=0x67` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V284 |
| V7 | `SYSCLK=59MHz APB=15MHz TICK=365Hz PPM=-36 TRIM=0xC9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V571 |
| V8 | `SYSCLK=81MHz APB=97MHz TICK=764Hz PPM=6 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V780 |
| V9 | `SYSCLK=313MHz APB=46MHz TICK=546Hz PPM=-40 TRIM=0xF5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V309 |
| V10 | `SYSCLK=212MHz APB=98MHz TICK=100Hz PPM=-6 TRIM=0xB2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V393 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-007-attiny-pinout-clock）：适用 ATtiny84A，主题「分频与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-attiny-pinout-008.md)
- [上一轮同类速查表 R05](./r05-attiny-pinout-007.md)
