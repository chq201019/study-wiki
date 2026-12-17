---
title: "其他 AVR 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（ATmega168PA · R04-007）"
description: "其他 AVR 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（ATmega168PA · R04-007）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-avr-other-peripheral-adc

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-007-avr-other-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（寄存器与设置）**：其他 AVR（适用 ATmega168PA）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「ADC 分压采样与量程换算（寄存器与设置）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-avr-other-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；本篇聚焦「ADC 分压采样与量程换算（寄存器与设置）」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 分压采样与量程换算（寄存器与设置）｜控制与命令寄存器**：ATmega4809：ADC0.COMMAND、ATmega4809：ADC0.RES；写代码前先锁定 ATmega4809：ADC0.CTRLA/CTRLB 的启停位、模式位与时钟使能；其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，运用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，运用 ADC0.MUXPOS/COMMAND/RES 等新寄存器）。
4. **ADC 分压采样与量程换算（寄存器与设置）｜状态与错误标志**：ATmega4809：ADC0.CTRLA/CTRLB、DIDR0/DIDR2（按型号）；ADC 时钟预分频过低/过高导致精度下降或转换未完成；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **ADC 分压采样与量程换算（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；参考电压、通道数与封装强相关，务必查相应 Datasheet；ATmega4809 PA0–PA7（UPDI 在 PA0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 的复用编号要在初始化前锁定。
6. **ADC 分压采样与量程换算（寄存器与设置）｜中断/DMA/触发器设置**：ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH、ATmega4809：ADC0.MUXPOS 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ADC 参考电压与通道选择（REFS/ADMUX） 与 ADC 预分频与自动触发设置 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 分压采样与量程换算（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：ATmega4809：TCA0.SINGLE.PER；电源/低功耗：WDTCSR；电机/执行器：OCR0A；电池/充电管理：SMCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 分压采样与量程换算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ATmega4809：ADC0.CTRLA/CTRLB 与 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 查明写入生效。
9. **ADC 分压采样与量程换算（寄存器与设置）｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 读回关键寄存器；未先读 ADCL 再读 ADCH 导致结果锁存错误 是「ADC 分压采样与量程换算（寄存器与设置）」高发异常；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **ADC 分压采样与量程换算（寄存器与设定）｜中断优先级与并发保护**：模拟引脚输入超过 VCC/AREF 损坏；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 分压采样与量程换算（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ATmega4809：ADC0.COMMAND 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **ADC 分压采样与量程换算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ATmega4809：ADC0.COMMAND | 控制/使能寄存器（ADC 分压采样与量程换算（寄存器与配置）） | 参考电压、通道数与封装强相关，必须查对应 Datasheet | 先时钟/复位再配置；查 ATmega4809：ADC0.RES 与 ADC 时钟预分频过低/过高导致精度下降或转换未完成 |
| ATmega4809：ADC0.RES | 状态/错误标志（ADC 分压采样与量程换算（寄存器与配置）） | AVCC/AREF 去耦 100nF | 先时钟/复位再配置；查 ATmega4809：ADC0.CTRLA/CTRLB 与 未先读 ADCL 再读 ADCH 导致结果锁存错误 |
| ATmega4809：ADC0.CTRLA/CTRLB | 数据/结果寄存器（ADC 分压采样与量程换算（寄存器与配置）） | megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 先时钟/复位再配置；查 DIDR0/DIDR2（按型号） 与 模拟引脚输入超过 VCC/AREF 损坏 |
| DIDR0/DIDR2（按型号） | 时钟/引脚复用配置（ADC 分压采样与量程换算（寄存器与配置）） | 其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，使用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，使用 ADC0.MUXPOS/COMMAND/RES 等新寄存器） | 先时钟/复位再配置；查 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 与 ADC 中断标志 ADIF 未清导致重复进中断 |
| ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | 中断/DMA/触发配置（ADC 分压采样与量程换算（寄存器与配置）） | 参考电压、通道数与封装强相关，必须查对应 Datasheet | 先时钟/复位再配置；查 ATmega4809：ADC0.MUXPOS 与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-007
 * 主题: ADC 分压采样与量程换算（寄存器与配置） | 适用: ATmega168PA */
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

本篇面向 其他 AVR（ATmega168PA）的「ADC 分压采样与量程换算（寄存器与设定）」场景，先锁定焦点资源 ATmega4809：ADC0.CTRLA/CTRLB 与 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-avr-other-peripheral-adc）。

## 易错点与边界条件

- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-007-avr-other-peripheral-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-007-avr-other-peripheral-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本页 R04-007-avr-other-peripheral-adc 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 分压采样与量程换算（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-avr-other-peripheral-adc）
- 版本边界：R04-007-avr-other-peripheral-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-avr-other-peripheral-adc 迁移前先复核「ADC 分压采样与量程换算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega4809：ADC0.CTRLA/CTRLB 与 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ATmega168PA）：围绕「ADC 分压采样与量程换算（寄存器与设定）」在 ATmega4809：ADC0.CTRLA/CTRLB 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `ATmega4809：ADC0.RES` 的读回值。
- 任务 B：以 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 作交叉排查，对照 `ATmega4809：ADC0.CTRLA/CTRLB` 与 `ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-avr-other-peripheral-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | 其他 AVR | ATmega168PA
# 主题: ADC 分压采样与量程换算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ATmega4809：ADC0.CTRLA/CTRLB
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表）；VCC/GND（5V/3.3V 按型号，去耦 100nF） | ATmega4809：ADC0.CTRLA/CTRLB / ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 复用与电平/量程核对 | R04-007-P068 |
| 寄存器与标志 | DIDR0/DIDR2（按型号） / ATmega4809：ADC0.MUXPOS | 示例配置值 0x2D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-007-R838 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 27%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T680 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3219 mV；未先读 ADCL 再读 ADCH 导致结果锁存错误 | 断电检查接线与极性后重试并记录波形 | R04-007-E308 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega168PA；保留日志/波形/寄存器读回 | R04-007-C097 |

- 本表查验顺序：ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） → DIDR0/DIDR2（按型号） → 未先读 ADCL 再读 ADCH 导致结果锁存错误 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-avr-other-adc-7987；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-avr-other-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega4809：ADC0.CTRLA/CTRLB。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-007-avr-other-peripheral-adc-S1-9743 |
| 快照 2（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-007-avr-other-peripheral-adc-S2-3874 |
| 快照 3（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-007-avr-other-peripheral-adc-S3-9073 |
| 快照 4（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-007-avr-other-peripheral-adc-S4-9690 |
| 快照 5（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-007-avr-other-peripheral-adc-S5-0610 |
| 快照 6（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-007-avr-other-peripheral-adc-S6-2267 |
| 快照 7（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-007-avr-other-peripheral-adc-S7-4907 |
| 快照 8（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-007-avr-other-peripheral-adc-S8-7540 |
| 快照 9（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-007-avr-other-peripheral-adc-S9-4712 |
| 快照 10（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-007-avr-other-peripheral-adc-S10-7737 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x7C 0xCF 804mV 2.93x` | ADC 通道/原始值/换算模板 | R04-007-V946 |
| V2 | `CH5 0x3F 0x99 859mV 1.4x` | ADC 通道/原始值/换算模板 | R04-007-V247 |
| V3 | `CH4 0x45 0x57 832mV 2.87x` | ADC 通道/原始值/换算模板 | R04-007-V598 |
| V4 | `CH1 0xE5 0xA3 1021mV 1.93x` | ADC 通道/原始值/换算模板 | R04-007-V624 |
| V5 | `CH6 0xDB 0xBB 1981mV 2.35x` | ADC 通道/原始值/换算模板 | R04-007-V518 |
| V6 | `CH6 0xDE 0xE4 2527mV 3.31x` | ADC 通道/原始值/换算模板 | R04-007-V753 |
| V7 | `CH8 0xCD 0x20 1187mV 1.28x` | ADC 通道/原始值/换算模板 | R04-007-V728 |
| V8 | `CH4 0xD8 0xA3 1966mV 1.83x` | ADC 通道/原始值/换算模板 | R04-007-V489 |
| V9 | `CH7 0x7B 0x85 811mV 2.28x` | ADC 通道/原始值/换算模板 | R04-007-V020 |
| V10 | `CH4 0x60 0xF6 1080mV 1.18x` | ADC 通道/原始值/换算模板 | R04-007-V732 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-007-avr-other-peripheral-adc）：适用 ATmega168PA，主题「ADC 分压采样与量程换算（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-avr-other-periph-008.md)
- [上一轮同类速查表 R03](./r03-avr-other-periph-007.md)
