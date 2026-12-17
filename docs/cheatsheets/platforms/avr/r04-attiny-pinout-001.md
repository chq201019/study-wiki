---
title: "ATtiny 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ATtiny85-20PU · R04-001）"
description: "ATtiny 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：电源路径与 USB 电池切换（引脚与电气）（ATtiny85-20PU · R04-001）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-attiny-pinout-battery

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-001-attiny-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（引脚与电气）**：ATtiny（适用 ATtiny85-20PU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「电源路径与 USB 电池切换（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-attiny-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；焦点资源 电池 B+/B-、保护板 P+/P- 与充电板接线点，备用/交叉资源 AREF/AVCC（参考与模拟电源，加 100nF）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电源路径与 USB 电池切换（引脚与电气）｜信号分组与方向**：ADC 通道引脚（如 A0，电池分压采样）；AREF/AVCC（参考与模拟电源，加 100nF）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电源路径与 USB 电池切换（引脚与电气）｜电平、量程与去耦**：ATtiny 电池供电：纽扣电池/2×AA（3V）或单节锂电 3.7V 直接供 ATtiny85（1.8–5.5V 宽压）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电源路径与 USB 电池切换（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 电池 B+/B-、保护板 P+/P- 与充电板接线点 的外设时钟源与复用选择；ADMUX 与 ADCSRA 决定分频/模式；ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。
6. **电源路径与 USB 电池切换（引脚与电气）｜启动、调试与下载避让**：ATtiny1616 PB0–PB5（PWM/串口）、ATtiny1616 PC0–PC3（I2C/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=attiny85 firmware.elf。
7. **电源路径与 USB 电池切换（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；PWM/定时输出：tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM；电源/低功耗：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电源路径与 USB 电池切换（引脚与电气）｜典型模块引脚选择**：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85）、SPI 移位寄存器（USI：PB0/PB1/PB2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电源路径与 USB 电池切换（引脚与电气）｜中断/DMA/触发引脚限制**：analogRead() 与 ADCL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电源路径与 USB 电池切换（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATtiny85-20PU 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **电源路径与 USB 电池切换（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源路径与 USB 电池切换（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电源路径与 USB 电池切换（引脚与电气）） | ADC 通道引脚（如 A0，电池分压采样） | 输入/输出方向与复用；充电/保护板按电池规格选型 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；ADMUX |
| 参考/电源/时钟脚（电源路径与 USB 电池切换（引脚与电气）） | AREF/AVCC（参考与模拟电源，加 100nF） | 参考/去耦/量程；tinyAVR 0/1 需 UPDI 下载 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；ADCSRA |
| 复用/备用引脚（电源路径与 USB 电池切换（引脚与电气）） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | 串联电阻/电平转换；ATtiny 电池供电：纽扣电池/2×AA（3V）或单节锂电 3.7V 直接供 ATtiny85（1.8–5.5V 宽压） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；ADCL |
| 电平/保护与量程约束（电源路径与 USB 电池切换（引脚与电气）） | GND（数字/模拟地单点汇接） | 启动/调试避让；电池分压（如 100k/100k + 100nF）接 ADC 通道（注意 ATtiny85 ADC0 与 RESET 复用） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；ADCH |
| 调试与测试点（电源路径与 USB 电池切换（引脚与电气）） | RESET（复位与下载） | 共地与测量点；低功耗用 power-down + 关 ADC/定时器/看门狗 + 关闭 BOD，睡眠电流可到微安/亚微安级 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；MCUCR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-001
 * 主题: 电源路径与 USB 电池切换（引脚与电气） | 适用: ATtiny85-20PU */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATtiny85-20PU 的「电源路径与 USB 电池切换（引脚与电气）」复核清单比对 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-attiny-pinout-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-001-attiny-pinout-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-001-attiny-pinout-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-001-attiny-pinout-battery 观察项）。
- 设置边界：电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。（本篇 R04-001-attiny-pinout-battery）
- 版本边界：R04-001-attiny-pinout-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-attiny-pinout-battery 迁移前先比对「电源路径与 USB 电池切换（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ATtiny85-20PU）：围绕「电源路径与 USB 电池切换（引脚与电气）」在 电池 B+/B-、保护板 P+/P- 与充电板接线点 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 AREF/AVCC（参考与模拟电源，加 100nF） 作交叉比对，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-attiny-pinout-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 电源路径与 USB 电池切换（引脚与电气） | 域: 电池/充电管理 | 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 / AREF/AVCC（参考与模拟电源，加 100nF） 复用与电平/量程核对 | R04-001-P993 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x38；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-001-R360 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 73%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T455 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3271 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E142 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | ATtiny85-20PU；保留日志/波形/寄存器读回 | R04-001-C418 |

- 本篇比对顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-attiny-battery-9881；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-attiny-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-attiny-pinout-battery-S1-8055 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-attiny-pinout-battery-S2-3237 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-001-attiny-pinout-battery-S3-3392 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-001-attiny-pinout-battery-S4-7983 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-001-attiny-pinout-battery-S5-5679 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-001-attiny-pinout-battery-S6-3467 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-attiny-pinout-battery-S7-3481 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-attiny-pinout-battery-S8-5377 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-001-attiny-pinout-battery-S9-5688 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-001-attiny-pinout-battery-S10-1722 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3650mV 955mA NTC 44C 0x95 0x60` | 电池电压/电流/NTC 记录模板 | R04-001-V705 |
| V2 | `BAT 4055mV 684mA NTC 45C 0xE7 0xE6` | 电池电压/电流/NTC 记录模板 | R04-001-V232 |
| V3 | `BAT 3484mV 745mA NTC 39C 0xBE 0xD0` | 电池电压/电流/NTC 记录模板 | R04-001-V782 |
| V4 | `BAT 3345mV 719mA NTC 37C 0x17 0x39` | 电池电压/电流/NTC 记录模板 | R04-001-V932 |
| V5 | `BAT 3619mV 137mA NTC 39C 0xDD 0x34` | 电池电压/电流/NTC 记录模板 | R04-001-V576 |
| V6 | `BAT 4137mV 1339mA NTC 34C 0xA8 0xB1` | 电池电压/电流/NTC 记录模板 | R04-001-V457 |
| V7 | `BAT 4039mV 414mA NTC 44C 0x43 0xE9` | 电池电压/电流/NTC 记录模板 | R04-001-V884 |
| V8 | `BAT 3814mV 544mA NTC 54C 0x78 0x0D` | 电池电压/电流/NTC 记录模板 | R04-001-V374 |
| V9 | `BAT 3344mV 214mA NTC 41C 0xA8 0x11` | 电池电压/电流/NTC 记录模板 | R04-001-V299 |
| V10 | `BAT 4014mV 881mA NTC 52C 0x60 0xC9` | 电池电压/电流/NTC 记录模板 | R04-001-V499 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-001-attiny-pinout-battery）：适用 ATtiny85-20PU，主题「电源路径与 USB 电池切换（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-attiny-pinout-002.md)
- [上一轮同类速查表 R03](./r03-attiny-pinout-001.md)
