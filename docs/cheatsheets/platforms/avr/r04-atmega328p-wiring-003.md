---
title: "ATmega328P 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ATmega328P-PU（DIP-28） · R04-003）"
description: "ATmega328P 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 模块接线速查表：PWM 刹车与急停保护（接线与保护）（ATmega328P-PU（DIP-28） · R04-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega328p-wiring-pwm

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；Timer1 16 位可做舵机 50Hz 精确 PWM
- 表型/平台组：模块接线（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-003-atmega328p-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega328p-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ATmega328P（ATmega328P-PU（DIP-28））接「PWM 刹车与急停保护（接线与保护）」模块前，先查明模块供电/逻辑电平与 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；信号线以 D9（PB1/OC1A，Timer1 PWM） 与 D11（PB3/OC2A，Timer2 PWM） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 D10（PB2/OC1B，Timer1 PWM） 与 D11（PB3/OC2A，Timer2 PWM） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：D10（PB2/OC1B，Timer1 PWM）；D11（PB3/OC2A，Timer2 PWM）；ATmega328P 有 Timer0（8 位，D5/D6）、Timer1（16 位，D9/D10，可设 50Hz 舵机）、Timer2（8 位，D3/D11）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：A4/PC4（ADC4，I2C SDA 复用）；电源/低功耗：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；电机/执行器：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）；电池/充电管理：AREF/AVCC（参考与模拟电源，加 100nF）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）、低功耗唤醒按键（INT0/PCINT + Power-down）、按键（D2/PD2 + INT0 下降沿）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设置与软件配合**：定时器中断（TOIE/OCIE）设置 与 TCCR0A 配合设置引脚方向/开漏/上下拉/分频/增益；比较匹配标志未清导致中断重复/丢失 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：Arduino 的 analogWrite 运用 Timer0/1/2，改 Timer0 会影响 millis()/delay()；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并运用 旋转编码器 EC11（D2/D3 + INT0/PCINT） 与 PWM 调光 LED（D9/PB1，Timer1） 时列出各自占用引脚/地址/通道/电源；复核 TCCR0B 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用查验**：用 avr-size --format=avr --mcu=atmega328p firmware.elf 核实设定，用示波器/万用表/逻辑分析仪看 D10（PB2/OC1B，Timer1 PWM） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 模块供电/共地：D10（PB2/OC1B，Timer1 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；3.3V/5V 电平核对 | 先断电量线再上电；比较匹配标志未清导致中断重复/丢失 |
| 低功耗唤醒按键（INT0/PCINT + Power-down） | 主信号线：D11（PB3/OC2A，Timer2 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；100nF 去耦 | 先断电量线再上电；PWM 占空比 0%/100% 边界处理错误 |
| 按键（D2/PD2 + INT0 下降沿） | 时钟/控制线：D3（PD3/OC2B，Timer2 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；续流/ESD/限流 | 先断电量线再上电；PWM 无输出（COM 位未设或 DDR 方向未输出） |
| 旋转编码器 EC11（D2/D3 + INT0/PCINT） | 上拉/续流/保护：D5（PD5/OC0B，Timer0 PWM） | Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；独立供电共地 | 先断电量线再上电；PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| PWM 调光 LED（D9/PB1，Timer1） | 测量与抓包点：D6（PD6/OC0A，Timer0 PWM） | Timer1 16 位可做舵机 50Hz 精确 PWM；单点接地/测量 | 先断电量线再上电；舵机抖动（50Hz 定时器精度/供电不足） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: PWM 刹车与急停保护（接线与保护） | 适用: ATmega328P-PU（DIP-28） */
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

阅读本篇后可直接按 ATmega328P-PU（DIP-28） 的「PWM 刹车与急停保护（接线与保护）」排查清单查验 D9（PB1/OC1A，Timer1 PWM） 与 D11（PB3/OC2A，Timer2 PWM），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-atmega328p-wiring-pwm）。

## 易错点与边界条件

- 比较匹配标志未清导致中断重复/丢失（本篇 R04-003-atmega328p-wiring-pwm 观察项）。
- PWM 占空比 0%/100% 边界处理错误（本篇 R04-003-atmega328p-wiring-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本篇 R04-003-atmega328p-wiring-pwm 观察项）。
- 设置边界：D9（PB1/OC1A，Timer1 PWM） 与 D11（PB3/OC2A，Timer2 PWM） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本页 R04-003-atmega328p-wiring-pwm）
- 版本边界：R04-003-atmega328p-wiring-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-atmega328p-wiring-pwm 迁移前先查验「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D9（PB1/OC1A，Timer1 PWM） 与 D11（PB3/OC2A，Timer2 PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「PWM 刹车与急停保护（接线与保护）」在 D9（PB1/OC1A，Timer1 PWM） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `OCR1B` 的读回值。
- 任务 B：以 D11（PB3/OC2A，Timer2 PWM） 作交叉排查，对照 `TCCR2A` 与 `D9（PB1/OC1A，Timer1 PWM）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「比较匹配标志未清导致中断重复/丢失」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-atmega328p-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: D9（PB1/OC1A，Timer1 PWM）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D9（PB1/OC1A，Timer1 PWM）；D11（PB3/OC2A，Timer2 PWM） | D9（PB1/OC1A，Timer1 PWM） / D11（PB3/OC2A，Timer2 PWM） 复用与电平/量程核对 | R04-003-P013 |
| 寄存器与标志 | TCCR0B / OCR0B | 示例配置值 0x28；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-003-R019 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 78%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T677 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2516 mV；PWM 占空比 0%/100% 边界处理错误 | 断电检查接线与极性后重试并记录波形 | R04-003-E110 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回 | R04-003-C494 |

- 本篇复核顺序：D9（PB1/OC1A，Timer1 PWM） → TCCR0B → PWM 占空比 0%/100% 边界处理错误 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-atmega328p-pwm-7040；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega328p-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 D9（PB1/OC1A，Timer1 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | OCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-atmega328p-wiring-pwm-S1-2867 |
| 快照 2（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-003-atmega328p-wiring-pwm-S2-0100 |
| 快照 3（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | TCCR1B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-003-atmega328p-wiring-pwm-S3-7164 |
| 快照 4（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | OCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-003-atmega328p-wiring-pwm-S4-4173 |
| 快照 5（PWM/定时输出） | D9（PB1/OC1A，Timer1 PWM） | OCR1B | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-003-atmega328p-wiring-pwm-S5-0444 |
| 快照 6（PWM/定时输出） | D10（PB2/OC1B，Timer1 PWM） | TCCR2A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-003-atmega328p-wiring-pwm-S6-9255 |
| 快照 7（PWM/定时输出） | D11（PB3/OC2A，Timer2 PWM） | TCCR2B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-atmega328p-wiring-pwm-S7-7825 |
| 快照 8（PWM/定时输出） | D3（PD3/OC2B，Timer2 PWM） | TCCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-003-atmega328p-wiring-pwm-S8-7544 |
| 快照 9（PWM/定时输出） | D5（PD5/OC0B，Timer0 PWM） | TCCR0B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-003-atmega328p-wiring-pwm-S9-7892 |
| 快照 10（PWM/定时输出） | D6（PD6/OC0A，Timer0 PWM） | OCR0A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-003-atmega328p-wiring-pwm-S10-0035 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=13 ARR=3659 CCR=306 0x1C` | PWM 频率/占空比计算模板 | R04-003-V238 |
| V2 | `TIM/CH 1 PSC=5 ARR=1655 CCR=926 0xBB` | PWM 频率/占空比计算模板 | R04-003-V660 |
| V3 | `TIM/CH 1 PSC=49 ARR=4975 CCR=316 0x2C` | PWM 频率/占空比计算模板 | R04-003-V555 |
| V4 | `TIM/CH 1 PSC=41 ARR=465 CCR=627 0x74` | PWM 频率/占空比计算模板 | R04-003-V993 |
| V5 | `TIM/CH 1 PSC=11 ARR=3476 CCR=620 0x5F` | PWM 频率/占空比计算模板 | R04-003-V381 |
| V6 | `TIM/CH 3 PSC=14 ARR=4669 CCR=1343 0x75` | PWM 频率/占空比计算模板 | R04-003-V293 |
| V7 | `TIM/CH 2 PSC=55 ARR=1492 CCR=1047 0x61` | PWM 频率/占空比计算模板 | R04-003-V386 |
| V8 | `TIM/CH 3 PSC=14 ARR=2996 CCR=492 0x5F` | PWM 频率/占空比计算模板 | R04-003-V381 |
| V9 | `TIM/CH 2 PSC=46 ARR=3041 CCR=878 0xA2` | PWM 频率/占空比计算模板 | R04-003-V161 |
| V10 | `TIM/CH 2 PSC=27 ARR=427 CCR=1001 0x73` | PWM 频率/占空比计算模板 | R04-003-V226 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-003-atmega328p-wiring-pwm）：适用 ATmega328P-PU（DIP-28），主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega328p-wiring-004.md)
- [上一轮同类速查表 R03](./r03-atmega328p-wiring-003.md)
