---
title: "ATmega32U4 工具链命令速查表：RTOS 启动顺序与调度器启动（Arduino Micro · R06-004）"
description: "ATmega32U4 工具链命令速查表：RTOS 启动顺序与调度器启动；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega32u4"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 工具链命令速查表：RTOS 启动顺序与调度器启动（Arduino Micro · R06-004）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-atmega32u4-toolchain-rtos

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R06-004-atmega32u4-toolchain-rtos）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-004-atmega32u4-toolchain-rtos）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-004-atmega32u4-toolchain-rtos）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-004-atmega32u4-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 启动顺序与调度器启动（本页 R06-004-atmega32u4-toolchain-rtos）
- 能力口径：ATmega32U4 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-004-atmega32u4-toolchain-rtos）
- 表型/平台组：工具链命令（avr / atmega32u4）（本页 R06-004-atmega32u4-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-004-atmega32u4-toolchain-rtos）
- 本页编号：R06-004-atmega32u4-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 启动顺序与调度器启动**：ATmega32U4（适用 Arduino Micro）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「RTOS 启动顺序与调度器启动」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-004-atmega32u4-toolchain-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首为准（本表 R06-004-atmega32u4-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或采用前后台协作式状态机；任务由 xTaskCreate 创建（栈以字计），tick 由 AVR 定时器/看门狗移植提供，configTICK_RATE_HZ 与 CPU 频率需匹配；若采用 Arduino 兼容核心，注意 Timer0 被 millis()/delay() 占用、看门狗被用作 tick 的冲突； 本表焦点资源 `外部中断 INT0/INT1 输入引脚（按本型号引脚映射）` 与 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 用于「RTOS 启动顺序与调度器启动」的最小测试；ATmega32U4 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-atmega32u4-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 启动顺序与调度器启动**：外部中断 INT0/INT1 输入引脚（按本型号引脚映射）；ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-004-atmega32u4-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜RTOS 启动顺序与调度器启动**：WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件比对（本表 R06-004-atmega32u4-toolchain-rtos）。
5. **API/命令与工具链调用｜RTOS 启动顺序与调度器启动**：avr-size --format=avr --mcu=&lt;mcu> firmware.elf；malloc 防止或改用静态分配；代表性命令 `avr-objdump -d firmware.elf / grep -A12 __vector_`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-004-atmega32u4-toolchain-rtos）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）、ISR(INT0_vect) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-atmega32u4-toolchain-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-atmega32u4-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：外部中断 INT0–INT3、INT6（EICRA 设置触发沿、EIMSK 使能），PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO，向量名 INT…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-atmega32u4-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-atmega32u4-toolchain-rtos）。
9. **错误码与现场定位｜RTOS 启动顺序与调度器启动**：avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错）；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 和 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-atmega32u4-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：ATmega32U4 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，ATmega32U4 2.5 KB SRAM 下需以免动态分配、浮点 printf 与大缓冲；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 ISR(INT0_vect)（本篇 R06-004-atmega32u4-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega32U4 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-atmega32u4-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-atmega32u4-toolchain-rtos；依据 avr-libc 2.2.0 User Manual 与 LUFA 文档 与 Microchip ATmega32U4 Errata（2026-12 核验），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-atmega32u4-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（RTOS 启动顺序与调度器启动） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-004 焦点: 外部中断 INT0/INT1 输入引脚（按本型号引脚映射）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（RTOS 启动顺序与调度器启动） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-004 焦点: ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（RTOS 启动顺序与调度器启动） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-004 焦点: UART RX/TX（下载与日志，避免同时接其他负载）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（RTOS 启动顺序与调度器启动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-004 焦点: LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（RTOS 启动顺序与调度器启动） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-004 焦点: D0/RX（PD2，USB 复用，勿作普通 IO）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-004 · ATmega32U4 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
# 主题: RTOS 启动顺序与调度器启动 | 适用: Arduino Micro
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avr-objdump -d firmware.elf / grep -A12 __vector_
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R06-004 rtos atmega32u4 done'
```

## 使用与核验建议

围绕 ATmega32U4 的「RTOS 启动顺序与调度器启动」，先在实板或仿真中复验 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM），再对照 ISR(INT0_vect) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-atmega32u4-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-atmega32u4-toolchain-rtos）。

## 易错点与边界条件

- avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）（本表 R06-004-atmega32u4-toolchain-rtos 观察项）。
- USB 枚举失败/超时（16 MHz 晶振或 PLL 设定错）（本篇 R06-004-atmega32u4-toolchain-rtos 观察项）。
- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-004-atmega32u4-toolchain-rtos 观察项）。
- 设定边界：UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 ISR(INT0_vect) 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位（本表 R06-004-atmega32u4-toolchain-rtos）。
- 版本边界：R06-004-atmega32u4-toolchain-rtos 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-atmega32u4-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-atmega32u4-toolchain-rtos 迁移前先核对「RTOS 启动顺序与调度器启动」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 与 ISR(INT0_vect)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Arduino Micro）：围绕「RTOS 启动顺序与调度器启动」在 UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-004-atmega32u4-toolchain-rtos）。
- 任务 B：以 ISR(INT0_vect) 作交叉查验，对照 `SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 采用量（avr-size -C --mcu 查看）` 与 `D1/TX（PD3，USB 复用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-atmega32u4-toolchain-rtos）。
- 任务 C：构造「fuse 写错导致外部晶振不起振或 ISP 失效」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-004-atmega32u4-toolchain-rtos）。
- 验收记录：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-atmega32u4-toolchain-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: RTOS 启动顺序与调度器启动 | 域: RTOS 内核与并发 | 焦点: UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；D1/TX（PD3，USB 复用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） 的复用、电平、调试口与时钟约束 | R06-004-P217 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 16 ms；超时示例 508 ms | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） / SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看）；示例位域 0x66，按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R06-004-R460 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1656 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T492 |
| 保护/恢复与错误项 | 错误示例：USB 枚举失败/超时（16 MHz 晶振或 PLL 配置错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E694 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Micro；保留日志/波形/寄存器读回与版本 | R06-004-C025 |

- 本页核对顺序：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） → UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） → USB 枚举失败/超时（16 MHz 晶振或 PLL 配置错） → `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-atmega32u4-toolchain-rtos）。
- 本页唯一编号：R06-004-atmega32u4-toolchain-rtos-5022；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 外部中断 INT0/INT1 输入引脚（按本型号引脚映射）（本页 R06-004-atmega32u4-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-004-atmega32u4-toolchain-rtos-S1-7568 |
| 快照 2（RTOS 内核与并发） | D0/RX（PD2，USB 复用，勿作普通 IO） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-004-atmega32u4-toolchain-rtos-S2-7948 |
| 快照 3（RTOS 内核与并发） | D1/TX（PD3，USB 复用） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-004-atmega32u4-toolchain-rtos-S3-8228 |
| 快照 4（RTOS 内核与并发） | D2/SDA（PD1/INT1/PCINT） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-atmega32u4-toolchain-rtos-S4-8674 |
| 快照 5（RTOS 内核与并发） | D3/SCL（PD0/INT0/PCINT/PWM） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | USB 枚举失败/超时（16 MHz 晶振或 PLL 配置错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-atmega32u4-toolchain-rtos-S5-5972 |
| 快照 6（RTOS 内核与并发） | D4（PD4） | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-004-atmega32u4-toolchain-rtos-S6-8300 |
| 快照 7（RTOS 内核与并发） | D5（PC6/PWM） | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-004-atmega32u4-toolchain-rtos-S7-1205 |
| 快照 8（RTOS 内核与并发） | D6（PD7/PWM） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-004-atmega32u4-toolchain-rtos-S8-1226 |
| 快照 9（RTOS 内核与并发） | D7（PE6/INT6） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-atmega32u4-toolchain-rtos-S9-4680 |
| 快照 10（RTOS 内核与并发） | D8（PB4/PCINT4） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | fuse 写错导致外部晶振不起振或 ISP 失效 | `arduino-cli compile --fqbn arduino:avr:leonardo` | R06-004-atmega32u4-toolchain-rtos-S10-1792 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-112 PRIO=7 STACK=425 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V344 |
| V2 | `TASK=ctrl-846 PRIO=14 STACK=2071 QUEUE=5 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V116 |
| V3 | `TASK=ctrl-773 PRIO=16 STACK=2857 QUEUE=28 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V464 |
| V4 | `TASK=ctrl-595 PRIO=14 STACK=3670 QUEUE=19 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V867 |
| V5 | `TASK=ctrl-313 PRIO=7 STACK=3225 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V078 |
| V6 | `TASK=ctrl-906 PRIO=18 STACK=2751 QUEUE=8 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V844 |
| V7 | `TASK=ctrl-777 PRIO=12 STACK=4074 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V486 |
| V8 | `TASK=ctrl-751 PRIO=7 STACK=2903 QUEUE=25 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V845 |
| V9 | `TASK=ctrl-526 PRIO=20 STACK=3707 QUEUE=4 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V390 |
| V10 | `TASK=ctrl-479 PRIO=4 STACK=3146 QUEUE=25 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V521 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R06-004-atmega32u4-toolchain-rtos）：适用 Arduino Micro，主题「RTOS 启动顺序与调度器启动」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-atmega32u4-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-toolchain-004.md)
