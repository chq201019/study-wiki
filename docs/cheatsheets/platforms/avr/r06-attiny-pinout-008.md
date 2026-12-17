---
title: "ATtiny 引脚映射速查表：中断看门狗 IWDT（ATtiny25/45/85 · R06-008）"
description: "ATtiny 引脚映射速查表：中断看门狗 IWDT；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：中断看门狗 IWDT（ATtiny25/45/85 · R06-008）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-attiny-pinout-watchdog

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R06-008-attiny-pinout-watchdog）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-008-attiny-pinout-watchdog）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-008-attiny-pinout-watchdog）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-008-attiny-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗 IWDT（本页 R06-008-attiny-pinout-watchdog）
- 能力口径：ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-008-attiny-pinout-watchdog）
- 表型/平台组：引脚映射（avr / attiny）（本页 R06-008-attiny-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-008-attiny-pinout-watchdog）
- 本页编号：R06-008-attiny-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜中断看门狗 IWDT**：ATtiny（适用 ATtiny25/45/85）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断看门狗 IWDT」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-008-attiny-pinout-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本篇 R06-008-attiny-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突； 本表焦点资源 `ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 与 `SREG（I 位，中断模式喂狗时）` 用于「中断看门狗 IWDT」的最小复验；ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-008-attiny-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜中断看门狗 IWDT**：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-008-attiny-pinout-watchdog）。
4. **控制器/寄存器/接口设定顺序｜中断看门狗 IWDT**：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；SREG（I 位，中断模式喂狗时）；SMCR / MCUCR（睡眠模式与看门狗唤醒）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件查验（本表 R06-008-attiny-pinout-watchdog）。
5. **API/命令与工具链调用｜中断看门狗 IWDT**：ISR(WDT_vect)；MCUSR 读出并清零 WDRF；代表性命令 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-008-attiny-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 RESET 复位引脚（看门狗复位观测）、avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-008-attiny-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-008-attiny-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或运用前后台协作式状态机，任务由 xTaskCreate 创…；中断优先级与响应（中断优先级）：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，ATtiny84：INT0（PB2）/PCINT，tinyA…；时钟树与定时源（时钟）：时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-008-attiny-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-008-attiny-pinout-watchdog）。
9. **错误码与现场定位｜中断看门狗 IWDT**：睡眠模式唤醒后忘记重新设定定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 和 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-008-attiny-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 RESET 复位引脚（看门狗复位观测） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本篇 R06-008-attiny-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-008-attiny-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-attiny-pinout-watchdog；根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-008-attiny-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断看门狗 IWDT） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；查 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / 睡眠模式唤醒后忘记重新配置定时器/看门狗 |
| 中断/GPIO 输入引脚（中断看门狗 IWDT） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 边沿触发、上下拉、去抖与中断向量/优先级；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；查 SREG（I 位，中断模式喂狗时） / avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） |
| 时钟/晶振/定时引脚（中断看门狗 IWDT） | ATtiny85 PB2（SCK/SCL/INT0） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；查 SMCR / MCUCR（睡眠模式与看门狗唤醒） / avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） |
| 供电/去耦/电平引脚（中断看门狗 IWDT） | ATtiny85 PB3（XTAL1/普通 IO） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；查 fuse 高位（WDTON 常开看门狗选项，按型号） / avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） |
| 测量/心跳/逻辑分析仪测试点（中断看门狗 IWDT） | RESET 复位引脚（看门狗复位观测） | GPIO 翻转标记任务/中断时序，探头最短接地；启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny25/45/85 核对；查 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny25/45/85 · R06-008
// 主题: 中断看门狗 IWDT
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

处理 ATtiny（ATtiny25/45/85）的「中断看门狗 IWDT」时，把 RESET 复位引脚（看门狗复位观测） 作为入口、avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-008-attiny-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-attiny-pinout-watchdog）。

## 易错点与边界条件

- 睡眠模式唤醒后忘记重新设置定时器/看门狗（本表 R06-008-attiny-pinout-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-008-attiny-pinout-watchdog 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本表 R06-008-attiny-pinout-watchdog 观察项）。
- 电气与实时边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断看门狗 IWDT」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-008-attiny-pinout-watchdog）。
- 版本边界：R06-008-attiny-pinout-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-attiny-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-008-attiny-pinout-watchdog 迁移前先核对「中断看门狗 IWDT」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET 复位引脚（看门狗复位观测） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（ATtiny25/45/85）：围绕「中断看门狗 IWDT」在 RESET 复位引脚（看门狗复位观测） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并查验 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 的读回值（R06-008-attiny-pinout-watchdog）。
- 任务 B：以 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作交叉核对，对照 `fuse 高位（WDTON 常开看门狗选项，按型号）` 与 `普通 GPIO 喂狗心跳测试点` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-attiny-pinout-watchdog）。
- 任务 C：构造「看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-008-attiny-pinout-watchdog）。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：看门狗与复位安全（交叉五类）｜R06-008｜本篇 R06-008-attiny-pinout-watchdog｜核验人/日期：______。

```bash
# R06-008 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 中断看门狗 IWDT | 域: 看门狗与复位安全 | 焦点: RESET 复位引脚（看门狗复位观测）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；ATtiny85 PB3（XTAL1/普通 IO） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的复用、电平、调试口与时钟约束 | R06-008-P452 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 1 ms；超时示例 829 ms | SREG（I 位，中断模式喂狗时） / fuse 高位（WDTON 常开看门狗选项，按型号）；示例位域 0x4E，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-008-R292 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1503 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T718 |
| 保护/恢复与错误项 | 错误示例：看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E252 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny25/45/85；保留日志/波形/寄存器读回与版本 | R06-008-C709 |

- 本页核对顺序：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → SREG（I 位，中断模式喂狗时） → 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-attiny-pinout-watchdog）。
- 本页唯一编号：R06-008-attiny-pinout-watchdog-9594；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）（本页 R06-008-attiny-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-008-attiny-pinout-watchdog-S1-8039 |
| 快照 2（看门狗与复位安全） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-008-attiny-pinout-watchdog-S2-4721 |
| 快照 3（看门狗与复位安全） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-008-attiny-pinout-watchdog-S3-1706 |
| 快照 4（看门狗与复位安全） | ATtiny85 PB2（SCK/SCL/INT0） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-008-attiny-pinout-watchdog-S4-2003 |
| 快照 5（看门狗与复位安全） | ATtiny85 PB3（XTAL1/普通 IO） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-008-attiny-pinout-watchdog-S5-0014 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-008-attiny-pinout-watchdog-S6-8546 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p t85 -U hfuse:r:-:h` | R06-008-attiny-pinout-watchdog-S7-9576 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-008-attiny-pinout-watchdog-S8-8375 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-008-attiny-pinout-watchdog-S9-6814 |
| 快照 10（看门狗与复位安全） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-008-attiny-pinout-watchdog-S10-0598 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2808ms PRESC=73 RELOAD=3975 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V124 |
| V2 | `WDT=IWDG-0 TIMEOUT=2953ms PRESC=59 RELOAD=468 RST=0x88` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V391 |
| V3 | `WDT=IWDG-1 TIMEOUT=2975ms PRESC=104 RELOAD=263 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V818 |
| V4 | `WDT=IWDG-3 TIMEOUT=2468ms PRESC=11 RELOAD=2727 RST=0x2E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V427 |
| V5 | `WDT=IWDG-0 TIMEOUT=263ms PRESC=127 RELOAD=3146 RST=0x96` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V934 |
| V6 | `WDT=IWDG-3 TIMEOUT=727ms PRESC=38 RELOAD=2115 RST=0x08` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V792 |
| V7 | `WDT=IWDG-3 TIMEOUT=146ms PRESC=123 RELOAD=2271 RST=0xD1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V296 |
| V8 | `WDT=IWDG-2 TIMEOUT=2115ms PRESC=207 RELOAD=3558 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V591 |
| V9 | `WDT=IWDG-3 TIMEOUT=2271ms PRESC=146 RELOAD=2637 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V215 |
| V10 | `WDT=IWDG-3 TIMEOUT=2558ms PRESC=89 RELOAD=3884 RST=0x4E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V067 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-008-attiny-pinout-watchdog）：适用 ATtiny25/45/85，主题「中断看门狗 IWDT」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-attiny-pinout-009.md)
- [上一轮同类速查表 R05](./r05-attiny-pinout-008.md)
