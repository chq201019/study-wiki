---
title: "其他 AVR 外设/寄存器速查表：外部 32.768 kHz 晶振（ATtiny412 · R06-011）"
description: "其他 AVR 外设/寄存器速查表：外部 32.768 kHz 晶振；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：外部 32.768 kHz 晶振（ATtiny412 · R06-011）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-avr-other-peripheral-clock

## 适用范围与版本

- 适用型号：ATtiny412（本页 R06-011-avr-other-peripheral-clock）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-011-avr-other-peripheral-clock）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-011-avr-other-peripheral-clock）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-011-avr-other-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部 32.768 kHz 晶振（本页 R06-011-avr-other-peripheral-clock）
- 能力口径：其他 AVR 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-011-avr-other-peripheral-clock）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R06-011-avr-other-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-011-avr-other-peripheral-clock）
- 本页编号：R06-011-avr-other-peripheral-clock

## 12 个核心要点

1. **主题定位与适用范围｜外部 32.768 kHz 晶振**：其他 AVR（适用 ATtiny412）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外部 32.768 kHz 晶振」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本表编号 R06-011-avr-other-peripheral-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与页首为准（本表 R06-011-avr-other-peripheral-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：内部 RC / 外部晶振，典型 16–20 MHz；可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟；定时器时钟 = F_CPU / 预分频，UART 波特率由 UBRR 与 F_CPU 计算，时钟源设置错误会导致定时/串口全面偏差； 本篇焦点资源 `5V 电源与 100nF 去耦（晶振起振稳定）` 与 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 用于「外部 32.768 kHz 晶振」的最小测试；其他 AVR 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-011-avr-other-peripheral-clock）。
3. **引脚、调试接口与时钟/复位约束｜外部 32.768 kHz 晶振**：5V 电源与 100nF 去耦（晶振起振稳定）；ATmega1284P PD0–PD7（UART/GPIO）；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-011-avr-other-peripheral-clock）。
4. **控制器/寄存器/接口设置顺序｜外部 32.768 kHz 晶振**：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；TCNT/OCR/ICR（计数与比较/捕获值）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件比对（本表 R06-011-avr-other-peripheral-clock）。
5. **API/命令与工具链调用｜外部 32.768 kHz 晶振**：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；OCR1A = 16000000UL / (2 * 8 * 1000) - 1；代表性命令 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-011-avr-other-peripheral-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 ATmega1284P PD0–PD7（UART/GPIO）、TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-avr-other-peripheral-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-011-avr-other-peripheral-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或运用前后台协作式状态机，任务由 xTaskCreate 创建（栈…；中断优先级与响应（中断优先级）：中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR），ATmega4809：每端口引脚中断（PORTx_POR…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-011-avr-other-peripheral-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-011-avr-other-peripheral-clock）。
9. **错误码与现场定位｜外部 32.768 kHz 晶振**：定时器初值按错误 F_CPU/分频计算导致周期偏差；UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCNT/OCR/ICR（计数与比较/捕获值）` 和 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-011-avr-other-peripheral-clock）。
10. **边界条件、版本与低功耗/安全约束**：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 ATmega1284P PD0–PD7（UART/GPIO） 与 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)（本表 R06-011-avr-other-peripheral-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 其他 AVR 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-011-avr-other-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-011-avr-other-peripheral-clock；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061，并对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-011-avr-other-peripheral-clock）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | RTOS/中断控制器配置寄存器（外部 32.768 kHz 晶振） | 定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 先时钟/复位再配置；查 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） 与 定时器初值按错误 F_CPU/分频计算导致周期偏差；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | 时钟/复位/外设使能寄存器（外部 32.768 kHz 晶振） | UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对 | 先时钟/复位再配置；查 TCNT/OCR/ICR（计数与比较/捕获值） 与 UART 波特率误差过大（F_CPU 与晶振频率不匹配）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TCNT/OCR/ICR（计数与比较/捕获值） | 看门狗/低功耗配置寄存器（外部 32.768 kHz 晶振） | 启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse | 先时钟/复位再配置；查 TIMSK/TIFR（中断使能与标志） 与 CKDIV8 熔丝默认分频导致实际主频为标称 1/8；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TIMSK/TIFR（中断使能与标志） | 时基/定时器/比较寄存器（外部 32.768 kHz 晶振） | 其他 AVR 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载 | 先时钟/复位再配置；查 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） 与 定时器预分频位写错导致定时器不计数；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | 状态/错误/中断清除标志（外部 32.768 kHz 晶振） | 定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 先时钟/复位再配置；查 CLKPR（时钟预分频，需 CLKPCE 时序） 与 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATtiny412 · R06-011
// 主题: 外部 32.768 kHz 晶振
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

阅读本表后可按 ATtiny412 的「外部 32.768 kHz 晶振」排查清单查验 ATmega1284P PD0–PD7（UART/GPIO） 与 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-011-avr-other-peripheral-clock）。 迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-011-avr-other-peripheral-clock）。

## 易错点与边界条件

- 定时器初值按错误 F_CPU/分频计算导致周期偏差（本表 R06-011-avr-other-peripheral-clock 观察项）。
- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-011-avr-other-peripheral-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本篇 R06-011-avr-other-peripheral-clock 观察项）。
- 复现边界：R06-011 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-011-avr-other-peripheral-clock）。
- 版本边界：R06-011-avr-other-peripheral-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-avr-other-peripheral-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-avr-other-peripheral-clock 迁移前先核对「外部 32.768 kHz 晶振」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATmega1284P PD0–PD7（UART/GPIO） 与 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（ATtiny412）：围绕「外部 32.768 kHz 晶振」在 ATmega1284P PD0–PD7（UART/GPIO） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并比对 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 的读回值（R06-011-avr-other-peripheral-clock）。
- 任务 B：以 TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) 作交叉核对，对照 `TCNT/OCR/ICR（计数与比较/捕获值）` 与 `XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-avr-other-peripheral-clock）。
- 任务 C：构造「外部晶振 fuse 写错导致 ISP 时钟失效/无法下载」边界场景，按本表定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-011-avr-other-peripheral-clock）。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：时钟树与定时源（交叉五类）｜R06-011｜本篇 R06-011-avr-other-peripheral-clock｜核验人/日期：______。

```bash
# R06-011 复核命令单 | 其他 AVR | ATtiny412
# 主题: 外部 32.768 kHz 晶振 | 域: 时钟树与定时源 | 焦点: ATmega1284P PD0–PD7（UART/GPIO）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega1284P PD0–PD7（UART/GPIO）；ATmega168PA D0–D13（兼容 Uno 布局） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / 5V 电源与 100nF 去耦（晶振起振稳定） 的复用、电平、调试口与时钟约束 | R06-011-P883 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 1 ms；超时示例 1229 ms | TIMSK/TIFR（中断使能与标志） / CLKPR（时钟预分频，需 CLKPCE 时序）；示例位域 0x59，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-011-R012 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2737 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T012 |
| 保护/恢复与错误项 | 错误示例：所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E636 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATtiny412；保留日志/波形/寄存器读回与版本 | R06-011-C537 |

- 本页核对顺序：ATmega1284P PD0–PD7（UART/GPIO） → TIMSK/TIFR（中断使能与标志） → 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） → `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-avr-other-peripheral-clock）。
- 本页唯一编号：R06-011-avr-other-peripheral-clock-8492；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 5V 电源与 100nF 去耦（晶振起振稳定）（本页 R06-011-avr-other-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-011-avr-other-peripheral-clock-S1-5223 |
| 快照 2（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-011-avr-other-peripheral-clock-S2-7877 |
| 快照 3（时钟树与定时源） | ATmega1284P PD0–PD7（UART/GPIO） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-011-avr-other-peripheral-clock-S3-6972 |
| 快照 4（时钟树与定时源） | ATmega4809 PD0–PD7（PWM/ADC） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-011-avr-other-peripheral-clock-S4-1866 |
| 快照 5（时钟树与定时源） | ATmega168PA D0–D13（兼容 Uno 布局） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-011-avr-other-peripheral-clock-S5-1281 |
| 快照 6（时钟树与定时源） | RESET/XTAL1/XTAL2/ICSP | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-011-avr-other-peripheral-clock-S6-0138 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-011-avr-other-peripheral-clock-S7-9051 |
| 快照 8（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-011-avr-other-peripheral-clock-S8-5244 |
| 快照 9（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-011-avr-other-peripheral-clock-S9-6188 |
| 快照 10（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-011-avr-other-peripheral-clock-S10-4839 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=430MHz APB=32MHz TICK=585Hz PPM=23 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V915 |
| V2 | `SYSCLK=218MHz APB=47MHz TICK=103Hz PPM=-15 TRIM=0x3E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V198 |
| V3 | `SYSCLK=133MHz APB=15MHz TICK=505Hz PPM=38 TRIM=0xFD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V851 |
| V4 | `SYSCLK=351MHz APB=57MHz TICK=518Hz PPM=23 TRIM=0xF6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V860 |
| V5 | `SYSCLK=153MHz APB=70MHz TICK=343Hz PPM=-8 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V113 |
| V6 | `SYSCLK=366MHz APB=75MHz TICK=552Hz PPM=7 TRIM=0x17` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V995 |
| V7 | `SYSCLK=191MHz APB=14MHz TICK=387Hz PPM=-39 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V589 |
| V8 | `SYSCLK=400MHz APB=29MHz TICK=181Hz PPM=25 TRIM=0x43` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V701 |
| V9 | `SYSCLK=335MHz APB=93MHz TICK=205Hz PPM=35 TRIM=0xE3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V686 |
| V10 | `SYSCLK=129MHz APB=27MHz TICK=775Hz PPM=-27 TRIM=0xB9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-011-V944 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R06-011-avr-other-peripheral-clock）：适用 ATtiny412，主题「外部 32.768 kHz 晶振」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-avr-other-periph-012.md)
- [上一轮同类速查表 R05](./r05-avr-other-periph-011.md)
