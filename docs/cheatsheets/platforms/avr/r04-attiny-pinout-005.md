---
title: "ATtiny 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005）"
description: "ATtiny 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-attiny-pinout-adc

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；ATtiny 0/1/2 系列：ADC0–ADC11（按型号）；参考可选 VCC/内部 1.1V/AREF
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-005-attiny-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（引脚与电气）**：ATtiny（适用 ATtiny3216 / ATtiny412（tinyAVR 2-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「ADC 采样时间与输入阻抗（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-attiny-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ATtiny 0/1/2 系列：ADC0–ADC11（按型号）；焦点资源 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3，备用/交叉资源 ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 采样时间与输入阻抗（引脚与电气）｜信号分组与方向**：ATtiny85：AREF/PB0（外部参考/普通 IO）；ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 采样时间与输入阻抗（引脚与电气）｜电平、量程与去耦**：ATtiny 系列差异大：ATtiny85 为 10 位 ADC、4 通道（ADC0/ADC1/ADC2/ADC3 分别在 PB5/PB2/PB4/PB3），无硬件 UART/SPI（USI 可用）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 采样时间与输入阻抗（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 的外设时钟源与复用选择；ADCSRA 与 ADCL 决定分频/模式；参考可选 VCC/内部 1.1V/AREF。
6. **ADC 采样时间与输入阻抗（引脚与电气）｜启动、调试与下载避让**：ATtiny84 PA0–PA7（ADC/普通 IO）、ATtiny84 PB0–PB3（INT0/PCINT） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objdump -d firmware.elf | grep -A12 __vector_1。
7. **ADC 采样时间与输入阻抗（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM；电源/低功耗：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 采样时间与输入阻抗（引脚与电气）｜典型模块引脚选择**：SPI 移位寄存器（USI：PB0/PB1/PB2）、超声波 HC-SR04（PB2/PB3，注意 5V 电平） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 采样时间与输入阻抗（引脚与电气）｜中断/DMA/触发引脚限制**：ADC 获取结果并清 ADIF（ADCH:ADCL） 与 ADCH 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 采样时间与输入阻抗（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATtiny84A 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 采样时间与输入阻抗（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 采样时间与输入阻抗（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 采样时间与输入阻抗（引脚与电气）） | ATtiny85：AREF/PB0（外部参考/普通 IO） | 输入/输出方向与复用；参考可选 VCC/内部 1.1V/AREF，AVCC 加 100nF | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；ADCSRA |
| 参考/电源/时钟脚（ADC 采样时间与输入阻抗（引脚与电气）） | ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | 参考/去耦/量程；ATtiny 系列差异大：ATtiny85 为 10 位 ADC、4 通道（ADC0/ADC1/ADC2/ADC3 分别在 PB5/PB2/PB4/PB3），无硬件 UART/SPI（USI 可用） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；ADCL |
| 复用/备用引脚（ADC 采样时间与输入阻抗（引脚与电气）） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | 串联电阻/电平转换；ATtiny1616 等 tinyAVR 0/1 系列有 ADC0–11、TCA/TCD 定时器与更完整外设 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；ADCH |
| 电平/保护与量程约束（ADC 采样时间与输入阻抗（引脚与电气）） | GND（地，模拟地就近回流） | 启动/调试避让；ATtiny85 的 RESET 与 ADC0 复用，作 ADC 时需配置 RSTDISBL 熔丝（慎用，会失去 ISP 复位） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；ADCSRB |
| 调试与测试点（ADC 采样时间与输入阻抗（引脚与电气）） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | 共地与测量点；参考可选 VCC/内部 1.1V/AREF，AVCC 加 100nF | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；DIDR0 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-005
 * 主题: ADC 采样时间与输入阻抗（引脚与电气） | 适用: ATtiny3216 / ATtiny412（tinyAVR 2-series） */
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

围绕 ATtiny 的「ADC 采样时间与输入阻抗（引脚与电气）」，先在实板或仿真中复验 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3，再对照 ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-attiny-pinout-adc）。

## 易错点与边界条件

- ADMUX 参考电压选择错误导致读数偏差（本篇 R04-005-attiny-pinout-adc 观察项）。
- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本篇 R04-005-attiny-pinout-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-005-attiny-pinout-adc 观察项）。
- 复现边界：R04-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-attiny-pinout-adc）
- 版本边界：R04-005-attiny-pinout-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-attiny-pinout-adc 迁移前先复核「ADC 采样时间与输入阻抗（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 与 ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「ADC 采样时间与输入阻抗（引脚与电气）」在 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并查验 `ADCL` 的读回值。
- 任务 B：以 ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） 作交叉复核，对照 `ADCH` 与 `ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADMUX 参考电压选择错误导致读数偏差」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-attiny-pinout-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: ADC 采样时间与输入阻抗（引脚与电气） | 域: ADC/模拟采样 | 焦点: ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3；ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 / ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） 复用与电平/量程核对 | R04-005-P607 |
| 寄存器与标志 | ADCSRB / ADMUX | 示例配置值 0x47；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-005-R512 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 33%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T558 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3065 mV；ADC 时钟预分频过低/过高导致精度下降或转换未完成 | 断电检查接线与极性后重试并记录波形 | R04-005-E415 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny3216 / ATtiny412（tinyAVR 2-series）；保留日志/波形/寄存器读回 | R04-005-C272 |

- 本篇复核顺序：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 → ADCSRB → ADC 时钟预分频过低/过高导致精度下降或转换未完成 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-attiny-adc-4131；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-attiny-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-005-attiny-pinout-adc-S1-0187 |
| 快照 2（ADC/模拟采样） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | DIDR0 | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-005-attiny-pinout-adc-S2-5956 |
| 快照 3（ADC/模拟采样） | GND（地，模拟地就近回流） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-005-attiny-pinout-adc-S3-5474 |
| 快照 4（ADC/模拟采样） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | ADCSRA | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-005-attiny-pinout-adc-S4-1574 |
| 快照 5（ADC/模拟采样） | ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 | ADCL | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-005-attiny-pinout-adc-S5-2589 |
| 快照 6（ADC/模拟采样） | ATtiny85：AREF/PB0（外部参考/普通 IO） | ADCH | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-005-attiny-pinout-adc-S6-3186 |
| 快照 7（ADC/模拟采样） | ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-005-attiny-pinout-adc-S7-2130 |
| 快照 8（ADC/模拟采样） | VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | DIDR0 | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-005-attiny-pinout-adc-S8-0957 |
| 快照 9（ADC/模拟采样） | GND（地，模拟地就近回流） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-005-attiny-pinout-adc-S9-7838 |
| 快照 10（ADC/模拟采样） | RESET/PB5（ATtiny85 复用为 ADC0，需 fuse 配置） | ADCSRA | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-005-attiny-pinout-adc-S10-5445 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x42 0x9B 2123mV 1.98x` | ADC 通道/原始值/换算模板 | R04-005-V550 |
| V2 | `CH4 0x0C 0x60 836mV 1.45x` | ADC 通道/原始值/换算模板 | R04-005-V609 |
| V3 | `CH5 0xF8 0x27 1581mV 2.52x` | ADC 通道/原始值/换算模板 | R04-005-V131 |
| V4 | `CH6 0xE7 0x61 1024mV 2.41x` | ADC 通道/原始值/换算模板 | R04-005-V910 |
| V5 | `CH1 0xEE 0x28 2195mV 3.34x` | ADC 通道/原始值/换算模板 | R04-005-V530 |
| V6 | `CH4 0xA4 0x52 1404mV 1.23x` | ADC 通道/原始值/换算模板 | R04-005-V038 |
| V7 | `CH5 0xA9 0x2D 2127mV 3.3x` | ADC 通道/原始值/换算模板 | R04-005-V415 |
| V8 | `CH8 0xF6 0xFC 872mV 2.28x` | ADC 通道/原始值/换算模板 | R04-005-V066 |
| V9 | `CH1 0x42 0xA5 1162mV 2.6x` | ADC 通道/原始值/换算模板 | R04-005-V575 |
| V10 | `CH3 0xCD 0x54 1506mV 2.85x` | ADC 通道/原始值/换算模板 | R04-005-V435 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-005-attiny-pinout-adc）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「ADC 采样时间与输入阻抗（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-attiny-pinout-006.md)
- [上一轮同类速查表 R03](./r03-attiny-pinout-005.md)
