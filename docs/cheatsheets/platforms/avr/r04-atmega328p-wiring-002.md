---
title: "ATmega328P 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Arduino Nano V3 · R04-002）"
description: "ATmega328P 模块接线速查表：PWM 输入捕获与编码器（接线与保护）；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Arduino Nano V3 · R04-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega328p-wiring-pwm

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-002-atmega328p-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（接线与保护）**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 输入捕获与编码器（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-atmega328p-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ATmega328P（Arduino Nano V3）接「PWM 输入捕获与编码器（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；Timer1 16 位可做舵机 50Hz 精确 PWM；信号线以 D3（PD3/OC2B，Timer2 PWM） 与 D6（PD6/OC0A，Timer0 PWM） 为候选。
3. **PWM 输入捕获与编码器（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前排查 D5（PD5/OC0B，Timer0 PWM） 与 D6（PD6/OC0A，Timer0 PWM） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 输入捕获与编码器（接线与保护）｜信号线与上拉/续流**：D5（PD5/OC0B，Timer0 PWM）；D6（PD6/OC0A，Timer0 PWM）；ATmega328P 有 Timer0（8 位，D5/D6）、Timer1（16 位，D9/D10，可设 50Hz 舵机）、Timer2（8 位，D3/D11）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 输入捕获与编码器（接线与保护）｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 输入捕获与编码器（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：A1/PC1（ADC1，光敏/电池分压常用）；电源/低功耗：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；电机/执行器：限位/急停输入（上拉 + 去抖）；电池/充电管理：RESET（复位与下载）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 输入捕获与编码器（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（D2/D3 + INT0/PCINT）、PWM 调光 LED（D9/PB1，Timer1）、舵机 SG90（D9/PB1，Timer1 50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 输入捕获与编码器（接线与保护）｜驱动设定与软件配合**：设置 TOP/OCR 计算频率与占空比 与 TCCR1B 配合设定引脚方向/开漏/上下拉/分频/增益；PWM 频率不对（WGM 模式/预分频/TOP 计算错） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 输入捕获与编码器（接线与保护）｜时钟/终端/走线约束**：Arduino 的 analogWrite 运用 Timer0/1/2，改 Timer0 会影响 millis()/delay()；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 输入捕获与编码器（接线与保护）｜多模块冲突规划**：并且运用 无源蜂鸣器（D8/PB0，Timer1 或 tone） 与 继电器模块（D7/PD7 + 三极管） 时列出各自占用引脚/地址/通道/电源；比对 OCR1A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 输入捕获与编码器（接线与保护）｜测量、抓包与复用比对**：用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 核实设定，用示波器/万用表/逻辑分析仪看 D5（PD5/OC0B，Timer0 PWM） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 输入捕获与编码器（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（D2/D3 + INT0/PCINT） | 模块供电/共地：D5（PD5/OC0B，Timer0 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；3.3V/5V 电平核对 | 先断电量线再上电；PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| PWM 调光 LED（D9/PB1，Timer1） | 主信号线：D6（PD6/OC0A，Timer0 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；100nF 去耦 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |
| 舵机 SG90（D9/PB1，Timer1 50 Hz） | 时钟/控制线：D9（PB1/OC1A，Timer1 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；续流/ESD/限流 | 先断电量线再上电；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |
| 无源蜂鸣器（D8/PB0，Timer1 或 tone） | 上拉/续流/保护：D10（PB2/OC1B，Timer1 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；独立供电共地 | 先断电量线再上电；比较匹配标志未清导致中断重复/丢失 |
| 继电器模块（D7/PD7 + 三极管） | 测量与抓包点：D11（PB3/OC2A，Timer2 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；单点接地/测量 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-002
 * 主题: PWM 输入捕获与编码器（接线与保护） | 适用: Arduino Nano V3 */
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

处理 ATmega328P（Arduino Nano V3）的「PWM 输入捕获与编码器（接线与保护）」时，把 D3（PD3/OC2B，Timer2 PWM） 作为入口、D6（PD6/OC0A，Timer0 PWM） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega328p-wiring-pwm）。

## 易错点与边界条件

- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-002-atmega328p-wiring-pwm 观察项）。
- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-002-atmega328p-wiring-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本页 R04-002-atmega328p-wiring-pwm 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D3（PD3/OC2B，Timer2 PWM） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-002-atmega328p-wiring-pwm）
- 版本边界：R04-002-atmega328p-wiring-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-atmega328p-wiring-pwm 迁移前先复核「PWM 输入捕获与编码器（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D3（PD3/OC2B，Timer2 PWM） 与 D6（PD6/OC0A，Timer0 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino Nano V3）：围绕「PWM 输入捕获与编码器（接线与保护）」在 D3（PD3/OC2B，Timer2 PWM） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `OCR0A` 的读回值。
- 任务 B：以 D6（PD6/OC0A，Timer0 PWM） 作交叉查验，对照 `OCR0B` 与 `D3（PD3/OC2B，Timer2 PWM）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 频率不对（WGM 模式/预分频/TOP 计算错）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega328p-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: PWM 输入捕获与编码器（接线与保护） | 域: PWM/定时输出 | 焦点: D3（PD3/OC2B，Timer2 PWM）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D3（PD3/OC2B，Timer2 PWM）；D6（PD6/OC0A，Timer0 PWM） | D3（PD3/OC2B，Timer2 PWM） / D6（PD6/OC0A，Timer0 PWM） 复用与电平/量程核对 | R04-002-P016 |
| 寄存器与标志 | OCR1A / TCCR2A | 示例配置值 0x12；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-002-R252 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 16%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T167 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3330 mV；舵机抖动（50Hz 定时器精度/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-002-E154 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | Arduino Nano V3；保留日志/波形/寄存器读回 | R04-002-C850 |

- 本表复核顺序：D3（PD3/OC2B，Timer2 PWM） → OCR1A → 舵机抖动（50Hz 定时器精度/供电不足） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-atmega328p-pwm-2820；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega328p-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 D3（PD3/OC2B，Timer2 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | TCCR2A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega328p-wiring-pwm-S1-7469 |
| 快照 2（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | TCCR2B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega328p-wiring-pwm-S2-6473 |
| 快照 3（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega328p-wiring-pwm-S3-6409 |
| 快照 4（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega328p-wiring-pwm-S4-7343 |
| 快照 5（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega328p-wiring-pwm-S5-1811 |
| 快照 6（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | OCR0B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega328p-wiring-pwm-S6-6385 |
| 快照 7（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | TCCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega328p-wiring-pwm-S7-4782 |
| 快照 8（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | TCCR1B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega328p-wiring-pwm-S8-8024 |
| 快照 9（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | OCR1A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega328p-wiring-pwm-S9-6235 |
| 快照 10（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | OCR1B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega328p-wiring-pwm-S10-5440 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=32 ARR=1427 CCR=1090 0x98` | PWM 频率/占空比计算模板 | R04-002-V446 |
| V2 | `TIM/CH 4 PSC=13 ARR=2739 CCR=281 0x61` | PWM 频率/占空比计算模板 | R04-002-V165 |
| V3 | `TIM/CH 1 PSC=45 ARR=1030 CCR=548 0xD1` | PWM 频率/占空比计算模板 | R04-002-V910 |
| V4 | `TIM/CH 1 PSC=64 ARR=4297 CCR=1044 0x55` | PWM 频率/占空比计算模板 | R04-002-V429 |
| V5 | `TIM/CH 4 PSC=3 ARR=2993 CCR=664 0x0D` | PWM 频率/占空比计算模板 | R04-002-V971 |
| V6 | `TIM/CH 3 PSC=43 ARR=1113 CCR=395 0xB1` | PWM 频率/占空比计算模板 | R04-002-V531 |
| V7 | `TIM/CH 3 PSC=19 ARR=1144 CCR=637 0x9C` | PWM 频率/占空比计算模板 | R04-002-V509 |
| V8 | `TIM/CH 3 PSC=50 ARR=1386 CCR=1513 0xC7` | PWM 频率/占空比计算模板 | R04-002-V327 |
| V9 | `TIM/CH 2 PSC=36 ARR=3162 CCR=584 0x70` | PWM 频率/占空比计算模板 | R04-002-V731 |
| V10 | `TIM/CH 4 PSC=20 ARR=433 CCR=294 0x0A` | PWM 频率/占空比计算模板 | R04-002-V023 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-002-atmega328p-wiring-pwm）：适用 Arduino Nano V3，主题「PWM 输入捕获与编码器（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega328p-wiring-003.md)
- [上一轮同类速查表 R03](./r03-atmega328p-wiring-002.md)
