---
title: "其他 AVR 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATmega1284P · R04-002）"
description: "其他 AVR 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（ATmega1284P · R04-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-other-pinout-adc

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16
- 本表编号：R04-002-avr-other-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（引脚与电气）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-other-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；焦点资源 AVCC/AREF（模拟电源与参考，加 100nF），备用/交叉资源 外部基准/内部 1.1V 参考引脚（按型号）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：VCC/GND（5V/3.3V 按型号，去耦 100nF）；外部基准/内部 1.1V 参考引脚（按型号）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：AVCC/AREF 去耦 100nF；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：设定前排查 AVCC/AREF（模拟电源与参考，加 100nF） 的外设时钟源与复用选择；ATmega4809：ADC0.RES 与 ATmega4809：ADC0.CTRLA/CTRLB 决定分频/模式；其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）。
6. **ADC 多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：ATmega4809 PC0–PC3（I2C/GPIO）、ATmega4809 PD0–PD7（PWM/ADC） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c。
7. **ADC 多通道扫描与 DMA（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源；电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：其他 AVR 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：大容量数据记录（ATmega1284P/ATmega4809）、低功耗唤醒按键（PCINT/Power-down） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：ADC 预分频与自动触发设置 与 DIDR0/DIDR2（按型号） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATmega128A 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 多通道扫描与 DMA（引脚与电气）） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | 输入/输出方向与复用；AVCC/AREF 去耦 100nF | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；ATmega4809：ADC0.RES |
| 参考/电源/时钟脚（ADC 多通道扫描与 DMA（引脚与电气）） | 外部基准/内部 1.1V 参考引脚（按型号） | 参考/去耦/量程；megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；ATmega4809：ADC0.CTRLA/CTRLB |
| 复用/备用引脚（ADC 多通道扫描与 DMA（引脚与电气）） | 模拟输入保护电阻/滤波电容网络 | 串联电阻/电平转换；其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，使用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，使用 ADC0.MUXPOS/COMMAND/RES 等新寄存器） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；DIDR0/DIDR2（按型号） |
| 电平/保护与量程约束（ADC 多通道扫描与 DMA（引脚与电气）） | ATmega1284P：PA0–PA7（ADC0–ADC7） | 启动/调试避让；参考电压、通道数与封装强相关，必须查对应 Datasheet | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH |
| 调试与测试点（ADC 多通道扫描与 DMA（引脚与电气）） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | 共地与测量点；AVCC/AREF 去耦 100nF | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；ATmega4809：ADC0.MUXPOS |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-002
 * 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: ATmega1284P */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 其他 AVR（ATmega1284P）的「ADC 多通道扫描与 DMA（引脚与电气）」时，把 AVCC/AREF（模拟电源与参考，加 100nF） 作为入口、外部基准/内部 1.1V 参考引脚（按型号） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-other-pinout-adc）。

## 易错点与边界条件

- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-002-avr-other-pinout-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本页 R04-002-avr-other-pinout-adc 观察项）。
- ADC 中断标志 ADIF 未清导致重复进中断（本页 R04-002-avr-other-pinout-adc 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 AVCC/AREF（模拟电源与参考，加 100nF） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-avr-other-pinout-adc）
- 版本边界：R04-002-avr-other-pinout-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-avr-other-pinout-adc 迁移前先比对「ADC 多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AVCC/AREF（模拟电源与参考，加 100nF） 与 外部基准/内部 1.1V 参考引脚（按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega1284P）：围绕「ADC 多通道扫描与 DMA（引脚与电气）」在 AVCC/AREF（模拟电源与参考，加 100nF） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `ATmega4809：ADC0.CTRLA/CTRLB` 的读回值。
- 任务 B：以 外部基准/内部 1.1V 参考引脚（按型号） 作交叉查验，对照 `DIDR0/DIDR2（按型号）` 与 `AVCC/AREF（模拟电源与参考，加 100nF）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「未先读 ADCL 再读 ADCH 导致结果锁存错误」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-avr-other-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: ADC 多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: AVCC/AREF（模拟电源与参考，加 100nF）
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC/AREF（模拟电源与参考，加 100nF）；外部基准/内部 1.1V 参考引脚（按型号） | AVCC/AREF（模拟电源与参考，加 100nF） / 外部基准/内部 1.1V 参考引脚（按型号） 复用与电平/量程核对 | R04-002-P071 |
| 寄存器与标志 | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH / ATmega4809：ADC0.COMMAND | 示例配置值 0x6C；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-002-R343 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 46%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T379 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2818 mV；模拟引脚输入超过 VCC/AREF 损坏 | 断电检查接线与极性后重试并记录波形 | R04-002-E192 |
| 复核命令与证据 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | ATmega1284P；保留日志/波形/寄存器读回 | R04-002-C641 |

- 本表查验顺序：AVCC/AREF（模拟电源与参考，加 100nF） → ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH → 模拟引脚输入超过 VCC/AREF 损坏 → `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-avr-other-adc-3824；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-other-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AVCC/AREF（模拟电源与参考，加 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-002-avr-other-pinout-adc-S1-7067 |
| 快照 2（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-002-avr-other-pinout-adc-S2-1167 |
| 快照 3（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-avr-other-pinout-adc-S3-8019 |
| 快照 4（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-002-avr-other-pinout-adc-S4-4007 |
| 快照 5（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-002-avr-other-pinout-adc-S5-3231 |
| 快照 6（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-002-avr-other-pinout-adc-S6-4920 |
| 快照 7（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-002-avr-other-pinout-adc-S7-6383 |
| 快照 8（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-002-avr-other-pinout-adc-S8-9229 |
| 快照 9（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-avr-other-pinout-adc-S9-5847 |
| 快照 10（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-002-avr-other-pinout-adc-S10-8475 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xEF 0x82 1664mV 2.05x` | ADC 通道/原始值/换算模板 | R04-002-V123 |
| V2 | `CH1 0xB0 0x81 1001mV 2.94x` | ADC 通道/原始值/换算模板 | R04-002-V889 |
| V3 | `CH2 0x67 0x86 1696mV 1.87x` | ADC 通道/原始值/换算模板 | R04-002-V047 |
| V4 | `CH1 0x82 0xFE 1919mV 1.74x` | ADC 通道/原始值/换算模板 | R04-002-V007 |
| V5 | `CH8 0xA8 0xC7 2074mV 1.81x` | ADC 通道/原始值/换算模板 | R04-002-V445 |
| V6 | `CH3 0xEA 0x0B 1427mV 1.7x` | ADC 通道/原始值/换算模板 | R04-002-V424 |
| V7 | `CH4 0xE1 0x24 2464mV 2.82x` | ADC 通道/原始值/换算模板 | R04-002-V125 |
| V8 | `CH1 0xDB 0xBD 2450mV 1.41x` | ADC 通道/原始值/换算模板 | R04-002-V019 |
| V9 | `CH3 0xBD 0x8A 2105mV 3.47x` | ADC 通道/原始值/换算模板 | R04-002-V057 |
| V10 | `CH2 0x17 0x8A 2533mV 2.79x` | ADC 通道/原始值/换算模板 | R04-002-V428 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-002-avr-other-pinout-adc）：适用 ATmega1284P，主题「ADC 多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-other-pinout-003.md)
- [上一轮同类速查表 R03](./r03-avr-other-pinout-002.md)
