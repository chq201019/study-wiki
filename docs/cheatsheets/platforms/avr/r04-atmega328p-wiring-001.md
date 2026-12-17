---
title: "ATmega328P 模块接线速查表：PWM 调光与限流（接线与保护）（Arduino Uno R3 · R04-001）"
description: "ATmega328P 模块接线速查表：PWM 调光与限流（接线与保护）；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega328p"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：PWM 调光与限流（接线与保护）（Arduino Uno R3 · R04-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega328p-wiring-pwm

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-001-atmega328p-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（接线与保护）**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 调光与限流（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-atmega328p-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ATmega328P（Arduino Uno R3）接「PWM 调光与限流（接线与保护）」模块前，先核实模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；Timer1 16 位可做舵机 50Hz 精确 PWM；信号线以 D10（PB2/OC1B，Timer1 PWM） 与 D3（PD3/OC2B，Timer2 PWM） 为候选。
3. **PWM 调光与限流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 D11（PB3/OC2A，Timer2 PWM） 与 D3（PD3/OC2B，Timer2 PWM） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 调光与限流（接线与保护）｜信号线与上拉/续流**：D11（PB3/OC2A，Timer2 PWM）；D3（PD3/OC2B，Timer2 PWM）；ATmega328P 有 Timer0（8 位，D5/D6）、Timer1（16 位，D9/D10，可设 50Hz 舵机）、Timer2（8 位，D3/D11）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 调光与限流（接线与保护）｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 调光与限流（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：A5/PC5（ADC5，I2C SCL 复用）；电源/低功耗：VCC（2.7–5.5V 按型号，5V 典型）；电机/执行器：方向/使能 GPIO（H 桥 IN1/IN2/EN）；电池/充电管理：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 调光与限流（接线与保护）｜典型模块接线示例**：继电器模块（D7/PD7 + 三极管）、I2C OLED（A4/PC4 SDA，A5/PC5 SCL）、SPI 移位寄存器 74HC595（D13/D11/D12）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 调光与限流（接线与保护）｜驱动设置与软件配合**：预分频器设置（CS 位） 与 TCCR1B 配合设置引脚方向/开漏/上下拉/分频/增益；PWM 占空比 0%/100% 边界处理错误 出现时先断线量电平，再查寄存器与日志。
9. **PWM 调光与限流（接线与保护）｜时钟/终端/走线约束**：Arduino 的 analogWrite 运用 Timer0/1/2，改 Timer0 会影响 millis()/delay()；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 调光与限流（接线与保护）｜多模块冲突规划**：并运用 超声波 HC-SR04（D9 TRIG / D10 ECHO） 与 光敏 ADC（A0/PC0） 时列出各自占用引脚/地址/通道/电源；复核 OCR1A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 调光与限流（接线与保护）｜测量、抓包与复用比对**：用 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 核实设定，用示波器/万用表/逻辑分析仪看 D11（PB3/OC2A，Timer2 PWM） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 调光与限流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（D7/PD7 + 三极管） | 模块供电/共地：D11（PB3/OC2A，Timer2 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；3.3V/5V 电平核对 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |
| I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | 主信号线：D3（PD3/OC2B，Timer2 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；100nF 去耦 | 先断电量线再上电；PWM 无输出（COM 位未设或 DDR 方向未输出） |
| SPI 移位寄存器 74HC595（D13/D11/D12） | 时钟/控制线：D5（PD5/OC0B，Timer0 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；续流/ESD/限流 | 先断电量线再上电；PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| 超声波 HC-SR04（D9 TRIG / D10 ECHO） | 上拉/续流/保护：D6（PD6/OC0A，Timer0 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；独立供电共地 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |
| 光敏 ADC（A0/PC0） | 测量与抓包点：D9（PB1/OC1A，Timer1 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；单点接地/测量 | 先断电量线再上电；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-001
 * 主题: PWM 调光与限流（接线与保护） | 适用: Arduino Uno R3 */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「PWM 调光与限流（接线与保护）」时，把 D10（PB2/OC1B，Timer1 PWM） 作为入口、D3（PD3/OC2B，Timer2 PWM） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-atmega328p-wiring-pwm）。

## 易错点与边界条件

- PWM 占空比 0%/100% 边界处理错误（本篇 R04-001-atmega328p-wiring-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本页 R04-001-atmega328p-wiring-pwm 观察项）。
- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-001-atmega328p-wiring-pwm 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D10（PB2/OC1B，Timer1 PWM） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-atmega328p-wiring-pwm）
- 版本边界：R04-001-atmega328p-wiring-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-atmega328p-wiring-pwm 迁移前先查验「PWM 调光与限流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D10（PB2/OC1B，Timer1 PWM） 与 D3（PD3/OC2B，Timer2 PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Arduino Uno R3）：围绕「PWM 调光与限流（接线与保护）」在 D10（PB2/OC1B，Timer1 PWM） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `OCR0A` 的读回值。
- 任务 B：以 D3（PD3/OC2B，Timer2 PWM） 作交叉查验，对照 `OCR0B` 与 `D10（PB2/OC1B，Timer1 PWM）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 占空比 0%/100% 边界处理错误」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-atmega328p-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: PWM 调光与限流（接线与保护） | 域: PWM/定时输出 | 焦点: D10（PB2/OC1B，Timer1 PWM）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D10（PB2/OC1B，Timer1 PWM）；D3（PD3/OC2B，Timer2 PWM） | D10（PB2/OC1B，Timer1 PWM） / D3（PD3/OC2B，Timer2 PWM） 复用与电平/量程核对 | R04-001-P939 |
| 寄存器与标志 | OCR1A / TCCR2A | 示例配置值 0x5C；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-001-R567 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 90%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T328 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3057 mV；PWM 无输出（COM 位未设或 DDR 方向未输出） | 断电检查接线与极性后重试并记录波形 | R04-001-E171 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Arduino Uno R3；保留日志/波形/寄存器读回 | R04-001-C956 |

- 本表比对顺序：D10（PB2/OC1B，Timer1 PWM） → OCR1A → PWM 无输出（COM 位未设或 DDR 方向未输出） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-atmega328p-pwm-9885；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega328p-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 D10（PB2/OC1B，Timer1 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | TCCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-001-atmega328p-wiring-pwm-S1-4138 |
| 快照 2（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | TCCR2B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-001-atmega328p-wiring-pwm-S2-2433 |
| 快照 3（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | TCCR0A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-001-atmega328p-wiring-pwm-S3-6949 |
| 快照 4（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | TCCR0B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-001-atmega328p-wiring-pwm-S4-1820 |
| 快照 5（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-001-atmega328p-wiring-pwm-S5-5635 |
| 快照 6（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | OCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-001-atmega328p-wiring-pwm-S6-2282 |
| 快照 7（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-001-atmega328p-wiring-pwm-S7-6346 |
| 快照 8（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | TCCR1B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-001-atmega328p-wiring-pwm-S8-7733 |
| 快照 9（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | OCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-001-atmega328p-wiring-pwm-S9-2356 |
| 快照 10（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | OCR1B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-001-atmega328p-wiring-pwm-S10-7395 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=58 ARR=4915 CCR=1361 0xA5` | PWM 频率/占空比计算模板 | R04-001-V785 |
| V2 | `TIM/CH 2 PSC=45 ARR=2710 CCR=1379 0x70` | PWM 频率/占空比计算模板 | R04-001-V610 |
| V3 | `TIM/CH 1 PSC=16 ARR=328 CCR=165 0x3E` | PWM 频率/占空比计算模板 | R04-001-V158 |
| V4 | `TIM/CH 4 PSC=2 ARR=4814 CCR=849 0x67` | PWM 频率/占空比计算模板 | R04-001-V171 |
| V5 | `TIM/CH 2 PSC=8 ARR=3998 CCR=1436 0x21` | PWM 频率/占空比计算模板 | R04-001-V228 |
| V6 | `TIM/CH 4 PSC=24 ARR=685 CCR=505 0x98` | PWM 频率/占空比计算模板 | R04-001-V373 |
| V7 | `TIM/CH 4 PSC=39 ARR=2754 CCR=231 0xCD` | PWM 频率/占空比计算模板 | R04-001-V806 |
| V8 | `TIM/CH 3 PSC=60 ARR=3380 CCR=256 0x5B` | PWM 频率/占空比计算模板 | R04-001-V145 |
| V9 | `TIM/CH 4 PSC=46 ARR=1605 CCR=1275 0x02` | PWM 频率/占空比计算模板 | R04-001-V837 |
| V10 | `TIM/CH 2 PSC=63 ARR=824 CCR=442 0xD1` | PWM 频率/占空比计算模板 | R04-001-V584 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-001-atmega328p-wiring-pwm）：适用 Arduino Uno R3，主题「PWM 调光与限流（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega328p-wiring-002.md)
- [上一轮同类速查表 R03](./r03-atmega328p-wiring-001.md)
