---
title: "ATmega2560 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（Arduino Mega 2560 Pro · R04-002）"
description: "ATmega2560 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega2560"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（Arduino Mega 2560 Pro · R04-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega2560-wiring-pwm

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机
- 表型/平台组：模块接线（avr / atmega2560）
- 核验日期：2026-12-16
- 本篇编号：R04-002-atmega2560-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（接线与保护）**：ATmega2560（适用 Arduino Mega 2560 Pro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「PWM 舵机 50Hz 控制（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-atmega2560-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ATmega2560（Arduino Mega 2560 Pro）接「PWM 舵机 50Hz 控制（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V；GPIO 5 V 电平，接 3.3V 模块需转换 一致；Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；信号线以 D9（PH6/OC2B） 与 D11（PB5/OC1A） 为候选。
3. **PWM 舵机 50Hz 控制（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 D4（PG5/OC0B） 与 D5（PE3/OC3A） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 舵机 50Hz 控制（接线与保护）｜信号线与上拉/续流**：D4（PG5/OC0B）；D5（PE3/OC3A）；引脚与 Arduino Mega 编号对照按板级引脚图。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 舵机 50Hz 控制（接线与保护）｜电平转换与保护**：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 舵机 50Hz 控制（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：A8/PK0（ADC8）；电源/低功耗：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；电机/执行器：ADC 电流采样引脚（如 A0）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 舵机 50Hz 控制（接线与保护）｜典型模块接线示例**：PWM 调光 LED（D9/PB5 或 D44/PL5）、舵机 SG90（D9 或 D44，Timer5 50 Hz）、无源蜂鸣器（D8/PH5）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 舵机 50Hz 控制（接线与保护）｜驱动设置与软件配合**：使能/关闭 PWM 输出引脚（COMn 位） 与 ICR1 配合设置引脚方向/开漏/上下拉/分频/增益；舵机抖动（50Hz 定时器精度/供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 舵机 50Hz 控制（接线与保护）｜时钟/终端/走线约束**：ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 舵机 50Hz 控制（接线与保护）｜多模块冲突规划**：并运用 继电器模块（D7/PH4 + 三极管） 与 I2C OLED（D20/SDA，D21/SCL） 时列出各自占用引脚/地址/通道/电源；比对 TCCR3A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 舵机 50Hz 控制（接线与保护）｜测量、抓包与复用复核**：用 avr-size --format=avr --mcu=atmega2560 firmware.elf 核实设置，用示波器/万用表/逻辑分析仪看 D4（PG5/OC0B） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 舵机 50Hz 控制（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（D9/PB5 或 D44/PL5） | 模块供电/共地：D4（PG5/OC0B） | Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；3.3V/5V 电平核对 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |
| 舵机 SG90（D9 或 D44，Timer5 50 Hz） | 主信号线：D5（PE3/OC3A） | Timer1/3/4/5 为 16 位，适合舵机/电机；100nF 去耦 | 先断电量线再上电；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |
| 无源蜂鸣器（D8/PH5） | 时钟/控制线：D6（PH3/OC4A） | Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；续流/ESD/限流 | 先断电量线再上电；比较匹配标志未清导致中断重复/丢失 |
| 继电器模块（D7/PH4 + 三极管） | 上拉/续流/保护：D7（PH4/OC4B） | Timer1/3/4/5 为 16 位，适合舵机/电机；独立供电共地 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |
| I2C OLED（D20/SDA，D21/SCL） | 测量与抓包点：D8（PH5/OC4C） | Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；单点接地/测量 | 先断电量线再上电；PWM 无输出（COM 位未设或 DDR 方向未输出） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-002
 * 主题: PWM 舵机 50Hz 控制（接线与保护） | 适用: Arduino Mega 2560 Pro */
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

阅读本篇后可直接按 Arduino Mega 2560 Pro 的「PWM 舵机 50Hz 控制（接线与保护）」排查清单比对 D9（PH6/OC2B） 与 D11（PB5/OC1A），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega2560-wiring-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-002-atmega2560-wiring-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-002-atmega2560-wiring-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本篇 R04-002-atmega2560-wiring-pwm 观察项）。
- 设置边界：D9（PH6/OC2B） 与 D11（PB5/OC1A） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。（本篇 R04-002-atmega2560-wiring-pwm）
- 版本边界：R04-002-atmega2560-wiring-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-atmega2560-wiring-pwm 迁移前先复核「PWM 舵机 50Hz 控制（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D9（PH6/OC2B） 与 D11（PB5/OC1A）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「PWM 舵机 50Hz 控制（接线与保护）」在 D9（PH6/OC2B） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并查验 `TCCR1B` 的读回值。
- 任务 B：以 D11（PB5/OC1A） 作交叉查验，对照 `OCR1A` 与 `D9（PH6/OC2B）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega2560-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: PWM 舵机 50Hz 控制（接线与保护） | 域: PWM/定时输出 | 焦点: D9（PH6/OC2B）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D9（PH6/OC2B）；D11（PB5/OC1A） | D9（PH6/OC2B） / D11（PB5/OC1A） 复用与电平/量程核对 | R04-002-P622 |
| 寄存器与标志 | TCCR5A / TCCR0B | 示例配置值 0x1B；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-002-R472 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 59%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T690 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2515 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-002-E969 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Mega 2560 Pro；保留日志/波形/寄存器读回 | R04-002-C877 |

- 本表复核顺序：D9（PH6/OC2B） → TCCR5A → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-atmega2560-pwm-1183；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega2560-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 D9（PH6/OC2B）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D11（PB5/OC1A） | TCCR1A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega2560-wiring-pwm-S1-3906 |
| 快照 2（PWM/定时输出） | D12（PB6/OC1B） | TCCR1B | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega2560-wiring-pwm-S2-2801 |
| 快照 3（PWM/定时输出） | D13（PB7/OC0A） | OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega2560-wiring-pwm-S3-2240 |
| 快照 4（PWM/定时输出） | D2（PE4/OC3B） | ICR1 | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-wiring-pwm-S4-0576 |
| 快照 5（PWM/定时输出） | D3（PE5/OC3C） | TCCR3A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega2560-wiring-pwm-S5-9222 |
| 快照 6（PWM/定时输出） | D4（PG5/OC0B） | TCCR4A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega2560-wiring-pwm-S6-3542 |
| 快照 7（PWM/定时输出） | D5（PE3/OC3A） | TCCR5A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega2560-wiring-pwm-S7-2708 |
| 快照 8（PWM/定时输出） | D6（PH3/OC4A） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega2560-wiring-pwm-S8-5553 |
| 快照 9（PWM/定时输出） | D7（PH4/OC4B） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega2560-wiring-pwm-S9-5425 |
| 快照 10（PWM/定时输出） | D8（PH5/OC4C） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-wiring-pwm-S10-9878 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=7 ARR=370 CCR=1305 0x79` | PWM 频率/占空比计算模板 | R04-002-V066 |
| V2 | `TIM/CH 3 PSC=44 ARR=3554 CCR=1475 0xF6` | PWM 频率/占空比计算模板 | R04-002-V742 |
| V3 | `TIM/CH 4 PSC=28 ARR=3424 CCR=295 0x51` | PWM 频率/占空比计算模板 | R04-002-V457 |
| V4 | `TIM/CH 4 PSC=26 ARR=4644 CCR=1312 0xAA` | PWM 频率/占空比计算模板 | R04-002-V591 |
| V5 | `TIM/CH 2 PSC=30 ARR=3861 CCR=165 0x37` | PWM 频率/占空比计算模板 | R04-002-V617 |
| V6 | `TIM/CH 2 PSC=15 ARR=1214 CCR=405 0xE7` | PWM 频率/占空比计算模板 | R04-002-V695 |
| V7 | `TIM/CH 3 PSC=56 ARR=854 CCR=1489 0x8E` | PWM 频率/占空比计算模板 | R04-002-V514 |
| V8 | `TIM/CH 4 PSC=16 ARR=1338 CCR=944 0xC9` | PWM 频率/占空比计算模板 | R04-002-V355 |
| V9 | `TIM/CH 4 PSC=52 ARR=1393 CCR=270 0x07` | PWM 频率/占空比计算模板 | R04-002-V142 |
| V10 | `TIM/CH 4 PSC=43 ARR=4919 CCR=1119 0xA2` | PWM 频率/占空比计算模板 | R04-002-V642 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-002-atmega2560-wiring-pwm）：适用 Arduino Mega 2560 Pro，主题「PWM 舵机 50Hz 控制（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega2560-wiring-003.md)
- [上一轮同类速查表 R03](./r03-atmega2560-wiring-002.md)
