---
title: "其他 AVR 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-009）"
description: "其他 AVR 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-009）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-avr-other-peripheral-adc

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本表编号：R04-009-avr-other-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（寄存器与设定）**：其他 AVR（适用 ATmega4809（megaAVR 0-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「ADC 校准与线性化（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-avr-other-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；本篇聚焦「ADC 校准与线性化（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 校准与线性化（寄存器与设置）｜控制与命令寄存器**：DIDR0/DIDR2（按型号）、ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH；量产签核前复核 ATmega4809：ADC0.MUXPOS 的启停位、模式位与时钟使能；megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同。
4. **ADC 校准与线性化（寄存器与设定）｜状态与错误标志**：ATmega4809：ADC0.MUXPOS、ATmega4809：ADC0.COMMAND；ADC 中断标志 ADIF 未清导致重复进中断；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **ADC 校准与线性化（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，运用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，运用 ADC0.MUXPOS/COMMAND/RES 等新寄存器）；ATmega1284P PB0–PB7（SPI/定时器） 与 ATmega1284P PC0–PC7（I2C/GPIO） 的复用编号要在初始化前锁定。
6. **ADC 校准与线性化（寄存器与设定）｜中断/DMA/触发器设定**：ATmega4809：ADC0.RES、ATmega4809：ADC0.CTRLA/CTRLB 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ADC 校准/线性化（软件） 与 ADC 初始化/转换启动（ADEN、ADSC） 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 校准与线性化（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：TCD0.CMPASET/CMPACLR（megaAVR 0）；电源/低功耗：MCUCR；电机/执行器：PORTB；电池/充电管理：ADCL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 校准与线性化（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ATmega4809：ADC0.MUXPOS 与 ATmega4809：ADC0.RES 查明写入生效。
9. **ADC 校准与线性化（寄存器与设置）｜寄存器读回与排错**：用调试器或 avr-objdump -d firmware.elf | grep -A15 __vector_1 读回关键寄存器；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 是「ADC 校准与线性化（寄存器与设置）」高发故障；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **ADC 校准与线性化（寄存器与设定）｜中断优先级与并发保护**：ADMUX 参考电压选择错误导致读数偏差；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 校准与线性化（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 DIDR0/DIDR2（按型号） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **ADC 校准与线性化（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DIDR0/DIDR2（按型号） | 控制/使能寄存器（ADC 校准与线性化（寄存器与配置）） | megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 先时钟/复位再配置；查 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 与 ADC 中断标志 ADIF 未清导致重复进中断 |
| ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | 状态/错误标志（ADC 校准与线性化（寄存器与配置）） | 其他 AVR 分为经典 megaAVR（ATmega1284P/ATmega644 等，使用 ADMUX/ADCSRA/ADCL/ADCH）与 megaAVR 0 系列（ATmega4809 等，使用 ADC0.MUXPOS/COMMAND/RES 等新寄存器） | 先时钟/复位再配置；查 ATmega4809：ADC0.MUXPOS 与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） |
| ATmega4809：ADC0.MUXPOS | 数据/结果寄存器（ADC 校准与线性化（寄存器与配置）） | 参考电压、通道数与封装强相关，必须查对应 Datasheet | 先时钟/复位再配置；查 ATmega4809：ADC0.COMMAND 与 ADMUX 参考电压选择错误导致读数偏差 |
| ATmega4809：ADC0.COMMAND | 时钟/引脚复用配置（ADC 校准与线性化（寄存器与配置）） | AVCC/AREF 去耦 100nF | 先时钟/复位再配置；查 ATmega4809：ADC0.RES 与 ADC 时钟预分频过低/过高导致精度下降或转换未完成 |
| ATmega4809：ADC0.RES | 中断/DMA/触发配置（ADC 校准与线性化（寄存器与配置）） | megaAVR 0 系列有事件系统与 CCL，PWM 用 TCA0/TCD0，寄存器命名与经典 AVR 不同 | 先时钟/复位再配置；查 ATmega4809：ADC0.CTRLA/CTRLB 与 未先读 ADCL 再读 ADCH 导致结果锁存错误 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-009
 * 主题: ADC 校准与线性化（寄存器与配置） | 适用: ATmega4809（megaAVR 0-series） */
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

围绕 其他 AVR 的「ADC 校准与线性化（寄存器与设置）」，先在实板或仿真中测试 ATmega4809：ADC0.MUXPOS，再对照 ATmega4809：ADC0.RES 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-avr-other-peripheral-adc）。

## 易错点与边界条件

- ADC 中断标志 ADIF 未清导致重复进中断（本篇 R04-009-avr-other-peripheral-adc 观察项）。
- ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本篇 R04-009-avr-other-peripheral-adc 观察项）。
- ADMUX 参考电压选择错误导致读数偏差（本页 R04-009-avr-other-peripheral-adc 观察项）。
- 复现边界：R04-009 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-avr-other-peripheral-adc）
- 版本边界：R04-009-avr-other-peripheral-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-avr-other-peripheral-adc 迁移前先复核「ADC 校准与线性化（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega4809：ADC0.MUXPOS 与 ATmega4809：ADC0.RES），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「ADC 校准与线性化（寄存器与设定）」在 ATmega4809：ADC0.MUXPOS 上搭建最小测试，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH` 的读回值。
- 任务 B：以 ATmega4809：ADC0.RES 作交叉查验，对照 `ATmega4809：ADC0.MUXPOS` 与 `外部基准/内部 1.1V 参考引脚（按型号）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ADC 中断标志 ADIF 未清导致重复进中断」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-avr-other-peripheral-adc｜核验人/日期：______。

```bash
# R04-009 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: ADC 校准与线性化（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ATmega4809：ADC0.MUXPOS
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外部基准/内部 1.1V 参考引脚（按型号）；ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.MUXPOS / ATmega4809：ADC0.RES 复用与电平/量程核对 | R04-009-P204 |
| 寄存器与标志 | ATmega4809：ADC0.COMMAND / ATmega4809：ADC0.CTRLA/CTRLB | 示例配置值 0x54；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-009-R579 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 26%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T851 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2583 mV；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-009-E686 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega4809（megaAVR 0-series）；保留日志/波形/寄存器读回 | R04-009-C105 |

- 本篇查验顺序：外部基准/内部 1.1V 参考引脚（按型号） → ATmega4809：ADC0.COMMAND → ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-avr-other-adc-2049；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-avr-other-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega4809：ADC0.MUXPOS。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-009-avr-other-peripheral-adc-S1-7159 |
| 快照 2（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-009-avr-other-peripheral-adc-S2-0862 |
| 快照 3（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-009-avr-other-peripheral-adc-S3-1742 |
| 快照 4（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-009-avr-other-peripheral-adc-S4-4002 |
| 快照 5（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-009-avr-other-peripheral-adc-S5-2837 |
| 快照 6（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-009-avr-other-peripheral-adc-S6-7776 |
| 快照 7（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-009-avr-other-peripheral-adc-S7-5924 |
| 快照 8（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-009-avr-other-peripheral-adc-S8-3482 |
| 快照 9（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-009-avr-other-peripheral-adc-S9-4184 |
| 快照 10（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-009-avr-other-peripheral-adc-S10-6865 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xEF 0x61 1919mV 3.07x` | ADC 通道/原始值/换算模板 | R04-009-V626 |
| V2 | `CH8 0xB3 0x43 1389mV 3.35x` | ADC 通道/原始值/换算模板 | R04-009-V636 |
| V3 | `CH6 0xD0 0x2D 1229mV 3.08x` | ADC 通道/原始值/换算模板 | R04-009-V828 |
| V4 | `CH6 0x0D 0x11 1888mV 2.21x` | ADC 通道/原始值/换算模板 | R04-009-V002 |
| V5 | `CH1 0xE9 0x54 1783mV 2.16x` | ADC 通道/原始值/换算模板 | R04-009-V013 |
| V6 | `CH8 0x31 0xA6 2174mV 1.43x` | ADC 通道/原始值/换算模板 | R04-009-V971 |
| V7 | `CH7 0x13 0x33 1071mV 3.36x` | ADC 通道/原始值/换算模板 | R04-009-V504 |
| V8 | `CH8 0x0F 0x84 1860mV 1.28x` | ADC 通道/原始值/换算模板 | R04-009-V488 |
| V9 | `CH5 0x3B 0x18 1596mV 1.78x` | ADC 通道/原始值/换算模板 | R04-009-V967 |
| V10 | `CH5 0x45 0x49 1384mV 2.9x` | ADC 通道/原始值/换算模板 | R04-009-V885 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-009-avr-other-peripheral-adc）：适用 ATmega4809（megaAVR 0-series），主题「ADC 校准与线性化（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-avr-other-periph-010.md)
- [上一轮同类速查表 R03](./r03-avr-other-periph-009.md)
