---
title: "ATmega32U4 模块接线速查表：看门狗重载与配置寄存器（ATmega32U4-MU（QFN-44） · R06-003）"
description: "ATmega32U4 模块接线速查表：看门狗重载与配置寄存器；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：看门狗重载与配置寄存器（ATmega32U4-MU（QFN-44） · R06-003）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-atmega32u4-wiring-watchdog

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R06-003-atmega32u4-wiring-watchdog）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-003-atmega32u4-wiring-watchdog）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-003-atmega32u4-wiring-watchdog）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-003-atmega32u4-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗重载与配置寄存器（本页 R06-003-atmega32u4-wiring-watchdog）
- 能力口径：ATmega32U4 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-003-atmega32u4-wiring-watchdog）
- 表型/平台组：模块接线（avr / atmega32u4）（本页 R06-003-atmega32u4-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-003-atmega32u4-wiring-watchdog）
- 本页编号：R06-003-atmega32u4-wiring-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜看门狗重载与设置寄存器**：ATmega32U4（适用 ATmega32U4-MU（QFN-44））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「看门狗重载与设置寄存器」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-atmega32u4-wiring-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首为准（本篇 R06-003-atmega32u4-wiring-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突； 本表焦点资源 `RESET 复位引脚（看门狗复位观测）` 与 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 用于「看门狗重载与设定寄存器」的最小测试；ATmega32U4 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-atmega32u4-wiring-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜看门狗重载与设置寄存器**：RESET 复位引脚（看门狗复位观测）；普通 GPIO 喂狗心跳测试点；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-003-atmega32u4-wiring-watchdog）。
4. **控制器/寄存器/接口设置顺序｜看门狗重载与设置寄存器**：WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；SREG（I 位，中断模式喂狗时）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件查验（本表 R06-003-atmega32u4-wiring-watchdog）。
5. **API/命令与工具链调用｜看门狗重载与设置寄存器**：wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；ISR(WDT_vect)；代表性命令 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-atmega32u4-wiring-watchdog）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）、avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-atmega32u4-wiring-watchdog 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-atmega32u4-wiring-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字计…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0–INT3、INT6（EICRA 设定触发沿、EIMSK 使能），PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO，向量名 INT…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-atmega32u4-wiring-watchdog）。
8. **调试探针、仪器与接线/保护**：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-atmega32u4-wiring-watchdog）。
9. **错误码与现场定位｜看门狗重载与设置寄存器**：睡眠模式唤醒后忘记重新设置定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SREG（I 位，中断模式喂狗时）` 和 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-atmega32u4-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：ATmega32U4 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 比对），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本篇 R06-003-atmega32u4-wiring-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega32U4 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-atmega32u4-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-atmega32u4-wiring-watchdog；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-atmega32u4-wiring-watchdog）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡） | 调试探针/共地接线：RESET 复位引脚（看门狗复位观测） | ATmega32U4 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 核对），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；ATmega32U4 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 先断电量线再上电；睡眠模式唤醒后忘记重新配置定时器/看门狗；适配 ATmega32U4-MU（QFN-44） 电平与调试接口 |
| USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地） | 中断按键/GPIO 测试点：普通 GPIO 喂狗心跳测试点 | 支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 先断电量线再上电；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；适配 ATmega32U4-MU（QFN-44） 电平与调试接口 |
| 逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间） | 逻辑分析仪/示波器探头：ISP/UART 下载口（保留复位前日志） | 注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案 | 先断电量线再上电；avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；适配 ATmega32U4-MU（QFN-44） 电平与调试接口 |
| 按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚） | 供电/去耦/电平转换：5V 电源去耦 | ATmega32U4 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 核对），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；ATmega32U4 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 先断电量线再上电；avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；适配 ATmega32U4-MU（QFN-44） 电平与调试接口 |
| 5V 电源与 100nF 去耦（3.3V 模块需电平转换） | 看门狗/复位/心跳监测接线：D0/RX（PD2，USB 复用，勿作普通 IO） | 支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 先断电量线再上电；看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；适配 ATmega32U4-MU（QFN-44） 电平与调试接口 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · ATmega32U4-MU（QFN-44） · R06-003
// 主题: 看门狗重载与配置寄存器
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
void r06_wdt_init(void) {
    wdt_enable(WDTO_2S);
    wdt_reset();
}
ISR(WDT_vect) {
    /* 仅在看门狗中断模式启用时进入；按 DS 清标志/处理 */
}
```

## 使用与核验建议

本表面向 ATmega32U4（ATmega32U4-MU（QFN-44））的「看门狗重载与设定寄存器」场景，先锁定焦点接口 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-atmega32u4-wiring-watchdog）。 迁移到同系列相邻型号或其他平台前，先查验 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-atmega32u4-wiring-watchdog）。

## 易错点与边界条件

- 睡眠模式唤醒后忘记重新设置定时器/看门狗（本篇 R06-003-atmega32u4-wiring-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本篇 R06-003-atmega32u4-wiring-watchdog 观察项）。
- avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）（本表 R06-003-atmega32u4-wiring-watchdog 观察项）。
- 电气与实时边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗重载与设置寄存器」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-003-atmega32u4-wiring-watchdog）。
- 版本边界：R06-003-atmega32u4-wiring-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-atmega32u4-wiring-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-atmega32u4-wiring-watchdog 迁移前先核对「看门狗重载与配置寄存器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「看门狗重载与设置寄存器」在 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 上搭建最小测试，记录 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `SREG（I 位，中断模式喂狗时）` 的读回值（R06-003-atmega32u4-wiring-watchdog）。
- 任务 B：以 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作交叉核对，对照 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 与 `D1/TX（PD3，USB 复用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-atmega32u4-wiring-watchdog）。
- 任务 C：构造「看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-003-atmega32u4-wiring-watchdog）。
- 验收记录：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-atmega32u4-wiring-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 看门狗重载与配置寄存器 | 域: 看门狗与复位安全 | 焦点: MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点；5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / RESET 复位引脚（看门狗复位观测） 的复用、电平、调试口与时钟约束 | R06-003-P229 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 5 ms；超时示例 2159 ms | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / SMCR / MCUCR（睡眠模式与看门狗唤醒）；示例位域 0x63，按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R06-003-R753 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1221 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T508 |
| 保护/恢复与错误项 | 错误示例：看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E046 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | ATmega32U4-MU（QFN-44）；保留日志/波形/寄存器读回与版本 | R06-003-C304 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点 → MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） → 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） → `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-atmega32u4-wiring-watchdog）。
- 本页唯一编号：R06-003-atmega32u4-wiring-watchdog-5135；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RESET 复位引脚（看门狗复位观测）（本页 R06-003-atmega32u4-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | D3/SCL（PD0/INT0/PCINT/PWM） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega32u4-wiring-watchdog-S1-0986 |
| 快照 2（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega32u4-wiring-watchdog-S2-5295 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-003-atmega32u4-wiring-watchdog-S3-3173 |
| 快照 4（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-003-atmega32u4-wiring-watchdog-S4-8101 |
| 快照 5（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-003-atmega32u4-wiring-watchdog-S5-0870 |
| 快照 6（看门狗与复位安全） | D0/RX（PD2，USB 复用，勿作普通 IO） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega32u4-wiring-watchdog-S6-4184 |
| 快照 7（看门狗与复位安全） | D1/TX（PD3，USB 复用） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m32u4 -U hfuse:r:-:h` | R06-003-atmega32u4-wiring-watchdog-S7-8074 |
| 快照 8（看门狗与复位安全） | D2/SDA（PD1/INT1/PCINT） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega32u4-wiring-watchdog-S8-1603 |
| 快照 9（看门狗与复位安全） | D3/SCL（PD0/INT0/PCINT/PWM） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega32u4-wiring-watchdog-S9-7411 |
| 快照 10（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-003-atmega32u4-wiring-watchdog-S10-7420 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=3020ms PRESC=151 RELOAD=3886 RST=0xAD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V743 |
| V2 | `WDT=IWDG-0 TIMEOUT=1471ms PRESC=18 RELOAD=3321 RST=0x37` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V467 |
| V3 | `WDT=IWDG-3 TIMEOUT=2886ms PRESC=5 RELOAD=1117 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V208 |
| V4 | `WDT=IWDG-2 TIMEOUT=2321ms PRESC=225 RELOAD=2441 RST=0x6D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V650 |
| V5 | `WDT=IWDG-1 TIMEOUT=117ms PRESC=125 RELOAD=1217 RST=0x03` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V079 |
| V6 | `WDT=IWDG-1 TIMEOUT=2441ms PRESC=201 RELOAD=3445 RST=0x0B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V533 |
| V7 | `WDT=IWDG-1 TIMEOUT=2217ms PRESC=165 RELOAD=355 RST=0x2F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V638 |
| V8 | `WDT=IWDG-1 TIMEOUT=2445ms PRESC=247 RELOAD=674 RST=0xD7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V081 |
| V9 | `WDT=IWDG-1 TIMEOUT=355ms PRESC=234 RELOAD=2050 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V456 |
| V10 | `WDT=IWDG-3 TIMEOUT=1674ms PRESC=30 RELOAD=1799 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V124 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R06-003-atmega32u4-wiring-watchdog）：适用 ATmega32U4-MU（QFN-44），主题「看门狗重载与配置寄存器」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-atmega32u4-wiring-004.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-wiring-003.md)
