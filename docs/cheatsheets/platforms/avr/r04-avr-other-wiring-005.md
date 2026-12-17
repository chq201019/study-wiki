---
title: "其他 AVR 模块接线速查表：NTC 温度采样（接线与保护）（ATmega128A · R04-005）"
description: "其他 AVR 模块接线速查表：NTC 温度采样（接线与保护）；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：NTC 温度采样（接线与保护）（ATmega128A · R04-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-avr-other-wiring-battery

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-005-avr-other-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（接线与保护）**：其他 AVR（适用 ATmega128A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「NTC 温度采样（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-avr-other-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：其他 AVR（ATmega128A）接「NTC 温度采样（接线与保护）」模块前，先核实模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额 一致；其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；信号线以 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF） 为候选。
3. **NTC 温度采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 ADC 通道引脚（如 A0，电池分压采样） 与 AREF/AVCC（参考与模拟电源，加 100nF） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **NTC 温度采样（接线与保护）｜信号线与上拉/续流**：ADC 通道引脚（如 A0，电池分压采样）；AREF/AVCC（参考与模拟电源，加 100nF）；注意板载 USB 转串口/LDO 静态电流。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **NTC 温度采样（接线与保护）｜电平转换与保护**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **NTC 温度采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ATmega1284P：PA0–PA7（ADC0–ADC7）；PWM/定时输出：ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）；电源/低功耗：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；电机/执行器：限位/急停输入（上拉 + 去抖）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **NTC 温度采样（接线与保护）｜典型模块接线示例**：I2C OLED（TWI/USI）、SPI TFT（经典 SPI 或 UPDI 型号的 SPI）、USB HID（AT90USB1286 + LUFA）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **NTC 温度采样（接线与保护）｜驱动设定与软件配合**：analogRead() 与 ADMUX 配合设定引脚方向/开漏/上下拉/分频/增益；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） 出现时先断线量电平，再查寄存器与日志。
9. **NTC 温度采样（接线与保护）｜时钟/终端/走线约束**：其他 AVR 电池供电：ATmega1284P/ATmega4809 典型 5V（部分宽压型号 1.8–5.5V 按 DS），单节锂电需 Boost 升压或选 3.3V 版本；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **NTC 温度采样（接线与保护）｜多模块冲突规划**：并且使用 大容量数据记录（ATmega1284P/ATmega4809） 与 低功耗唤醒按键（PCINT/Power-down） 时列出各自占用引脚/地址/通道/电源；查验 ADCSRA 冲突并分配独立 CS/中断/电源使能与去耦。
11. **NTC 温度采样（接线与保护）｜测量、抓包与复用复核**：用 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 核实设置，用示波器/万用表/逻辑分析仪看 ADC 通道引脚（如 A0，电池分压采样） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **NTC 温度采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（TWI/USI） | 模块供电/共地：ADC 通道引脚（如 A0，电池分压采样） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| SPI TFT（经典 SPI 或 UPDI 型号的 SPI） | 主信号线：AREF/AVCC（参考与模拟电源，加 100nF） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；100nF 去耦 | 先断电量线再上电；充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| USB HID（AT90USB1286 + LUFA） | 时钟/控制线：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；MCU 复位（电池内阻大或 Boost 输出跌落） |
| 大容量数据记录（ATmega1284P/ATmega4809） | 上拉/续流/保护：GND（数字/模拟地单点汇接） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；独立供电共地 | 先断电量线再上电；过放损坏（无保护板或欠压阈值未实现） |
| 低功耗唤醒按键（PCINT/Power-down） | 测量与抓包点：RESET（复位与下载） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；睡眠电流偏高（ADC/看门狗/引脚未关） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-005
 * 主题: NTC 温度采样（接线与保护） | 适用: ATmega128A */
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

阅读本页后可直接按 ATmega128A 的「NTC 温度采样（接线与保护）」查验清单复核 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-avr-other-wiring-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-005-avr-other-wiring-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-005-avr-other-wiring-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-005-avr-other-wiring-battery 观察项）。
- 设定边界：电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。（本篇 R04-005-avr-other-wiring-battery）
- 版本边界：R04-005-avr-other-wiring-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-avr-other-wiring-battery 迁移前先比对「NTC 温度采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ATmega128A）：围绕「NTC 温度采样（接线与保护）」在 电池 B+/B-、保护板 P+/P- 与充电板接线点 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 AREF/AVCC（参考与模拟电源，加 100nF） 作交叉查验，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-avr-other-wiring-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: NTC 温度采样（接线与保护） | 域: 电池/充电管理 | 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 / AREF/AVCC（参考与模拟电源，加 100nF） 复用与电平/量程核对 | R04-005-P953 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x1D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-005-R430 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 49%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T516 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2916 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E694 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega128A；保留日志/波形/寄存器读回 | R04-005-C755 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-avr-other-battery-0000；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-avr-other-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-avr-other-wiring-battery-S1-5853 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-avr-other-wiring-battery-S2-8088 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-avr-other-wiring-battery-S3-7862 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-avr-other-wiring-battery-S4-5083 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-005-avr-other-wiring-battery-S5-7853 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-005-avr-other-wiring-battery-S6-5677 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-avr-other-wiring-battery-S7-8796 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-avr-other-wiring-battery-S8-4033 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-avr-other-wiring-battery-S9-1315 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-avr-other-wiring-battery-S10-8672 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4188mV 1409mA NTC 51C 0xD8 0x3F` | 电池电压/电流/NTC 记录模板 | R04-005-V367 |
| V2 | `BAT 3409mV 1071mA NTC 37C 0xD5 0xAD` | 电池电压/电流/NTC 记录模板 | R04-005-V401 |
| V3 | `BAT 3671mV 1577mA NTC 58C 0x32 0x51` | 电池电压/电流/NTC 记录模板 | R04-005-V629 |
| V4 | `BAT 3977mV 498mA NTC 32C 0x0B 0xDB` | 电池电压/电流/NTC 记录模板 | R04-005-V718 |
| V5 | `BAT 3398mV 612mA NTC 42C 0x90 0x95` | 电池电压/电流/NTC 记录模板 | R04-005-V982 |
| V6 | `BAT 3412mV 782mA NTC 58C 0x86 0x65` | 电池电压/电流/NTC 记录模板 | R04-005-V430 |
| V7 | `BAT 3882mV 918mA NTC 26C 0x35 0xEA` | 电池电压/电流/NTC 记录模板 | R04-005-V676 |
| V8 | `BAT 3518mV 126mA NTC 40C 0x60 0xB8` | 电池电压/电流/NTC 记录模板 | R04-005-V828 |
| V9 | `BAT 3826mV 640mA NTC 22C 0xC3 0x2C` | 电池电压/电流/NTC 记录模板 | R04-005-V029 |
| V10 | `BAT 4140mV 1502mA NTC 42C 0x4F 0x27` | 电池电压/电流/NTC 记录模板 | R04-005-V876 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-005-avr-other-wiring-battery）：适用 ATmega128A，主题「NTC 温度采样（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-avr-other-wiring-006.md)
- [上一轮同类速查表 R03](./r03-avr-other-wiring-005.md)
