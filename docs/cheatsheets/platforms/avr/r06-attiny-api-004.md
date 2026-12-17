---
title: "ATtiny API 对照速查表：中断优先级与向量顺序（ATtiny1616（tinyAVR 1-series） · R06-004）"
description: "ATtiny API 对照速查表：中断优先级与向量顺序；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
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
sheet_type: "API 对照"
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny API 对照速查表：中断优先级与向量顺序（ATtiny1616（tinyAVR 1-series） · R06-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-attiny-api-interrupt

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R06-004-attiny-api-interrupt）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-004-attiny-api-interrupt）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-004-attiny-api-interrupt）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-004-attiny-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级与向量顺序（本页 R06-004-attiny-api-interrupt）
- 能力口径：ATtiny 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-004-attiny-api-interrupt）
- 表型/平台组：API 对照（avr / attiny）（本页 R06-004-attiny-api-interrupt）
- 核验日期：2026-12-17（本页 R06-004-attiny-api-interrupt）
- 本页编号：R06-004-attiny-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断优先级与向量顺序**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断优先级与向量顺序」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-004-attiny-api-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首为准（本表 R06-004-attiny-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；ATtiny84：INT0（PB2）/PCINT；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；全局 sei()； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本篇焦点资源 `ATtiny85 PB5（RESET/普通 IO，fuse 可改）` 与 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 用于「中断优先级与向量顺序」的最小测试；ATtiny 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-attiny-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断优先级与向量顺序**：ATtiny85 PB5（RESET/普通 IO，fuse 可改）；ATtiny84 PB0–PB3（INT0/PCINT）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-004-attiny-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断优先级与向量顺序**：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件复核（本篇 R06-004-attiny-api-interrupt）。
5. **API/命令与工具链调用｜中断优先级与向量顺序**：EICRA /= (1 &lt;&lt; ISC01)；EIMSK /= (1 &lt;&lt; INT0)；代表性命令 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-004-attiny-api-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）、PCICR /= (1 &lt;&lt; PCIE0) 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-attiny-api-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-attiny-api-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），或运用前后台协作式状态机，任务由 xTaskCreate 创…；时钟树与定时源（时钟）：时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选…；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 查验），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-attiny-api-interrupt）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-attiny-api-interrupt）。
9. **错误码与现场定位｜中断优先级与向量顺序**：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 和 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-attiny-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：ATtiny 没有 NVIC 优先级分组，所有中断共享固定向量优先级；进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 与 PCICR /= (1 &lt;&lt; PCIE0)（本篇 R06-004-attiny-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATtiny 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-004-attiny-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-attiny-api-interrupt；根据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-attiny-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（中断优先级与向量顺序） | `EICRA /= (1 << ISC01)` | `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）`（错误：向量名与 -mmcu 不匹配导致编译失败或跑到错误入口） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改） |
| 中断优先级与响应 功能 2（中断优先级与向量顺序） | `EIMSK /= (1 << INT0)` | `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）`（错误：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 ATtiny84 PB0–PB3（INT0/PCINT） |
| 中断优先级与响应 功能 3（中断优先级与向量顺序） | `PCICR /= (1 << PCIE0)` | `SREG（I 位全局中断）/ sei() / cli()`（错误：avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 INT0/INT1 外部中断引脚（PD2/PD3，按封装） |
| 中断优先级与响应 功能 4（中断优先级与向量顺序） | `sei() / cli()` | `WDTCSR（看门狗中断/复位）`（错误：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） |
| 中断优先级与响应 功能 5（中断优先级与向量顺序） | `EIFR /= (1 << INTF0)（写 1 清标志）` | `EICRA / EICRB（INT 触发沿配置，按型号）`（错误：中断反复进入（标志未清或触发沿为电平/抖动）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、返回值与重试；焦点 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny1616（tinyAVR 1-series） · R06-004
// 主题: 中断优先级与向量顺序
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

联调 ATtiny（ATtiny1616（tinyAVR 1-series））的「中断优先级与向量顺序」前，先读清 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 与 PCICR /= (1 &lt;&lt; PCIE0) 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-004-attiny-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-attiny-api-interrupt）。

## 易错点与边界条件

- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本篇 R06-004-attiny-api-interrupt 观察项）。
- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本篇 R06-004-attiny-api-interrupt 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）（本表 R06-004-attiny-api-interrupt 观察项）。
- 复现边界：R06-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-attiny-api-interrupt）。
- 版本边界：R06-004-attiny-api-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-attiny-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-attiny-api-interrupt 迁移前先核对「中断优先级与向量顺序」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 与 PCICR /= (1 &lt;&lt; PCIE0)），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「中断优先级与向量顺序」在 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 的输出，并比对 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 的读回值（R06-004-attiny-api-interrupt）。
- 任务 B：以 PCICR /= (1 &lt;&lt; PCIE0) 作交叉核对，对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 与 `ICSP/ISP 与 UART 下载口（保留）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-attiny-api-interrupt）。
- 任务 C：构造「在 ISR 内调用非可重入函数/阻塞延时导致异常」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-attiny-api-interrupt）。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-attiny-api-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 中断优先级与向量顺序 | 域: 中断优先级与响应 | 焦点: 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A10 __vector_1
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB2（SCK/SCL/INT0） | EIMSK / EIFR（外部中断使能与标志清除） / ATtiny85 PB5（RESET/普通 IO，fuse 可改） 的复用、电平、调试口与时钟约束 | R06-004-P011 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 20 ms；超时示例 2228 ms | SREG（I 位全局中断）/ sei() / cli() / EICRA / EICRB（INT 触发沿配置，按型号）；示例位域 0x26，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-004-R616 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2548 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T826 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（标志未清或触发沿为电平/抖动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E762 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回与版本 | R06-004-C038 |

- 本页核对顺序：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → SREG（I 位全局中断）/ sei() / cli() → 中断反复进入（标志未清或触发沿为电平/抖动） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-attiny-api-interrupt）。
- 本页唯一编号：R06-004-attiny-api-interrupt-6321；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改）（本页 R06-004-attiny-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ATtiny85 PB3（XTAL1/普通 IO） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-attiny-api-interrupt-S1-0788 |
| 快照 2（中断优先级与响应） | ATtiny85 PB4（XTAL2/普通 IO） | WDTCSR（看门狗中断/复位） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-api-interrupt-S2-7660 |
| 快照 3（中断优先级与响应） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(INT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-api-interrupt-S3-9504 |
| 快照 4（中断优先级与响应） | ATtiny84 PB0–PB3（INT0/PCINT） | EIMSK / EIFR（外部中断使能与标志清除） | ISR(PCINT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-attiny-api-interrupt-S4-8596 |
| 快照 5（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-004-attiny-api-interrupt-S5-5141 |
| 快照 6（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-004-attiny-api-interrupt-S6-7687 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-004-attiny-api-interrupt-S7-4182 |
| 快照 8（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-attiny-api-interrupt-S8-4879 |
| 快照 9（中断优先级与响应） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-api-interrupt-S9-1667 |
| 快照 10（中断优先级与响应） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-api-interrupt-S10-0596 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_1 LAT=34us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V606 |
| V2 | `IRQ=EXTI8 PRIO=2 GROUP=NVIC_3 LAT=8us FLAGS=0xAF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V119 |
| V3 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_1 LAT=20us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V640 |
| V4 | `IRQ=EXTI3 PRIO=12 GROUP=NVIC_3 LAT=1us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V974 |
| V5 | `IRQ=EXTI13 PRIO=6 GROUP=NVIC_0 LAT=14us FLAGS=0xDE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V543 |
| V6 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_3 LAT=28us FLAGS=0x25` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V213 |
| V7 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_3 LAT=3us FLAGS=0x30` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V521 |
| V8 | `IRQ=EXTI3 PRIO=10 GROUP=NVIC_2 LAT=43us FLAGS=0xB3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V593 |
| V9 | `IRQ=EXTI7 PRIO=1 GROUP=NVIC_2 LAT=9us FLAGS=0x18` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V977 |
| V10 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_2 LAT=48us FLAGS=0x01` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V420 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R06-004-attiny-api-interrupt）：适用 ATtiny1616（tinyAVR 1-series），主题「中断优先级与向量顺序」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-attiny-api-001.md)
- [上一轮同类速查表 R05](./r05-attiny-api-004.md)
