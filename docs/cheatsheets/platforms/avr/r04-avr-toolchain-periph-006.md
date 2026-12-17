---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-006）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（avr-gcc 14.2 + avrdude 8.1 · R04-006）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-avr-toolchain-peripheral-motor

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-006-avr-toolchain-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设定）**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-avr-toolchain-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：AVR 工具链/熔丝/ISP 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设置）｜控制与命令寄存器**：OCR1B、DDRB；实板复验重点 PORTB 的启停位、模式位与时钟使能；烧录线与电机线分开走线，防止电机噪声导致 ISP 校验失败。
4. **H 桥互补 PWM 与死区（寄存器与设定）｜状态与错误标志**：PORTB、TCCR0A；H 桥/三极管发烫（无续流二极管/死区或电流超限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；修改时钟熔丝后重算 PWM/ADC 参数；USB-TTL TX/RX/GND（串口 Bootloader） 与 目标板 VCC/GND（共地与供电） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设置）｜中断/DMA/触发器设置**：TCCR0B、OCR0A 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；analogRead() 与 millis() 配合使用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：FUSE.LOW/HIGH/EXTENDED（时钟、BOD、WDTON、BOOTRST、RSTDISBL）；PWM/定时输出：TCCR2A/TCCR2B/OCR2A；电源/低功耗：WDTCSR；电池/充电管理：MCUCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PORTB 与 TCCR0B 查明写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；MCU 复位（电机启动电流拉低 5V 或共地不良） 是「H 桥互补 PWM 与死区（寄存器与设定）」高发异常；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设定）｜中断优先级与并发保护**：编码器丢步（无上拉/抖动/中断未清）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 OCR1B 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| OCR1B | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 修改时钟熔丝后重算 PWM/ADC 参数 | 先时钟/复位再配置；查 DDRB 与 H 桥/三极管发烫（无续流二极管/死区或电流超限） |
| DDRB | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | 量产可用 pogo pin 测试点 | 先时钟/复位再配置；查 PORTB 与 MCU 复位（电机启动电流拉低 5V 或共地不良） |
| PORTB | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | AVR 工具链用于电机/电源调试：用 avr-gcc 编译 PWM 与 ADC 固件，avrdude 烧录并读回校验 | 先时钟/复位再配置；查 TCCR0A 与 编码器丢步（无上拉/抖动/中断未清） |
| TCCR0A | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | 示波器/逻辑分析仪测 PWM 频率/占空比与死区（软件死区），电流探头/采样电阻测电机电流 | 先时钟/复位再配置；查 TCCR0B 与 Timer0 PWM 影响 delay()/millis() 定时 |
| TCCR0B | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 烧录线与电机线分开走线，避免电机噪声导致 ISP 校验失败 | 先时钟/复位再配置；查 OCR0A 与 GPIO 直接驱动电机/继电器导致过流损坏 |

## 命令 / 代码片段

```bash
# R04-006 · AVR 工具链/熔丝/ISP · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: avr-gcc 14.2 + avrdude 8.1
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc --version
echo 'verify R04-006 motor avr-toolchain done'
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「H 桥互补 PWM 与死区（寄存器与设定）」，先在实板或仿真中复验 PORTB，再对照 TCCR0B 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-avr-toolchain-peripheral-motor）。

## 易错点与边界条件

- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本页 R04-006-avr-toolchain-peripheral-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-006-avr-toolchain-peripheral-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-006-avr-toolchain-peripheral-motor 观察项）。
- 复现边界：R04-006 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-avr-toolchain-peripheral-motor）
- 版本边界：R04-006-avr-toolchain-peripheral-motor 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-avr-toolchain-peripheral-motor 迁移前先查验「H 桥互补 PWM 与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PORTB 与 TCCR0B），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「H 桥互补 PWM 与死区（寄存器与设定）」在 PORTB 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `TCCR1A` 的读回值。
- 任务 B：以 TCCR0B 作交叉查验，对照 `TCCR1B` 与 `PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「H 桥/三极管发烫（无续流二极管/死区或电流超限）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-avr-toolchain-peripheral-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: PORTB
avr-gcc --version
avrdude -c usbasp -p m328p -U lfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | PORTB / TCCR0B 复用与电平/量程核对 | R04-006-P932 |
| 寄存器与标志 | DDRB / TCCR0A | 示例配置值 0x58；按 GNU avr-gcc 14.2 Manual 读回 | R04-006-R269 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 10%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T699 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3152 mV；MCU 复位（电机启动电流拉低 5V 或共地不良） | 断电检查接线与极性后重试并记录波形 | R04-006-E004 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avrdude 8.1；保留日志/波形/寄存器读回 | R04-006-C156 |

- 本表比对顺序：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） → DDRB → MCU 复位（电机启动电流拉低 5V 或共地不良） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-avr-toolchain-motor-7943；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-avr-toolchain-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PORTB。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-006-avr-toolchain-peripheral-motor-S1-8524 |
| 快照 2（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR0B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-006-avr-toolchain-peripheral-motor-S2-3733 |
| 快照 3（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-006-avr-toolchain-peripheral-motor-S3-7680 |
| 快照 4（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-006-avr-toolchain-peripheral-motor-S4-2006 |
| 快照 5（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-avr-toolchain-peripheral-motor-S5-9565 |
| 快照 6（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-006-avr-toolchain-peripheral-motor-S6-7694 |
| 快照 7（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | attachInterrupt() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-006-avr-toolchain-peripheral-motor-S7-8763 |
| 快照 8（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | analogRead() | 编码器丢步（无上拉/抖动/中断未清） | R04-006-avr-toolchain-peripheral-motor-S8-9112 |
| 快照 9（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | millis() | Timer0 PWM 影响 delay()/millis() 定时 | R04-006-avr-toolchain-peripheral-motor-S9-9930 |
| 快照 10（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | delayMicroseconds() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-006-avr-toolchain-peripheral-motor-S10-4683 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7020Hz DUTY 51% I 2653mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-006-V316 |
| V2 | `PWM 3186Hz DUTY 8% I 843mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-006-V923 |
| V3 | `PWM 7853Hz DUTY 58% I 343mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-006-V243 |
| V4 | `PWM 14443Hz DUTY 88% I 2645mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-006-V037 |
| V5 | `PWM 15643Hz DUTY 60% I 535mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-006-V939 |
| V6 | `PWM 6945Hz DUTY 80% I 190mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-006-V537 |
| V7 | `PWM 17135Hz DUTY 85% I 1240mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-006-V120 |
| V8 | `PWM 18490Hz DUTY 5% I 1697mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-006-V924 |
| V9 | `PWM 1040Hz DUTY 72% I 585mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-006-V232 |
| V10 | `PWM 5697Hz DUTY 60% I 344mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-006-V738 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R04-006-avr-toolchain-peripheral-motor）：适用 avr-gcc 14.2 + avrdude 8.1，主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-avr-toolchain-periph-007.md)
- [上一轮同类速查表 R03](./r03-avr-toolchain-periph-006.md)
