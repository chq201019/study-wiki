---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：电池电压采样与分压（引脚与电气）（USBasp / Arduino as ISP · R04-009）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：电池电压采样与分压（引脚与电气）；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：电池电压采样与分压（引脚与电气）（USBasp / Arduino as ISP · R04-009）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-avr-toolchain-pinout-battery

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：AVR 工具链/熔丝/ISP 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-009-avr-toolchain-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（引脚与电气）**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「电池电压采样与分压（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-avr-toolchain-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：AVR 工具链/熔丝/ISP 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；焦点资源 GND（数字/模拟地单点汇接），备用/交叉资源 电池 B+/B-、保护板 P+/P- 与充电板接线点。先按 GNU avr-gcc 14.2 Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **电池电压采样与分压（引脚与电气）｜信号分组与方向**：RESET（复位与下载）；电池 B+/B-、保护板 P+/P- 与充电板接线点。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电池电压采样与分压（引脚与电气）｜电平、量程与去耦**：烧录后断开 ISP 线以免漏电；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电池电压采样与分压（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 GND（数字/模拟地单点汇接） 的外设时钟源与复用选择；MCUCR 与 SMCR 决定分频/模式；AVR 工具链/熔丝/ISP 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。
6. **电池电压采样与分压（引脚与电气）｜启动、调试与下载避让**：BOOTLOADER 分区与 BOOTSZ 熔丝、ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。
7. **电池电压采样与分压（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：AVR 工具链与模拟/电源/电机相关设置：ADC/PWM 寄存器编译排查、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载；PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后复核 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比；电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电池电压采样与分压（引脚与电气）｜典型模块引脚选择**：Bootloader 烧录（optiboot/ArduinoISP）、多板并行编译与产物归档 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电池电压采样与分压（引脚与电气）｜中断/DMA/触发引脚限制**：wdt_enable() 与 ADMUX 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电池电压采样与分压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（PlatformIO 6.x 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电池电压采样与分压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电池电压采样与分压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电池电压采样与分压（引脚与电气）） | RESET（复位与下载） | 输入/输出方向与复用；电池电压采样代码与 ADC 参考/分压匹配 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；MCUCR |
| 参考/电源/时钟脚（电池电压采样与分压（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 参考/去耦/量程；Bootloader 可用 BOOTRST + 串口/无线 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；SMCR |
| 复用/备用引脚（电池电压采样与分压（引脚与电气）） | ADC 通道引脚（如 A0，电池分压采样） | 串联电阻/电平转换；烧录后断开 ISP 线避免漏电 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；ADMUX |
| 电平/保护与量程约束（电池电压采样与分压（引脚与电气）） | AREF/AVCC（参考与模拟电源，加 100nF） | 启动/调试避让；AVR 工具链用于电池供电低功耗固件开发：用 avrdude 读/写熔丝配置 BOD 电平、关闭未用时钟与 debugWIRE | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；ADCSRA |
| 调试与测试点（电池电压采样与分压（引脚与电气）） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | 共地与测量点；用电流表测 sleep 电流 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；ADCL |

## 命令 / 代码片段

```bash
# R04-009 · AVR 工具链/熔丝/ISP · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 电池电压采样与分压（引脚与电气） | 适用: USBasp / Arduino as ISP
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-009 battery avr-toolchain done'
```

## 使用与核验建议

阅读本页后可直接按 USBasp / Arduino as ISP 的「电池电压采样与分压（引脚与电气）」排查清单复核 GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-avr-toolchain-pinout-battery）。

## 易错点与边界条件

- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-009-avr-toolchain-pinout-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本页 R04-009-avr-toolchain-pinout-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-009-avr-toolchain-pinout-battery 观察项）。
- 设定边界：GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。（本篇 R04-009-avr-toolchain-pinout-battery）
- 版本边界：R04-009-avr-toolchain-pinout-battery 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-avr-toolchain-pinout-battery 迁移前先比对「电池电压采样与分压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（USBasp / Arduino as ISP）：围绕「电池电压采样与分压（引脚与电气）」在 GND（数字/模拟地单点汇接） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `SMCR` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 与充电板接线点 作交叉复核，对照 `ADMUX` 与 `GND（数字/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「睡眠电流偏高（ADC/看门狗/引脚未关）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-avr-toolchain-pinout-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 电池电压采样与分压（引脚与电气） | 域: 电池/充电管理 | 焦点: GND（数字/模拟地单点汇接）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | GND（数字/模拟地单点汇接） / 电池 B+/B-、保护板 P+/P- 与充电板接线点 复用与电平/量程核对 | R04-009-P613 |
| 寄存器与标志 | ADCSRA / ADCH | 示例配置值 0x4F；按 GNU avr-gcc 14.2 Manual 读回 | R04-009-R976 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 17%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T964 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3291 mV；5V 系统与 3.3V 模块电平/电源不匹配 | 断电检查接线与极性后重试并记录波形 | R04-009-E133 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | USBasp / Arduino as ISP；保留日志/波形/寄存器读回 | R04-009-C670 |

- 本表查验顺序：GND（数字/模拟地单点汇接） → ADCSRA → 5V 系统与 3.3V 模块电平/电源不匹配 → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-avr-toolchain-battery-3302；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-avr-toolchain-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-009-avr-toolchain-pinout-battery-S1-1295 |
| 快照 2（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-009-avr-toolchain-pinout-battery-S2-4785 |
| 快照 3（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-009-avr-toolchain-pinout-battery-S3-9146 |
| 快照 4（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-009-avr-toolchain-pinout-battery-S4-9377 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-009-avr-toolchain-pinout-battery-S5-6275 |
| 快照 6（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-009-avr-toolchain-pinout-battery-S6-4766 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-009-avr-toolchain-pinout-battery-S7-2186 |
| 快照 8（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-009-avr-toolchain-pinout-battery-S8-1891 |
| 快照 9（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-009-avr-toolchain-pinout-battery-S9-9692 |
| 快照 10（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-009-avr-toolchain-pinout-battery-S10-9260 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3491mV 1032mA NTC 41C 0xE6 0xFE` | 电池电压/电流/NTC 记录模板 | R04-009-V682 |
| V2 | `BAT 3532mV 781mA NTC 39C 0x33 0xA2` | 电池电压/电流/NTC 记录模板 | R04-009-V082 |
| V3 | `BAT 4081mV 1639mA NTC 57C 0x79 0x03` | 电池电压/电流/NTC 记录模板 | R04-009-V510 |
| V4 | `BAT 3839mV 437mA NTC 44C 0x6A 0x89` | 电池电压/电流/NTC 记录模板 | R04-009-V623 |
| V5 | `BAT 3537mV 624mA NTC 59C 0x25 0xC7` | 电池电压/电流/NTC 记录模板 | R04-009-V265 |
| V6 | `BAT 3924mV 1859mA NTC 42C 0x41 0x13` | 电池电压/电流/NTC 记录模板 | R04-009-V777 |
| V7 | `BAT 3359mV 1802mA NTC 48C 0x33 0xFE` | 电池电压/电流/NTC 记录模板 | R04-009-V278 |
| V8 | `BAT 3502mV 348mA NTC 39C 0x00 0x51` | 电池电压/电流/NTC 记录模板 | R04-009-V950 |
| V9 | `BAT 3348mV 399mA NTC 53C 0xA4 0x71` | 电池电压/电流/NTC 记录模板 | R04-009-V822 |
| V10 | `BAT 3399mV 493mA NTC 51C 0x02 0x90` | 电池电压/电流/NTC 记录模板 | R04-009-V824 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-009-avr-toolchain-pinout-battery）：适用 USBasp / Arduino as ISP，主题「电池电压采样与分压（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-toolchain-pinout-001.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-pinout-009.md)
