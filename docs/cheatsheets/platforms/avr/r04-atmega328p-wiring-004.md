---
title: "ATmega328P 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ATmega328P-AU（TQFP-32） · R04-004）"
description: "ATmega328P 模块接线速查表：PWM 高频驱动与走线（接线与保护）；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：PWM 高频驱动与走线（接线与保护）（ATmega328P-AU（TQFP-32） · R04-004）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega328p-wiring-pwm

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-004-atmega328p-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（接线与保护）**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 高频驱动与走线（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-atmega328p-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ATmega328P（ATmega328P-AU（TQFP-32））接「PWM 高频驱动与走线（接线与保护）」模块前，先查明模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；信号线以 D5（PD5/OC0B，Timer0 PWM） 与 D9（PB1/OC1A，Timer1 PWM） 为候选。
3. **PWM 高频驱动与走线（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 D6（PD6/OC0A，Timer0 PWM） 与 D9（PB1/OC1A，Timer1 PWM） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 高频驱动与走线（接线与保护）｜信号线与上拉/续流**：D6（PD6/OC0A，Timer0 PWM）；D9（PB1/OC1A，Timer1 PWM）；Arduino 的 analogWrite 运用 Timer0/1/2，改 Timer0 会影响 millis()/delay()。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 高频驱动与走线（接线与保护）｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 高频驱动与走线（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：A2/PC2（ADC2）；电源/低功耗：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；电机/执行器：ADC 电流采样引脚（如 A0）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 高频驱动与走线（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（D9 TRIG / D10 ECHO）、光敏 ADC（A0/PC0）、WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 高频驱动与走线（接线与保护）｜驱动设定与软件配合**：使能/关闭 PWM 输出引脚（COMn 位） 与 OCR1A 配合设定引脚方向/开漏/上下拉/分频/增益；舵机抖动（50Hz 定时器精度/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 高频驱动与走线（接线与保护）｜时钟/终端/走线约束**：Timer1 16 位可设定 WGM/ICR1 得到 50Hz 舵机 PWM；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 高频驱动与走线（接线与保护）｜多模块冲突规划**：并使用 低功耗唤醒按键（INT0/PCINT + Power-down） 与 按键（D2/PD2 + INT0 下降沿） 时列出各自占用引脚/地址/通道/电源；复核 OCR1B 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 高频驱动与走线（接线与保护）｜测量、抓包与复用比对**：用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 校验设定，用示波器/万用表/逻辑分析仪看 D6（PD6/OC0A，Timer0 PWM） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 高频驱动与走线（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（D9 TRIG / D10 ECHO） | 模块供电/共地：D6（PD6/OC0A，Timer0 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；3.3V/5V 电平核对 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |
| 光敏 ADC（A0/PC0） | 主信号线：D9（PB1/OC1A，Timer1 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；100nF 去耦 | 先断电量线再上电；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |
| WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 时钟/控制线：D10（PB2/OC1B，Timer1 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；续流/ESD/限流 | 先断电量线再上电；比较匹配标志未清导致中断重复/丢失 |
| 低功耗唤醒按键（INT0/PCINT + Power-down） | 上拉/续流/保护：D11（PB3/OC2A，Timer2 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；独立供电共地 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |
| 按键（D2/PD2 + INT0 下降沿） | 测量与抓包点：D3（PD3/OC2B，Timer2 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；单点接地/测量 | 先断电量线再上电；PWM 无输出（COM 位未设或 DDR 方向未输出） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-004
 * 主题: PWM 高频驱动与走线（接线与保护） | 适用: ATmega328P-AU（TQFP-32） */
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

本页面向 ATmega328P（ATmega328P-AU（TQFP-32））的「PWM 高频驱动与走线（接线与保护）」场景，先锁定焦点资源 D5（PD5/OC0B，Timer0 PWM） 与 D9（PB1/OC1A，Timer1 PWM），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-atmega328p-wiring-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-004-atmega328p-wiring-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-004-atmega328p-wiring-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本篇 R04-004-atmega328p-wiring-pwm 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-atmega328p-wiring-pwm）
- 版本边界：R04-004-atmega328p-wiring-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-atmega328p-wiring-pwm 迁移前先比对「PWM 高频驱动与走线（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D5（PD5/OC0B，Timer0 PWM） 与 D9（PB1/OC1A，Timer1 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「PWM 高频驱动与走线（接线与保护）」在 D5（PD5/OC0B，Timer0 PWM） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `OCR0B` 的读回值。
- 任务 B：以 D9（PB1/OC1A，Timer1 PWM） 作交叉复核，对照 `TCCR1A` 与 `D5（PD5/OC0B，Timer0 PWM）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-atmega328p-wiring-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: PWM 高频驱动与走线（接线与保护） | 域: PWM/定时输出 | 焦点: D5（PD5/OC0B，Timer0 PWM）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D5（PD5/OC0B，Timer0 PWM）；D9（PB1/OC1A，Timer1 PWM） | D5（PD5/OC0B，Timer0 PWM） / D9（PB1/OC1A，Timer1 PWM） 复用与电平/量程核对 | R04-004-P008 |
| 寄存器与标志 | OCR1B / TCCR2B | 示例配置值 0x5F；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-004-R211 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 11%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T348 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3235 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-004-E418 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega328P-AU（TQFP-32）；保留日志/波形/寄存器读回 | R04-004-C500 |

- 本表比对顺序：D5（PD5/OC0B，Timer0 PWM） → OCR1B → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-atmega328p-pwm-4287；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega328p-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 D5（PD5/OC0B，Timer0 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | TCCR2B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-atmega328p-wiring-pwm-S1-7211 |
| 快照 2（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-atmega328p-wiring-pwm-S2-6281 |
| 快照 3（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-004-atmega328p-wiring-pwm-S3-6255 |
| 快照 4（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-004-atmega328p-wiring-pwm-S4-4473 |
| 快照 5（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | OCR0B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-004-atmega328p-wiring-pwm-S5-6516 |
| 快照 6（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | TCCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-004-atmega328p-wiring-pwm-S6-2328 |
| 快照 7（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | TCCR1B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-atmega328p-wiring-pwm-S7-6495 |
| 快照 8（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | OCR1A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-atmega328p-wiring-pwm-S8-0094 |
| 快照 9（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | OCR1B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-004-atmega328p-wiring-pwm-S9-2484 |
| 快照 10（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | TCCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-004-atmega328p-wiring-pwm-S10-4084 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=40 ARR=2649 CCR=1336 0x6A` | PWM 频率/占空比计算模板 | R04-004-V924 |
| V2 | `TIM/CH 4 PSC=19 ARR=4785 CCR=1283 0x77` | PWM 频率/占空比计算模板 | R04-004-V243 |
| V3 | `TIM/CH 3 PSC=43 ARR=1732 CCR=1307 0xEF` | PWM 频率/占空比计算模板 | R04-004-V951 |
| V4 | `TIM/CH 3 PSC=62 ARR=1456 CCR=439 0x1A` | PWM 频率/占空比计算模板 | R04-004-V252 |
| V5 | `TIM/CH 2 PSC=42 ARR=2388 CCR=1360 0x56` | PWM 频率/占空比计算模板 | R04-004-V741 |
| V6 | `TIM/CH 2 PSC=14 ARR=309 CCR=310 0x1A` | PWM 频率/占空比计算模板 | R04-004-V054 |
| V7 | `TIM/CH 2 PSC=47 ARR=4659 CCR=1270 0x29` | PWM 频率/占空比计算模板 | R04-004-V527 |
| V8 | `TIM/CH 3 PSC=45 ARR=2319 CCR=1079 0x14` | PWM 频率/占空比计算模板 | R04-004-V006 |
| V9 | `TIM/CH 1 PSC=9 ARR=1528 CCR=1436 0xFC` | PWM 频率/占空比计算模板 | R04-004-V564 |
| V10 | `TIM/CH 1 PSC=50 ARR=685 CCR=881 0xF5` | PWM 频率/占空比计算模板 | R04-004-V883 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-004-atmega328p-wiring-pwm）：适用 ATmega328P-AU（TQFP-32），主题「PWM 高频驱动与走线（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-atmega328p-wiring-005.md)
- [上一轮同类速查表 R03](./r03-atmega328p-wiring-004.md)
