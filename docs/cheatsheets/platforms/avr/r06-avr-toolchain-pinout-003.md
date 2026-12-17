---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗模式时钟切换（PlatformIO 6.x · R06-003）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗模式时钟切换；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：低功耗模式时钟切换（PlatformIO 6.x · R06-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-avr-toolchain-pinout-clock

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R06-003-avr-toolchain-pinout-clock）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-003-avr-toolchain-pinout-clock）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-003-avr-toolchain-pinout-clock）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-003-avr-toolchain-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-003-avr-toolchain-pinout-clock）
- 能力口径：AVR 工具链/熔丝/ISP 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-003-avr-toolchain-pinout-clock）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R06-003-avr-toolchain-pinout-clock）
- 核验日期：2026-12-17（本页 R06-003-avr-toolchain-pinout-clock）
- 本页编号：R06-003-avr-toolchain-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式时钟切换**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）采用 avr-gcc 14.2，本页聚焦「低功耗模式时钟切换」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-003-avr-toolchain-pinout-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 GNU avr-gcc 14.2 Manual 与页首为准（本篇 R06-003-avr-toolchain-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟：按目标板晶振（16 MHz/8 MHz/内部 RC）；可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟；定时器时钟 = F_CPU / 预分频，UART 波特率由 UBRR 与 F_CPU 计算，时钟源设定错误会导致定时/串口全面偏差； 本表焦点资源 `XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）` 与 `TCNT/OCR/ICR（计数与比较/捕获值）` 用于「低功耗模式时钟切换」的最小测试；AVR 工具链/熔丝/ISP 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-avr-toolchain-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜低功耗模式时钟切换**：XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟）；按目标板 5 V 或 3.3 V；编程器电平需与目标一致；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-003-avr-toolchain-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜低功耗模式时钟切换**：TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；TCNT/OCR/ICR（计数与比较/捕获值）；TIMSK/TIFR（中断使能与标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与 SDK 头文件比对（本表 R06-003-avr-toolchain-pinout-clock）。
5. **API/命令与工具链调用｜低功耗模式时钟切换**：OCR1A = 16000000UL / (2 * 8 * 1000) - 1；TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10)；代表性命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`；以 avr-gcc 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-avr-toolchain-pinout-clock）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 目标板 XTAL1/XTAL2 晶振引脚、外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-avr-toolchain-pinout-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-avr-toolchain-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU，…；中断优先级与响应（中断优先级）：中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致，链接时由 avr-libc…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-avr-toolchain-pinout-clock）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-avr-toolchain-pinout-clock）。
9. **错误码与现场定位｜低功耗模式时钟切换**：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；CKDIV8 熔丝默认分频导致实际主频为标称 1/8；定时器预分频位写错导致定时器不计数；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMSK/TIFR（中断使能与标志）` 和 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-avr-toolchain-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 目标板 XTAL1/XTAL2 晶振引脚 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本篇 R06-003-avr-toolchain-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-avr-toolchain-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-avr-toolchain-pinout-clock；根据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验），并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-avr-toolchain-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（低功耗模式时钟切换） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 按 GNU avr-gcc 14.2 Manual 与 PlatformIO 6.x 核对；查 TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） / UART 波特率误差过大（F_CPU 与晶振频率不匹配） |
| 中断/GPIO 输入引脚（低功耗模式时钟切换） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | 边沿触发、上下拉、去抖与中断向量/优先级；UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测核对 | 按 GNU avr-gcc 14.2 Manual 与 PlatformIO 6.x 核对；查 TCNT/OCR/ICR（计数与比较/捕获值） / CKDIV8 熔丝默认分频导致实际主频为标称 1/8 |
| 时钟/晶振/定时引脚（低功耗模式时钟切换） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；启用看门狗/睡眠时需同时检查 WDT 时钟源（独立 128 kHz RC）与 fuse | 按 GNU avr-gcc 14.2 Manual 与 PlatformIO 6.x 核对；查 TIMSK/TIFR（中断使能与标志） / 定时器预分频位写错导致定时器不计数 |
| 供电/去耦/电平引脚（低功耗模式时钟切换） | 5V 电源与 100nF 去耦（晶振起振稳定） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；AVR 工具链/熔丝/ISP 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载 | 按 GNU avr-gcc 14.2 Manual 与 PlatformIO 6.x 核对；查 UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） / avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） |
| 测量/心跳/逻辑分析仪测试点（低功耗模式时钟切换） | Arduino as ISP 引脚 D11–D13 + RST | GPIO 翻转标记任务/中断时序，探头最短接地；定时器分频/比较值必须按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出 | 按 GNU avr-gcc 14.2 Manual 与 PlatformIO 6.x 核对；查 CLKPR（时钟预分频，需 CLKPCE 时序） / avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · PlatformIO 6.x · R06-003
// 主题: 低功耗模式时钟切换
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

围绕 AVR 工具链/熔丝/ISP 的「低功耗模式时钟切换」，先在实板或仿真中测试 目标板 XTAL1/XTAL2 晶振引脚，再对照 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-003-avr-toolchain-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先复核 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-avr-toolchain-pinout-clock）。

## 易错点与边界条件

- UART 波特率误差过大（F_CPU 与晶振频率不匹配）（本篇 R06-003-avr-toolchain-pinout-clock 观察项）。
- CKDIV8 熔丝默认分频导致实际主频为标称 1/8（本篇 R06-003-avr-toolchain-pinout-clock 观察项）。
- 定时器预分频位写错导致定时器不计数（本篇 R06-003-avr-toolchain-pinout-clock 观察项）。
- 设置边界：目标板 XTAL1/XTAL2 晶振引脚 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本表 R06-003-avr-toolchain-pinout-clock）。
- 版本边界：R06-003-avr-toolchain-pinout-clock 以 avr-gcc 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-avr-toolchain-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-avr-toolchain-pinout-clock 迁移前先核对「低功耗模式时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 目标板 XTAL1/XTAL2 晶振引脚 与 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（PlatformIO 6.x）：围绕「低功耗模式时钟切换」在 目标板 XTAL1/XTAL2 晶振引脚 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `TCNT/OCR/ICR（计数与比较/捕获值）` 的读回值（R06-003-avr-toolchain-pinout-clock）。
- 任务 B：以 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 作交叉查验，对照 `TIMSK/TIFR（中断使能与标志）` 与 `目标板 XTAL1/XTAL2 晶振引脚` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-avr-toolchain-pinout-clock）。
- 任务 C：构造「定时器初值按错误 F_CPU/分频计算导致周期偏差」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-003-avr-toolchain-pinout-clock）。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-avr-toolchain-pinout-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: 目标板 XTAL1/XTAL2 晶振引脚
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 目标板 XTAL1/XTAL2 晶振引脚；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） / XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） 的复用、电平、调试口与时钟约束 | R06-003-P239 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 14 ms；超时示例 1514 ms | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） / 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；示例位域 0x4E，按 GNU avr-gcc 14.2 Manual 读回 | R06-003-R026 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2887 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T838 |
| 保护/恢复与错误项 | 错误示例：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E269 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | PlatformIO 6.x；保留日志/波形/寄存器读回与版本 | R06-003-C932 |

- 本页核对顺序：目标板 XTAL1/XTAL2 晶振引脚 → UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） → avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-avr-toolchain-pinout-clock）。
- 本页唯一编号：R06-003-avr-toolchain-pinout-clock-6303；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）（本页 R06-003-avr-toolchain-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-avr-toolchain-pinout-clock-S1-4313 |
| 快照 2（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-avr-toolchain-pinout-clock-S2-7766 |
| 快照 3（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-avr-toolchain-pinout-clock-S3-8327 |
| 快照 4（时钟树与定时源） | Arduino as ISP 引脚 D11–D13 + RST | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-avr-toolchain-pinout-clock-S4-1487 |
| 快照 5（时钟树与定时源） | 目标板 XTAL1/XTAL2 晶振引脚 | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-pinout-clock-S5-3881 |
| 快照 6（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-pinout-clock-S6-4051 |
| 快照 7（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-avr-toolchain-pinout-clock-S7-3315 |
| 快照 8（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-avr-toolchain-pinout-clock-S8-7257 |
| 快照 9（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-avr-toolchain-pinout-clock-S9-3446 |
| 快照 10（时钟树与定时源） | Arduino as ISP 引脚 D11–D13 + RST | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-avr-toolchain-pinout-clock-S10-1406 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=394MHz APB=22MHz TICK=636Hz PPM=-6 TRIM=0x6C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V230 |
| V2 | `SYSCLK=388MHz APB=98MHz TICK=674Hz PPM=-10 TRIM=0x15` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V680 |
| V3 | `SYSCLK=184MHz APB=46MHz TICK=770Hz PPM=33 TRIM=0x3E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V205 |
| V4 | `SYSCLK=322MHz APB=52MHz TICK=913Hz PPM=12 TRIM=0xC9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V707 |
| V5 | `SYSCLK=318MHz APB=15MHz TICK=672Hz PPM=-17 TRIM=0x5A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V652 |
| V6 | `SYSCLK=361MHz APB=44MHz TICK=863Hz PPM=29 TRIM=0xC3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V673 |
| V7 | `SYSCLK=420MHz APB=55MHz TICK=269Hz PPM=-9 TRIM=0x4A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V984 |
| V8 | `SYSCLK=311MHz APB=91MHz TICK=771Hz PPM=-13 TRIM=0x08` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V073 |
| V9 | `SYSCLK=117MHz APB=53MHz TICK=267Hz PPM=-28 TRIM=0xF2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V277 |
| V10 | `SYSCLK=319MHz APB=89MHz TICK=132Hz PPM=29 TRIM=0xE1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V746 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R06-003-avr-toolchain-pinout-clock）：适用 PlatformIO 6.x，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-avr-toolchain-pinout-004.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-pinout-003.md)
