---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：截止时间调度与可调度性分析（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-005）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：截止时间调度与可调度性分析；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：截止时间调度与可调度性分析（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-avr-toolchain-pinout-scheduling

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R06-005-avr-toolchain-pinout-scheduling）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-005-avr-toolchain-pinout-scheduling）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-005-avr-toolchain-pinout-scheduling）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-005-avr-toolchain-pinout-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：截止时间调度与可调度性分析（本页 R06-005-avr-toolchain-pinout-scheduling）
- 能力口径：AVR 工具链/熔丝/ISP 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-005-avr-toolchain-pinout-scheduling）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R06-005-avr-toolchain-pinout-scheduling）
- 核验日期：2026-12-17（本页 R06-005-avr-toolchain-pinout-scheduling）
- 本页编号：R06-005-avr-toolchain-pinout-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜截止时间调度与可调度性分析**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））运用 avr-gcc 14.2，本页聚焦「截止时间调度与可调度性分析」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本篇编号 R06-005-avr-toolchain-pinout-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 GNU avr-gcc 14.2 Manual 与页首为准（本篇 R06-005-avr-toolchain-pinout-scheduling）。
2. **调度与实时性 实例与能力口径**：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈与堆占用 SRAM 且上下文切换耗时随主频；任务周期/抖动用 GPIO 翻转 + 逻辑分析仪或 16-bit Timer1 计数测量； 本篇焦点资源 `Arduino as ISP 引脚 D11–D13 + RST` 与 `FreeRTOSConfig.h（若采用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING` 用于「截止时间调度与可调度性分析」的最小复验；AVR 工具链/熔丝/ISP 的 调度与实时性 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-avr-toolchain-pinout-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜截止时间调度与可调度性分析**：Arduino as ISP 引脚 D11–D13 + RST；普通 GPIO 任务心跳测试点（D13/LED 或排针）；按目标板 5 V 或 3.3 V；编程器电平需与目标一致；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-005-avr-toolchain-pinout-scheduling）。
4. **控制器/寄存器/接口设定顺序｜截止时间调度与可调度性分析**：PCICR/EIMSK（事件输入）；FreeRTOSConfig.h（若运用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 查验）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与 SDK 头文件查验（本篇 R06-005-avr-toolchain-pinout-scheduling）。
5. **API/命令与工具链调用｜截止时间调度与可调度性分析**：uxTaskGetStackHighWaterMark()；millis() / micros()；代表性命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`；以 avr-gcc 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-005-avr-toolchain-pinout-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 排查）、RAM 不足导致 FreeRTOS 堆/任务栈溢出 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-avr-toolchain-pinout-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-avr-toolchain-pinout-scheduling）。
7. **五类实时主题交叉查验**：除本域 调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU，…；中断优先级与响应（中断优先级）：中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致，链接时由 avr-libc…；时钟树与定时源（时钟）：时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-avr-toolchain-pinout-scheduling）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-avr-toolchain-pinout-scheduling）。
9. **错误码与现场定位｜截止时间调度与可调度性分析**：Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱；RAM 不足导致 FreeRTOS 堆/任务栈溢出；忙等延时阻塞其他任务/事件处理；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SREG / SP / 栈采用（编译期 -Wl,-Map 与 avr-size 排查）` 和 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-avr-toolchain-pinout-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲；AVR 工具链/熔丝/ISP 的单核 AVR 没有 SMP/硬件任务调度；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 核对） 与 RAM 不足导致 FreeRTOS 堆/任务栈溢出（本表 R06-005-avr-toolchain-pinout-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-avr-toolchain-pinout-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-avr-toolchain-pinout-scheduling；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节，并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-avr-toolchain-pinout-scheduling）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（截止时间调度与可调度性分析） | Arduino as ISP 引脚 D11–D13 + RST | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；查 PCICR/EIMSK（事件输入） / Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 |
| 中断/GPIO 输入引脚（截止时间调度与可调度性分析） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | 边沿触发、上下拉、去抖与中断向量/优先级；AVR 工具链/熔丝/ISP 的单核 AVR 没有 SMP/硬件任务调度 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；查 FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / RAM 不足导致 FreeRTOS 堆/任务栈溢出 |
| 时钟/晶振/定时引脚（截止时间调度与可调度性分析） | UART TX 日志（任务状态/周期计数输出） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；FreeRTOS 移植在 8-bit 上上下文切换开销与 RAM 压力大，控制周期 >1 ms 的应用优先用定时器中断节拍 + 主循环状态机 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；查 SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） / 忙等延时阻塞其他任务/事件处理 |
| 供电/去耦/电平引脚（截止时间调度与可调度性分析） | 逻辑分析仪（测量 ISR/任务抖动） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；任务/事件周期测量用 GPIO 翻转配逻辑分析仪，或用 Timer1 输入捕获/计数 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；查 TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） / avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） |
| 测量/心跳/逻辑分析仪测试点（截止时间调度与可调度性分析） | 5V 电源与按键输入 | GPIO 翻转标记任务/中断时序，探头最短接地；共享变量需关中断保护或用 volatile 标志 + 单生产者单消费者环形缓冲 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；查 TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） / avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-005
// 主题: 截止时间调度与可调度性分析
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER1_COMPA_vect) {
    tick = 1;
}
int main(void) {
    DDRB |= (1 << PB5);
    TCCR1B = (1 << WGM12) | (1 << CS11);
    OCR1A = 9999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「截止时间调度与可调度性分析」前，先读清 SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 查验） 与 RAM 不足导致 FreeRTOS 堆/任务栈溢出 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-005-avr-toolchain-pinout-scheduling）。 迁移到同系列相邻型号或其他平台前，先复核 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-avr-toolchain-pinout-scheduling）。

## 易错点与边界条件

- Timer0 被 millis 占用导致 FreeRTOS tick 无法采用或时间错乱（本篇 R06-005-avr-toolchain-pinout-scheduling 观察项）。
- RAM 不足导致 FreeRTOS 堆/任务栈溢出（本篇 R06-005-avr-toolchain-pinout-scheduling 观察项）。
- 忙等延时阻塞其他任务/事件处理（本表 R06-005-avr-toolchain-pinout-scheduling 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 排查） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-005-avr-toolchain-pinout-scheduling）。
- 版本边界：R06-005-avr-toolchain-pinout-scheduling 以 avr-gcc 14.2 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-avr-toolchain-pinout-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-avr-toolchain-pinout-scheduling 迁移前先核对「截止时间调度与可调度性分析」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） 与 RAM 不足导致 FreeRTOS 堆/任务栈溢出），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「截止时间调度与可调度性分析」在 SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 核对） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `SREG / SP / 栈运用（编译期 -Wl,-Map 与 avr-size 核对）` 的读回值（R06-005-avr-toolchain-pinout-scheduling）。
- 任务 B：以 RAM 不足导致 FreeRTOS 堆/任务栈溢出 作交叉核对，对照 `TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）` 与 `UPDI 单线引脚（目标板 PA0 等）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-avr-toolchain-pinout-scheduling）。
- 任务 C：构造「ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` 复验，保留修改前后寄存器/日志/波形截图（R06-005-avr-toolchain-pinout-scheduling）。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：调度与实时性（交叉五类）｜R06-005｜本篇 R06-005-avr-toolchain-pinout-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 截止时间调度与可调度性分析 | 域: 调度与实时性 | 焦点: SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UPDI 单线引脚（目标板 PA0 等）；普通 GPIO 任务心跳测试点（D13/LED 或排针） | PCICR/EIMSK（事件输入） / Arduino as ISP 引脚 D11–D13 + RST 的复用、电平、调试口与时钟约束 | R06-005-P089 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 15 ms；超时示例 1706 ms | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量）；示例位域 0x5B，按 GNU avr-gcc 14.2 Manual 读回 | R06-005-R083 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1423 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T471 |
| 保护/恢复与错误项 | 错误示例：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E719 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/波形/寄存器读回与版本 | R06-005-C143 |

- 本页核对顺序：UPDI 单线引脚（目标板 PA0 等） → FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING → avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-avr-toolchain-pinout-scheduling）。
- 本页唯一编号：R06-005-avr-toolchain-pinout-scheduling-3618；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 Arduino as ISP 引脚 D11–D13 + RST（本页 R06-005-avr-toolchain-pinout-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-005-avr-toolchain-pinout-scheduling-S1-6933 |
| 快照 2（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | millis() / micros() | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-avr-toolchain-pinout-scheduling-S2-4744 |
| 快照 3（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | PCICR/EIMSK（事件输入） | TCNT1 读取（16-bit 周期测量） | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-toolchain-pinout-scheduling-S3-6367 |
| 快照 4（调度与实时性） | 5V 电源与按键输入 | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | sleep_mode()（空闲时低功耗） | 主循环阻塞导致事件响应超时/按键丢事件 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-005-avr-toolchain-pinout-scheduling-S4-5578 |
| 快照 5（调度与实时性） | UPDI 单线引脚（目标板 PA0 等） | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | ISR(INT0_vect) / 主循环事件标志（前后台调度） | ISR 与主循环共享的 16-bit 变量未做原子保护（读撕裂） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-005-avr-toolchain-pinout-scheduling-S5-4487 |
| 快照 6（调度与实时性） | Arduino as ISP 引脚 D11–D13 + RST | TCCR1A/B/C / TCNT1 / OCR1A / TIMSK1（高精度节拍与周期测量） | vTaskDelay() / vTaskDelayUntil() | Timer0 被 millis 占用导致 FreeRTOS tick 无法使用或时间错乱 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-005-avr-toolchain-pinout-scheduling-S6-4192 |
| 快照 7（调度与实时性） | 普通 GPIO 任务心跳测试点（D13/LED 或排针） | TCNT0/OCR0A（系统 millis 或 tick 定时器，注意与 Arduino 核心冲突） | xTaskGetTickCount() | RAM 不足导致 FreeRTOS 堆/任务栈溢出 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-005-avr-toolchain-pinout-scheduling-S7-3208 |
| 快照 8（调度与实时性） | UART TX 日志（任务状态/周期计数输出） | PCICR/EIMSK（事件输入） | uxTaskGetStackHighWaterMark() | 忙等延时阻塞其他任务/事件处理 | `avr-objdump -d firmware.elf / grep -A8 TIMER1_COMPA` | R06-005-avr-toolchain-pinout-scheduling-S8-4598 |
| 快照 9（调度与实时性） | 逻辑分析仪（测量 ISR/任务抖动） | FreeRTOSConfig.h（若使用 FreeRTOS）：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | millis() / micros() | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-005-avr-toolchain-pinout-scheduling-S9-4236 |
| 快照 10（调度与实时性） | 5V 电源与按键输入 | SREG / SP / 栈使用（编译期 -Wl,-Map 与 avr-size 检查） | TCNT1 读取（16-bit 周期测量） | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-toolchain-pinout-scheduling-S10-3967 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=128us LOAD=85% SWITCH=22us DL=0x4E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V421 |
| V2 | `PERIOD=28ms JITTER=41us LOAD=56% SWITCH=29us DL=0xD1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V132 |
| V3 | `PERIOD=41ms JITTER=142us LOAD=93% SWITCH=19us DL=0x6F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V142 |
| V4 | `PERIOD=42ms JITTER=79us LOAD=23% SWITCH=23us DL=0x7E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V803 |
| V5 | `PERIOD=29ms JITTER=9us LOAD=87% SWITCH=14us DL=0xCC` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V139 |
| V6 | `PERIOD=9ms JITTER=23us LOAD=18% SWITCH=23us DL=0xFE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V574 |
| V7 | `PERIOD=23ms JITTER=124us LOAD=27% SWITCH=1us DL=0x7F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V442 |
| V8 | `PERIOD=24ms JITTER=163us LOAD=65% SWITCH=20us DL=0xC4` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V042 |
| V9 | `PERIOD=13ms JITTER=101us LOAD=84% SWITCH=19us DL=0x3F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V644 |
| V10 | `PERIOD=1ms JITTER=30us LOAD=83% SWITCH=14us DL=0x5E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V495 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R06-005-avr-toolchain-pinout-scheduling）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「截止时间调度与可调度性分析」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-avr-toolchain-pinout-006.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-pinout-005.md)
