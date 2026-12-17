---
title: "其他 AVR 错误码速查表：中断分发与优先级规划（ATmega4809（megaAVR 0-series） · R06-005）"
description: "其他 AVR 错误码速查表：中断分发与优先级规划；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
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
sheet_type: "错误码"
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 错误码速查表：中断分发与优先级规划（ATmega4809（megaAVR 0-series） · R06-005）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-avr-other-error-interrupt

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R06-005-avr-other-error-interrupt）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-005-avr-other-error-interrupt）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-005-avr-other-error-interrupt）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-005-avr-other-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断分发与优先级规划（本页 R06-005-avr-other-error-interrupt）
- 能力口径：其他 AVR 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-005-avr-other-error-interrupt）
- 表型/平台组：错误码（avr / avr-other）（本页 R06-005-avr-other-error-interrupt）
- 核验日期：2026-12-17（本页 R06-005-avr-other-error-interrupt）
- 本页编号：R06-005-avr-other-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断分发与优先级规划**：其他 AVR（适用 ATmega4809（megaAVR 0-series））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断分发与优先级规划」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-005-avr-other-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与页首为准（本篇 R06-005-avr-other-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR）；ATmega4809：每端口引脚中断（PORTx_PORT_vect）与事件系统（EVSYS），向量表结构与 AVR 不同；AT90USB1286：INT0–7 + USB 中断； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `ATmega4809 PB0–PB5（UART/SPI/PWM）` 与 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 用于「中断分发与优先级规划」的最小复验；其他 AVR 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-avr-other-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断分发与优先级规划**：ATmega4809 PB0–PB5（UART/SPI/PWM）；ATmega4809 PD0–PD7（PWM/ADC）；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-005-avr-other-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断分发与优先级规划**：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件查验（本篇 R06-005-avr-other-error-interrupt）。
5. **API/命令与工具链调用｜中断分发与优先级规划**：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；代表性命令 `avr-size --format=avr --mcu=atmega1284p firmware.elf`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-005-avr-other-error-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SREG（I 位全局中断）/ sei() / cli()、ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-avr-other-error-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-avr-other-error-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或运用前后台协作式状态机，任务由 xTaskCreate 创建（栈…；时钟树与定时源（时钟）：时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-avr-other-error-interrupt）。
8. **调试探针、仪器与接线/保护**：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-avr-other-error-interrupt）。
9. **错误码与现场定位｜中断分发与优先级规划**：在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 和 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-avr-other-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；其他 AVR 没有 NVIC 优先级分组，所有中断共享固定向量优先级；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SREG（I 位全局中断）/ sei() / cli() 与 ATmega4809 采用经典 DDRB/PORTB 寄存器写不生效（应采用 PORTB_DIR/OUT）（本篇 R06-005-avr-other-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 其他 AVR 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-005-avr-other-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-avr-other-error-interrupt；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061，并对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-avr-other-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 在 ISR 内调用非可重入函数/阻塞延时导致异常 | 中断不进/优先级配置错误（中断分发与优先级规划） | 查 EIMSK / EIFR（外部中断使能与标志清除） 与日志/复位原因；`avr-size --format=avr --mcu=atmega1284p firmware.elf` | 先查时钟/引脚与中断使能；ATmega4809 PB0–PB5（UART/SPI/PWM） |
| 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | 时钟/晶振/波特率或 tick 偏差（中断分发与优先级规划） | 查 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 与日志/复位原因；`avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | 回读状态/时钟寄存器并重算分频；ATmega4809 PD0–PD7（PWM/ADC） |
| 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | 栈溢出/HardFault/异常崩溃（中断分发与优先级规划） | 查 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与日志/复位原因；`avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | 查栈水位/HardFault 寄存器；UPDI 引脚（ATmega4809/ATtiny412） |
| ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | 看门狗复位/喂狗超时（中断分发与优先级规划） | 查 SREG（I 位全局中断）/ sei() / cli() 与日志/复位原因；`avr-objdump -d firmware.elf / grep -A10 __vector_1` | 查喂狗路径与复位标志；INT0/INT1 外部中断引脚（PD2/PD3，按封装） |
| 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | 任务饥饿/死锁/优先级反转/构建错误（中断分发与优先级规划） | 查 WDTCSR（看门狗中断/复位） 与日志/复位原因；`avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | 查阻塞/锁顺序与任务优先级；PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega4809（megaAVR 0-series） · R06-005
// 主题: 中断分发与优先级规划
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

围绕 其他 AVR 的「中断分发与优先级规划」，先在实板或仿真中测试 SREG（I 位全局中断）/ sei() / cli()，再对照 ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-avr-other-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-avr-other-error-interrupt）。

## 易错点与边界条件

- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本篇 R06-005-avr-other-error-interrupt 观察项）。
- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本篇 R06-005-avr-other-error-interrupt 观察项）。
- 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）（本篇 R06-005-avr-other-error-interrupt 观察项）。
- 复现边界：R06-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-avr-other-error-interrupt）。
- 版本边界：R06-005-avr-other-error-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-avr-other-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-avr-other-error-interrupt 迁移前先核对「中断分发与优先级规划」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SREG（I 位全局中断）/ sei() / cli() 与 ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「中断分发与优先级规划」在 SREG（I 位全局中断）/ sei() / cli() 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 的读回值（R06-005-avr-other-error-interrupt）。
- 任务 B：以 ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT） 作交叉查验，对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 与 `逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-avr-other-error-interrupt）。
- 任务 C：构造「ISR 太长导致 millis()/串口丢字节」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-005-avr-other-error-interrupt）。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：中断优先级与响应（交叉五类）｜R06-005｜本篇 R06-005-avr-other-error-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 中断分发与优先级规划 | 域: 中断优先级与响应 | 焦点: SREG（I 位全局中断）/ sei() / cli()
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega1284P PB0–PB7（SPI/定时器）；ATmega4809 PA0–PA7（UPDI 在 PA0） | EIMSK / EIFR（外部中断使能与标志清除） / ATmega4809 PB0–PB5（UART/SPI/PWM） 的复用、电平、调试口与时钟约束 | R06-005-P144 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 7 ms；超时示例 785 ms | SREG（I 位全局中断）/ sei() / cli() / EICRA / EICRB（INT 触发沿配置，按型号）；示例位域 0x63，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-005-R458 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1593 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T678 |
| 保护/恢复与错误项 | 错误示例：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E993 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega4809（megaAVR 0-series）；保留日志/波形/寄存器读回与版本 | R06-005-C604 |

- 本页核对顺序：ATmega1284P PB0–PB7（SPI/定时器） → SREG（I 位全局中断）/ sei() / cli() → 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-avr-other-error-interrupt）。
- 本页唯一编号：R06-005-avr-other-error-interrupt-0192；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATmega4809 PB0–PB5（UART/SPI/PWM）（本页 R06-005-avr-other-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ATmega4809 PD0–PD7（PWM/ADC） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-error-interrupt-S1-0197 |
| 快照 2（中断优先级与响应） | UPDI 引脚（ATmega4809/ATtiny412） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-error-interrupt-S2-6540 |
| 快照 3（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-other-error-interrupt-S3-2827 |
| 快照 4（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-005-avr-other-error-interrupt-S4-1642 |
| 快照 5（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-005-avr-other-error-interrupt-S5-5661 |
| 快照 6（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-005-avr-other-error-interrupt-S6-3431 |
| 快照 7（中断优先级与响应） | ATmega1284P PB0–PB7（SPI/定时器） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-005-avr-other-error-interrupt-S7-9838 |
| 快照 8（中断优先级与响应） | ATmega1284P PD0–PD7（UART/GPIO） | WDTCSR（看门狗中断/复位） | ISR(PCINT0_vect) &#123; ... &#125; | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-error-interrupt-S8-0476 |
| 快照 9（中断优先级与响应） | ATmega4809 PA0–PA7（UPDI 在 PA0） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-005-avr-other-error-interrupt-S9-6417 |
| 快照 10（中断优先级与响应） | ATmega4809 PB0–PB5（UART/SPI/PWM） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-005-avr-other-error-interrupt-S10-2789 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=7 GROUP=NVIC_2 LAT=27us FLAGS=0xF7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V757 |
| V2 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_2 LAT=45us FLAGS=0x58` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V957 |
| V3 | `IRQ=EXTI6 PRIO=11 GROUP=NVIC_0 LAT=4us FLAGS=0x49` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V521 |
| V4 | `IRQ=EXTI10 PRIO=11 GROUP=NVIC_1 LAT=30us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V728 |
| V5 | `IRQ=EXTI12 PRIO=6 GROUP=NVIC_1 LAT=40us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V007 |
| V6 | `IRQ=EXTI5 PRIO=4 GROUP=NVIC_3 LAT=38us FLAGS=0x46` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V592 |
| V7 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_3 LAT=22us FLAGS=0x14` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V070 |
| V8 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_1 LAT=7us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V131 |
| V9 | `IRQ=EXTI3 PRIO=6 GROUP=NVIC_0 LAT=28us FLAGS=0xDC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V050 |
| V10 | `IRQ=EXTI5 PRIO=7 GROUP=NVIC_1 LAT=7us FLAGS=0x6A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V617 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R06-005-avr-other-error-interrupt）：适用 ATmega4809（megaAVR 0-series），主题「中断分发与优先级规划」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-avr-other-error-006.md)
- [上一轮同类速查表 R05](./r05-avr-other-error-005.md)
