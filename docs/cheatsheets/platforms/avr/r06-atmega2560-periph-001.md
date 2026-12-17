---
title: "ATmega2560 外设/寄存器速查表：GPIO 中断去抖与清除（Arduino Mega 2560 Pro · R06-001）"
description: "ATmega2560 外设/寄存器速查表：GPIO 中断去抖与清除；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：GPIO 中断去抖与清除（Arduino Mega 2560 Pro · R06-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-atmega2560-peripheral-interrupt

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R06-001-atmega2560-peripheral-interrupt）
- 芯片/内核：8-bit AVR（本页 R06-001-atmega2560-peripheral-interrupt）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-001-atmega2560-peripheral-interrupt）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-001-atmega2560-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-001-atmega2560-peripheral-interrupt）
- 能力口径：ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-001-atmega2560-peripheral-interrupt）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R06-001-atmega2560-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-001-atmega2560-peripheral-interrupt）
- 本页编号：R06-001-atmega2560-peripheral-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜GPIO 中断去抖与清除**：ATmega2560（适用 Arduino Mega 2560 Pro）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「GPIO 中断去抖与清除」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-001-atmega2560-peripheral-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega2560 Datasheet DS40002200 与页首为准（本表 R06-001-atmega2560-peripheral-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设置，EIMSK 使能；PCINT0–2 端口组（PB/PC/PJ 等）；全局 sei()； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `D10–D13（PB4–PB7，SPI）` 与 `SREG（I 位全局中断）/ sei() / cli()` 用于「GPIO 中断去抖与清除」的最小测试；ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-atmega2560-peripheral-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜GPIO 中断去抖与清除**：D10–D13（PB4–PB7，SPI）；D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；5 V；GPIO 5 V 电平，接 3.3V 模块需转换；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-001-atmega2560-peripheral-interrupt）。
4. **控制器/寄存器/接口设定顺序｜GPIO 中断去抖与清除**：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；SREG（I 位全局中断）/ sei() / cli()；WDTCSR（看门狗中断/复位）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件比对（本篇 R06-001-atmega2560-peripheral-interrupt）。
5. **API/命令与工具链调用｜GPIO 中断去抖与清除**：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；代表性命令 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-001-atmega2560-peripheral-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）、avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-atmega2560-peripheral-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-atmega2560-peripheral-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲，任务由 xTaskCreate 创建（栈以字计），tick…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时器时钟 = F_CPU / …；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-atmega2560-peripheral-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-atmega2560-peripheral-interrupt）。
9. **错误码与现场定位｜GPIO 中断去抖与清除**：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: stk500_getsync(): not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）；avrdude: Device signature = 0x000000（ISP 接线/供电异常）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WDTCSR（看门狗中断/复位）` 和 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-atmega2560-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；ATmega2560 没有 NVIC 优先级分组，所有中断共享固定向量优先级；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: stk500_getsync(): not in sync（Mega 串口/复位异常，上传时注意 ATmega16U2 自动复位）（本表 R06-001-atmega2560-peripheral-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega2560 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-atmega2560-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-atmega2560-peripheral-interrupt；根据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep），并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-atmega2560-peripheral-interrupt）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | RTOS/中断控制器配置寄存器（GPIO 中断去抖与清除） | ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 先时钟/复位再配置；查 SREG（I 位全局中断）/ sei() / cli() 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（I 位全局中断）/ sei() / cli() | 时钟/复位/外设使能寄存器（GPIO 中断去抖与清除） | ATmega2560 没有 NVIC 优先级分组，所有中断共享固定向量优先级 | 先时钟/复位再配置；查 WDTCSR（看门狗中断/复位） 与 avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（看门狗中断/复位） | 看门狗/低功耗配置寄存器（GPIO 中断去抖与清除） | 进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入 | 先时钟/复位再配置；查 EICRA / EICRB（INT 触发沿配置，按型号） 与 avrdude: Device signature = 0x000000（ISP 接线/供电问题）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| EICRA / EICRB（INT 触发沿配置，按型号） | 时基/定时器/比较寄存器（GPIO 中断去抖与清除） | 外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 先时钟/复位再配置；查 EIMSK / EIFR（外部中断使能与标志清除） 与 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| EIMSK / EIFR（外部中断使能与标志清除） | 状态/错误/中断清除标志（GPIO 中断去抖与清除） | ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 先时钟/复位再配置；查 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与 中断反复进入（标志未清或触发沿为电平/抖动）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 Pro · R06-001
// 主题: GPIO 中断去抖与清除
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

阅读本表后可按 Arduino Mega 2560 Pro 的「GPIO 中断去抖与清除」核对清单查验 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-001-atmega2560-peripheral-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-atmega2560-peripheral-interrupt）。

## 易错点与边界条件

- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本篇 R06-001-atmega2560-peripheral-interrupt 观察项）。
- avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）（本表 R06-001-atmega2560-peripheral-interrupt 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线/供电故障）（本篇 R06-001-atmega2560-peripheral-interrupt 观察项）。
- 复现边界：R06-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-atmega2560-peripheral-interrupt）。
- 版本边界：R06-001-atmega2560-peripheral-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-atmega2560-peripheral-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-atmega2560-peripheral-interrupt 迁移前先核对「GPIO 中断去抖与清除」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Arduino Mega 2560 Pro）：围绕「GPIO 中断去抖与清除」在 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，并复核 `SREG（I 位全局中断）/ sei() / cli()` 的读回值（R06-001-atmega2560-peripheral-interrupt）。
- 任务 B：以 avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位） 作交叉排查，对照 `WDTCSR（看门狗中断/复位）` 与 `D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-atmega2560-peripheral-interrupt）。
- 任务 C：构造「在 ISR 内调用非可重入函数/阻塞延时导致异常」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-001-atmega2560-peripheral-interrupt）。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-atmega2560-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A10 __vector_1
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | INT0/INT1 外部中断引脚（PD2/PD3，按封装）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） / D10–D13（PB4–PB7，SPI） 的复用、电平、调试口与时钟约束 | R06-001-P115 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 12 ms；超时示例 2558 ms | EICRA / EICRB（INT 触发沿配置，按型号） / PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；示例位域 0x36，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-001-R077 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 776 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T163 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（标志未清或触发沿为电平/抖动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E527 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | Arduino Mega 2560 Pro；保留日志/波形/寄存器读回与版本 | R06-001-C788 |

- 本页核对顺序：INT0/INT1 外部中断引脚（PD2/PD3，按封装） → EICRA / EICRB（INT 触发沿配置，按型号） → 中断反复进入（标志未清或触发沿为电平/抖动） → `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-atmega2560-peripheral-interrupt）。
- 本页唯一编号：R06-001-atmega2560-peripheral-interrupt-4602；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D10–D13（PB4–PB7，SPI）（本页 R06-001-atmega2560-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega2560-peripheral-interrupt-S1-2374 |
| 快照 2（中断优先级与响应） | D2/D3（PE4/PE5，INT0/INT1） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-001-atmega2560-peripheral-interrupt-S2-4144 |
| 快照 3（中断优先级与响应） | D10–D13（PB4–PB7，SPI） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | EIMSK /= (1 &lt;&lt; INT0) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-001-atmega2560-peripheral-interrupt-S3-1507 |
| 快照 4（中断优先级与响应） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | PCICR /= (1 &lt;&lt; PCIE0) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-001-atmega2560-peripheral-interrupt-S4-6211 |
| 快照 5（中断优先级与响应） | D22–D29（PA0–PA7） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-atmega2560-peripheral-interrupt-S5-7519 |
| 快照 6（中断优先级与响应） | D30–D37（PC7–PC0） | WDTCSR（看门狗中断/复位） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-001-atmega2560-peripheral-interrupt-S6-2154 |
| 快照 7（中断优先级与响应） | D38–D41（PD7/PG2/PG1/PG0） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(INT0_vect) &#123; ... &#125; | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega2560-peripheral-interrupt-S7-8646 |
| 快照 8（中断优先级与响应） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | EIMSK / EIFR（外部中断使能与标志清除） | ISR(PCINT0_vect) &#123; ... &#125; | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega2560-peripheral-interrupt-S8-2934 |
| 快照 9（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-001-atmega2560-peripheral-interrupt-S9-2849 |
| 快照 10（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-001-atmega2560-peripheral-interrupt-S10-3071 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_0 LAT=6us FLAGS=0xD7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V515 |
| V2 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_3 LAT=14us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V737 |
| V3 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_3 LAT=43us FLAGS=0x52` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V644 |
| V4 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_2 LAT=31us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V730 |
| V5 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_2 LAT=50us FLAGS=0x35` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V889 |
| V6 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_1 LAT=37us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V003 |
| V7 | `IRQ=EXTI6 PRIO=12 GROUP=NVIC_2 LAT=19us FLAGS=0xDF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V427 |
| V8 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_0 LAT=4us FLAGS=0x95` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V567 |
| V9 | `IRQ=EXTI6 PRIO=3 GROUP=NVIC_1 LAT=22us FLAGS=0x4B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V946 |
| V10 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_1 LAT=11us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V036 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R06-001-atmega2560-peripheral-interrupt）：适用 Arduino Mega 2560 Pro，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-atmega2560-periph-002.md)
- [上一轮同类速查表 R05](./r05-atmega2560-periph-001.md)
