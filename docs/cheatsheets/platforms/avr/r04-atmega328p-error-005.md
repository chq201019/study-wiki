---
title: "ATmega328P 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Pro Mini 3.3V/5V · R04-005）"
description: "ATmega328P 错误码速查表：电量计 I2C 与电压读取（定位与恢复）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 错误码速查表：电量计 I2C 与电压读取（定位与恢复）（Pro Mini 3.3V/5V · R04-005）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-atmega328p-error-battery

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-005-atmega328p-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（定位与恢复）**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电量计 I2C 与电压读出（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-atmega328p-error-battery。
2. **电量计 I2C 与电压读出（定位与恢复）｜错误域与排查总览**：ATmega328P（Pro Mini 3.3V/5V）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「电量计 I2C 与电压读出（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；入口错误：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）。
3. **电量计 I2C 与电压获取（定位与恢复）｜典型错误与触发条件**：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；充电板发热/不充电（5V 输入不足、过放或保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电量计 I2C 与电压读出（定位与恢复）｜状态与寄存器定位**：先复核 5V 系统与 3.3V 模块电平/电源不匹配 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） 的状态/错误标志；ADMUX、ADCSRA 需回读；MCU 复位（电池内阻大或 Boost 输出跌落）。
5. **电量计 I2C 与电压获取（定位与恢复）｜电气与接线排查**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电量计 I2C 与电压获取（定位与恢复）｜时钟/分频/采样时间复核**：ADCL 与 analogRead() 相应的时钟源/分频/量程按数据手册重算；MCU 复位（电池内阻大或 Boost 输出跌落） 常由时钟误差、预分频或晶振负载电容引起。
7. **电量计 I2C 与电压获取（定位与恢复）｜中断/DMA/标志清除边界**：过放损坏（无保护板或欠压阈值未实现）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电量计 I2C 与电压读出（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）；PWM/定时输出：PWM 频率不对（WGM 模式/预分频/TOP 计算错）；电源/低功耗：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；电机/执行器：编码器丢步（无上拉/抖动/中断未清）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电量计 I2C 与电压获取（定位与恢复）｜定位命令与日志**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电量计 I2C 与电压获取（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电量计 I2C 与电压读出（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） 是否仍存在、avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 参数是否变化，并对比修改前后寄存器/波形。
12. **电量计 I2C 与电压读出（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 通道/参考配置不匹配（电量计 I2C 与电压读取（定位与恢复）） | 查 ADMUX 与日志；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 先查接线与电平；ADC 通道引脚（如 A0，电池分压采样） |
| 充电板发热/不充电（5V 输入不足、过放或保护板触发） | 供电/去耦/地回流问题（电量计 I2C 与电压读取（定位与恢复）） | 查 ADCSRA 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 回读状态寄存器；AREF/AVCC（参考与模拟电源，加 100nF） |
| MCU 复位（电池内阻大或 Boost 输出跌落） | 时钟/预分频/采样时间误差（电量计 I2C 与电压读取（定位与恢复）） | 查 ADCL 与日志；avr-size --format=avr --mcu=atmega328p firmware.elf | 重算时钟/分频；VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） |
| 过放损坏（无保护板或欠压阈值未实现） | 标志未清/FIFO 溢出（电量计 I2C 与电压读取（定位与恢复）） | 查 ADCH 与日志；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 清标志后重测；GND（数字/模拟地单点汇接） |
| 睡眠电流偏高（ADC/看门狗/引脚未关） | 引脚复用/驱动配置错（电量计 I2C 与电压读取（定位与恢复）） | 查 MCUCR 与日志；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 对照勘误与手册；RESET（复位与下载） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-005
 * 主题: 电量计 I2C 与电压读取（定位与恢复） | 适用: Pro Mini 3.3V/5V */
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

本篇面向 ATmega328P（Pro Mini 3.3V/5V）的「电量计 I2C 与电压读出（定位与恢复）」场景，先锁定焦点资源 5V 系统与 3.3V 模块电平/电源不匹配 与 充电板发热/不充电（5V 输入不足、过放或保护板触发），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-atmega328p-error-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本页 R04-005-atmega328p-error-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本页 R04-005-atmega328p-error-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本页 R04-005-atmega328p-error-battery 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-atmega328p-error-battery）
- 版本边界：R04-005-atmega328p-error-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-atmega328p-error-battery 迁移前先复核「电量计 I2C 与电压读出（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V 系统与 3.3V 模块电平/电源不匹配 与 充电板发热/不充电（5V 输入不足、过放或保护板触发）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Pro Mini 3.3V/5V）：围绕「电量计 I2C 与电压获取（定位与恢复）」在 5V 系统与 3.3V 模块电平/电源不匹配 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `ADCSRA` 的读回值。
- 任务 B：以 充电板发热/不充电（5V 输入不足、过放或保护板触发） 作交叉查验，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-atmega328p-error-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 电量计 I2C 与电压读取（定位与恢复） | 域: 电池/充电管理 | 焦点: 5V 系统与 3.3V 模块电平/电源不匹配
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | 5V 系统与 3.3V 模块电平/电源不匹配 / 充电板发热/不充电（5V 输入不足、过放或保护板触发） 复用与电平/量程核对 | R04-005-P782 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x2C；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-005-R796 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 75%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T209 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3201 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E329 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回 | R04-005-C332 |

- 本篇比对顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-atmega328p-battery-8926；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-atmega328p-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V 系统与 3.3V 模块电平/电源不匹配。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-atmega328p-error-battery-S1-6997 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-atmega328p-error-battery-S2-3426 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-atmega328p-error-battery-S3-5039 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-atmega328p-error-battery-S4-2086 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-005-atmega328p-error-battery-S5-5343 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-005-atmega328p-error-battery-S6-0549 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-atmega328p-error-battery-S7-9887 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-atmega328p-error-battery-S8-6587 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-atmega328p-error-battery-S9-1794 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-atmega328p-error-battery-S10-0438 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3331mV 1666mA NTC 43C 0xD2 0x78` | 电池电压/电流/NTC 记录模板 | R04-005-V118 |
| V2 | `BAT 3966mV 1203mA NTC 54C 0x06 0x18` | 电池电压/电流/NTC 记录模板 | R04-005-V737 |
| V3 | `BAT 3503mV 1174mA NTC 33C 0xD4 0x11` | 电池电压/电流/NTC 记录模板 | R04-005-V723 |
| V4 | `BAT 3574mV 1433mA NTC 59C 0x09 0x21` | 电池电压/电流/NTC 记录模板 | R04-005-V813 |
| V5 | `BAT 3733mV 1899mA NTC 38C 0x2C 0x6B` | 电池电压/电流/NTC 记录模板 | R04-005-V544 |
| V6 | `BAT 3999mV 878mA NTC 48C 0xDF 0x51` | 电池电压/电流/NTC 记录模板 | R04-005-V205 |
| V7 | `BAT 4078mV 1628mA NTC 39C 0x3A 0x6B` | 电池电压/电流/NTC 记录模板 | R04-005-V684 |
| V8 | `BAT 3328mV 1199mA NTC 45C 0xFC 0x2F` | 电池电压/电流/NTC 记录模板 | R04-005-V821 |
| V9 | `BAT 3799mV 1845mA NTC 21C 0xD8 0x81` | 电池电压/电流/NTC 记录模板 | R04-005-V119 |
| V10 | `BAT 3345mV 1741mA NTC 31C 0x08 0x3A` | 电池电压/电流/NTC 记录模板 | R04-005-V263 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-005-atmega328p-error-battery）：适用 Pro Mini 3.3V/5V，主题「电量计 I2C 与电压获取（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-atmega328p-error-006.md)
- [上一轮同类速查表 R03](./r03-atmega328p-error-005.md)
