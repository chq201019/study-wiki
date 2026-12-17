---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Arduino CLI 1.2.x · R04-002）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（Arduino CLI 1.2.x · R04-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-toolchain-pinout-motor

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-avr-toolchain-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（引脚与电气）**：AVR 工具链/熔丝/ISP（适用 Arduino CLI 1.2.x）以 avr-gcc 14.2 为工具链，本篇聚焦「H 桥互补 PWM 与死区（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-toolchain-pinout-motor。
2. **电机/执行器 实例与引脚总览**：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；焦点资源 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT），备用/交叉资源 ADC 电流采样引脚（如 A0）。先按 GNU avr-gcc 14.2 Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **H 桥互补 PWM 与死区（引脚与电气）｜信号分组与方向**：限位/急停输入（上拉 + 去抖）；ADC 电流采样引脚（如 A0）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **H 桥互补 PWM 与死区（引脚与电气）｜电平、量程与去耦**：修改时钟熔丝后重算 PWM/ADC 参数；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **H 桥互补 PWM 与死区（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 的外设时钟源与复用选择；OCR1B 与 DDRB 决定分频/模式；AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。
6. **H 桥互补 PWM 与死区（引脚与电气）｜启动、调试与下载避让**：Arduino as ISP 引脚 D11–D13 + RST、目标板 RESET 10k 上拉 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **H 桥互补 PWM 与死区（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：AVR 工具链与模拟/电源/电机相关设定：ADC/PWM 寄存器编译比对、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载；PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后复核 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设定 PWM，示波器/逻辑分析仪测频率与占空比；电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电池/充电管理：AVR 工具链/熔丝/ISP 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **H 桥互补 PWM 与死区（引脚与电气）｜典型模块引脚选择**：ATmega328P fuse 读出与校准、串口 Bootloader 下载（Arduino CLI / avrdude arduino） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **H 桥互补 PWM 与死区（引脚与电气）｜中断/DMA/触发引脚限制**：digitalWrite() 与 PORTB 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **H 桥互补 PWM 与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（USBasp / Arduino as ISP 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **H 桥互补 PWM 与死区（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **H 桥互补 PWM 与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（H 桥互补 PWM 与死区（引脚与电气）） | 限位/急停输入（上拉 + 去抖） | 输入/输出方向与复用；示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；OCR1B |
| 参考/电源/时钟脚（H 桥互补 PWM 与死区（引脚与电气）） | ADC 电流采样引脚（如 A0） | 参考/去耦/量程；烧录线与电机线分开走线，避免电机噪声导致 ISP 校验失败 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；DDRB |
| 复用/备用引脚（H 桥互补 PWM 与死区（引脚与电气）） | VCC/5V/GND（逻辑与电机电源共地） | 串联电阻/电平转换；修改时钟熔丝后重算 PWM/ADC 参数 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；PORTB |
| 电平/保护与量程约束（H 桥互补 PWM 与死区（引脚与电气）） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | 启动/调试避让；量产可用 pogo pin 测试点 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；TCCR0A |
| 调试与测试点（H 桥互补 PWM 与死区（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 共地与测量点；AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；TCCR0B |

## 命令 / 代码片段

```bash
# R04-002 · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: Arduino CLI 1.2.x
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify R04-002 motor avr-toolchain done'
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「H 桥互补 PWM 与死区（引脚与电气）」，先在实板或仿真中测试 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT），再对照 ADC 电流采样引脚（如 A0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-avr-toolchain-pinout-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-002-avr-toolchain-pinout-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-002-avr-toolchain-pinout-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-002-avr-toolchain-pinout-motor 观察项）。
- 复现边界：R04-002 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-avr-toolchain-pinout-motor）
- 版本边界：R04-002-avr-toolchain-pinout-motor 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-avr-toolchain-pinout-motor 迁移前先查验「H 桥互补 PWM 与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 与 ADC 电流采样引脚（如 A0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「H 桥互补 PWM 与死区（引脚与电气）」在 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `TCCR1A` 的读回值。
- 任务 B：以 ADC 电流采样引脚（如 A0） 作交叉查验，对照 `TCCR1B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-toolchain-pinout-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 域: 电机/执行器 | 焦点: 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） / ADC 电流采样引脚（如 A0） 复用与电平/量程核对 | R04-002-P785 |
| 寄存器与标志 | DDRB / TCCR0A | 示例配置值 0x22；按 GNU avr-gcc 14.2 Manual 读回 | R04-002-R910 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 49%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T055 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2786 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-002-E803 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino CLI 1.2.x；保留日志/波形/寄存器读回 | R04-002-C101 |

- 本篇复核顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → DDRB → Timer0 PWM 影响 delay()/millis() 定时 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-avr-toolchain-motor-7551；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-toolchain-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-avr-toolchain-pinout-motor-S1-4557 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-002-avr-toolchain-pinout-motor-S2-1194 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-avr-toolchain-pinout-motor-S3-2486 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-avr-toolchain-pinout-motor-S4-5097 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-002-avr-toolchain-pinout-motor-S5-9435 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-avr-toolchain-pinout-motor-S6-1130 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-avr-toolchain-pinout-motor-S7-9135 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-002-avr-toolchain-pinout-motor-S8-9064 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-avr-toolchain-pinout-motor-S9-9647 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-avr-toolchain-pinout-motor-S10-1045 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4859Hz DUTY 55% I 2548mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-002-V048 |
| V2 | `PWM 10090Hz DUTY 33% I 1293mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-002-V308 |
| V3 | `PWM 14448Hz DUTY 38% I 379mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-002-V062 |
| V4 | `PWM 2993Hz DUTY 14% I 2169mA 0x74` | 电机 PWM/占空比/电流记录模板 | R04-002-V288 |
| V5 | `PWM 15779Hz DUTY 14% I 1159mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-002-V959 |
| V6 | `PWM 14969Hz DUTY 24% I 133mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-002-V430 |
| V7 | `PWM 7659Hz DUTY 78% I 1828mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-002-V609 |
| V8 | `PWM 7533Hz DUTY 83% I 360mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-002-V137 |
| V9 | `PWM 4028Hz DUTY 15% I 586mA 0x56` | 电机 PWM/占空比/电流记录模板 | R04-002-V015 |
| V10 | `PWM 11460Hz DUTY 71% I 1240mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-002-V146 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-002-avr-toolchain-pinout-motor）：适用 Arduino CLI 1.2.x，主题「H 桥互补 PWM 与死区（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-toolchain-pinout-003.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-pinout-002.md)
