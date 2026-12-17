---
title: "ATmega328P 工具链命令速查表：中断屏蔽与任务隔离（Arduino Uno R3 · R06-003）"
description: "ATmega328P 工具链命令速查表：中断屏蔽与任务隔离；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：中断屏蔽与任务隔离（Arduino Uno R3 · R06-003）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-atmega328p-toolchain-scheduling

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R06-003-atmega328p-toolchain-scheduling）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-003-atmega328p-toolchain-scheduling）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-003-atmega328p-toolchain-scheduling）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-003-atmega328p-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：中断屏蔽与任务隔离（本页 R06-003-atmega328p-toolchain-scheduling）
- 能力口径：ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-003-atmega328p-toolchain-scheduling）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R06-003-atmega328p-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-003-atmega328p-toolchain-scheduling）
- 本页编号：R06-003-atmega328p-toolchain-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜中断屏蔽与任务隔离**：ATmega328P（适用 Arduino Uno R3）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断屏蔽与任务隔离」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-003-atmega328p-toolchain-scheduling；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本篇 R06-003-atmega328p-toolchain-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量； 本表焦点资源 `D2（PD2/INT0）` 与 `SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 排查）` 用于「中断屏蔽与任务隔离」的最小测试；ATmega328P 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-atmega328p-toolchain-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜中断屏蔽与任务隔离**：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-003-atmega328p-toolchain-scheduling）。
4. **控制器/寄存器/接口设置顺序｜中断屏蔽与任务隔离**：FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 核对）；TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件复核（本篇 R06-003-atmega328p-toolchain-scheduling）。
5. **API/命令与工具链调用｜中断屏蔽与任务隔离**：millis() / micros()；TCNT1 获取（16-bit 周期测量）；代表性命令 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-003-atmega328p-toolchain-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）、忙等延时阻塞其他任务/事件处理 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-atmega328p-toolchain-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-atmega328p-toolchain-scheduling）。
7. **五类实时主题交叉复核**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 I…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-atmega328p-toolchain-scheduling）。
8. **调试探针、仪器与接线/保护**：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-atmega328p-toolchain-scheduling）。
9. **错误码与现场定位｜中断屏蔽与任务隔离**：RAM 不足导致 FreeRTOS 堆/任务栈溢出；忙等延时阻塞其他任务/事件处理；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 和 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-atmega328p-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机；任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 与 忙等延时阻塞其他任务/事件处理（本表 R06-003-atmega328p-toolchain-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-atmega328p-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-atmega328p-toolchain-scheduling；根据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835，并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-atmega328p-toolchain-scheduling）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（中断屏蔽与任务隔离） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-003 焦点: D2（PD2/INT0）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（中断屏蔽与任务隔离） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-003 焦点: D3（PD3/INT1/OC2B/PWM）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（中断屏蔽与任务隔离） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-003 焦点: D4（PD4）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（中断屏蔽与任务隔离） | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-003 焦点: 普通 GPIO 任务心跳测试点（D13/LED 或排针）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（中断屏蔽与任务隔离） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-003 焦点: UART TX 日志（任务状态/周期计数输出）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · ATmega328P · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 中断屏蔽与任务隔离 | 适用: Arduino Uno R3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-003 scheduling atmega328p done'
```

## 使用与核验建议

本篇面向 ATmega328P（Arduino Uno R3）的「中断屏蔽与任务隔离」场景，先锁定焦点接口 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 与 忙等延时阻塞其他任务/事件处理，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-003-atmega328p-toolchain-scheduling）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-atmega328p-toolchain-scheduling）。

## 易错点与边界条件

- RAM 不足导致 FreeRTOS 堆/任务栈溢出（本篇 R06-003-atmega328p-toolchain-scheduling 观察项）。
- 忙等延时阻塞其他任务/事件处理（本表 R06-003-atmega328p-toolchain-scheduling 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本表 R06-003-atmega328p-toolchain-scheduling 观察项）。
- 设置边界：TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 与 忙等延时阻塞其他任务/事件处理 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R06-003-atmega328p-toolchain-scheduling）。
- 版本边界：R06-003-atmega328p-toolchain-scheduling 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-atmega328p-toolchain-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-atmega328p-toolchain-scheduling 迁移前先核对「中断屏蔽与任务隔离」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 与 忙等延时阻塞其他任务/事件处理），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Arduino Uno R3）：围绕「中断屏蔽与任务隔离」在 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 的读回值（R06-003-atmega328p-toolchain-scheduling）。
- 任务 B：以 忙等延时阻塞其他任务/事件处理 作交叉查验，对照 `TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）` 与 `逻辑分析仪（测量 ISR/任务抖动）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-atmega328p-toolchain-scheduling）。
- 任务 C：构造「Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-003-atmega328p-toolchain-scheduling）。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：调度与实时性（交叉五类）｜R06-003｜本篇 R06-003-atmega328p-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 中断屏蔽与任务隔离 | 域: 调度与实时性 | 焦点: TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D3（PD3/INT1/OC2B/PWM）；普通 GPIO 任务心跳测试点（D13/LED 或排针） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / D2（PD2/INT0） 的复用、电平、调试口与时钟约束 | R06-003-P167 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 2 ms；超时示例 1233 ms | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） / TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突）；示例位域 0x38，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-003-R911 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1664 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T576 |
| 保护/恢复与错误项 | 错误示例：主循环阻塞导致事件响应超时/按键丢事件；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E280 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | Arduino Uno R3；保留日志/波形/寄存器读回与版本 | R06-003-C397 |

- 本页核对顺序：D3（PD3/INT1/OC2B/PWM） → SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） → 主循环阻塞导致事件响应超时/按键丢事件 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-atmega328p-toolchain-scheduling）。
- 本页唯一编号：R06-003-atmega328p-toolchain-scheduling-1620；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D2（PD2/INT0）（本页 R06-003-atmega328p-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | D1/TX（PD1） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega328p-toolchain-scheduling-S1-6928 |
| 快照 2（调度与实时性） | D2（PD2/INT0） | PCICR/EIMSK（事件输入） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega328p-toolchain-scheduling-S2-3810 |
| 快照 3（调度与实时性） | D3（PD3/INT1/OC2B/PWM） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-atmega328p-toolchain-scheduling-S3-0384 |
| 快照 4（调度与实时性） | D4（PD4） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-toolchain-scheduling-S4-3991 |
| 快照 5（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-atmega328p-toolchain-scheduling-S5-1463 |
| 快照 6（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega328p-toolchain-scheduling-S6-2767 |
| 快照 7（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | PCICR/EIMSK（事件输入） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-003-atmega328p-toolchain-scheduling-S7-8277 |
| 快照 8（调度与实时性） | D0/RX（PD0，串口下载占时勿用） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | millis() / micros() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega328p-toolchain-scheduling-S8-1522 |
| 快照 9（调度与实时性） | D1/TX（PD1） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | TCNT1 读取（16-bit 周期测量） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega328p-toolchain-scheduling-S9-8095 |
| 快照 10（调度与实时性） | D2（PD2/INT0） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-atmega328p-toolchain-scheduling-S10-8126 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=32ms JITTER=179us LOAD=71% SWITCH=30us DL=0x95` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V849 |
| V2 | `PERIOD=29ms JITTER=67us LOAD=64% SWITCH=1us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V793 |
| V3 | `PERIOD=17ms JITTER=50us LOAD=5% SWITCH=17us DL=0x47` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V565 |
| V4 | `PERIOD=50ms JITTER=41us LOAD=51% SWITCH=15us DL=0xC2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V031 |
| V5 | `PERIOD=41ms JITTER=147us LOAD=49% SWITCH=14us DL=0xF8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V925 |
| V6 | `PERIOD=47ms JITTER=35us LOAD=48% SWITCH=20us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V357 |
| V7 | `PERIOD=35ms JITTER=144us LOAD=84% SWITCH=17us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V780 |
| V8 | `PERIOD=44ms JITTER=180us LOAD=21% SWITCH=16us DL=0x19` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V945 |
| V9 | `PERIOD=30ms JITTER=147us LOAD=80% SWITCH=14us DL=0x18` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V258 |
| V10 | `PERIOD=47ms JITTER=86us LOAD=78% SWITCH=29us DL=0xA8` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-003-V353 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-003-atmega328p-toolchain-scheduling）：适用 Arduino Uno R3，主题「中断屏蔽与任务隔离」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-atmega328p-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-atmega328p-toolchain-003.md)
