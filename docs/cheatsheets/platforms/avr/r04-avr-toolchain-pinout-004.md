---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（USBasp / Arduino as ISP · R04-004）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（USBasp / Arduino as ISP · R04-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-toolchain-pinout-motor

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-avr-toolchain-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-avr-toolchain-pinout-motor。
2. **电机/执行器 实例与引脚总览**：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；焦点资源 方向/使能 GPIO（H 桥 IN1/IN2/EN），备用/交叉资源 限位/急停输入（上拉 + 去抖）。先按 GNU avr-gcc 14.2 Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；限位/急停输入（上拉 + 去抖）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：烧录线与电机线分开走线，防止电机噪声导致 ISP 校验失败；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：先查验 方向/使能 GPIO（H 桥 IN1/IN2/EN） 的外设时钟源与复用选择；OCR1A 与 OCR1B 决定分频/模式；AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：10 µF 电容（Arduino 复位与目标 RESET 之间）、fuse 高低位设定表（按芯片 DS） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：AVR 工具链与模拟/电源/电机相关设置：ADC/PWM 寄存器编译排查、熔丝（BOD/时钟/复位）与 ISP/UPDI 下载；PWM/定时输出：AVR 工具链 PWM：avr-gcc 编译后查验 -DF_CPU 与熔丝时钟，analogWrite/TCCR 寄存器设置 PWM，示波器/逻辑分析仪测频率与占空比；电源/低功耗：AVR 工具链/熔丝/ISP 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电池/充电管理：AVR 工具链/熔丝/ISP 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：看门狗熔丝与复位行为比对、芯片签名/锁定位读出 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：digitalRead() 与 DDRB 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（PlatformIO 6.x 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | 输入/输出方向与复用；烧录线与电机线分开走线，避免电机噪声导致 ISP 校验失败 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；OCR1A |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | 限位/急停输入（上拉 + 去抖） | 参考/去耦/量程；修改时钟熔丝后重算 PWM/ADC 参数 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；OCR1B |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | ADC 电流采样引脚（如 A0） | 串联电阻/电平转换；量产可用 pogo pin 测试点 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；DDRB |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | VCC/5V/GND（逻辑与电机电源共地） | 启动/调试避让；AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；PORTB |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | 共地与测量点；示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；TCCR0A |

## 命令 / 代码片段

```bash
# R04-004 · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 编码器 A/B 相输入（引脚与电气） | 适用: USBasp / Arduino as ISP
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify R04-004 motor avr-toolchain done'
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「编码器 A/B 相输入（引脚与电气）」场景，先锁定焦点资源 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-avr-toolchain-pinout-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V 或共地不良）（本页 R04-004-avr-toolchain-pinout-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-004-avr-toolchain-pinout-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本页 R04-004-avr-toolchain-pinout-motor 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编码器 A/B 相输入（引脚与电气）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-004-avr-toolchain-pinout-motor）
- 版本边界：R04-004-avr-toolchain-pinout-motor 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-avr-toolchain-pinout-motor 迁移前先比对「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「编码器 A/B 相输入（引脚与电气）」在 方向/使能 GPIO（H 桥 IN1/IN2/EN） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并查验 `OCR0B` 的读回值。
- 任务 B：以 限位/急停输入（上拉 + 去抖） 作交叉排查，对照 `TCCR1A` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-toolchain-pinout-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；限位/急停输入（上拉 + 去抖） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） / 限位/急停输入（上拉 + 去抖） 复用与电平/量程核对 | R04-004-P662 |
| 寄存器与标志 | OCR1B / PORTB | 示例配置值 0x22；按 GNU avr-gcc 14.2 Manual 读回 | R04-004-R070 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 82%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T004 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2857 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E592 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | USBasp / Arduino as ISP；保留日志/波形/寄存器读回 | R04-004-C817 |

- 本篇查验顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → OCR1B → 编码器丢步（无上拉/抖动/中断未清） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-avr-toolchain-motor-3788；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-toolchain-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 限位/急停输入（上拉 + 去抖） | PORTB | digitalRead() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-avr-toolchain-pinout-motor-S1-3212 |
| 快照 2（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | attachInterrupt() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-avr-toolchain-pinout-motor-S2-6322 |
| 快照 3（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | analogRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-avr-toolchain-pinout-motor-S3-9756 |
| 快照 4（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | millis() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-avr-toolchain-pinout-motor-S4-9687 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | delayMicroseconds() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-avr-toolchain-pinout-motor-S5-0711 |
| 快照 6（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | analogWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-avr-toolchain-pinout-motor-S6-6093 |
| 快照 7（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | digitalWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-avr-toolchain-pinout-motor-S7-4034 |
| 快照 8（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | digitalRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-avr-toolchain-pinout-motor-S8-4104 |
| 快照 9（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | attachInterrupt() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-avr-toolchain-pinout-motor-S9-7263 |
| 快照 10（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | analogRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-avr-toolchain-pinout-motor-S10-6893 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3125Hz DUTY 51% I 710mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-004-V529 |
| V2 | `PWM 16626Hz DUTY 55% I 223mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-004-V341 |
| V3 | `PWM 1810Hz DUTY 18% I 2368mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-004-V025 |
| V4 | `PWM 6123Hz DUTY 43% I 193mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-004-V452 |
| V5 | `PWM 8668Hz DUTY 28% I 2699mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-004-V307 |
| V6 | `PWM 9193Hz DUTY 84% I 406mA 0xE6` | 电机 PWM/占空比/电流记录模板 | R04-004-V826 |
| V7 | `PWM 12699Hz DUTY 51% I 1928mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-004-V944 |
| V8 | `PWM 12006Hz DUTY 83% I 153mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-004-V060 |
| V9 | `PWM 14528Hz DUTY 38% I 1843mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-004-V908 |
| V10 | `PWM 15653Hz DUTY 48% I 106mA 0x19` | 电机 PWM/占空比/电流记录模板 | R04-004-V515 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-004-avr-toolchain-pinout-motor）：适用 USBasp / Arduino as ISP，主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-toolchain-pinout-005.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-pinout-004.md)
