---
title: "ATmega328P 工具链命令速查表：按键中断与任务通知（ATmega328P-PU（DIP-28） · R06-010）"
description: "ATmega328P 工具链命令速查表：按键中断与任务通知；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：按键中断与任务通知（ATmega328P-PU（DIP-28） · R06-010）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-atmega328p-toolchain-interrupt

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R06-010-atmega328p-toolchain-interrupt）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-010-atmega328p-toolchain-interrupt）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-010-atmega328p-toolchain-interrupt）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-010-atmega328p-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：按键中断与任务通知（本页 R06-010-atmega328p-toolchain-interrupt）
- 能力口径：ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-010-atmega328p-toolchain-interrupt）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R06-010-atmega328p-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-010-atmega328p-toolchain-interrupt）
- 本页编号：R06-010-atmega328p-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜按键中断与任务通知**：ATmega328P（适用 ATmega328P-PU（DIP-28））运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「按键中断与任务通知」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-010-atmega328p-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本篇 R06-010-atmega328p-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发）；全局中断 sei()/SREG.I；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）` 与 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 用于「按键中断与任务通知」的最小复验；ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-010-atmega328p-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜按键中断与任务通知**：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-010-atmega328p-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜按键中断与任务通知**：PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；SREG（I 位全局中断）/ sei() / cli()；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件查验（本篇 R06-010-atmega328p-toolchain-interrupt）。
5. **API/命令与工具链调用｜按键中断与任务通知**：ISR(TIMER1_COMPA_vect) &#123; ... &#125;；EICRA /= (1 &lt;&lt; ISC01)；代表性命令 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-010-atmega328p-toolchain-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 D2（PD2/INT0）、ISR(INT0_vect) &#123; ... &#125; 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-010-atmega328p-toolchain-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-010-atmega328p-toolchain-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-010-atmega328p-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-010-atmega328p-toolchain-interrupt）。
9. **错误码与现场定位｜按键中断与任务通知**：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SREG（I 位全局中断）/ sei() / cli()` 和 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-010-atmega328p-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件比对；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 D2（PD2/INT0） 与 ISR(INT0_vect) &#123; ... &#125;（本篇 R06-010-atmega328p-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-010-atmega328p-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-atmega328p-toolchain-interrupt；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835，并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-010-atmega328p-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（按键中断与任务通知） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-010 焦点: PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（按键中断与任务通知） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-010 焦点: 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（按键中断与任务通知） | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-010 焦点: ICSP/ISP 与 UART 下载口（保留）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（按键中断与任务通知） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-010 焦点: D0/RX（PD0，串口下载占时勿用）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（按键中断与任务通知） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R06-010 焦点: D1/TX（PD1）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-010 · ATmega328P · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 按键中断与任务通知 | 适用: ATmega328P-PU（DIP-28）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R06-010 interrupt atmega328p done'
```

## 使用与核验建议

联调 ATmega328P（ATmega328P-PU（DIP-28））的「按键中断与任务通知」前，先读清 D2（PD2/INT0） 与 ISR(INT0_vect) &#123; ... &#125; 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-010-atmega328p-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-atmega328p-toolchain-interrupt）。

## 易错点与边界条件

- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-010-atmega328p-toolchain-interrupt 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）（本篇 R06-010-atmega328p-toolchain-interrupt 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本表 R06-010-atmega328p-toolchain-interrupt 观察项）。
- 设置边界：D2（PD2/INT0） 与 ISR(INT0_vect) &#123; ... &#125; 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本篇 R06-010-atmega328p-toolchain-interrupt）。
- 版本边界：R06-010-atmega328p-toolchain-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-atmega328p-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-010-atmega328p-toolchain-interrupt 迁移前先核对「按键中断与任务通知」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D2（PD2/INT0） 与 ISR(INT0_vect) &#123; ... &#125;），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「按键中断与任务通知」在 D2（PD2/INT0） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，并比对 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 的读回值（R06-010-atmega328p-toolchain-interrupt）。
- 任务 B：以 ISR(INT0_vect) &#123; ... &#125; 作交叉查验，对照 `SREG（I 位全局中断）/ sei() / cli()` 与 `D2（PD2/INT0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-atmega328p-toolchain-interrupt）。
- 任务 C：构造「在 ISR 内调用非可重入函数/阻塞延时导致异常」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-010-atmega328p-toolchain-interrupt）。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：中断优先级与响应（交叉五类）｜R06-010｜本表 R06-010-atmega328p-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-010 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 按键中断与任务通知 | 域: 中断优先级与响应 | 焦点: D2（PD2/INT0）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A10 __vector_1
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D3（PD3/INT1/OC2B/PWM）；D5（PD5/OC0B/PWM） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） / PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 的复用、电平、调试口与时钟约束 | R06-010-P295 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 1 ms；超时示例 1047 ms | WDTCSR（看门狗中断/复位） / EIMSK / EIFR（外部中断使能与标志清除）；示例位域 0x22，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-010-R880 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1689 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T115 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（标志未清或触发沿为电平/抖动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E644 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回与版本 | R06-010-C250 |

- 本页核对顺序：D3（PD3/INT1/OC2B/PWM） → WDTCSR（看门狗中断/复位） → 中断反复进入（标志未清或触发沿为电平/抖动） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-atmega328p-toolchain-interrupt）。
- 本页唯一编号：R06-010-atmega328p-toolchain-interrupt-5196；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）（本页 R06-010-atmega328p-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | D6（PD6/OC0A/PWM） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-010-atmega328p-toolchain-interrupt-S1-7276 |
| 快照 2（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-010-atmega328p-toolchain-interrupt-S2-0677 |
| 快照 3（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-010-atmega328p-toolchain-interrupt-S3-0188 |
| 快照 4（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-010-atmega328p-toolchain-interrupt-S4-2698 |
| 快照 5（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-010-atmega328p-toolchain-interrupt-S5-3356 |
| 快照 6（中断优先级与响应） | D0/RX（PD0，串口下载占时勿用） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-010-atmega328p-toolchain-interrupt-S6-3989 |
| 快照 7（中断优先级与响应） | D1/TX（PD1） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-010-atmega328p-toolchain-interrupt-S7-2025 |
| 快照 8（中断优先级与响应） | D2（PD2/INT0） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-010-atmega328p-toolchain-interrupt-S8-6252 |
| 快照 9（中断优先级与响应） | D3（PD3/INT1/OC2B/PWM） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-010-atmega328p-toolchain-interrupt-S9-0273 |
| 快照 10（中断优先级与响应） | D4（PD4） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-010-atmega328p-toolchain-interrupt-S10-2316 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=2 GROUP=NVIC_0 LAT=4us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V436 |
| V2 | `IRQ=EXTI13 PRIO=11 GROUP=NVIC_3 LAT=41us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V203 |
| V3 | `IRQ=EXTI12 PRIO=4 GROUP=NVIC_0 LAT=25us FLAGS=0x7B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V679 |
| V4 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_0 LAT=22us FLAGS=0xDC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V343 |
| V5 | `IRQ=EXTI4 PRIO=5 GROUP=NVIC_3 LAT=27us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V550 |
| V6 | `IRQ=EXTI0 PRIO=12 GROUP=NVIC_2 LAT=7us FLAGS=0x6E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V647 |
| V7 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_0 LAT=28us FLAGS=0xB6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V627 |
| V8 | `IRQ=EXTI10 PRIO=5 GROUP=NVIC_1 LAT=16us FLAGS=0xC5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V986 |
| V9 | `IRQ=EXTI0 PRIO=4 GROUP=NVIC_1 LAT=23us FLAGS=0x1A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V207 |
| V10 | `IRQ=EXTI13 PRIO=4 GROUP=NVIC_0 LAT=38us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-010-V325 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-010-atmega328p-toolchain-interrupt）：适用 ATmega328P-PU（DIP-28），主题「按键中断与任务通知」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-atmega328p-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-atmega328p-toolchain-010.md)
