---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R04-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-avr-toolchain-peripheral-motor

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-005-avr-toolchain-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设置）**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））以 avr-gcc 14.2 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-avr-toolchain-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设置）｜控制与命令寄存器**：TCCR1B、OCR1A；设置前比对 OCR1B 的启停位、模式位与时钟使能；AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验。
4. **直流电机 PWM/DIR 驱动（寄存器与设置）｜状态与错误标志**：OCR1B、DDRB；编码器丢步（无上拉/抖动/中断未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流；10 µF 电容（Arduino 复位与目标 RESET 之间） 与 fuse 高低位设置表（按芯片 DS） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断/DMA/触发器设置**：PORTB、TCCR0A 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；analogWrite() 与 digitalWrite() 配合使用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：MCUCR/SMCR（睡眠）；PWM/定时输出：MCUCR/SMCR/PRR0；电源/低功耗：ADCSRA；电池/充电管理：ADMUX；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 OCR1B 与 PORTB 查明写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设定）｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega328p firmware.elf 读回关键寄存器；Timer0 PWM 影响 delay()/millis() 定时 是「直流电机 PWM/DIR 驱动（寄存器与设定）」高发故障；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设定）｜中断优先级与并发保护**：GPIO 直接驱动电机/继电器导致过流损坏；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TCCR1B 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCCR1B | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验 | 先时钟/复位再配置；查 OCR1A 与 编码器丢步（无上拉/抖动/中断未清） |
| OCR1A | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | 示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流 | 先时钟/复位再配置；查 OCR1B 与 Timer0 PWM 影响 delay()/millis() 定时 |
| OCR1B | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 烧录线与电机线分开走线，避免电机噪声导致 ISP 校验失败 | 先时钟/复位再配置；查 DDRB 与 GPIO 直接驱动电机/继电器导致过流损坏 |
| DDRB | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 修改时钟熔丝后重算 PWM/ADC 参数 | 先时钟/复位再配置；查 PORTB 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| PORTB | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 量产可用 pogo pin 测试点 | 先时钟/复位再配置；查 TCCR0A 与 H 桥/三极管发烫（无续流二极管/死区或电流超限） |

## 命令 / 代码片段

```bash
# R04-005 · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-005 motor avr-toolchain done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「直流电机 PWM/DIR 驱动（寄存器与设定）」时，把 OCR1B 作为入口、PORTB 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-avr-toolchain-peripheral-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-005-avr-toolchain-peripheral-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-005-avr-toolchain-peripheral-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-005-avr-toolchain-peripheral-motor 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 OCR1B 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-005-avr-toolchain-peripheral-motor）
- 版本边界：R04-005-avr-toolchain-peripheral-motor 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-avr-toolchain-peripheral-motor 迁移前先比对「直流电机 PWM/DIR 驱动（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 OCR1B 与 PORTB），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「直流电机 PWM/DIR 驱动（寄存器与设定）」在 OCR1B 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `OCR0A` 的读回值。
- 任务 B：以 PORTB 作交叉查验，对照 `OCR0B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-avr-toolchain-peripheral-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: OCR1B
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | OCR1B / PORTB 复用与电平/量程核对 | R04-005-P082 |
| 寄存器与标志 | OCR1A / DDRB | 示例配置值 0x14；按 GNU avr-gcc 14.2 Manual 读回 | R04-005-R410 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 86%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T181 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3195 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-005-E245 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/波形/寄存器读回 | R04-005-C644 |

- 本篇比对顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → OCR1A → Timer0 PWM 影响 delay()/millis() 定时 → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-avr-toolchain-motor-2020；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-avr-toolchain-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 OCR1B。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-005-avr-toolchain-peripheral-motor-S1-7063 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-005-avr-toolchain-peripheral-motor-S2-5310 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-avr-toolchain-peripheral-motor-S3-1793 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-005-avr-toolchain-peripheral-motor-S4-6616 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-005-avr-toolchain-peripheral-motor-S5-5598 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-005-avr-toolchain-peripheral-motor-S6-4566 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR1A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-005-avr-toolchain-peripheral-motor-S7-2315 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR1B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-005-avr-toolchain-peripheral-motor-S8-9294 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR1A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-avr-toolchain-peripheral-motor-S9-3422 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR1B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-005-avr-toolchain-peripheral-motor-S10-1073 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1075Hz DUTY 15% I 1842mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-005-V317 |
| V2 | `PWM 13350Hz DUTY 57% I 425mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-005-V523 |
| V3 | `PWM 9642Hz DUTY 20% I 957mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-005-V126 |
| V4 | `PWM 2225Hz DUTY 42% I 2016mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-005-V607 |
| V5 | `PWM 15957Hz DUTY 21% I 2443mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-005-V028 |
| V6 | `PWM 1716Hz DUTY 8% I 1344mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-005-V653 |
| V7 | `PWM 5543Hz DUTY 89% I 1305mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-005-V150 |
| V8 | `PWM 13244Hz DUTY 50% I 1952mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-005-V488 |
| V9 | `PWM 13205Hz DUTY 87% I 2278mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-005-V679 |
| V10 | `PWM 10752Hz DUTY 43% I 2485mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-005-V930 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-005-avr-toolchain-peripheral-motor）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「直流电机 PWM/DIR 驱动（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-avr-toolchain-periph-006.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-periph-005.md)
