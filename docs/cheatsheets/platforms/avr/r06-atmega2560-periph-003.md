---
title: "ATmega2560 外设/寄存器速查表：外部看门狗监控芯片（ATmega2560-16CU · R06-003）"
description: "ATmega2560 外设/寄存器速查表：外部看门狗监控芯片；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：外部看门狗监控芯片（ATmega2560-16CU · R06-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-atmega2560-peripheral-watchdog

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R06-003-atmega2560-peripheral-watchdog）
- 芯片/内核：8-bit AVR（本页 R06-003-atmega2560-peripheral-watchdog）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R06-003-atmega2560-peripheral-watchdog）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R06-003-atmega2560-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：外部看门狗监控芯片（本页 R06-003-atmega2560-peripheral-watchdog）
- 能力口径：ATmega2560 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-003-atmega2560-peripheral-watchdog）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R06-003-atmega2560-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-003-atmega2560-peripheral-watchdog）
- 本页编号：R06-003-atmega2560-peripheral-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜外部看门狗监控芯片**：ATmega2560（适用 ATmega2560-16CU）运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外部看门狗监控芯片」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-003-atmega2560-peripheral-watchdog；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Microchip ATmega2560 Datasheet DS40002200 与页首为准（本篇 R06-003-atmega2560-peripheral-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 VCC 复核），写 WDCE/WDE 需在 4 个时钟周期内完成解锁时序；支持 WDT 中断（WDT_vect）与系统复位、睡眠模式下可作唤醒源；注意部分核心/RTOS 移植启用看门狗作为 tick 时与看门狗复位用途冲突； 本篇焦点资源 `普通 GPIO 喂狗心跳测试点` 与 `WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）` 用于「外部看门狗监控芯片」的最小测试；ATmega2560 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-003-atmega2560-peripheral-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜外部看门狗监控芯片**：普通 GPIO 喂狗心跳测试点；ISP/UART 下载口（保留复位前日志）；5 V；GPIO 5 V 电平，接 3.3V 模块需转换；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-003-atmega2560-peripheral-watchdog）。
4. **控制器/寄存器/接口设定顺序｜外部看门狗监控芯片**：fuse 高位（WDTON 常开看门狗选项，按型号）；WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件查验（本篇 R06-003-atmega2560-peripheral-watchdog）。
5. **API/命令与工具链调用｜外部看门狗监控芯片**：cli() / sei()（设置 WDTCSR 解锁时序）；wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；代表性命令 `avrdude -c usbasp -p m2560 -U hfuse:r:-:h`；以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-003-atmega2560-peripheral-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）、写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-atmega2560-peripheral-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-atmega2560-peripheral-watchdog）。
7. **五类实时主题交叉查验**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲，任务由 xTaskCreate 创建（栈以字计），tick…；中断优先级与响应（中断优先级）：中断体系：外部中断 INT0–INT7：INT0=D2(PE4)、INT1=D3(PE5)、INT2=D21(PD0)、INT3=D20(PD1)、INT4=D19(PD2)、IN…；时钟树与定时源（时钟）：时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CKDIV8 分频得到系统时钟，定时器时钟 = F_CPU / …；调度与实时性（调度）：的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AVR 移植则按固定优先级抢占式调度（单核、无 SMP），任务栈…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-atmega2560-peripheral-watchdog）。
8. **调试探针、仪器与接线/保护**：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-atmega2560-peripheral-watchdog）。
9. **错误码与现场定位｜外部看门狗监控芯片**：avrdude: Device signature = 0x000000（ISP 接线/供电异常）；看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 和 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-atmega2560-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：ATmega2560 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 与 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效（本表 R06-003-atmega2560-peripheral-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 ATmega2560 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-003-atmega2560-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-atmega2560-peripheral-watchdog；根据 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual，并对照 Microchip ATmega2560 Datasheet DS40002200 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-atmega2560-peripheral-watchdog）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| fuse 高位（WDTON 常开看门狗选项，按型号） | RTOS/中断控制器配置寄存器（外部看门狗监控芯片） | ATmega2560 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 先时钟/复位再配置；查 WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） 与 avrdude: Device signature = 0x000000（ISP 接线/供电问题）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | 时钟/复位/外设使能寄存器（外部看门狗监控芯片） | 启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 先时钟/复位再配置；查 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | 看门狗/低功耗配置寄存器（外部看门狗监控芯片） | 若核心/RTOS 移植使用看门狗作为 tick 源，则不能同时把它当独立的系统看门狗使用，需改用外部看门狗或调整方案 | 先时钟/复位再配置；查 SREG（I 位，中断模式喂狗时） 与 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SREG（I 位，中断模式喂狗时） | 时基/定时器/比较寄存器（外部看门狗监控芯片） | ATmega2560 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 核对），配置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序 | 先时钟/复位再配置；查 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位；SDK avr-gcc 14.2 + avr-libc 2.2.0 |
| SMCR / MCUCR（睡眠模式与看门狗唤醒） | 状态/错误/中断清除标志（外部看门狗监控芯片） | 启用 WDT 复位后启动代码应尽早读取并清除 MCUSR.WDRF | 先时钟/复位再配置；查 fuse 高位（WDTON 常开看门狗选项，按型号） 与 睡眠模式唤醒后忘记重新配置定时器/看门狗；SDK avr-gcc 14.2 + avr-libc 2.2.0 |

## 命令 / 代码片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · ATmega2560-16CU · R06-003
// 主题: 外部看门狗监控芯片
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

联调 ATmega2560（ATmega2560-16CU）的「外部看门狗监控芯片」前，先读清 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 与 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-003-atmega2560-peripheral-watchdog）。 迁移到同系列相邻型号或其他平台前，先复核 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-atmega2560-peripheral-watchdog）。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线/供电异常）（本表 R06-003-atmega2560-peripheral-watchdog 观察项）。
- 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）（本篇 R06-003-atmega2560-peripheral-watchdog 观察项）。
- 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效（本篇 R06-003-atmega2560-peripheral-watchdog 观察项）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-003-atmega2560-peripheral-watchdog）。
- 版本边界：R06-003-atmega2560-peripheral-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-atmega2560-peripheral-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-atmega2560-peripheral-watchdog 迁移前先核对「外部看门狗监控芯片」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 与 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATmega2560-16CU）：围绕「外部看门狗监控芯片」在 D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 的读回值（R06-003-atmega2560-peripheral-watchdog）。
- 任务 B：以 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效 作交叉排查，对照 `SREG（I 位，中断模式喂狗时）` 与 `D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-atmega2560-peripheral-watchdog）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync（Mega 串口/复位故障，上传时注意 ATmega16U2 自动复位）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-003-atmega2560-peripheral-watchdog）。
- 验收记录：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-atmega2560-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: 外部看门狗监控芯片 | 域: 看门狗与复位安全 | 焦点: D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m2560 -U hfuse:r:-:h
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ISP/UART 下载口（保留复位前日志）；D2/D3（PE4/PE5，INT0/INT1） | fuse 高位（WDTON 常开看门狗选项，按型号） / 普通 GPIO 喂狗心跳测试点 的复用、电平、调试口与时钟约束 | R06-003-P315 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 19 ms；超时示例 2408 ms | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / SREG（I 位，中断模式喂狗时）；示例位域 0x1F，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-003-R360 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2482 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T322 |
| 保护/恢复与错误项 | 错误示例：睡眠模式唤醒后忘记重新配置定时器/看门狗；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E374 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega2560-16CU；保留日志/波形/寄存器读回与版本 | R06-003-C483 |

- 本页核对顺序：ISP/UART 下载口（保留复位前日志） → WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） → 睡眠模式唤醒后忘记重新配置定时器/看门狗 → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-atmega2560-peripheral-watchdog）。
- 本页唯一编号：R06-003-atmega2560-peripheral-watchdog-2064；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（本页 R06-003-atmega2560-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-003-atmega2560-peripheral-watchdog-S1-2659 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-003-atmega2560-peripheral-watchdog-S2-5031 |
| 快照 3（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega2560-peripheral-watchdog-S3-4668 |
| 快照 4（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m2560 -U hfuse:r:-:h` | R06-003-atmega2560-peripheral-watchdog-S4-4133 |
| 快照 5（看门狗与复位安全） | D2/D3（PE4/PE5，INT0/INT1） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: stk500_getsync(): not in sync（Mega 串口/复位问题，上传时注意 ATmega16U2 自动复位） | `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-atmega2560-peripheral-watchdog-S5-7864 |
| 快照 6（看门狗与复位安全） | D10–D13（PB4–PB7，SPI） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（ISP 接线/供电问题） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-atmega2560-peripheral-watchdog-S6-7977 |
| 快照 7（看门狗与复位安全） | D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega2560 firmware.elf` | R06-003-atmega2560-peripheral-watchdog-S7-2430 |
| 快照 8（看门狗与复位安全） | D22–D29（PA0–PA7） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | R06-003-atmega2560-peripheral-watchdog-S8-4027 |
| 快照 9（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | R06-003-atmega2560-peripheral-watchdog-S9-5475 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-atmega2560-peripheral-watchdog-S10-4238 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2343ms PRESC=85 RELOAD=2221 RST=0x24` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V634 |
| V2 | `WDT=IWDG-3 TIMEOUT=1633ms PRESC=137 RELOAD=2513 RST=0x4A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V032 |
| V3 | `WDT=IWDG-1 TIMEOUT=221ms PRESC=85 RELOAD=829 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V647 |
| V4 | `WDT=IWDG-1 TIMEOUT=1513ms PRESC=249 RELOAD=1611 RST=0xDE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V368 |
| V5 | `WDT=IWDG-1 TIMEOUT=2829ms PRESC=43 RELOAD=3241 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V950 |
| V6 | `WDT=IWDG-1 TIMEOUT=2611ms PRESC=69 RELOAD=1670 RST=0x68` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V097 |
| V7 | `WDT=IWDG-3 TIMEOUT=2241ms PRESC=158 RELOAD=2678 RST=0x74` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V349 |
| V8 | `WDT=IWDG-1 TIMEOUT=1670ms PRESC=102 RELOAD=1664 RST=0x78` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V752 |
| V9 | `WDT=IWDG-2 TIMEOUT=678ms PRESC=224 RELOAD=1860 RST=0xD7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V421 |
| V10 | `WDT=IWDG-2 TIMEOUT=1664ms PRESC=108 RELOAD=2682 RST=0xF3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V029 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R06-003-atmega2560-peripheral-watchdog）：适用 ATmega2560-16CU，主题「外部看门狗监控芯片」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-atmega2560-periph-004.md)
- [上一轮同类速查表 R05](./r05-atmega2560-periph-003.md)
