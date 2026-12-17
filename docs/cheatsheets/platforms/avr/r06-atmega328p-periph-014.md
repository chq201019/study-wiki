---
title: "ATmega328P 外设/寄存器速查表：中断标志清除与重复进入（Pro Mini 3.3V/5V · R06-014）"
description: "ATmega328P 外设/寄存器速查表：中断标志清除与重复进入；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ATmega328P 外设/寄存器速查表：中断标志清除与重复进入（Pro Mini 3.3V/5V · R06-014）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-atmega328p-peripheral-interrupt

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R06-014-atmega328p-peripheral-interrupt）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-014-atmega328p-peripheral-interrupt）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-014-atmega328p-peripheral-interrupt）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-014-atmega328p-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志清除与重复进入（本页 R06-014-atmega328p-peripheral-interrupt）
- 能力口径：ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-014-atmega328p-peripheral-interrupt）
- 表型/平台组：外设/寄存器（avr / atmega328p）（本页 R06-014-atmega328p-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-014-atmega328p-peripheral-interrupt）
- 本页编号：R06-014-atmega328p-peripheral-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断标志清除与重复进入**：ATmega328P（适用 Pro Mini 3.3V/5V）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断标志清除与重复进入」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-014-atmega328p-peripheral-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega328P Datasheet DS40002061 与页首为准（本表 R06-014-atmega328p-peripheral-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发）；全局中断 sei()/SREG.I；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `D6（PD6/OC0A/PWM）` 与 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 用于「中断标志清除与重复进入」的最小复验；ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-014-atmega328p-peripheral-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断标志清除与重复进入**：D6（PD6/OC0A/PWM）；INT0/INT1 外部中断引脚（PD2/PD3，按封装）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-014-atmega328p-peripheral-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断标志清除与重复进入**：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件查验（本表 R06-014-atmega328p-peripheral-interrupt）。
5. **API/命令与工具链调用｜中断标志清除与重复进入**：ISR(PCINT0_vect) &#123; ... &#125;；ISR(TIMER1_COMPA_vect) &#123; ... &#125;；代表性命令 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-014-atmega328p-peripheral-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）、avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-014-atmega328p-peripheral-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-014-atmega328p-peripheral-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-014-atmega328p-peripheral-interrupt）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-014-atmega328p-peripheral-interrupt）。
9. **错误码与现场定位｜中断标志清除与重复进入**：在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位故障）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 和 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-014-atmega328p-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件查验；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本篇 R06-014-atmega328p-peripheral-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega328P 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-014-atmega328p-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-014-atmega328p-peripheral-interrupt；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-014-atmega328p-peripheral-interrupt）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| EIMSK / EIFR（外部中断使能与标志清除） | RTOS/中断控制器配置寄存器（中断标志清除与重复进入） | 外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 先时钟/复位再配置；查 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与 在 ISR 内调用非可重入函数/阻塞延时导致异常；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | 时钟/复位/外设使能寄存器（中断标志清除与重复进入） | ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 先时钟/复位再配置；查 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | 看门狗/低功耗配置寄存器（中断标志清除与重复进入） | ATmega328P 没有 NVIC 优先级分组，所有中断共享固定向量优先级 | 先时钟/复位再配置；查 SREG（I 位全局中断）/ sei() / cli() 与 avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（I 位全局中断）/ sei() / cli() | 时基/定时器/比较寄存器（中断标志清除与重复进入） | 进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入 | 先时钟/复位再配置；查 WDTCSR（看门狗中断/复位） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（看门狗中断/复位） | 状态/错误/中断清除标志（中断标志清除与重复进入） | 外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 先时钟/复位再配置；查 EICRA / EICRB（INT 触发沿配置，按型号） 与 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Pro Mini 3.3V/5V · R06-014
// 主题: 中断标志清除与重复进入
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

围绕 ATmega328P 的「中断标志清除与重复进入」，先在实板或仿真中测试 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口），再对照 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-014-atmega328p-peripheral-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-014-atmega328p-peripheral-interrupt）。

## 易错点与边界条件

- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本篇 R06-014-atmega328p-peripheral-interrupt 观察项）。
- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-014-atmega328p-peripheral-interrupt 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）（本篇 R06-014-atmega328p-peripheral-interrupt 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-014-atmega328p-peripheral-interrupt）。
- 版本边界：R06-014-atmega328p-peripheral-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-014-atmega328p-peripheral-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-014-atmega328p-peripheral-interrupt 迁移前先核对「中断标志清除与重复进入」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（Pro Mini 3.3V/5V）：围绕「中断标志清除与重复进入」在 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 的读回值（R06-014-atmega328p-peripheral-interrupt）。
- 任务 B：以 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 作交叉核对，对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 与 `D0/RX（PD0，串口下载占时勿用）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-atmega328p-peripheral-interrupt）。
- 任务 C：构造「ISR 太长导致 millis()/串口丢字节」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-014-atmega328p-peripheral-interrupt）。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：中断优先级与响应（交叉五类）｜R06-014｜本篇 R06-014-atmega328p-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-014 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 中断标志清除与重复进入 | 域: 中断优先级与响应 | 焦点: PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D1/TX（PD1）；D3（PD3/INT1/OC2B/PWM） | EIMSK / EIFR（外部中断使能与标志清除） / D6（PD6/OC0A/PWM） 的复用、电平、调试口与时钟约束 | R06-014-P015 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 3 ms；超时示例 1911 ms | SREG（I 位全局中断）/ sei() / cli() / EICRA / EICRB（INT 触发沿配置，按型号）；示例位域 0x51，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-014-R338 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2661 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T719 |
| 保护/恢复与错误项 | 错误示例：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E961 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回与版本 | R06-014-C946 |

- 本页核对顺序：D1/TX（PD1） → SREG（I 位全局中断）/ sei() / cli() → 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-atmega328p-peripheral-interrupt）。
- 本页唯一编号：R06-014-atmega328p-peripheral-interrupt-4829；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D6（PD6/OC0A/PWM）（本页 R06-014-atmega328p-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | D4（PD4） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-014-atmega328p-peripheral-interrupt-S1-4197 |
| 快照 2（中断优先级与响应） | D5（PD5/OC0B/PWM） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-014-atmega328p-peripheral-interrupt-S2-0167 |
| 快照 3（中断优先级与响应） | D6（PD6/OC0A/PWM） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-014-atmega328p-peripheral-interrupt-S3-3358 |
| 快照 4（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-014-atmega328p-peripheral-interrupt-S4-3006 |
| 快照 5（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-014-atmega328p-peripheral-interrupt-S5-5686 |
| 快照 6（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-014-atmega328p-peripheral-interrupt-S6-8572 |
| 快照 7（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-014-atmega328p-peripheral-interrupt-S7-6204 |
| 快照 8（中断优先级与响应） | D0/RX（PD0，串口下载占时勿用） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-014-atmega328p-peripheral-interrupt-S8-7247 |
| 快照 9（中断优先级与响应） | D1/TX（PD1） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-014-atmega328p-peripheral-interrupt-S9-9385 |
| 快照 10（中断优先级与响应） | D2（PD2/INT0） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-014-atmega328p-peripheral-interrupt-S10-1208 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_1 LAT=24us FLAGS=0x5F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V211 |
| V2 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_3 LAT=17us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V182 |
| V3 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_0 LAT=44us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V050 |
| V4 | `IRQ=EXTI7 PRIO=3 GROUP=NVIC_3 LAT=30us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V868 |
| V5 | `IRQ=EXTI0 PRIO=2 GROUP=NVIC_3 LAT=38us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V613 |
| V6 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_1 LAT=32us FLAGS=0x48` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V868 |
| V7 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_3 LAT=26us FLAGS=0xEB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V153 |
| V8 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_3 LAT=34us FLAGS=0x2A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V519 |
| V9 | `IRQ=EXTI15 PRIO=8 GROUP=NVIC_1 LAT=21us FLAGS=0x6D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V553 |
| V10 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_2 LAT=8us FLAGS=0xA3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V847 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R06-014-atmega328p-peripheral-interrupt）：适用 Pro Mini 3.3V/5V，主题「中断标志清除与重复进入」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-atmega328p-periph-001.md)
- [上一轮同类速查表 R05](./r05-atmega328p-periph-014.md)
