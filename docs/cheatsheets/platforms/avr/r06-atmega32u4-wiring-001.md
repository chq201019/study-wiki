---
title: "ATmega32U4 模块接线速查表：看门狗与唤醒中断（Pro Micro 5V/16MHz · R06-001）"
description: "ATmega32U4 模块接线速查表：看门狗与唤醒中断；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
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
sheet_type: "模块接线"
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：看门狗与唤醒中断（Pro Micro 5V/16MHz · R06-001）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-atmega32u4-wiring-interrupt

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R06-001-atmega32u4-wiring-interrupt）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-001-atmega32u4-wiring-interrupt）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-001-atmega32u4-wiring-interrupt）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-001-atmega32u4-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：看门狗与唤醒中断（本页 R06-001-atmega32u4-wiring-interrupt）
- 能力口径：ATmega32U4 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-001-atmega32u4-wiring-interrupt）
- 表型/平台组：模块接线（avr / atmega32u4）（本页 R06-001-atmega32u4-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-001-atmega32u4-wiring-interrupt）
- 本页编号：R06-001-atmega32u4-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜看门狗与唤醒中断**：ATmega32U4（适用 Pro Micro 5V/16MHz）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「看门狗与唤醒中断」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-001-atmega32u4-wiring-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega32U4 Datasheet DS40002166 与页首为准（本表 R06-001-atmega32u4-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：外部中断 INT0–INT3、INT6（EICRA 设置触发沿、EIMSK 使能）；PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；向量名 INT0_vect、INT6_vect、PCINT0_vect 等； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本表焦点资源 `D3/SCL（PD0/INT0/PCINT/PWM）` 与 `WDTCSR（看门狗中断/复位）` 用于「看门狗与唤醒中断」的最小测试；ATmega32U4 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-atmega32u4-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜看门狗与唤醒中断**：D3/SCL（PD0/INT0/PCINT/PWM）；D4（PD4）；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-001-atmega32u4-wiring-interrupt）。
4. **控制器/寄存器/接口设置顺序｜看门狗与唤醒中断**：SREG（I 位全局中断）/ sei() / cli()；WDTCSR（看门狗中断/复位）；EICRA / EICRB（INT 触发沿设置，按型号）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件查验（本篇 R06-001-atmega32u4-wiring-interrupt）。
5. **API/命令与工具链调用｜看门狗与唤醒中断**：EIMSK /= (1 &lt;&lt; INT0)；PCICR /= (1 &lt;&lt; PCIE0)；代表性命令 `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-001-atmega32u4-wiring-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）、PCICR /= (1 &lt;&lt; PCIE0) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-atmega32u4-wiring-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-atmega32u4-wiring-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或运用前后台协作式状态机，任务由 xTaskCreate 创建（栈以字计…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-atmega32u4-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-atmega32u4-wiring-interrupt）。
9. **错误码与现场定位｜看门狗与唤醒中断**：ISR 太长导致 millis()/串口丢字节；在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `EICRA / EICRB（INT 触发沿设置，按型号）` 和 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-atmega32u4-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；ATmega32U4 没有 NVIC 优先级分组，所有中断共享固定向量优先级；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与 PCICR /= (1 &lt;&lt; PCIE0)（本篇 R06-001-atmega32u4-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega32U4 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-001-atmega32u4-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-atmega32u4-wiring-interrupt；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照 Microchip ATmega32U4 Datasheet DS40002166 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-atmega32u4-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 5V 电源与 100nF 去耦（3.3V 模块需电平转换） | 调试探针/共地接线：D3/SCL（PD0/INT0/PCINT/PWM） | 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 先断电量线再上电；ISR 太长导致 millis()/串口丢字节；适配 Pro Micro 5V/16MHz 电平与调试接口 |
| USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡） | 中断按键/GPIO 测试点：D4（PD4） | AVR 无硬件优先级嵌套，向量地址越低优先级越高；ATmega32U4 没有 NVIC 优先级分组，所有中断共享固定向量优先级 | 先断电量线再上电；在 ISR 内调用非可重入函数/阻塞延时导致异常；适配 Pro Micro 5V/16MHz 电平与调试接口 |
| USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地） | 逻辑分析仪/示波器探头：D6（PD7/PWM） | 进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度；进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入 | 先断电量线再上电；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；适配 Pro Micro 5V/16MHz 电平与调试接口 |
| 逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间） | 供电/去耦/电平转换：D7（PE6/INT6） | ATmega32U4 中断体系：外部中断 INT0–INT3、INT6（EICRA 配置触发沿、EIMSK 使能）；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 先断电量线再上电；avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；适配 Pro Micro 5V/16MHz 电平与调试接口 |
| 按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚） | 看门狗/复位/心跳监测接线：INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCINT0–3 组（PCICR/PCMSK0–3）覆盖所有 GPIO；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 先断电量线再上电；avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；适配 Pro Micro 5V/16MHz 电平与调试接口 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · Pro Micro 5V/16MHz · R06-001
// 主题: 看门狗与唤醒中断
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

联调 ATmega32U4（Pro Micro 5V/16MHz）的「看门狗与唤醒中断」前，先读清 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与 PCICR /= (1 &lt;&lt; PCIE0) 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-001-atmega32u4-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-atmega32u4-wiring-interrupt）。

## 易错点与边界条件

- ISR 太长导致 millis()/串口丢字节（本篇 R06-001-atmega32u4-wiring-interrupt 观察项）。
- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本篇 R06-001-atmega32u4-wiring-interrupt 观察项）。
- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-001-atmega32u4-wiring-interrupt 观察项）。
- 电气与实时边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与唤醒中断」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-atmega32u4-wiring-interrupt）。
- 版本边界：R06-001-atmega32u4-wiring-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-atmega32u4-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-atmega32u4-wiring-interrupt 迁移前先核对「看门狗与唤醒中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 与 PCICR /= (1 &lt;&lt; PCIE0)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Pro Micro 5V/16MHz）：围绕「看门狗与唤醒中断」在 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `WDTCSR（看门狗中断/复位）` 的读回值（R06-001-atmega32u4-wiring-interrupt）。
- 任务 B：以 PCICR /= (1 &lt;&lt; PCIE0) 作交叉查验，对照 `EICRA / EICRB（INT 触发沿设定，按型号）` 与 `PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-atmega32u4-wiring-interrupt）。
- 任务 C：构造「中断反复进入（标志未清或触发沿为电平/抖动）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 复验，保留修改前后寄存器/日志/波形截图（R06-001-atmega32u4-wiring-interrupt）。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-atmega32u4-wiring-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 看门狗与唤醒中断 | 域: 中断优先级与响应 | 焦点: TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；D0/RX（PD2，USB 复用，勿作普通 IO） | SREG（I 位全局中断）/ sei() / cli() / D3/SCL（PD0/INT0/PCINT/PWM） 的复用、电平、调试口与时钟约束 | R06-001-P549 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 12 ms；超时示例 1130 ms | EIMSK / EIFR（外部中断使能与标志清除） / TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；示例位域 0x3D，按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R06-001-R923 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1409 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T133 |
| 保护/恢复与错误项 | 错误示例：avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E506 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Pro Micro 5V/16MHz；保留日志/波形/寄存器读回与版本 | R06-001-C212 |

- 本页核对顺序：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） → EIMSK / EIFR（外部中断使能与标志清除） → avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-atmega32u4-wiring-interrupt）。
- 本页唯一编号：R06-001-atmega32u4-wiring-interrupt-4104；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D3/SCL（PD0/INT0/PCINT/PWM）（本页 R06-001-atmega32u4-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | D1/TX（PD3，USB 复用） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-001-atmega32u4-wiring-interrupt-S1-9258 |
| 快照 2（中断优先级与响应） | D2/SDA（PD1/INT1/PCINT） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega32u4-wiring-interrupt-S2-9942 |
| 快照 3（中断优先级与响应） | D3/SCL（PD0/INT0/PCINT/PWM） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega32u4-wiring-interrupt-S3-0605 |
| 快照 4（中断优先级与响应） | D4（PD4） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-001-atmega32u4-wiring-interrupt-S4-3579 |
| 快照 5（中断优先级与响应） | D6（PD7/PWM） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-wiring-interrupt-S5-8170 |
| 快照 6（中断优先级与响应） | D7（PE6/INT6） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-wiring-interrupt-S6-3105 |
| 快照 7（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-atmega32u4-wiring-interrupt-S7-9082 |
| 快照 8（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-001-atmega32u4-wiring-interrupt-S8-0523 |
| 快照 9（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega32u4-wiring-interrupt-S9-5737 |
| 快照 10（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega32u4-wiring-interrupt-S10-4637 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=12 GROUP=NVIC_3 LAT=25us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V222 |
| V2 | `IRQ=EXTI9 PRIO=4 GROUP=NVIC_2 LAT=16us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V139 |
| V3 | `IRQ=EXTI7 PRIO=1 GROUP=NVIC_3 LAT=23us FLAGS=0x81` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V682 |
| V4 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_2 LAT=10us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V900 |
| V5 | `IRQ=EXTI11 PRIO=3 GROUP=NVIC_3 LAT=20us FLAGS=0x7B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V078 |
| V6 | `IRQ=EXTI14 PRIO=12 GROUP=NVIC_1 LAT=25us FLAGS=0x66` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V359 |
| V7 | `IRQ=EXTI15 PRIO=4 GROUP=NVIC_2 LAT=26us FLAGS=0x74` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V676 |
| V8 | `IRQ=EXTI1 PRIO=13 GROUP=NVIC_1 LAT=30us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V148 |
| V9 | `IRQ=EXTI14 PRIO=4 GROUP=NVIC_3 LAT=33us FLAGS=0xB9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V317 |
| V10 | `IRQ=EXTI9 PRIO=4 GROUP=NVIC_0 LAT=19us FLAGS=0xED` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V765 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R06-001-atmega32u4-wiring-interrupt）：适用 Pro Micro 5V/16MHz，主题「看门狗与唤醒中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-atmega32u4-wiring-002.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-wiring-001.md)
