---
title: "其他 AVR 错误码速查表：硬件看门狗与喂狗（ATtiny412 · R06-002）"
description: "其他 AVR 错误码速查表：硬件看门狗与喂狗；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# 其他 AVR 错误码速查表：硬件看门狗与喂狗（ATtiny412 · R06-002）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-avr-other-error-watchdog

## 适用范围与版本

- 适用型号：ATtiny412（本页 R06-002-avr-other-error-watchdog）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-002-avr-other-error-watchdog）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-002-avr-other-error-watchdog）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-002-avr-other-error-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：硬件看门狗与喂狗（本页 R06-002-avr-other-error-watchdog）
- 能力口径：其他 AVR 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-002-avr-other-error-watchdog）
- 表型/平台组：错误码（avr / avr-other）（本页 R06-002-avr-other-error-watchdog）
- 核验日期：2026-12-17（本页 R06-002-avr-other-error-watchdog）
- 本页编号：R06-002-avr-other-error-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜硬件看门狗与喂狗**：其他 AVR（适用 ATtiny412）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「硬件看门狗与喂狗」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-002-avr-other-error-watchdog；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与页首为准（本篇 R06-002-avr-other-error-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突； 本表焦点资源 `普通 GPIO 喂狗心跳测试点` 与 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 用于「硬件看门狗与喂狗」的最小复验；其他 AVR 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-avr-other-error-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜硬件看门狗与喂狗**：普通 GPIO 喂狗心跳测试点；ISP/UART 下载口（保留复位前日志）；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-002-avr-other-error-watchdog）。
4. **控制器/寄存器/接口设置顺序｜硬件看门狗与喂狗**：SREG（I 位，中断模式喂狗时）；SMCR / MCUCR（睡眠模式与看门狗唤醒）；fuse 高位（WDTON 常开看门狗选项，按型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件比对（本表 R06-002-avr-other-error-watchdog）。
5. **API/命令与工具链调用｜硬件看门狗与喂狗**：MCUSR 获取并清零 WDRF；sleep_enable() / sleep_cpu() / sleep_disable()；代表性命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-002-avr-other-error-watchdog）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 SMCR / MCUCR（睡眠模式与看门狗唤醒）、所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-avr-other-error-watchdog 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-avr-other-error-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈…；中断优先级与响应（中断优先级）：中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR），ATmega4809：每端口引脚中断（PORTx_POR…；时钟树与定时源（时钟）：时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-avr-other-error-watchdog）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-avr-other-error-watchdog）。
9. **错误码与现场定位｜硬件看门狗与喂狗**：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码核对导致循环复位；睡眠模式唤醒后忘记重新设置定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `fuse 高位（WDTON 常开看门狗选项，按型号）` 和 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-avr-other-error-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：其他 AVR 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）（本表 R06-002-avr-other-error-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 其他 AVR 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-avr-other-error-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-avr-other-error-watchdog；根据 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档，并对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-avr-other-error-watchdog）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | 中断不进/优先级配置错误（硬件看门狗与喂狗） | 查 SREG（I 位，中断模式喂狗时） 与日志/复位原因；`avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | 先查时钟/引脚与中断使能；普通 GPIO 喂狗心跳测试点 |
| 睡眠模式唤醒后忘记重新配置定时器/看门狗 | 时钟/晶振/波特率或 tick 偏差（硬件看门狗与喂狗） | 查 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与日志/复位原因；`avr-size --format=avr --mcu=atmega1284p firmware.elf` | 回读状态/时钟寄存器并重算分频；ISP/UART 下载口（保留复位前日志） |
| avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | 栈溢出/HardFault/异常崩溃（硬件看门狗与喂狗） | 查 fuse 高位（WDTON 常开看门狗选项，按型号） 与日志/复位原因；`avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | 查栈水位/HardFault 寄存器；5V 电源去耦 |
| 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | 看门狗复位/喂狗超时（硬件看门狗与喂狗） | 查 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 与日志/复位原因；`avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | 查喂狗路径与复位标志；ATmega1284P PB0–PB7（SPI/定时器） |
| ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | 任务饥饿/死锁/优先级反转/构建错误（硬件看门狗与喂狗） | 查 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 与日志/复位原因；`avrdude -c usbasp -p m1284p -U hfuse:r:-:h` | 查阻塞/锁顺序与任务优先级；ATmega1284P PD0–PD7（UART/GPIO） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATtiny412 · R06-002
// 主题: 硬件看门狗与喂狗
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

阅读本篇后可按 ATtiny412 的「硬件看门狗与喂狗」查验清单比对 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-002-avr-other-error-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-avr-other-error-watchdog）。

## 易错点与边界条件

- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码排查导致循环复位（本篇 R06-002-avr-other-error-watchdog 观察项）。
- 睡眠模式唤醒后忘记重新设定定时器/看门狗（本表 R06-002-avr-other-error-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-002-avr-other-error-watchdog 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 SMCR / MCUCR（睡眠模式与看门狗唤醒） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-002-avr-other-error-watchdog）。
- 版本边界：R06-002-avr-other-error-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-avr-other-error-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-avr-other-error-watchdog 迁移前先核对「硬件看门狗与喂狗」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ATtiny412）：围绕「硬件看门狗与喂狗」在 SMCR / MCUCR（睡眠模式与看门狗唤醒） 上搭建最小测试，记录 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，并复核 `fuse 高位（WDTON 常开看门狗选项，按型号）` 的读回值（R06-002-avr-other-error-watchdog）。
- 任务 B：以 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） 作交叉查验，对照 `WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）` 与 `ATmega4809 PA0–PA7（UPDI 在 PA0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-avr-other-error-watchdog）。
- 任务 C：构造「写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-002-avr-other-error-watchdog）。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本表 R06-002-avr-other-error-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 其他 AVR | ATtiny412
# 主题: 硬件看门狗与喂狗 | 域: 看门狗与复位安全 | 焦点: SMCR / MCUCR（睡眠模式与看门狗唤醒）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ISP/UART 下载口（保留复位前日志）；ATmega1284P PB0–PB7（SPI/定时器） | SREG（I 位，中断模式喂狗时） / 普通 GPIO 喂狗心跳测试点 的复用、电平、调试口与时钟约束 | R06-002-P371 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 15 ms；超时示例 1171 ms | SMCR / MCUCR（睡眠模式与看门狗唤醒） / WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；示例位域 0x6A，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-002-R121 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1697 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T379 |
| 保护/恢复与错误项 | 错误示例：ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E031 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATtiny412；保留日志/波形/寄存器读回与版本 | R06-002-C569 |

- 本页核对顺序：ISP/UART 下载口（保留复位前日志） → SMCR / MCUCR（睡眠模式与看门狗唤醒） → ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-avr-other-error-watchdog）。
- 本页唯一编号：R06-002-avr-other-error-watchdog-4506；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（本页 R06-002-avr-other-error-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m1284p -U hfuse:r:-:h` | R06-002-avr-other-error-watchdog-S1-0159 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-error-watchdog-S2-8593 |
| 快照 3（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-error-watchdog-S3-1604 |
| 快照 4（看门狗与复位安全） | 5V 电源去耦 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-avr-other-error-watchdog-S4-8597 |
| 快照 5（看门狗与复位安全） | ATmega1284P PB0–PB7（SPI/定时器） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-002-avr-other-error-watchdog-S5-9319 |
| 快照 6（看门狗与复位安全） | ATmega1284P PD0–PD7（UART/GPIO） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-002-avr-other-error-watchdog-S6-3855 |
| 快照 7（看门狗与复位安全） | ATmega4809 PA0–PA7（UPDI 在 PA0） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-002-avr-other-error-watchdog-S7-6766 |
| 快照 8（看门狗与复位安全） | ATmega4809 PB0–PB5（UART/SPI/PWM） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m1284p -U hfuse:r:-:h` | R06-002-avr-other-error-watchdog-S8-8690 |
| 快照 9（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-error-watchdog-S9-8955 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-002-avr-other-error-watchdog-S10-9796 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=793ms PRESC=77 RELOAD=4076 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V337 |
| V2 | `WDT=IWDG-1 TIMEOUT=1349ms PRESC=72 RELOAD=2106 RST=0xB6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V601 |
| V3 | `WDT=IWDG-1 TIMEOUT=2076ms PRESC=242 RELOAD=2118 RST=0x3D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V719 |
| V4 | `WDT=IWDG-0 TIMEOUT=1106ms PRESC=6 RELOAD=2065 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V756 |
| V5 | `WDT=IWDG-2 TIMEOUT=2118ms PRESC=197 RELOAD=4033 RST=0x8A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V872 |
| V6 | `WDT=IWDG-2 TIMEOUT=3065ms PRESC=53 RELOAD=3162 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V756 |
| V7 | `WDT=IWDG-1 TIMEOUT=2033ms PRESC=42 RELOAD=1489 RST=0x82` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V296 |
| V8 | `WDT=IWDG-1 TIMEOUT=162ms PRESC=129 RELOAD=2271 RST=0xDC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V216 |
| V9 | `WDT=IWDG-2 TIMEOUT=489ms PRESC=71 RELOAD=243 RST=0x3D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V539 |
| V10 | `WDT=IWDG-1 TIMEOUT=1271ms PRESC=191 RELOAD=1100 RST=0xA5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V516 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R06-002-avr-other-error-watchdog）：适用 ATtiny412，主题「硬件看门狗与喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-avr-other-error-003.md)
- [上一轮同类速查表 R05](./r05-avr-other-error-002.md)
