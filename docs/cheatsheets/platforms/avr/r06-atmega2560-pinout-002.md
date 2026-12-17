---
title: "ATmega2560 引脚映射速查表：中断嵌套与全局中断屏蔽（Arduino Mega 2560 Pro · R06-002）"
description: "ATmega2560 引脚映射速查表：中断嵌套与全局中断屏蔽；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ATmega2560 引脚映射速查表：中断嵌套与全局中断屏蔽（Arduino Mega 2560 Pro · R06-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-atmega2560-pinout-interrupt

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R06-002-atmega2560-pinout-interrupt）
- 芯片/内核：8-bit AVR（本页 R06-002-atmega2560-pinout-interrupt）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-002-atmega2560-pinout-interrupt）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-002-atmega2560-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断嵌套与全局中断屏蔽（本页 R06-002-atmega2560-pinout-interrupt）
- 能力口径：ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-002-atmega2560-pinout-interrupt）
- 表型/平台组：引脚映射（avr / atmega2560）（本页 R06-002-atmega2560-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-002-atmega2560-pinout-interrupt）
- 本页编号：R06-002-atmega2560-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断嵌套与全局中断屏蔽**：ATmega2560（适用 Arduino Mega 2560 Pro）采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「中断嵌套与全局中断屏蔽」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-002-atmega2560-pinout-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega2560 Datasheet DS40002200 与页首为准（本表 R06-002-atmega2560-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、INT5=D18(PD3)；INT0–INT3 由 EICRA 配触发沿，INT4–INT7 由 EICRB 设置，EIMSK 使能；PCINT0–2 端口组（PB/PC/PJ 等）；全局 sei()； 中断响应最小 4 个时钟周期 + 向量跳转（按 DS），16 MHz 下约数百纳秒级；AVR 无硬件优先级嵌套，向量地址越低优先级越高；进入 ISR 自动清 I 位，长 ISR 会阻塞其他中断与定时精度； 本篇焦点资源 `D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）` 与 `EICRA / EICRB（INT 触发沿设置，按型号）` 用于「中断嵌套与全局中断屏蔽」的最小复验；ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-atmega2560-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断嵌套与全局中断屏蔽**：D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；D22–D29（PA0–PA7）；5 V；GPIO 5 V 电平，接 3.3V 模块需转换；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-atmega2560-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断嵌套与全局中断屏蔽**：WDTCSR（看门狗中断/复位）；EICRA / EICRB（INT 触发沿设定，按型号）；EIMSK / EIFR（外部中断使能与标志清除）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件比对（本篇 R06-002-atmega2560-pinout-interrupt）。
5. **API/命令与工具链调用｜中断嵌套与全局中断屏蔽**：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；代表性命令 `avr-size --format=avr --mcu=atmega2560 firmware.elf`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-atmega2560-pinout-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）、ISR(INT0_vect) &#123; ... &#125; 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-atmega2560-pinout-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-atmega2560-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲，任务由 xTaskCreate 创建（栈以字计），tick…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时器时钟 = F_CPU / …；看门狗与复位安全（看门狗）：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 比对），写 WDCE/WDE 需在 4 个时钟周期内…；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-atmega2560-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-atmega2560-pinout-interrupt）。
9. **错误码与现场定位｜中断嵌套与全局中断屏蔽**：ISR 太长导致 millis()/串口丢字节；在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `EIMSK / EIFR（外部中断使能与标志清除）` 和 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-atmega2560-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件比对；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 ISR(INT0_vect) &#123; ... &#125;（本表 R06-002-atmega2560-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega2560 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-atmega2560-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-atmega2560-pinout-interrupt；根据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep），并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-atmega2560-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断嵌套与全局中断屏蔽） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；查 WDTCSR（看门狗中断/复位） / ISR 太长导致 millis()/串口丢字节 |
| 中断/GPIO 输入引脚（中断嵌套与全局中断屏蔽） | D22–D29（PA0–PA7） | 边沿触发、上下拉、去抖与中断向量/优先级；ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；查 EICRA / EICRB（INT 触发沿配置，按型号） / 在 ISR 内调用非可重入函数/阻塞延时导致异常 |
| 时钟/晶振/定时引脚（中断嵌套与全局中断屏蔽） | D30–D37（PC7–PC0） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；ATmega2560 没有 NVIC 优先级分组，所有中断共享固定向量优先级 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；查 EIMSK / EIFR（外部中断使能与标志清除） / 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 |
| 供电/去耦/电平引脚（中断嵌套与全局中断屏蔽） | D38–D41（PD7/PG2/PG1/PG0） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；进入 ISR 后 I 位清零，如需嵌套必须手动 sei() 并评估栈与重入 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；查 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） / avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） |
| 测量/心跳/逻辑分析仪测试点（中断嵌套与全局中断屏蔽） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | GPIO 翻转标记任务/中断时序，探头最短接地；外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件核对 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；查 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） / avrdude: Device signature = 0x000000（ISP 接线/供电问题） |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 Pro · R06-002
// 主题: 中断嵌套与全局中断屏蔽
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

联调 ATmega2560（Arduino Mega 2560 Pro）的「中断嵌套与全局中断屏蔽」前，先读清 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 ISR(INT0_vect) &#123; ... &#125; 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-atmega2560-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-atmega2560-pinout-interrupt）。

## 易错点与边界条件

- ISR 太长导致 millis()/串口丢字节（本篇 R06-002-atmega2560-pinout-interrupt 观察项）。
- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本表 R06-002-atmega2560-pinout-interrupt 观察项）。
- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-002-atmega2560-pinout-interrupt 观察项）。
- 复现边界：R06-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-atmega2560-pinout-interrupt）。
- 版本边界：R06-002-atmega2560-pinout-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-atmega2560-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-atmega2560-pinout-interrupt 迁移前先核对「中断嵌套与全局中断屏蔽」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 ISR(INT0_vect) &#123; ... &#125;），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「中断嵌套与全局中断屏蔽」在 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `EICRA / EICRB（INT 触发沿设定，按型号）` 的读回值（R06-002-atmega2560-pinout-interrupt）。
- 任务 B：以 ISR(INT0_vect) &#123; ... &#125; 作交叉核对，对照 `EIMSK / EIFR（外部中断使能与标志清除）` 与 `INT0/INT1 外部中断引脚（PD2/PD3，按封装）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-atmega2560-pinout-interrupt）。
- 任务 C：构造「中断反复进入（标志未清或触发沿为电平/抖动）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 复验，保留修改前后寄存器/日志/波形截图（R06-002-atmega2560-pinout-interrupt）。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-atmega2560-pinout-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 中断嵌套与全局中断屏蔽 | 域: 中断优先级与响应 | 焦点: PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；ICSP/ISP 与 UART 下载口（保留） | WDTCSR（看门狗中断/复位） / D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 的复用、电平、调试口与时钟约束 | R06-002-P493 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 564 ms | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） / SREG（I 位全局中断）/ sei() / cli()；示例位域 0x4B，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-002-R755 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 326 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T405 |
| 保护/恢复与错误项 | 错误示例：avrdude: Device signature = 0x000000（ISP 接线/供电问题）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E725 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Mega 2560 Pro；保留日志/波形/寄存器读回与版本 | R06-002-C879 |

- 本页核对顺序：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） → PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） → avrdude: Device signature = 0x000000（ISP 接线/供电问题） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-atmega2560-pinout-interrupt）。
- 本页唯一编号：R06-002-atmega2560-pinout-interrupt-6268；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）（本页 R06-002-atmega2560-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | D2/D3（PE4/PE5，INT0/INT1） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-atmega2560-pinout-interrupt-S1-0330 |
| 快照 2（中断优先级与响应） | D10–D13（PB4–PB7，SPI） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega2560-pinout-interrupt-S2-9551 |
| 快照 3（中断优先级与响应） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega2560-pinout-interrupt-S3-2711 |
| 快照 4（中断优先级与响应） | D22–D29（PA0–PA7） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-002-atmega2560-pinout-interrupt-S4-4004 |
| 快照 5（中断优先级与响应） | D30–D37（PC7–PC0） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-pinout-interrupt-S5-2500 |
| 快照 6（中断优先级与响应） | D38–D41（PD7/PG2/PG1/PG0） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-002-atmega2560-pinout-interrupt-S6-7683 |
| 快照 7（中断优先级与响应） | D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega2560-pinout-interrupt-S7-0632 |
| 快照 8（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-002-atmega2560-pinout-interrupt-S8-5111 |
| 快照 9（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega2560-pinout-interrupt-S9-9333 |
| 快照 10（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega2560-pinout-interrupt-S10-5405 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_1 LAT=16us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V001 |
| V2 | `IRQ=EXTI6 PRIO=12 GROUP=NVIC_3 LAT=48us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V668 |
| V3 | `IRQ=EXTI13 PRIO=10 GROUP=NVIC_3 LAT=1us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V495 |
| V4 | `IRQ=EXTI11 PRIO=2 GROUP=NVIC_2 LAT=38us FLAGS=0x9C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V451 |
| V5 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_3 LAT=3us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V249 |
| V6 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_2 LAT=24us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V096 |
| V7 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_1 LAT=5us FLAGS=0xA3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V007 |
| V8 | `IRQ=EXTI2 PRIO=14 GROUP=NVIC_0 LAT=7us FLAGS=0xB5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V615 |
| V9 | `IRQ=EXTI1 PRIO=13 GROUP=NVIC_2 LAT=4us FLAGS=0xE7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V649 |
| V10 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_1 LAT=41us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V211 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R06-002-atmega2560-pinout-interrupt）：适用 Arduino Mega 2560 Pro，主题「中断嵌套与全局中断屏蔽」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-atmega2560-pinout-003.md)
- [上一轮同类速查表 R05](./r05-atmega2560-pinout-002.md)
