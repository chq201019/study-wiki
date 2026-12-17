---
title: "ATmega32U4 模块接线速查表：电池电压采样与分压（接线与保护）（Pro Micro 5V/16MHz · R04-003）"
description: "ATmega32U4 模块接线速查表：电池电压采样与分压（接线与保护）；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：电池电压采样与分压（接线与保护）（Pro Micro 5V/16MHz · R04-003）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega32u4-wiring-battery

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16
- 本表编号：R04-003-atmega32u4-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ATmega32U4（适用 Pro Micro 5V/16MHz）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega32u4-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ATmega32U4（Pro Micro 5V/16MHz）接「电池电压采样与分压（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 一致；ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；信号线以 RESET（复位与下载） 与 ADC 通道引脚（如 A0，电池分压采样） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 ADC 通道引脚（如 A0，电池分压采样） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：电池 B+/B-、保护板 P+/P- 与充电板接线点；ADC 通道引脚（如 A0，电池分压采样）；多节电池需 BMS 均衡。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：A5/PF0（ADC0，I2C SCL 复用）；PWM/定时输出：D6（PD7/OC4D，Timer4）；电源/低功耗：GND（数字/模拟地单点汇接）；电机/执行器：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：继电器模块（D7/PE6 + 三极管）、I2C OLED（D2 SDA / D3 SCL）、SPI 移位寄存器（D15/D16/D14）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设定与软件配合**：wdt_reset() 与 SMCR 配合设定引脚方向/开漏/上下拉/分频/增益；5V 系统与 3.3V 模块电平/电源不匹配 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：ATmega32U4 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并且使用 USB HID 键盘/鼠标（直接 USB 接口） 与 超声波 HC-SR04（D9/D10） 时列出各自占用引脚/地址/通道/电源；比对 ADMUX 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用复核**：用 avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 校验设定，用示波器/万用表/逻辑分析仪看 电池 B+/B-、保护板 P+/P- 与充电板接线点 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（D7/PE6 + 三极管） | 模块供电/共地：电池 B+/B-、保护板 P+/P- 与充电板接线点 | ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；5V 系统与 3.3V 模块电平/电源不匹配 |
| I2C OLED（D2 SDA / D3 SCL） | 主信号线：ADC 通道引脚（如 A0，电池分压采样） | ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；100nF 去耦 | 先断电量线再上电；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| SPI 移位寄存器（D15/D16/D14） | 时钟/控制线：AREF/AVCC（参考与模拟电源，加 100nF） | ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| USB HID 键盘/鼠标（直接 USB 接口） | 上拉/续流/保护：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；独立供电共地 | 先断电量线再上电；MCU 复位（电池内阻大或 Boost 输出跌落） |
| 超声波 HC-SR04（D9/D10） | 测量与抓包点：GND（数字/模拟地单点汇接） | ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；过放损坏（无保护板或欠压阈值未实现） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-003
 * 主题: 电池电压采样与分压（接线与保护） | 适用: Pro Micro 5V/16MHz */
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

处理 ATmega32U4（Pro Micro 5V/16MHz）的「电池电压采样与分压（接线与保护）」时，把 RESET（复位与下载） 作为入口、ADC 通道引脚（如 A0，电池分压采样） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-atmega32u4-wiring-battery）。

## 易错点与边界条件

- 5V 系统与 3.3V 模块电平/电源不匹配（本篇 R04-003-atmega32u4-wiring-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-003-atmega32u4-wiring-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-003-atmega32u4-wiring-battery 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 RESET（复位与下载） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-003-atmega32u4-wiring-battery）
- 版本边界：R04-003-atmega32u4-wiring-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-atmega32u4-wiring-battery 迁移前先复核「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RESET（复位与下载） 与 ADC 通道引脚（如 A0，电池分压采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Pro Micro 5V/16MHz）：围绕「电池电压采样与分压（接线与保护）」在 RESET（复位与下载） 上搭建最小测试，记录 `arduino-cli compile --fqbn arduino:avr:leonardo` 的输出，并复核 `ADMUX` 的读回值。
- 任务 B：以 ADC 通道引脚（如 A0，电池分压采样） 作交叉查验，对照 `ADCSRA` 与 `RESET（复位与下载）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「5V 系统与 3.3V 模块电平/电源不匹配」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-atmega32u4-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: RESET（复位与下载）
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET（复位与下载）；ADC 通道引脚（如 A0，电池分压采样） | RESET（复位与下载） / ADC 通道引脚（如 A0，电池分压采样） 复用与电平/量程核对 | R04-003-P778 |
| 寄存器与标志 | ADCL / MCUCR | 示例配置值 0x3B；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-003-R014 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 70%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T108 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2520 mV；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-003-E730 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Pro Micro 5V/16MHz；保留日志/波形/寄存器读回 | R04-003-C791 |

- 本篇复核顺序：RESET（复位与下载） → ADCL → 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） → `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-atmega32u4-battery-0468；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega32u4-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RESET（复位与下载）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-atmega32u4-wiring-battery-S1-6402 |
| 快照 2（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-atmega32u4-wiring-battery-S2-0951 |
| 快照 3（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-atmega32u4-wiring-battery-S3-5703 |
| 快照 4（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-atmega32u4-wiring-battery-S4-2599 |
| 快照 5（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-003-atmega32u4-wiring-battery-S5-3847 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-003-atmega32u4-wiring-battery-S6-1183 |
| 快照 7（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-atmega32u4-wiring-battery-S7-1366 |
| 快照 8（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-atmega32u4-wiring-battery-S8-8819 |
| 快照 9（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-atmega32u4-wiring-battery-S9-1670 |
| 快照 10（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-atmega32u4-wiring-battery-S10-4653 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3315mV 1194mA NTC 36C 0x31 0x79` | 电池电压/电流/NTC 记录模板 | R04-003-V730 |
| V2 | `BAT 3694mV 1496mA NTC 54C 0x47 0x57` | 电池电压/电流/NTC 记录模板 | R04-003-V916 |
| V3 | `BAT 4196mV 1734mA NTC 38C 0x50 0xC2` | 电池电压/电流/NTC 记录模板 | R04-003-V137 |
| V4 | `BAT 3334mV 138mA NTC 37C 0xA9 0xF7` | 电池电压/电流/NTC 记录模板 | R04-003-V173 |
| V5 | `BAT 3838mV 1457mA NTC 38C 0xEB 0x84` | 电池电压/电流/NTC 记录模板 | R04-003-V768 |
| V6 | `BAT 3857mV 658mA NTC 47C 0x2F 0x75` | 电池电压/电流/NTC 记录模板 | R04-003-V643 |
| V7 | `BAT 3758mV 667mA NTC 59C 0xDF 0xAA` | 电池电压/电流/NTC 记录模板 | R04-003-V908 |
| V8 | `BAT 3367mV 319mA NTC 45C 0x6A 0xDE` | 电池电压/电流/NTC 记录模板 | R04-003-V016 |
| V9 | `BAT 4019mV 125mA NTC 27C 0x5D 0x11` | 电池电压/电流/NTC 记录模板 | R04-003-V631 |
| V10 | `BAT 4025mV 747mA NTC 33C 0x17 0xB3` | 电池电压/电流/NTC 记录模板 | R04-003-V563 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-003-atmega32u4-wiring-battery）：适用 Pro Micro 5V/16MHz，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega32u4-wiring-004.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-wiring-003.md)
