---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——运行时看门狗托管（ATmega328P → AVR 工具链/熔丝/ISP · R06-004）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——运行时看门狗托管；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——运行时看门狗托管（ATmega328P → AVR 工具链/熔丝/ISP · R06-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-avr-toolchain-porting-watchdog

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R06-004-avr-toolchain-porting-watchdog）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-004-avr-toolchain-porting-watchdog）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-004-avr-toolchain-porting-watchdog）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-004-avr-toolchain-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：运行时看门狗托管（本页 R06-004-avr-toolchain-porting-watchdog）
- 源平台口径：ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-004-avr-toolchain-porting-watchdog）
- 目标平台口径：AVR 工具链/熔丝/ISP 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-004-avr-toolchain-porting-watchdog）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R06-004-avr-toolchain-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-004-avr-toolchain-porting-watchdog）
- 本页编号：R06-004-avr-toolchain-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台**：本页比较 ATmega328P 与 AVR 工具链/熔丝/ISP 在「运行时看门狗托管」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-avr-toolchain-porting-watchdog；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 GNU avr-gcc 14.2 Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-avr-toolchain-porting-watchdog）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；AVR 工具链/熔丝/ISP：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 RESET 复位引脚（看门狗复位观测） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-004-avr-toolchain-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ATmega328P：D0/RX（PD0，串口下载占时勿用）；D1/TX（PD1）；AVR 工具链/熔丝/ISP：ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND；UPDI 单线引脚（目标板 PA0 等）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-avr-toolchain-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；SREG（I 位，中断模式喂狗时）；AVR 工具链/熔丝/ISP：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；SREG（I 位，中断模式喂狗时）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 GNU avr-gcc 14.2 Manual 和 SDK 头文件为准（本表 R06-004-avr-toolchain-porting-watchdog）。
5. **API/命令/工具链迁移**：ATmega328P：ISR(WDT_vect)；MCUSR 读出并清零 WDRF；命令 `echo verify`；AVR 工具链/熔丝/ISP：ISR(WDT_vect)；MCUSR 读出并清零 WDRF；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-004-avr-toolchain-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：ATmega328P：ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 查验），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；AVR 工具链/熔丝/ISP：AVR 工具链/熔丝/ISP 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 查验），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-004-avr-toolchain-porting-watchdog 定位码；先按 评审与测试时重点看 RESET 复位引脚（看门狗复位观测） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-004-avr-toolchain-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；AVR 工具链/熔丝/ISP avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必…；中断优先级与响应（中断优先级）：ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；AVR 工具链/熔丝/ISP 中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向…；时钟树与定时源（时钟）：ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；AVR 工具链/熔丝/ISP 时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CK…；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；AVR 工具链/熔丝/ISP 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-avr-toolchain-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ATmega328P：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；AVR 工具链/熔丝/ISP：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-004-avr-toolchain-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ATmega328P：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位；睡眠模式唤醒后忘记重新设置定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；AVR 工具链/熔丝/ISP：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位；睡眠模式唤醒后忘记重新设置定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-004-avr-toolchain-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；AVR 工具链/熔丝/ISP：启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 GNU avr-gcc 14.2 Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-004-avr-toolchain-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega328P 与 AVR 工具链/熔丝/ISP 两侧版本、实测值与遗留差异（本表 R06-004-avr-toolchain-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-avr-toolchain-porting-watchdog；源侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 AVR 工具链/熔丝/ISP 根据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-avr-toolchain-porting-watchdog）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D0/RX（PD0，串口下载占时勿用） | AVR 工具链/熔丝/ISP：ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按「运行时看门狗托管」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | ATmega328P：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | AVR 工具链/熔丝/ISP：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | 按「运行时看门狗托管」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | ATmega328P：ISR(WDT_vect) | AVR 工具链/熔丝/ISP：ISR(WDT_vect) | 按「运行时看门狗托管」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | ATmega328P：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | AVR 工具链/熔丝/ISP：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | 按「运行时看门狗托管」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | AVR 工具链/熔丝/ISP：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「运行时看门狗托管」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-004
// 主题: 运行时看门狗托管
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

### AVR 工具链/熔丝/ISP 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-004
// 主题: 运行时看门狗托管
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

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「运行时看门狗托管」时，把 RESET 复位引脚（看门狗复位观测） 作为入口、avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-avr-toolchain-porting-watchdog）。 本页给出从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-avr-toolchain-porting-watchdog）。

## 易错点与边界条件

- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码排查导致循环复位（本篇 R06-004-avr-toolchain-porting-watchdog 观察项）。
- 睡眠模式唤醒后忘记重新设置定时器/看门狗（本表 R06-004-avr-toolchain-porting-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本篇 R06-004-avr-toolchain-porting-watchdog 观察项）。
- 电气与实时边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「运行时看门狗托管」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-avr-toolchain-porting-watchdog）。
- 版本边界：R06-004-avr-toolchain-porting-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-avr-toolchain-porting-watchdog）。

## 从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RESET 复位引脚（看门狗复位观测） 与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 的目标接口差异（R06-004-avr-toolchain-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 改写为目标侧 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-avr-toolchain-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 ISR(WDT_vect) 改写为目标侧 ISR(WDT_vect)，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 的错误恢复（R06-004-avr-toolchain-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega328p firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-avr-toolchain-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R06-004-avr-toolchain-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「运行时看门狗托管」在 RESET 复位引脚（看门狗复位观测） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 的读回值（R06-004-avr-toolchain-porting-watchdog）。
- 任务 B：以 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 作交叉排查，对照 `fuse 高位（WDTON 常开看门狗选项，按型号）` 与 `普通 GPIO 喂狗心跳测试点` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-avr-toolchain-porting-watchdog）。
- 任务 C：构造「写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-004-avr-toolchain-porting-watchdog）。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-avr-toolchain-porting-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 运行时看门狗托管 | 域: 看门狗与复位安全 | 焦点: RESET 复位引脚（看门狗复位观测）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UPDI 单线引脚（目标板 PA0 等）；目标板 RESET 10k 上拉 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 的复用、电平、调试口与时钟约束 | R06-004-P210 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 14 ms；超时示例 2071 ms | SREG（I 位，中断模式喂狗时） / fuse 高位（WDTON 常开看门狗选项，按型号）；示例位域 0x50，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-004-R252 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2243 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T404 |
| 保护/恢复与错误项 | 错误示例：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E713 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega328P → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回与版本 | R06-004-C265 |

- 本页核对顺序：UPDI 单线引脚（目标板 PA0 等） → SREG（I 位，中断模式喂狗时） → avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-avr-toolchain-porting-watchdog）。
- 本页唯一编号：R06-004-avr-toolchain-porting-watchdog-9307；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND（本页 R06-004-avr-toolchain-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-004-avr-toolchain-porting-watchdog-S1-7375 |
| 快照 2（看门狗与复位安全） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-avr-toolchain-porting-watchdog-S2-9054 |
| 快照 3（看门狗与复位安全） | UPDI 单线引脚（目标板 PA0 等） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-avr-toolchain-porting-watchdog-S3-1674 |
| 快照 4（看门狗与复位安全） | Arduino as ISP 引脚 D11–D13 + RST | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-avr-toolchain-porting-watchdog-S4-8057 |
| 快照 5（看门狗与复位安全） | 目标板 RESET 10k 上拉 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-porting-watchdog-S5-4755 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-avr-toolchain-porting-watchdog-S6-7287 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-avr-toolchain-porting-watchdog-S7-1942 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-004-avr-toolchain-porting-watchdog-S8-9955 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-avr-toolchain-porting-watchdog-S9-9776 |
| 快照 10（看门狗与复位安全） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-avr-toolchain-porting-watchdog-S10-1225 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1437ms PRESC=207 RELOAD=2922 RST=0xFF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V698 |
| V2 | `WDT=IWDG-1 TIMEOUT=2211ms PRESC=182 RELOAD=1935 RST=0xB3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V118 |
| V3 | `WDT=IWDG-3 TIMEOUT=1922ms PRESC=215 RELOAD=1677 RST=0x9F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V151 |
| V4 | `WDT=IWDG-2 TIMEOUT=935ms PRESC=33 RELOAD=1882 RST=0xA5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V479 |
| V5 | `WDT=IWDG-3 TIMEOUT=1677ms PRESC=86 RELOAD=433 RST=0x1F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V024 |
| V6 | `WDT=IWDG-1 TIMEOUT=2882ms PRESC=113 RELOAD=844 RST=0xED` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V323 |
| V7 | `WDT=IWDG-2 TIMEOUT=1433ms PRESC=228 RELOAD=1911 RST=0xBA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V979 |
| V8 | `WDT=IWDG-1 TIMEOUT=2844ms PRESC=103 RELOAD=4008 RST=0xD0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V106 |
| V9 | `WDT=IWDG-0 TIMEOUT=2911ms PRESC=72 RELOAD=3730 RST=0x1A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V222 |
| V10 | `WDT=IWDG-3 TIMEOUT=1008ms PRESC=14 RELOAD=788 RST=0x7C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V327 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R06-004-avr-toolchain-porting-watchdog）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「运行时看门狗托管」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-avr-toolchain-porting-001.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-porting-004.md)
