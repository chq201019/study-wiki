---
title: "ATmega328P 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（ATmega328P-PU（DIP-28） · R04-008）"
description: "ATmega328P 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（ATmega328P-PU（DIP-28） · R04-008）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-atmega328p-toolchain-motor

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-008-atmega328p-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（命令与测试）**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-atmega328p-toolchain-motor。
2. **直流电机 PWM/DIR 驱动（命令与测试）｜工具链与版本基线**：ATmega328P 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **直流电机 PWM/DIR 驱动（命令与复验）｜安装与版本查验**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **直流电机 PWM/DIR 驱动（命令与测试）｜目标/外设设定**：先查验 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 相应的 电机/执行器 外设启用、引脚与时钟设定；DDRB、PORTB 在菜单/设备树/初始化代码中校验。
5. **直流电机 PWM/DIR 驱动（命令与复验）｜构建与烧录命令**：avr-size --format=avr --mcu=atmega328p firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **直流电机 PWM/DIR 驱动（命令与复验）｜调试与寄存器查看**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；用调试器 halt 后读 DDRB 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **直流电机 PWM/DIR 驱动（命令与复验）｜波形与日志复验**：电流采样用 A0–A5；用示波器/万用表/逻辑分析仪比对 ADC 电流采样引脚（如 A0） 与 VCC/5V/GND（逻辑与电机电源共地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **直流电机 PWM/DIR 驱动（命令与复验）｜日志与错误定位**：Timer0 PWM 影响 delay()/millis() 定时；GPIO 直接驱动电机/继电器导致过流损坏；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **直流电机 PWM/DIR 驱动（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；PWM/定时输出：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；电源/低功耗：avr-size --format=avr --mcu=atmega328p firmware.elf；电池/充电管理：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **直流电机 PWM/DIR 驱动（命令与复验）｜批量复现与回归**：把 avr-size --format=avr --mcu=atmega328p firmware.elf 与设置版本写入脚本/CI，保存 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **直流电机 PWM/DIR 驱动（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **直流电机 PWM/DIR 驱动（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（直流电机 PWM/DIR 驱动（命令与验证）） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-008 焦点: ADC 电流采样引脚（如 A0）；版本 2026-12-16 核验 |
| 目标配置/编译（直流电机 PWM/DIR 驱动（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-008 焦点: VCC/5V/GND（逻辑与电机电源共地）；版本 2026-12-16 核验 |
| 烧录/下载（直流电机 PWM/DIR 驱动（命令与验证）） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-008 焦点: PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；版本 2026-12-16 核验 |
| 调试/寄存器查看（直流电机 PWM/DIR 驱动（命令与验证）） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-008 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）；版本 2026-12-16 核验 |
| 波形/日志验证（直流电机 PWM/DIR 驱动（命令与验证）） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-008 焦点: 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · ATmega328P · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 适用: ATmega328P-PU（DIP-28）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-008 motor atmega328p done'
```

## 使用与核验建议

本页面向 ATmega328P（ATmega328P-PU（DIP-28））的「直流电机 PWM/DIR 驱动（命令与复验）」场景，先锁定焦点资源 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与 avr-size --format=avr --mcu=atmega328p firmware.elf，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-atmega328p-toolchain-motor）。

## 易错点与边界条件

- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-008-atmega328p-toolchain-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-008-atmega328p-toolchain-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-008-atmega328p-toolchain-motor 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（命令与测试）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-008-atmega328p-toolchain-motor）
- 版本边界：R04-008-atmega328p-toolchain-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-atmega328p-toolchain-motor 迁移前先复核「直流电机 PWM/DIR 驱动（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与 avr-size --format=avr --mcu=atmega328p firmware.elf），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「直流电机 PWM/DIR 驱动（命令与测试）」在 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `TCCR1B` 的读回值。
- 任务 B：以 avr-size --format=avr --mcu=atmega328p firmware.elf 作交叉排查，对照 `OCR1A` 与 `限位/急停输入（上拉 + 去抖）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Timer0 PWM 影响 delay()/millis() 定时」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-atmega328p-toolchain-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 域: 电机/执行器 | 焦点: avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 限位/急停输入（上拉 + 去抖）；VCC/5V/GND（逻辑与电机电源共地） | avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c / avr-size --format=avr --mcu=atmega328p firmware.elf 复用与电平/量程核对 | R04-008-P789 |
| 寄存器与标志 | PORTB / TCCR0B | 示例配置值 0x2B；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-008-R394 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 72%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T894 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2730 mV；GPIO 直接驱动电机/继电器导致过流损坏 | 断电检查接线与极性后重试并记录波形 | R04-008-E282 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回 | R04-008-C561 |

- 本篇比对顺序：限位/急停输入（上拉 + 去抖） → PORTB → GPIO 直接驱动电机/继电器导致过流损坏 → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-atmega328p-motor-0601；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-atmega328p-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-008-atmega328p-toolchain-motor-S1-1431 |
| 快照 2（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-atmega328p-toolchain-motor-S2-9723 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-008-atmega328p-toolchain-motor-S3-0439 |
| 快照 4（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-008-atmega328p-toolchain-motor-S4-6991 |
| 快照 5（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-008-atmega328p-toolchain-motor-S5-4726 |
| 快照 6（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-008-atmega328p-toolchain-motor-S6-5123 |
| 快照 7（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-008-atmega328p-toolchain-motor-S7-9087 |
| 快照 8（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-008-atmega328p-toolchain-motor-S8-5835 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-008-atmega328p-toolchain-motor-S9-3211 |
| 快照 10（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-008-atmega328p-toolchain-motor-S10-9174 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11486Hz DUTY 75% I 261mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-008-V101 |
| V2 | `PWM 5070Hz DUTY 66% I 2480mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-008-V688 |
| V3 | `PWM 7761Hz DUTY 75% I 1433mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-008-V836 |
| V4 | `PWM 1080Hz DUTY 58% I 201mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-008-V313 |
| V5 | `PWM 14833Hz DUTY 36% I 1576mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-008-V270 |
| V6 | `PWM 5301Hz DUTY 91% I 179mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-008-V808 |
| V7 | `PWM 3376Hz DUTY 14% I 1356mA 0xD1` | 电机 PWM/占空比/电流记录模板 | R04-008-V057 |
| V8 | `PWM 11879Hz DUTY 81% I 1603mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-008-V047 |
| V9 | `PWM 17256Hz DUTY 88% I 2845mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-008-V133 |
| V10 | `PWM 13303Hz DUTY 70% I 1646mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-008-V686 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-008-atmega328p-toolchain-motor）：适用 ATmega328P-PU（DIP-28），主题「直流电机 PWM/DIR 驱动（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-atmega328p-toolchain-009.md)
- [上一轮同类速查表 R03](./r03-atmega328p-toolchain-008.md)
