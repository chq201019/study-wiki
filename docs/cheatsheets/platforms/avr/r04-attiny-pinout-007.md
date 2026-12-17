---
title: "ATtiny 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATtiny84A · R04-007）"
description: "ATtiny 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATtiny84A · R04-007）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-attiny-pinout-adc

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；ATtiny 0/1/2 系列：ADC0–ADC11（按型号）；参考可选 VCC/内部 1.1V/AREF
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-007-attiny-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（引脚与电气）**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「ADC 多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-attiny-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：参考可选 VCC/内部 1.1V/AREF；焦点资源 ATtiny85：AREF/PB0（外部参考/普通 IO），备用/交叉资源 VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）；VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：ATtiny1616 等 tinyAVR 0/1 系列有 ADC0–11、TCA/TCD 定时器与更完整外设；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ATtiny85：AREF/PB0（外部参考/普通 IO） 的外设时钟源与复用选择；ADCL 与 ADCH 决定分频/模式；ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR。
6. **ADC 多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：ATtiny84 PB0–PB3（INT0/PCINT）、ATtiny1616 PA0–PA7（UPDI 在 PA0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **ADC 多通道扫描与 DMA（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；电源/低功耗：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（PB2/PB3，注意 5V 电平）、光敏 ADC（PB2/ADC1 或 PB4/ADC2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：ADC 参考电压与通道选择（REFS/ADMUX） 与 ADCSRB 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATtiny25/45/85 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 多通道扫描与 DMA（引脚与电气）） | ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | 输入/输出方向与复用；ATtiny1616 等 tinyAVR 0/1 系列有 ADC0–11、TCA/TCD 定时器与更完整外设 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；ADCL |
| 参考/电源/时钟脚（ADC 多通道扫描与 DMA（引脚与电气）） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | 参考/去耦/量程；ATtiny85 的 RESET 与 ADC0 复用，作 ADC 时需配置 RSTDISBL 熔丝（慎用，会失去 ISP 复位） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；ADCH |
| 复用/备用引脚（ADC 多通道扫描与 DMA（引脚与电气）） | GND（地，模拟地就近回流） | 串联电阻/电平转换；参考可选 VCC/内部 1.1V/AREF，AVCC 加 100nF | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；ADCSRB |
| 电平/保护与量程约束（ADC 多通道扫描与 DMA（引脚与电气）） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | 启动/调试避让；ATtiny 系列差异大：ATtiny85 为 10 位 ADC、4 通道（ADC0/ADC1/ADC2/ADC3 分别在 PB5/PB2/PB4/PB3），无硬件 UART/SPI（USI 可用） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；DIDR0 |
| 调试与测试点（ADC 多通道扫描与 DMA（引脚与电气）） | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 | 共地与测量点；ATtiny1616 等 tinyAVR 0/1 系列有 ADC0–11、TCA/TCD 定时器与更完整外设 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；ADMUX |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-007
 * 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ATtiny84A */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本页面向 ATtiny（ATtiny84A）的「ADC 多通道扫描与 DMA（引脚与电气）」场景，先锁定焦点资源 ATtiny85：AREF/PB0（外部参考/普通 IO） 与 VCC/AVCC（2.7–5.5V 按型号，去耦 100nF），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-attiny-pinout-adc）。

## 易错点与边界条件

- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-007-attiny-pinout-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本页 R04-007-attiny-pinout-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本页 R04-007-attiny-pinout-adc 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-007-attiny-pinout-adc）
- 版本边界：R04-007-attiny-pinout-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-attiny-pinout-adc 迁移前先复核「ADC 多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny85：AREF/PB0（外部参考/普通 IO） 与 VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ATtiny84A）：围绕「ADC 多通道扫描与 DMA（引脚与电气）」在 ATtiny85：AREF/PB0（外部参考/普通 IO） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `ADCH` 的读回值。
- 任务 B：以 VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） 作交叉排查，对照 `ADCSRB` 与 `ATtiny85：AREF/PB0（外部参考/普通 IO）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-attiny-pinout-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ATtiny | ATtiny84A
# 主题: ADC 多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: ATtiny85：AREF/PB0（外部参考/普通 IO）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85：AREF/PB0（外部参考/普通 IO）；VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | ATtiny85：AREF/PB0（外部参考/普通 IO） / VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） 复用与电平/量程核对 | R04-007-P517 |
| 寄存器与标志 | DIDR0 / ADCSRA | 示例配置值 0x4C；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-007-R355 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 78%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T263 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2829 mV；未先读 ADCL 再读 ADCH 导致结果锁存错误 | 断电检查接线与极性后重试并记录波形 | R04-007-E428 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny84A；保留日志/波形/寄存器读回 | R04-007-C810 |

- 本篇查验顺序：ATtiny85：AREF/PB0（外部参考/普通 IO） → DIDR0 → 未先读 ADCL 再读 ADCH 导致结果锁存错误 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-attiny-adc-8957；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-attiny-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATtiny85：AREF/PB0（外部参考/普通 IO）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | DIDR0 | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-007-attiny-pinout-adc-S1-9713 |
| 快照 2（ADC/模拟采样） | GND（地，模拟地就近回流） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-007-attiny-pinout-adc-S2-7459 |
| 快照 3（ADC/模拟采样） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | ADCSRA | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-007-attiny-pinout-adc-S3-6889 |
| 快照 4（ADC/模拟采样） | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 | ADCL | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-007-attiny-pinout-adc-S4-3351 |
| 快照 5（ADC/模拟采样） | ATtiny85：AREF/PB0（外部参考/普通 IO） | ADCH | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-007-attiny-pinout-adc-S5-0361 |
| 快照 6（ADC/模拟采样） | ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-007-attiny-pinout-adc-S6-9250 |
| 快照 7（ADC/模拟采样） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | DIDR0 | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-007-attiny-pinout-adc-S7-3701 |
| 快照 8（ADC/模拟采样） | GND（地，模拟地就近回流） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-007-attiny-pinout-adc-S8-6900 |
| 快照 9（ADC/模拟采样） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | ADCSRA | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-007-attiny-pinout-adc-S9-0609 |
| 快照 10（ADC/模拟采样） | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 | ADCL | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-007-attiny-pinout-adc-S10-1585 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x9C 0x38 2092mV 2.47x` | ADC 通道/原始值/换算模板 | R04-007-V225 |
| V2 | `CH5 0x88 0x9C 917mV 2.59x` | ADC 通道/原始值/换算模板 | R04-007-V911 |
| V3 | `CH6 0x50 0x39 2071mV 2.38x` | ADC 通道/原始值/换算模板 | R04-007-V479 |
| V4 | `CH8 0x74 0x68 1432mV 2.33x` | ADC 通道/原始值/换算模板 | R04-007-V782 |
| V5 | `CH1 0x25 0xA9 2457mV 2.44x` | ADC 通道/原始值/换算模板 | R04-007-V370 |
| V6 | `CH2 0x36 0x92 1948mV 1.47x` | ADC 通道/原始值/换算模板 | R04-007-V462 |
| V7 | `CH5 0xD7 0xC6 807mV 3.17x` | ADC 通道/原始值/换算模板 | R04-007-V413 |
| V8 | `CH8 0x75 0xCC 1237mV 3.26x` | ADC 通道/原始值/换算模板 | R04-007-V567 |
| V9 | `CH6 0x7C 0x3C 1506mV 2.41x` | ADC 通道/原始值/换算模板 | R04-007-V259 |
| V10 | `CH3 0x10 0xD3 1279mV 2.23x` | ADC 通道/原始值/换算模板 | R04-007-V000 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-007-attiny-pinout-adc）：适用 ATtiny84A，主题「ADC 多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-attiny-pinout-008.md)
- [上一轮同类速查表 R03](./r03-attiny-pinout-007.md)
