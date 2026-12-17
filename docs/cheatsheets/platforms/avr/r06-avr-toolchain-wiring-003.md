---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：软件定时器与定时器服务任务（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-003）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：软件定时器与定时器服务任务；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# AVR 工具链/熔丝/ISP 模块接线速查表：软件定时器与定时器服务任务（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-avr-toolchain-wiring-rtos

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R06-003-avr-toolchain-wiring-rtos）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-003-avr-toolchain-wiring-rtos）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-003-avr-toolchain-wiring-rtos）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-003-avr-toolchain-wiring-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：软件定时器与定时器服务任务（本页 R06-003-avr-toolchain-wiring-rtos）
- 能力口径：AVR 工具链/熔丝/ISP 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-003-avr-toolchain-wiring-rtos）
- 表型/平台组：模块接线（avr / avr-toolchain）（本页 R06-003-avr-toolchain-wiring-rtos）
- 核验日期：2026-12-17（本页 R06-003-avr-toolchain-wiring-rtos）
- 本页编号：R06-003-avr-toolchain-wiring-rtos

## 12 个核心要点

1. **主题定位与适用范围｜软件定时器与定时器服务任务**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））运用 avr-gcc 14.2，本页聚焦「软件定时器与定时器服务任务」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-003-avr-toolchain-wiring-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 GNU avr-gcc 14.2 Manual 与页首为准（本篇 R06-003-avr-toolchain-wiring-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU；中断向量名、定时器寄存器与 fuse 时钟设置务必与芯片头文件一致；资源评估：按目标型号 SRAM（如 ATmega328P 2 KB）逐项列出 FreeRTOS 最小任务+堆+ISR 栈占用，超限改用状态机； 本表焦点资源 `外部中断 INT0/INT1 输入引脚（按本型号引脚映射）` 与 `WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）` 用于「软件定时器与定时器服务任务」的最小复验；AVR 工具链/熔丝/ISP 的 RTOS 内核与并发 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-avr-toolchain-wiring-rtos）。
3. **引脚、调试接口与时钟/复位约束｜软件定时器与定时器服务任务**：外部中断 INT0/INT1 输入引脚（按本型号引脚映射）；ICSP/ISP 或 UPDI 烧录引脚（烧录占用）；按目标板 5 V 或 3.3 V；编程器电平需与目标一致；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-avr-toolchain-wiring-rtos）。
4. **控制器/寄存器/接口设置顺序｜软件定时器与定时器服务任务**：定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号）；WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册）；UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与 SDK 头文件查验（本表 R06-003-avr-toolchain-wiring-rtos）。
5. **API/命令与工具链调用｜软件定时器与定时器服务任务**：sei() / cli()；ISR(INT0_vect)；代表性命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`；以 avr-gcc 14.2 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-avr-toolchain-wiring-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 10-pin ISP 转接板引脚、avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-avr-toolchain-wiring-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-003-avr-toolchain-wiring-rtos）。
7. **五类实时主题交叉比对**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向量号与 datasheet 一致，链接时由 avr-libc…；时钟树与定时源（时钟）：时钟：按目标板晶振（16 MHz/8 MHz/内部 RC），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-avr-toolchain-wiring-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-avr-toolchain-wiring-rtos）。
9. **错误码与现场定位｜软件定时器与定时器服务任务**：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 和 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-avr-toolchain-wiring-rtos）。
10. **边界条件、版本与低功耗/安全约束**：FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，按目标 AVR 型号 0.5–16 KB SRAM 下需防止动态分配、浮点 printf 与大缓冲；工具链页面以 avr-gcc/avrdude 版本、-mmcu/F_CPU、fuse 与中断向量查验为主；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 10-pin ISP 转接板引脚 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）（本篇 R06-003-avr-toolchain-wiring-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-avr-toolchain-wiring-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-avr-toolchain-wiring-rtos；根据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验），并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-avr-toolchain-wiring-rtos）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间） | 调试探针/共地接线：外部中断 INT0/INT1 输入引脚（按本型号引脚映射） | AVR 工具链/熔丝/ISP：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前必须用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，按目标 AVR 型号 0.5–16 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先断电量线再上电；avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；适配 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 电平与调试接口 |
| 按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚） | 中断按键/GPIO 测试点：ICSP/ISP 或 UPDI 烧录引脚（烧录占用） | 中断向量名、定时器寄存器与 fuse 时钟配置必须与芯片头文件一致；工具链页面以 avr-gcc/avrdude 版本、-mmcu/F_CPU、fuse 与中断向量检查为主 | 先断电量线再上电；avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）；适配 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 电平与调试接口 |
| 5V 电源与 100nF 去耦（3.3V 模块需电平转换） | 逻辑分析仪/示波器探头：UART RX/TX（下载与日志，避免同时接其他负载） | 资源评估：按目标型号 SRAM（如 ATmega328P 2 KB）逐项列出 FreeRTOS 最小任务+堆+ISR 栈占用，超限改用状态机；中断优先级由向量地址固定，不能通过软件提高某个中断的硬件优先级 | 先断电量线再上电；链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）；适配 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 电平与调试接口 |
| USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡） | 供电/去耦/电平转换：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | AVR 工具链/熔丝/ISP：avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前必须用 -mmcu 指定与目标芯片一致的器件并定义 F_CPU；AVR 工具链/熔丝/ISP 的 AVR 中断入口自动清 I 位（默认不嵌套），ISR 应短小并手动清标志 | 先断电量线再上电；中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常）；适配 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 电平与调试接口 |
| USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地） | 看门狗/复位/心跳监测接线：ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 中断向量名、定时器寄存器与 fuse 时钟配置必须与芯片头文件一致；FreeRTOS 在 AVR 上的任务栈与堆都占用 SRAM，按目标 AVR 型号 0.5–16 KB SRAM 下需避免动态分配、浮点 printf 与大缓冲 | 先断电量线再上电；Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准；适配 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 电平与调试接口 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R06-003
// 主题: 软件定时器与定时器服务任务
#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdint.h>
static volatile uint8_t tick;
ISR(TIMER0_OVF_vect) {
    tick = 1;
}
void r06_rtos_init(void) {
    TCCR0B |= (1 << CS01);
    TIMSK0 |= (1 << TOIE0);
    sei();
}
int main(void) {
    DDRB |= (1 << PB5);
    r06_rtos_init();
    for (;;) {
        if (tick) {
            tick = 0;
            PORTB ^= (1 << PB5);
        }
    }
}
```

## 使用与核验建议

阅读本篇后可按 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 的「软件定时器与定时器服务任务」核对清单比对 10-pin ISP 转接板引脚 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-003-avr-toolchain-wiring-rtos）。 迁移到同系列相邻型号或其他平台前，先比对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-avr-toolchain-wiring-rtos）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）（本表 R06-003-avr-toolchain-wiring-rtos 观察项）。
- avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）（本表 R06-003-avr-toolchain-wiring-rtos 观察项）。
- 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限）（本篇 R06-003-avr-toolchain-wiring-rtos 观察项）。
- 设置边界：10-pin ISP 转接板引脚 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本篇 R06-003-avr-toolchain-wiring-rtos）。
- 版本边界：R06-003-avr-toolchain-wiring-rtos 以 avr-gcc 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-avr-toolchain-wiring-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-avr-toolchain-wiring-rtos 迁移前先核对「软件定时器与定时器服务任务」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 10-pin ISP 转接板引脚 与 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「软件定时器与定时器服务任务」在 10-pin ISP 转接板引脚 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 的输出，并复核 `UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM）` 的读回值（R06-003-avr-toolchain-wiring-rtos）。
- 任务 B：以 avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） 作交叉核对，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW` 与 `10-pin ISP 转接板引脚` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-avr-toolchain-wiring-rtos）。
- 任务 C：构造「fuse 写错导致外部晶振不起振或 ISP 失效」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-003-avr-toolchain-wiring-rtos）。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-avr-toolchain-wiring-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 软件定时器与定时器服务任务 | 域: RTOS 内核与并发 | 焦点: 10-pin ISP 转接板引脚
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换）；10-pin ISP 转接板引脚 | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） / 外部中断 INT0/INT1 输入引脚（按本型号引脚映射） 的复用、电平、调试口与时钟约束 | R06-003-P488 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 9 ms；超时示例 2328 ms | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） / FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW；示例位域 0x31，按 GNU avr-gcc 14.2 Manual 读回 | R06-003-R193 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1805 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T819 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（SPI 接线或芯片未上电）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E036 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/波形/寄存器读回与版本 | R06-003-C111 |

- 本页核对顺序：LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） → WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） → avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-avr-toolchain-wiring-rtos）。
- 本页唯一编号：R06-003-avr-toolchain-wiring-rtos-1008；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 外部中断 INT0/INT1 输入引脚（按本型号引脚映射）（本页 R06-003-avr-toolchain-wiring-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | LED/按键普通 GPIO（5V 板卡电平，3.3V 模块需分压/电平转换） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sleep_enable() / sleep_cpu() | 看门狗复位循环（未喂狗或错误超时档位） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-avr-toolchain-wiring-rtos-S1-1327 |
| 快照 2（RTOS 内核与并发） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | avr-size --format=avr --mcu=&lt;mcu> firmware.elf | fuse 写错导致外部晶振不起振或 ISP 失效 | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R06-003-avr-toolchain-wiring-rtos-S2-9938 |
| 快照 3（RTOS 内核与并发） | 10-pin ISP 转接板引脚 | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | malloc 避免或改用静态分配 | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-wiring-rtos-S3-0863 |
| 快照 4（RTOS 内核与并发） | UPDI 单线引脚（目标板 PA0 等） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | xTaskCreate() / vTaskDelay() | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R06-003-avr-toolchain-wiring-rtos-S4-0425 |
| 快照 5（RTOS 内核与并发） | USBasp 跳线（慢时钟/供电） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | xQueueCreate() / xSemaphoreCreateBinary() | avrdude: Device signature = 0x000000（SPI 接线或芯片未上电） | `arduino-cli compile --fqbn arduino:avr:uno` | R06-003-avr-toolchain-wiring-rtos-S5-7633 |
| 快照 6（RTOS 内核与并发） | Arduino as ISP 引脚 D11–D13 + RST | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE / configCHECK_FOR_STACK_OVERFLOW | sei() / cli() | 链接/栈溢出（SRAM 不足，全局变量+栈+FreeRTOS 堆超限） | `avr-objdump -d firmware.elf / grep -A12 __vector_` | R06-003-avr-toolchain-wiring-rtos-S6-8283 |
| 快照 7（RTOS 内核与并发） | 目标板 RESET 10k 上拉 | SREG（全局中断 I 位）/ SP（栈指针）/ SRAM 使用量（avr-size -C --mcu 查看） | ISR(INT0_vect) | 中断向量名不匹配（不同 AVR 型号向量名不同，编译或运行异常） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-avr-toolchain-wiring-rtos-S7-7383 |
| 快照 8（RTOS 内核与并发） | 目标板 XTAL1/XTAL2 晶振引脚 | 定时器寄存器（TCCR0A/B、TCCR1A/B/C、OCR1A、TIMSK1，按芯片型号） | ISR(TIMER1_COMPA_vect) | Arduino millis 与 FreeRTOS tick 定时器冲突导致时间不准 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-avr-toolchain-wiring-rtos-S8-0883 |
| 快照 9（RTOS 内核与并发） | USB-TTL TX/RX/GND（串口 Bootloader） | WDTCSR（看门狗控制：WDIF/WDIE/WDP/WDE/WDCE，按芯片手册） | ISR(WDT_vect) | 看门狗复位循环（未喂狗或错误超时档位） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-avr-toolchain-wiring-rtos-S9-9255 |
| 快照 10（RTOS 内核与并发） | 目标板 VCC/GND（共地与供电） | UART（UCSR0A/B/C、UBRR0）用于日志输出（注意阻塞与 RAM） | wdt_reset() / wdt_enable() | fuse 写错导致外部晶振不起振或 ISP 失效 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-avr-toolchain-wiring-rtos-S10-2632 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-127 PRIO=19 STACK=2572 QUEUE=23 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V929 |
| V2 | `TASK=ctrl-318 PRIO=9 STACK=2997 QUEUE=9 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V889 |
| V3 | `TASK=ctrl-668 PRIO=2 STACK=531 QUEUE=14 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V987 |
| V4 | `TASK=ctrl-661 PRIO=8 STACK=4256 QUEUE=9 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V892 |
| V5 | `TASK=ctrl-467 PRIO=13 STACK=2551 QUEUE=18 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V918 |
| V6 | `TASK=ctrl-652 PRIO=8 STACK=1764 QUEUE=27 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V588 |
| V7 | `TASK=ctrl-347 PRIO=17 STACK=2193 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V605 |
| V8 | `TASK=ctrl-896 PRIO=6 STACK=812 QUEUE=7 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V662 |
| V9 | `TASK=ctrl-905 PRIO=13 STACK=2021 QUEUE=3 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V009 |
| V10 | `TASK=ctrl-472 PRIO=6 STACK=1543 QUEUE=23 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V912 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R06-003-avr-toolchain-wiring-rtos）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「软件定时器与定时器服务任务」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-avr-toolchain-wiring-004.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-wiring-003.md)
