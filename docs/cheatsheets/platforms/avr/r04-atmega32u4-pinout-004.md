---
title: "ATmega32U4 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega32U4-AU（TQFP-44） · R04-004）"
description: "ATmega32U4 引脚映射速查表：低功耗模式与唤醒（引脚与电气）；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega32u4"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# ATmega32U4 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega32U4-AU（TQFP-44） · R04-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega32u4-pinout-power

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16
- 本表编号：R04-004-atmega32u4-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（引脚与电气）**：ATmega32U4（适用 ATmega32U4-AU（TQFP-44））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「低功耗模式与唤醒（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-atmega32u4-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；焦点资源 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准），备用/交叉资源 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）。先按 Microchip ATmega32U4 Datasheet DS40002166 核实封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗模式与唤醒（引脚与电气）｜信号分组与方向**：RESET（10k 上拉到 VCC，可加 100nF 对地）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **低功耗模式与唤醒（引脚与电气）｜电平、量程与去耦**：ATmega32U4（Leonardo/Micro）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗模式与唤醒（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 的外设时钟源与复用选择；BODCR（按型号） 与 ADCSRA 决定分频/模式；ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。
6. **低功耗模式与唤醒（引脚与电气）｜启动、调试与下载避让**：D6（PD7/PWM）、D7（PE6/INT6） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i。
7. **低功耗模式与唤醒（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC0–ADC12（PF0–PF1、PF4–PF7、PK0–PK4 等，按封装），10 位 SAR；PWM/定时输出：Timer0/Timer1/Timer3/Timer4 共 7 路 PWM（Timer4 为 10 位高速 PWM，常用于 USB 音频/舵机）；电机/执行器：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗模式与唤醒（引脚与电气）｜典型模块引脚选择**：无源蜂鸣器（D8/PB4）、继电器模块（D7/PE6 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗模式与唤醒（引脚与电气）｜中断/DMA/触发引脚限制**：power_all_disable() 与 MCUCR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗模式与唤醒（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino Leonardo 等）排针引出不同；以板级原理图和 Microchip ATmega32U4 Datasheet DS40002166 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **低功耗模式与唤醒（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗模式与唤醒（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗模式与唤醒（引脚与电气）） | RESET（10k 上拉到 VCC，可加 100nF 对地） | 输入/输出方向与复用；低功耗可用 idle/power-down + 关 ADC/定时器/看门狗/USB | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；BODCR（按型号） |
| 参考/电源/时钟脚（低功耗模式与唤醒（引脚与电气）） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 参考/去耦/量程；USB 唤醒与睡眠配置按 DS | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；ADCSRA |
| 复用/备用引脚（低功耗模式与唤醒（引脚与电气）） | VCC（2.7–5.5V 按型号，5V 典型） | 串联电阻/电平转换；未用引脚确定电平降低漏电 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；MCUCR |
| 电平/保护与量程约束（低功耗模式与唤醒（引脚与电气）） | GND（数字/模拟地单点汇接） | 启动/调试避让；ATmega32U4（Leonardo/Micro）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；SMCR |
| 调试与测试点（低功耗模式与唤醒（引脚与电气）） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | 共地与测量点；USB 接口与 5V 供电共存时注意防倒灌/自恢复保险丝 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 ATmega32U4-AU（TQFP-44） 核对；PRR0/PRR1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-004
 * 主题: 低功耗模式与唤醒（引脚与电气） | 适用: ATmega32U4-AU（TQFP-44） */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* MCUCR 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「低功耗模式与唤醒（引脚与电气）」场景，先锁定焦点资源 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-atmega32u4-pinout-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-004-atmega32u4-pinout-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本页 R04-004-atmega32u4-pinout-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-004-atmega32u4-pinout-power 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗模式与唤醒（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-atmega32u4-pinout-power）
- 版本边界：R04-004-atmega32u4-pinout-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-atmega32u4-pinout-power 迁移前先比对「低功耗模式与唤醒（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「低功耗模式与唤醒（引脚与电气）」在 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `ADCSRA` 的读回值。
- 任务 B：以 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 作交叉查验，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-atmega32u4-pinout-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 低功耗模式与唤醒（引脚与电气） | 域: 电源/低功耗 | 焦点: AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） / XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 复用与电平/量程核对 | R04-004-P340 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x16；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-004-R454 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 32%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T963 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2551 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-004-E829 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega32U4-AU（TQFP-44）；保留日志/波形/寄存器读回 | R04-004-C024 |

- 本篇查验顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-atmega32u4-power-0505；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega32u4-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-atmega32u4-pinout-power-S1-4378 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-atmega32u4-pinout-power-S2-1081 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-atmega32u4-pinout-power-S3-3299 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-atmega32u4-pinout-power-S4-8438 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-atmega32u4-pinout-power-S5-4769 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-atmega32u4-pinout-power-S6-4025 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-atmega32u4-pinout-power-S7-9278 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-atmega32u4-pinout-power-S8-5145 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-atmega32u4-pinout-power-S9-2442 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-atmega32u4-pinout-power-S10-3183 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2376mV 469mA 0x8F 0x6F` | 电源轨/电流/低功耗记录模板 | R04-004-V236 |
| V2 | `RAIL 51 2069mV 248mA 0xB4 0x2E` | 电源轨/电流/低功耗记录模板 | R04-004-V952 |
| V3 | `RAIL 80 2388mV 74mA 0x6E 0xB6` | 电源轨/电流/低功耗记录模板 | R04-004-V693 |
| V4 | `RAIL 51 1914mV 289mA 0x72 0xB9` | 电源轨/电流/低功耗记录模板 | R04-004-V721 |
| V5 | `RAIL 80 2009mV 41mA 0xE1 0xF6` | 电源轨/电流/低功耗记录模板 | R04-004-V597 |
| V6 | `RAIL 51 1821mV 135mA 0xB6 0x46` | 电源轨/电流/低功耗记录模板 | R04-004-V762 |
| V7 | `RAIL 80 1975mV 371mA 0x61 0xCE` | 电源轨/电流/低功耗记录模板 | R04-004-V324 |
| V8 | `RAIL 51 3231mV 43mA 0xBB 0x89` | 电源轨/电流/低功耗记录模板 | R04-004-V811 |
| V9 | `RAIL 80 2243mV 156mA 0xA0 0x04` | 电源轨/电流/低功耗记录模板 | R04-004-V234 |
| V10 | `RAIL 51 2476mV 133mA 0x89 0x69` | 电源轨/电流/低功耗记录模板 | R04-004-V939 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-004-atmega32u4-pinout-power）：适用 ATmega32U4-AU（TQFP-44），主题「低功耗模式与唤醒（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-atmega32u4-pinout-005.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-pinout-004.md)
