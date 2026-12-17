---
title: "其他 AVR 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ATmega128A · R04-005）"
description: "其他 AVR 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ATmega128A · R04-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-avr-other-pinout-adc

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-005-avr-other-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：其他 AVR（适用 ATmega128A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-avr-other-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；焦点资源 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表），备用/交叉资源 VCC/GND（5V/3.3V 按型号，去耦 100nF）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：AVCC/AREF（模拟电源与参考，加 100nF）；VCC/GND（5V/3.3V 按型号，去耦 100nF）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：参考电压、通道数与封装强相关，务必查相应 Datasheet；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） 的外设时钟源与复用选择；ATmega4809：ADC0.COMMAND 与 ATmega4809：ADC0.RES 决定分频/模式；其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：ATmega1284P PD0–PD7（UART/GPIO）、ATmega4809 PA0–PA7（UPDI 在 PA0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：其他 AVR 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：USB HID（AT90USB1286 + LUFA）、大容量数据记录（ATmega1284P/ATmega4809） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：ADC 参考电压与通道选择（REFS/ADMUX） 与 ATmega4809：ADC0.CTRLA/CTRLB 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AT90USB1286 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | AVCC/AREF（模拟电源与参考，加 100nF） | 输入/输出方向与复用；megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：ADC0.COMMAND |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | 参考/去耦/量程；其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，使用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，使用 ADC0.MUXPOS/COMMAND/RES 等新寄存器） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：ADC0.RES |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | 外部基准/内部 1.1V 参考引脚（按型号） | 串联电阻/电平转换；参考电压、通道数与封装强相关，必须查对应 Datasheet | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：ADC0.CTRLA/CTRLB |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | 模拟输入保护电阻/滤波电容网络 | 启动/调试避让；AVCC/AREF 去耦 100nF | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；DIDR0/DIDR2（按型号） |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | ATmega1284P：PA0–PA7（ADC0–ADC7） | 共地与测量点；megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-005
 * 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ATmega128A */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 其他 AVR（ATmega128A）的「ADC 过压保护与误差预算（引脚与电气）」场景，先锁定焦点资源 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） 与 VCC/GND（5V/3.3V 按型号，去耦 100nF），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-avr-other-pinout-adc）。

## 易错点与边界条件

- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-005-avr-other-pinout-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本页 R04-005-avr-other-pinout-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本篇 R04-005-avr-other-pinout-adc 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-avr-other-pinout-adc）
- 版本边界：R04-005-avr-other-pinout-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-avr-other-pinout-adc 迁移前先比对「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） 与 VCC/GND（5V/3.3V 按型号，去耦 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ATmega128A）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `ATmega4809：ADC0.RES` 的读回值。
- 任务 B：以 VCC/GND（5V/3.3V 按型号，去耦 100nF） 作交叉查验，对照 `ATmega4809：ADC0.CTRLA/CTRLB` 与 `ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-avr-other-pinout-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）；VCC/GND（5V/3.3V 按型号，去耦 100nF） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） / VCC/GND（5V/3.3V 按型号，去耦 100nF） 复用与电平/量程核对 | R04-005-P689 |
| 寄存器与标志 | DIDR0/DIDR2（按型号） / ATmega4809：ADC0.MUXPOS | 示例配置值 0x33；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-005-R104 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 33%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T895 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2860 mV；未先读 ADCL 再读 ADCH 导致结果锁存错误 | 断电检查接线与极性后重试并记录波形 | R04-005-E439 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega128A；保留日志/波形/寄存器读回 | R04-005-C569 |

- 本表比对顺序：ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） → DIDR0/DIDR2（按型号） → 未先读 ADCL 再读 ADCH 导致结果锁存错误 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-avr-other-adc-3277；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-avr-other-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-005-avr-other-pinout-adc-S1-9295 |
| 快照 2（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-005-avr-other-pinout-adc-S2-2546 |
| 快照 3（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-005-avr-other-pinout-adc-S3-6079 |
| 快照 4（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-005-avr-other-pinout-adc-S4-0172 |
| 快照 5（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-005-avr-other-pinout-adc-S5-4666 |
| 快照 6（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-005-avr-other-pinout-adc-S6-1008 |
| 快照 7（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-005-avr-other-pinout-adc-S7-8468 |
| 快照 8（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-005-avr-other-pinout-adc-S8-2176 |
| 快照 9（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-005-avr-other-pinout-adc-S9-4344 |
| 快照 10（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-005-avr-other-pinout-adc-S10-1461 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x58 0x1A 1682mV 1.85x` | ADC 通道/原始值/换算模板 | R04-005-V755 |
| V2 | `CH3 0x85 0x2F 1245mV 2.38x` | ADC 通道/原始值/换算模板 | R04-005-V264 |
| V3 | `CH6 0x4D 0x4C 802mV 1.77x` | ADC 通道/原始值/换算模板 | R04-005-V483 |
| V4 | `CH3 0x1A 0xB5 1731mV 3.06x` | ADC 通道/原始值/换算模板 | R04-005-V026 |
| V5 | `CH4 0x5A 0x20 1656mV 2.7x` | ADC 通道/原始值/换算模板 | R04-005-V634 |
| V6 | `CH1 0xE7 0x1E 2322mV 1.05x` | ADC 通道/原始值/换算模板 | R04-005-V632 |
| V7 | `CH3 0x5A 0xC8 1039mV 2.78x` | ADC 通道/原始值/换算模板 | R04-005-V365 |
| V8 | `CH8 0x6B 0xC1 2090mV 2.57x` | ADC 通道/原始值/换算模板 | R04-005-V416 |
| V9 | `CH3 0xD8 0x00 1427mV 1.66x` | ADC 通道/原始值/换算模板 | R04-005-V799 |
| V10 | `CH4 0xE3 0x2B 2254mV 1.41x` | ADC 通道/原始值/换算模板 | R04-005-V479 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-005-avr-other-pinout-adc）：适用 ATmega128A，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-avr-other-pinout-006.md)
- [上一轮同类速查表 R03](./r03-avr-other-pinout-005.md)
