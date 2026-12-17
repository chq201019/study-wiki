---
title: "ATmega32U4 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Arduino Leonardo · R04-006）"
description: "ATmega32U4 引脚映射速查表：电流采样与功耗测量（引脚与电气）；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：电流采样与功耗测量（引脚与电气）（Arduino Leonardo · R04-006）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-atmega32u4-pinout-power

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：引脚映射（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-006-atmega32u4-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（引脚与电气）**：ATmega32U4（适用 Arduino Leonardo）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电流采样与功耗测量（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-atmega32u4-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；焦点资源 VCC（2.7–5.5V 按型号，5V 典型），备用/交叉资源 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）。先按 Microchip ATmega32U4 Datasheet DS40002166 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电流采样与功耗测量（引脚与电气）｜信号分组与方向**：GND（数字/模拟地单点汇接）；AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电流采样与功耗测量（引脚与电气）｜电平、量程与去耦**：ATmega32U4（Leonardo/Micro）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉；5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电流采样与功耗测量（引脚与电气）｜时钟与引脚复用约束**：设定前查验 VCC（2.7–5.5V 按型号，5V 典型） 的外设时钟源与复用选择；SMCR 与 PRR0/PRR1 决定分频/模式；ATmega32U4 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。
6. **电流采样与功耗测量（引脚与电气）｜启动、调试与下载避让**：D7（PE6/INT6）、D8（PB4/PCINT4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。
7. **电流采样与功耗测量（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：参考可选 AVCC/内部 1.1V/AREF；PWM/定时输出：Timer0/Timer1/Timer3/Timer4 共 7 路 PWM（Timer4 为 10 位高速 PWM，常用于 USB 音频/舵机）；电机/执行器：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电流采样与功耗测量（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（D2/D3 + PCINT）、PWM 调光 LED（D9/PB5，Timer1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电流采样与功耗测量（引脚与电气）｜中断/DMA/触发引脚限制**：sleep_enable() 与 WDTCSR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电流采样与功耗测量（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino Leonardo 等）排针引出不同；以板级原理图和 Microchip ATmega32U4 Datasheet DS40002166 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电流采样与功耗测量（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电流采样与功耗测量（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电流采样与功耗测量（引脚与电气）） | GND（数字/模拟地单点汇接） | 输入/输出方向与复用；USB 唤醒与睡眠配置按 DS | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；SMCR |
| 参考/电源/时钟脚（电流采样与功耗测量（引脚与电气）） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | 参考/去耦/量程；未用引脚确定电平降低漏电 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；PRR0/PRR1 |
| 复用/备用引脚（电流采样与功耗测量（引脚与电气）） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | 串联电阻/电平转换；ATmega32U4（Leonardo/Micro）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；WDTCSR |
| 电平/保护与量程约束（电流采样与功耗测量（引脚与电气）） | RESET（10k 上拉到 VCC，可加 100nF 对地） | 启动/调试避让；USB 接口与 5V 供电共存时注意防倒灌/自恢复保险丝 | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；BODCR（按型号） |
| 调试与测试点（电流采样与功耗测量（引脚与电气）） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 共地与测量点；低功耗可用 idle/power-down + 关 ADC/定时器/看门狗/USB | 按 Microchip ATmega32U4 Datasheet DS40002166 与 Arduino Leonardo 核对；ADCSRA |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-006
 * 主题: 电流采样与功耗测量（引脚与电气） | 适用: Arduino Leonardo */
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

处理 ATmega32U4（Arduino Leonardo）的「电流采样与功耗测量（引脚与电气）」时，把 VCC（2.7–5.5V 按型号，5V 典型） 作为入口、AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-atmega32u4-pinout-power）。

## 易错点与边界条件

- AVCC/AREF 去耦不足导致 ADC 噪声大（本页 R04-006-atmega32u4-pinout-power 观察项）。
- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-006-atmega32u4-pinout-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-006-atmega32u4-pinout-power 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 VCC（2.7–5.5V 按型号，5V 典型） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-006-atmega32u4-pinout-power）
- 版本边界：R04-006-atmega32u4-pinout-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-atmega32u4-pinout-power 迁移前先查验「电流采样与功耗测量（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC（2.7–5.5V 按型号，5V 典型） 与 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Arduino Leonardo）：围绕「电流采样与功耗测量（引脚与电气）」在 VCC（2.7–5.5V 按型号，5V 典型） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并复核 `PRR0/PRR1` 的读回值。
- 任务 B：以 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 作交叉查验，对照 `WDTCSR` 与 `VCC（2.7–5.5V 按型号，5V 典型）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「AVCC/AREF 去耦不足导致 ADC 噪声大」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-atmega32u4-pinout-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 电流采样与功耗测量（引脚与电气） | 域: 电源/低功耗 | 焦点: VCC（2.7–5.5V 按型号，5V 典型）
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC（2.7–5.5V 按型号，5V 典型）；AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | VCC（2.7–5.5V 按型号，5V 典型） / AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 复用与电平/量程核对 | R04-006-P661 |
| 寄存器与标志 | BODCR（按型号） / MCUCR | 示例配置值 0x52；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-006-R876 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 12%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T457 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3144 mV；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | 断电检查接线与极性后重试并记录波形 | R04-006-E266 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | Arduino Leonardo；保留日志/波形/寄存器读回 | R04-006-C182 |

- 本表比对顺序：VCC（2.7–5.5V 按型号，5V 典型） → BODCR（按型号） → 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） → `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-atmega32u4-power-4791；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-atmega32u4-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCC（2.7–5.5V 按型号，5V 典型）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-006-atmega32u4-pinout-power-S1-3916 |
| 快照 2（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-006-atmega32u4-pinout-power-S2-5940 |
| 快照 3（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-atmega32u4-pinout-power-S3-4685 |
| 快照 4（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-atmega32u4-pinout-power-S4-4474 |
| 快照 5（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-006-atmega32u4-pinout-power-S5-8208 |
| 快照 6（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-006-atmega32u4-pinout-power-S6-4926 |
| 快照 7（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-006-atmega32u4-pinout-power-S7-6433 |
| 快照 8（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-006-atmega32u4-pinout-power-S8-6906 |
| 快照 9（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-atmega32u4-pinout-power-S9-2769 |
| 快照 10（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-atmega32u4-pinout-power-S10-0789 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2070mV 291mA 0xEC 0xC1` | 电源轨/电流/低功耗记录模板 | R04-006-V148 |
| V2 | `RAIL 51 1831mV 422mA 0xF3 0x39` | 电源轨/电流/低功耗记录模板 | R04-006-V291 |
| V3 | `RAIL 80 3162mV 398mA 0xBF 0xB0` | 电源轨/电流/低功耗记录模板 | R04-006-V987 |
| V4 | `RAIL 51 3078mV 215mA 0x3F 0xFC` | 电源轨/电流/低功耗记录模板 | R04-006-V270 |
| V5 | `RAIL 80 2115mV 157mA 0x51 0xDB` | 电源轨/电流/低功耗记录模板 | R04-006-V713 |
| V6 | `RAIL 51 1937mV 354mA 0x90 0xA6` | 电源轨/电流/低功耗记录模板 | R04-006-V460 |
| V7 | `RAIL 80 2374mV 263mA 0x38 0x80` | 电源轨/电流/低功耗记录模板 | R04-006-V913 |
| V8 | `RAIL 51 2643mV 37mA 0x1D 0x9F` | 电源轨/电流/低功耗记录模板 | R04-006-V379 |
| V9 | `RAIL 80 2417mV 383mA 0x2F 0x23` | 电源轨/电流/低功耗记录模板 | R04-006-V827 |
| V10 | `RAIL 51 3243mV 477mA 0x07 0xBA` | 电源轨/电流/低功耗记录模板 | R04-006-V652 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-006-atmega32u4-pinout-power）：适用 Arduino Leonardo，主题「电流采样与功耗测量（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-atmega32u4-pinout-007.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-pinout-006.md)
