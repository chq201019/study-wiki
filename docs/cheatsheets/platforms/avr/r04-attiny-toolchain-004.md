---
title: "ATtiny 工具链命令速查表：电机电流采样（命令与验证）（ATtiny1616（tinyAVR 1-series） · R04-004）"
description: "ATtiny 工具链命令速查表：电机电流采样（命令与验证）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 工具链命令速查表：电机电流采样（命令与验证）（ATtiny1616（tinyAVR 1-series） · R04-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-toolchain-motor

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：工具链命令（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-004-attiny-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（命令与复验）**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电机电流采样（命令与复验）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-attiny-toolchain-motor。
2. **电机电流采样（命令与复验）｜工具链与版本基线**：ATtiny 运用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电机电流采样（命令与测试）｜安装与版本排查**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电机电流采样（命令与测试）｜目标/外设设定**：写代码前先锁定 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 相应的 电机/执行器 外设启用、引脚与时钟设定；DDRB、PORTB 在菜单/设备树/初始化代码中查明。
5. **电机电流采样（命令与测试）｜构建与烧录命令**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；avr-objdump -d firmware.elf | grep -A12 __vector_1。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电机电流采样（命令与测试）｜调试与寄存器查看**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；用调试器 halt 后读 DDRB 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电机电流采样（命令与测试）｜波形与日志测试**：电流采样用 ADC 通道（ATtiny85 仅 ADC0–3，与 ISP 引脚复用需规划）；用示波器/万用表/逻辑分析仪复核 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 与 限位/急停输入（上拉 + 去抖） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电机电流采样（命令与测试）｜日志与错误定位**：MCU 复位（电机启动电流拉低 5V 或共地不良）；编码器丢步（无上拉/抖动/中断未清）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电机电流采样（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；PWM/定时输出：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；电源/低功耗：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；电池/充电管理：avr-objdump -d firmware.elf | grep -A12 __vector_1；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电机电流采样（命令与复验）｜批量复现与回归**：把 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 输出；每次升级 SDK/换板重跑并对比结果。
11. **电机电流采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电机电流采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电机电流采样（命令与验证）） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；版本 2026-12-16 核验 |
| 目标配置/编译（电机电流采样（命令与验证）） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: 限位/急停输入（上拉 + 去抖）；版本 2026-12-16 核验 |
| 烧录/下载（电机电流采样（命令与验证）） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: ADC 电流采样引脚（如 A0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电机电流采样（命令与验证）） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: VCC/5V/GND（逻辑与电机电源共地）；版本 2026-12-16 核验 |
| 波形/日志验证（电机电流采样（命令与验证）） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · ATtiny · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
# 主题: 电机电流采样（命令与验证） | 适用: ATtiny1616（tinyAVR 1-series）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 motor attiny done'
```

## 使用与核验建议

本篇面向 ATtiny（ATtiny1616（tinyAVR 1-series））的「电机电流采样（命令与复验）」场景，先锁定焦点资源 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-attiny-toolchain-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-004-attiny-toolchain-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-004-attiny-toolchain-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-004-attiny-toolchain-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-attiny-toolchain-motor）
- 版本边界：R04-004-attiny-toolchain-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-attiny-toolchain-motor 迁移前先查验「电机电流采样（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「电机电流采样（命令与测试）」在 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `TCCR1B` 的读回值。
- 任务 B：以 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 作交叉查验，对照 `OCR1A` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-toolchain-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 电机电流采样（命令与验证） | 域: 电机/执行器 | 焦点: avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；限位/急停输入（上拉 + 去抖） | avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h / arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 复用与电平/量程核对 | R04-004-P016 |
| 寄存器与标志 | PORTB / TCCR0B | 示例配置值 0x14；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R272 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 20%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T862 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2959 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E705 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回 | R04-004-C030 |

- 本表比对顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → PORTB → 编码器丢步（无上拉/抖动/中断未清） → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-attiny-motor-4074；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR0B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-toolchain-motor-S1-8063 |
| 快照 2（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-toolchain-motor-S2-1346 |
| 快照 3（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-toolchain-motor-S3-3906 |
| 快照 4（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-toolchain-motor-S4-8567 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-toolchain-motor-S5-7722 |
| 快照 6（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | attachInterrupt() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-attiny-toolchain-motor-S6-6439 |
| 快照 7（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | analogRead() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-toolchain-motor-S7-7399 |
| 快照 8（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | millis() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-toolchain-motor-S8-5759 |
| 快照 9（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | delayMicroseconds() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-toolchain-motor-S9-6367 |
| 快照 10（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | analogWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-toolchain-motor-S10-0310 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8873Hz DUTY 80% I 325mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-004-V500 |
| V2 | `PWM 7595Hz DUTY 50% I 1769mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-004-V173 |
| V3 | `PWM 17825Hz DUTY 94% I 856mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-004-V690 |
| V4 | `PWM 4969Hz DUTY 11% I 286mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-004-V680 |
| V5 | `PWM 15956Hz DUTY 21% I 1046mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-004-V487 |
| V6 | `PWM 10086Hz DUTY 81% I 677mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-004-V502 |
| V7 | `PWM 17646Hz DUTY 22% I 1205mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-004-V122 |
| V8 | `PWM 2977Hz DUTY 80% I 1834mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-004-V681 |
| V9 | `PWM 18905Hz DUTY 49% I 828mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-004-V664 |
| V10 | `PWM 5434Hz DUTY 73% I 951mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-004-V212 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-toolchain-motor）：适用 ATtiny1616（tinyAVR 1-series），主题「电机电流采样（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-attiny-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-attiny-toolchain-004.md)
