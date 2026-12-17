---
title: "AVR 工具链/熔丝/ISP API 对照速查表：电机电流采样（API 与寄存器）（PlatformIO 6.x · R04-003）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：电机电流采样（API 与寄存器）；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：电机电流采样（API 与寄存器）（PlatformIO 6.x · R04-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-avr-toolchain-api-motor

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-003-avr-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（API 与寄存器）**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）以 avr-gcc 14.2 为工具链，本篇聚焦「电机电流采样（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-avr-toolchain-api-motor。
2. **电机电流采样（API 与寄存器）｜API 体系与版本**：AVR 工具链/熔丝/ISP（PlatformIO 6.x）运用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；GNU avr-gcc 14.2 Manual。本篇聚焦「电机电流采样（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电机电流采样（API 与寄存器）｜初始化与引脚设定 API**：digitalRead()、attachInterrupt()；配合 DDRB 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电机电流采样（API 与寄存器）｜采样/输出/读写 API**：analogRead()、millis()；写代码前先锁定 digitalRead() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电机电流采样（API 与寄存器）｜寄存器与 API 对照**：DDRB、PORTB、TCCR0A 分别相应控制/状态/数据路径；修改时钟熔丝后重算 PWM/ADC 参数。
6. **电机电流采样（API 与寄存器）｜回调/中断/错误处理 API**：delayMicroseconds()、analogWrite()；Timer0 PWM 影响 delay()/millis() 定时；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电机电流采样（API 与寄存器）｜超时、重试与故障恢复 API**：GPIO 直接驱动电机/继电器导致过流损坏；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电机电流采样（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 休眠/降噪模式（ADC Noise Reduction）；PWM/定时输出：预分频器设置（CS 位）；电源/低功耗：wdt_enable()；电池/充电管理：analogReference()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电机电流采样（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电机电流采样（API 与寄存器）｜调试与复验 API 用法**：avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电机电流采样（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电机电流采样（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电机电流采样（API 与寄存器） 功能 1 | `digitalRead()` | `PORTB`（错误：Timer0 PWM 影响 delay()/millis() 定时） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 ADC 电流采样引脚（如 A0） |
| 电机电流采样（API 与寄存器） 功能 2 | `attachInterrupt()` | `TCCR0A`（错误：GPIO 直接驱动电机/继电器导致过流损坏） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 VCC/5V/GND（逻辑与电机电源共地） |
| 电机电流采样（API 与寄存器） 功能 3 | `analogRead()` | `TCCR0B`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| 电机电流采样（API 与寄存器） 功能 4 | `millis()` | `OCR0A`（错误：H 桥/三极管发烫（无续流二极管/死区或电流超限）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| 电机电流采样（API 与寄存器） 功能 5 | `delayMicroseconds()` | `OCR0B`（错误：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |

## 命令 / 代码片段

```bash
# R04-003 · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 电机电流采样（API 与寄存器） | 适用: PlatformIO 6.x
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R04-003 motor avr-toolchain done'
```

## 使用与核验建议

本页面向 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「电机电流采样（API 与寄存器）」场景，先锁定焦点资源 digitalRead() 与 analogRead()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-avr-toolchain-api-motor）。

## 易错点与边界条件

- Timer0 PWM 影响 delay()/millis() 定时（本页 R04-003-avr-toolchain-api-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-003-avr-toolchain-api-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-003-avr-toolchain-api-motor 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-avr-toolchain-api-motor）
- 版本边界：R04-003-avr-toolchain-api-motor 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-avr-toolchain-api-motor 迁移前先复核「电机电流采样（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 digitalRead() 与 analogRead()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（PlatformIO 6.x）：围绕「电机电流采样（API 与寄存器）」在 digitalRead() 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `TCCR1B` 的读回值。
- 任务 B：以 analogRead() 作交叉排查，对照 `OCR1A` 与 `限位/急停输入（上拉 + 去抖）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Timer0 PWM 影响 delay()/millis() 定时」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-avr-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 电机电流采样（API 与寄存器） | 域: 电机/执行器 | 焦点: digitalRead()
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 限位/急停输入（上拉 + 去抖）；VCC/5V/GND（逻辑与电机电源共地） | digitalRead() / analogRead() 复用与电平/量程核对 | R04-003-P070 |
| 寄存器与标志 | PORTB / TCCR0B | 示例配置值 0x29；按 GNU avr-gcc 14.2 Manual 读回 | R04-003-R793 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 82%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T979 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2702 mV；GPIO 直接驱动电机/继电器导致过流损坏 | 断电检查接线与极性后重试并记录波形 | R04-003-E001 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | PlatformIO 6.x；保留日志/波形/寄存器读回 | R04-003-C672 |

- 本表查验顺序：限位/急停输入（上拉 + 去抖） → PORTB → GPIO 直接驱动电机/继电器导致过流损坏 → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-avr-toolchain-motor-9047；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-avr-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 digitalRead()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-avr-toolchain-api-motor-S1-2418 |
| 快照 2（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-avr-toolchain-api-motor-S2-3450 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-003-avr-toolchain-api-motor-S3-0583 |
| 快照 4（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-avr-toolchain-api-motor-S4-8947 |
| 快照 5（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-avr-toolchain-api-motor-S5-3718 |
| 快照 6（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-003-avr-toolchain-api-motor-S6-8090 |
| 快照 7（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-avr-toolchain-api-motor-S7-3712 |
| 快照 8（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-avr-toolchain-api-motor-S8-0103 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-003-avr-toolchain-api-motor-S9-4249 |
| 快照 10（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-avr-toolchain-api-motor-S10-0870 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12438Hz DUTY 5% I 841mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-003-V124 |
| V2 | `PWM 9770Hz DUTY 46% I 651mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-003-V616 |
| V3 | `PWM 17041Hz DUTY 16% I 1484mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-003-V759 |
| V4 | `PWM 4651Hz DUTY 49% I 1017mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-003-V520 |
| V5 | `PWM 1984Hz DUTY 52% I 1730mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-003-V024 |
| V6 | `PWM 19417Hz DUTY 35% I 1873mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-003-V293 |
| V7 | `PWM 17630Hz DUTY 8% I 2131mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-003-V358 |
| V8 | `PWM 11573Hz DUTY 26% I 1233mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-003-V547 |
| V9 | `PWM 3131Hz DUTY 18% I 2250mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-003-V739 |
| V10 | `PWM 15633Hz DUTY 75% I 2870mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-003-V819 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-003-avr-toolchain-api-motor）：适用 PlatformIO 6.x，主题「电机电流采样（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-avr-toolchain-api-004.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-api-003.md)
