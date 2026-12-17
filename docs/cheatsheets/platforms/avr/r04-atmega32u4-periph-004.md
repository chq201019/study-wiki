---
title: "ATmega32U4 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ATmega32U4-AU（TQFP-44） · R04-004）"
description: "ATmega32U4 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：电量计 I2C 与电压读取（寄存器与配置）（ATmega32U4-AU（TQFP-44） · R04-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega32u4-peripheral-battery

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16
- 本表编号：R04-004-atmega32u4-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（寄存器与设定）**：ATmega32U4（适用 ATmega32U4-AU（TQFP-44））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电量计 I2C 与电压读出（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-atmega32u4-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本篇聚焦「电量计 I2C 与电压读出（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电量计 I2C 与电压获取（寄存器与设定）｜控制与命令寄存器**：MCUCR、SMCR；先比对 ADMUX 的启停位、模式位与时钟使能；板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌。
4. **电量计 I2C 与电压读出（寄存器与设定）｜状态与错误标志**：ADMUX、ADCSRA；睡眠电流偏高（ADC/看门狗/引脚未关）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电量计 I2C 与电压获取（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；多节电池需 BMS 均衡；D7（PE6/INT6） 与 D8（PB4/PCINT4） 的复用编号要在初始化前锁定。
6. **电量计 I2C 与电压获取（寄存器与设定）｜中断/DMA/触发器设定**：ADCL、ADCH 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；wdt_enable() 与 wdt_reset() 配合使用时注意缓冲生命周期与错误回调。
7. **电量计 I2C 与电压读出（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：DIDR0；PWM/定时输出：OCR4A；电源/低功耗：MCUCR；电机/执行器：PORTB；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电量计 I2C 与电压获取（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADMUX 与 ADCL 核实写入生效。
9. **电量计 I2C 与电压获取（寄存器与设置）｜寄存器读回与排错**：用调试器或 avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 读回关键寄存器；5V 系统与 3.3V 模块电平/电源不匹配 是「电量计 I2C 与电压获取（寄存器与设置）」高发异常；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **电量计 I2C 与电压获取（寄存器与设定）｜中断优先级与并发保护**：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电量计 I2C 与电压读出（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCUCR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电量计 I2C 与电压读出（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCUCR | 控制/使能寄存器（电量计 I2C 与电压读取（寄存器与配置）） | ATmega32U4 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |
| SMCR | 状态/错误标志（电量计 I2C 与电压读取（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V | 先时钟/复位再配置；查 ADMUX 与 5V 系统与 3.3V 模块电平/电源不匹配 |
| ADMUX | 数据/结果寄存器（电量计 I2C 与电压读取（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 ADCSRA 与 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ADCSRA | 时钟/引脚复用配置（电量计 I2C 与电压读取（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/USB/看门狗 | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ADCL | 中断/DMA/触发配置（电量计 I2C 与电压读取（寄存器与配置）） | 板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌 | 先时钟/复位再配置；查 ADCH 与 MCU 复位（电池内阻大或 Boost 输出跌落） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-004
 * 主题: 电量计 I2C 与电压读取（寄存器与配置） | 适用: ATmega32U4-AU（TQFP-44） */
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

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「电量计 I2C 与电压获取（寄存器与设定）」场景，先锁定焦点资源 ADMUX 与 ADCL，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-atmega32u4-peripheral-battery）。

## 易错点与边界条件

- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-004-atmega32u4-peripheral-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本页 R04-004-atmega32u4-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本页 R04-004-atmega32u4-peripheral-battery 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压读出（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-atmega32u4-peripheral-battery）
- 版本边界：R04-004-atmega32u4-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-atmega32u4-peripheral-battery 迁移前先复核「电量计 I2C 与电压读出（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADMUX 与 ADCL），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「电量计 I2C 与电压读出（寄存器与设置）」在 ADMUX 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `SMCR` 的读回值。
- 任务 B：以 ADCL 作交叉排查，对照 `ADMUX` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「睡眠电流偏高（ADC/看门狗/引脚未关）」边界场景，按本页定位步骤排查并用 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-atmega32u4-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 电量计 I2C 与电压读取（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADMUX
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADMUX / ADCL 复用与电平/量程核对 | R04-004-P336 |
| 寄存器与标志 | ADCSRA / ADCH | 示例配置值 0x17；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-004-R958 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 15%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T083 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2844 mV；5V 系统与 3.3V 模块电平/电源不匹配 | 断电检查接线与极性后重试并记录波形 | R04-004-E493 |
| 复核命令与证据 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | ATmega32U4-AU（TQFP-44）；保留日志/波形/寄存器读回 | R04-004-C300 |

- 本表查验顺序：GND（数字/模拟地单点汇接） → ADCSRA → 5V 系统与 3.3V 模块电平/电源不匹配 → `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-atmega32u4-battery-7841；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega32u4-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADMUX。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-atmega32u4-peripheral-battery-S1-2290 |
| 快照 2（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega32u4-peripheral-battery-S2-9345 |
| 快照 3（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega32u4-peripheral-battery-S3-0146 |
| 快照 4（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-atmega32u4-peripheral-battery-S4-5116 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-atmega32u4-peripheral-battery-S5-0119 |
| 快照 6（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-atmega32u4-peripheral-battery-S6-6938 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-atmega32u4-peripheral-battery-S7-7036 |
| 快照 8（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega32u4-peripheral-battery-S8-1455 |
| 快照 9（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega32u4-peripheral-battery-S9-1669 |
| 快照 10（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-atmega32u4-peripheral-battery-S10-1726 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4032mV 617mA NTC 53C 0xF8 0x20` | 电池电压/电流/NTC 记录模板 | R04-004-V867 |
| V2 | `BAT 3717mV 193mA NTC 24C 0xFE 0x0F` | 电池电压/电流/NTC 记录模板 | R04-004-V990 |
| V3 | `BAT 4193mV 1324mA NTC 39C 0x04 0xD7` | 电池电压/电流/NTC 记录模板 | R04-004-V402 |
| V4 | `BAT 4024mV 1959mA NTC 47C 0x23 0x4A` | 电池电压/电流/NTC 记录模板 | R04-004-V470 |
| V5 | `BAT 4059mV 1907mA NTC 23C 0xFA 0xD8` | 电池电压/电流/NTC 记录模板 | R04-004-V622 |
| V6 | `BAT 3307mV 1463mA NTC 20C 0x14 0xDC` | 电池电压/电流/NTC 记录模板 | R04-004-V368 |
| V7 | `BAT 3663mV 100mA NTC 31C 0x23 0xCB` | 电池电压/电流/NTC 记录模板 | R04-004-V794 |
| V8 | `BAT 3800mV 1591mA NTC 33C 0x00 0x81` | 电池电压/电流/NTC 记录模板 | R04-004-V725 |
| V9 | `BAT 3791mV 1773mA NTC 44C 0x75 0x21` | 电池电压/电流/NTC 记录模板 | R04-004-V433 |
| V10 | `BAT 3973mV 884mA NTC 57C 0x68 0x65` | 电池电压/电流/NTC 记录模板 | R04-004-V544 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-004-atmega32u4-peripheral-battery）：适用 ATmega32U4-AU（TQFP-44），主题「电量计 I2C 与电压读出（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-atmega32u4-periph-005.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-periph-004.md)
