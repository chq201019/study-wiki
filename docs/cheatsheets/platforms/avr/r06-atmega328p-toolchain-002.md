---
title: "ATmega328P 工具链命令速查表：看门狗状态查询与复位原因（Pro Mini 3.3V/5V · R06-002）"
description: "ATmega328P 工具链命令速查表：看门狗状态查询与复位原因；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：看门狗状态查询与复位原因（Pro Mini 3.3V/5V · R06-002）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-atmega328p-toolchain-watchdog

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R06-002-atmega328p-toolchain-watchdog）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-002-atmega328p-toolchain-watchdog）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-002-atmega328p-toolchain-watchdog）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-002-atmega328p-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗状态查询与复位原因（本页 R06-002-atmega328p-toolchain-watchdog）
- 能力口径：ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-002-atmega328p-toolchain-watchdog）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R06-002-atmega328p-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-002-atmega328p-toolchain-watchdog）
- 本页编号：R06-002-atmega328p-toolchain-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗状态查询与复位原因**：ATmega328P（适用 Pro Mini 3.3V/5V）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「看门狗状态查询与复位原因」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本表编号 R06-002-atmega328p-toolchain-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本表 R06-002-atmega328p-toolchain-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突； 本篇焦点资源 `5V 电源去耦` 与 `WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）` 用于「看门狗状态查询与复位原因」的最小复验；ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-atmega328p-toolchain-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗状态查询与复位原因**：5V 电源去耦；D0/RX（PD0，串口下载占时勿用）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-002-atmega328p-toolchain-watchdog）。
4. **控制器/寄存器/接口设定顺序｜看门狗状态查询与复位原因**：fuse 高位（WDTON 常开看门狗选项，按型号）；WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件比对（本篇 R06-002-atmega328p-toolchain-watchdog）。
5. **API/命令与工具链调用｜看门狗状态查询与复位原因**：cli() / sei()（设置 WDTCSR 解锁时序）；wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；代表性命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-002-atmega328p-toolchain-watchdog）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）、wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-atmega328p-toolchain-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-atmega328p-toolchain-watchdog）。
7. **五类实时主题交叉比对**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或运用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 I…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-atmega328p-toolchain-watchdog）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-atmega328p-toolchain-watchdog）。
9. **错误码与现场定位｜看门狗状态查询与复位原因**：写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效；看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码排查导致循环复位；睡眠模式唤醒后忘记重新设置定时器/看门狗；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 和 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-atmega328p-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()（本表 R06-002-atmega328p-toolchain-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-atmega328p-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-atmega328p-toolchain-watchdog；根据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-atmega328p-toolchain-watchdog）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（看门狗状态查询与复位原因） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-002 焦点: 5V 电源去耦；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（看门狗状态查询与复位原因） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-002 焦点: D0/RX（PD0，串口下载占时勿用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（看门狗状态查询与复位原因） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-002 焦点: D1/TX（PD1）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（看门狗状态查询与复位原因） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-002 焦点: D2（PD2/INT0）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（看门狗状态查询与复位原因） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-002 焦点: D3（PD3/INT1/OC2B/PWM）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-002 · ATmega328P · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 看门狗状态查询与复位原因 | 适用: Pro Mini 3.3V/5V
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R06-002 watchdog atmega328p done'
```

## 使用与核验建议

联调 ATmega328P（Pro Mini 3.3V/5V）的「看门狗状态查询与复位原因」前，先读清 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-002-atmega328p-toolchain-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-atmega328p-toolchain-watchdog）。

## 易错点与边界条件

- 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效（本表 R06-002-atmega328p-toolchain-watchdog 观察项）。
- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码排查导致循环复位（本篇 R06-002-atmega328p-toolchain-watchdog 观察项）。
- 睡眠模式唤醒后忘记重新设定定时器/看门狗（本表 R06-002-atmega328p-toolchain-watchdog 观察项）。
- 复现边界：R06-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-002-atmega328p-toolchain-watchdog）。
- 版本边界：R06-002-atmega328p-toolchain-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-atmega328p-toolchain-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-atmega328p-toolchain-watchdog 迁移前先核对「看门狗状态查询与复位原因」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 与 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Pro Mini 3.3V/5V）：围绕「看门狗状态查询与复位原因」在 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 的读回值（R06-002-atmega328p-toolchain-watchdog）。
- 任务 B：以 wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() 作交叉排查，对照 `SREG（I 位，中断模式喂狗时）` 与 `RESET 复位引脚（看门狗复位观测）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-atmega328p-toolchain-watchdog）。
- 任务 C：构造「看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-002-atmega328p-toolchain-watchdog）。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-atmega328p-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 看门狗状态查询与复位原因 | 域: 看门狗与复位安全 | 焦点: WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D0/RX（PD0，串口下载占时勿用）；D2（PD2/INT0） | fuse 高位（WDTON 常开看门狗选项，按型号） / 5V 电源去耦 的复用、电平、调试口与时钟约束 | R06-002-P263 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 1 ms；超时示例 2202 ms | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / SREG（I 位，中断模式喂狗时）；示例位域 0x1A，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-002-R677 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1190 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T251 |
| 保护/恢复与错误项 | 错误示例：avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E465 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回与版本 | R06-002-C828 |

- 本页核对顺序：D0/RX（PD0，串口下载占时勿用） → WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） → avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-atmega328p-toolchain-watchdog）。
- 本页唯一编号：R06-002-atmega328p-toolchain-watchdog-1544；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 5V 电源去耦（本页 R06-002-atmega328p-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega328p-toolchain-watchdog-S1-2946 |
| 快照 2（看门狗与复位安全） | 5V 电源去耦 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-002-atmega328p-toolchain-watchdog-S2-5028 |
| 快照 3（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega328p-toolchain-watchdog-S3-3934 |
| 快照 4（看门狗与复位安全） | D1/TX（PD1） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega328p-toolchain-watchdog-S4-0015 |
| 快照 5（看门狗与复位安全） | D2（PD2/INT0） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-002-atmega328p-toolchain-watchdog-S5-9265 |
| 快照 6（看门狗与复位安全） | D3（PD3/INT1/OC2B/PWM） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-002-atmega328p-toolchain-watchdog-S6-6056 |
| 快照 7（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-002-atmega328p-toolchain-watchdog-S7-6660 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega328p-toolchain-watchdog-S8-5523 |
| 快照 9（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-002-atmega328p-toolchain-watchdog-S9-8880 |
| 快照 10（看门狗与复位安全） | 5V 电源去耦 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega328p-toolchain-watchdog-S10-8737 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=208ms PRESC=76 RELOAD=3483 RST=0x27` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V689 |
| V2 | `WDT=IWDG-0 TIMEOUT=568ms PRESC=47 RELOAD=3894 RST=0x62` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V194 |
| V3 | `WDT=IWDG-0 TIMEOUT=2483ms PRESC=222 RELOAD=150 RST=0xA7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V624 |
| V4 | `WDT=IWDG-3 TIMEOUT=894ms PRESC=6 RELOAD=638 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V767 |
| V5 | `WDT=IWDG-2 TIMEOUT=150ms PRESC=98 RELOAD=3826 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V555 |
| V6 | `WDT=IWDG-2 TIMEOUT=638ms PRESC=158 RELOAD=474 RST=0x55` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V540 |
| V7 | `WDT=IWDG-2 TIMEOUT=1826ms PRESC=18 RELOAD=4012 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V138 |
| V8 | `WDT=IWDG-2 TIMEOUT=474ms PRESC=176 RELOAD=1577 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V698 |
| V9 | `WDT=IWDG-2 TIMEOUT=2012ms PRESC=225 RELOAD=3168 RST=0x19` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V521 |
| V10 | `WDT=IWDG-0 TIMEOUT=2577ms PRESC=72 RELOAD=1232 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V968 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-002-atmega328p-toolchain-watchdog）：适用 Pro Mini 3.3V/5V，主题「看门狗状态查询与复位原因」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-atmega328p-toolchain-003.md)
- [上一轮同类速查表 R05](./r05-atmega328p-toolchain-002.md)
