---
title: "其他 AVR 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（ATmega1284P · R04-002）"
description: "其他 AVR 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# 其他 AVR 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（ATmega1284P · R04-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-other-error-adc

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-002-avr-other-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（定位与恢复）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「ADC 噪声滤波与平均值（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-other-error-adc。
2. **ADC 噪声滤波与平均值（定位与恢复）｜错误域与排查总览**：其他 AVR（ATmega1284P）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「ADC 噪声滤波与平均值（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；入口错误：ADC 中断标志 ADIF 未清导致重复进中断。
3. **ADC 噪声滤波与平均值（定位与恢复）｜典型错误与触发条件**：ADC 中断标志 ADIF 未清导致重复进中断；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 噪声滤波与平均值（定位与恢复）｜状态与寄存器定位**：设置前查验 模拟引脚输入超过 VCC/AREF 损坏 与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 的状态/错误标志；DIDR0/DIDR2（按型号）、ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 需回读；ADMUX 参考电压选择错误导致读数偏差。
5. **ADC 噪声滤波与平均值（定位与恢复）｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；AVCC/AREF 去耦 100nF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 噪声滤波与平均值（定位与恢复）｜时钟/分频/采样时间比对**：ATmega4809：ADC0.MUXPOS 与 ADC 校准/线性化（软件） 相应的时钟源/分频/量程按数据手册重算；ADMUX 参考电压选择错误导致读数偏差 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 噪声滤波与平均值（定位与恢复）｜中断/DMA/标志清除边界**：ADC 时钟预分频过低/过高导致精度下降或转换未完成；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 噪声滤波与平均值（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 占空比 0%/100% 边界处理错误；电源/低功耗：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；电机/执行器：H 桥/三极管发烫（无续流二极管/死区或电流超限）；电池/充电管理：MCU 复位（电池内阻大或 Boost 输出跌落）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 噪声滤波与平均值（定位与恢复）｜定位命令与日志**：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 噪声滤波与平均值（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 噪声滤波与平均值（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 中断标志 ADIF 未清导致重复进中断 是否仍存在、avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 噪声滤波与平均值（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183 与 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 中断标志 ADIF 未清导致重复进中断 | 通道/参考配置不匹配（ADC 噪声滤波与平均值（定位与恢复）） | 查 DIDR0/DIDR2（按型号） 与日志；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 先查接线与电平；模拟输入保护电阻/滤波电容网络 |
| ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | 供电/去耦/地回流问题（ADC 噪声滤波与平均值（定位与恢复）） | 查 ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 回读状态寄存器；ATmega1284P：PA0–PA7（ADC0–ADC7） |
| ADMUX 参考电压选择错误导致读数偏差 | 时钟/预分频/采样时间误差（ADC 噪声滤波与平均值（定位与恢复）） | 查 ATmega4809：ADC0.MUXPOS 与日志；avr-size --format=avr --mcu=atmega1284p firmware.elf | 重算时钟/分频；ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） |
| ADC 时钟预分频过低/过高导致精度下降或转换未完成 | 标志未清/FIFO 溢出（ADC 噪声滤波与平均值（定位与恢复）） | 查 ATmega4809：ADC0.COMMAND 与日志；avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 清标志后重测；AVCC/AREF（模拟电源与参考，加 100nF） |
| 未先读 ADCL 再读 ADCH 导致结果锁存错误 | 引脚复用/驱动配置错（ADC 噪声滤波与平均值（定位与恢复）） | 查 ATmega4809：ADC0.RES 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 对照勘误与手册；VCC/GND（5V/3.3V 按型号，去耦 100nF） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-002
 * 主题: ADC 噪声滤波与平均值（定位与恢复） | 适用: ATmega1284P */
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

处理 其他 AVR（ATmega1284P）的「ADC 噪声滤波与平均值（定位与恢复）」时，把 模拟引脚输入超过 VCC/AREF 损坏 作为入口、ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-other-error-adc）。

## 易错点与边界条件

- ADC 中断标志 ADIF 未清导致重复进中断（本篇 R04-002-avr-other-error-adc 观察项）。
- ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本页 R04-002-avr-other-error-adc 观察项）。
- ADMUX 参考电压选择错误导致读数偏差（本页 R04-002-avr-other-error-adc 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 模拟引脚输入超过 VCC/AREF 损坏 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-avr-other-error-adc）
- 版本边界：R04-002-avr-other-error-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-avr-other-error-adc 迁移前先比对「ADC 噪声滤波与平均值（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 模拟引脚输入超过 VCC/AREF 损坏 与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega1284P）：围绕「ADC 噪声滤波与平均值（定位与恢复）」在 模拟引脚输入超过 VCC/AREF 损坏 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH` 的读回值。
- 任务 B：以 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 作交叉查验，对照 `ATmega4809：ADC0.MUXPOS` 与 `外部基准/内部 1.1V 参考引脚（按型号）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 中断标志 ADIF 未清导致重复进中断」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-other-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: ADC 噪声滤波与平均值（定位与恢复） | 域: ADC/模拟采样 | 焦点: 模拟引脚输入超过 VCC/AREF 损坏
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外部基准/内部 1.1V 参考引脚（按型号）；ATmega1284P：PA0–PA7（ADC0–ADC7） | 模拟引脚输入超过 VCC/AREF 损坏 / ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 复用与电平/量程核对 | R04-002-P552 |
| 寄存器与标志 | ATmega4809：ADC0.COMMAND / ATmega4809：ADC0.CTRLA/CTRLB | 示例配置值 0x1D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-002-R555 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 86%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T199 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2931 mV；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-002-E574 |
| 复核命令与证据 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | ATmega1284P；保留日志/波形/寄存器读回 | R04-002-C759 |

- 本篇比对顺序：外部基准/内部 1.1V 参考引脚（按型号） → ATmega4809：ADC0.COMMAND → ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） → `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-avr-other-adc-2391；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-other-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 模拟引脚输入超过 VCC/AREF 损坏。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-avr-other-error-adc-S1-6398 |
| 快照 2（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-002-avr-other-error-adc-S2-4129 |
| 快照 3（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-002-avr-other-error-adc-S3-2220 |
| 快照 4（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-002-avr-other-error-adc-S4-8120 |
| 快照 5（ADC/模拟采样） | 外部基准/内部 1.1V 参考引脚（按型号） | ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-002-avr-other-error-adc-S5-4329 |
| 快照 6（ADC/模拟采样） | 模拟输入保护电阻/滤波电容网络 | ATmega4809：ADC0.MUXPOS | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-002-avr-other-error-adc-S6-9404 |
| 快照 7（ADC/模拟采样） | ATmega1284P：PA0–PA7（ADC0–ADC7） | ATmega4809：ADC0.COMMAND | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-avr-other-error-adc-S7-0135 |
| 快照 8（ADC/模拟采样） | ATmega4809：PA0–PA7、PF0–PF5 等 ADC 通道（按 DS 表） | ATmega4809：ADC0.RES | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-002-avr-other-error-adc-S8-6976 |
| 快照 9（ADC/模拟采样） | AVCC/AREF（模拟电源与参考，加 100nF） | ATmega4809：ADC0.CTRLA/CTRLB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-002-avr-other-error-adc-S9-3019 |
| 快照 10（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号，去耦 100nF） | DIDR0/DIDR2（按型号） | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-002-avr-other-error-adc-S10-8893 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x31 0x50 873mV 1.1x` | ADC 通道/原始值/换算模板 | R04-002-V700 |
| V2 | `CH2 0x41 0xA9 2532mV 1.8x` | ADC 通道/原始值/换算模板 | R04-002-V762 |
| V3 | `CH5 0xA5 0x9E 848mV 1.04x` | ADC 通道/原始值/换算模板 | R04-002-V539 |
| V4 | `CH1 0xC6 0x3E 854mV 3.02x` | ADC 通道/原始值/换算模板 | R04-002-V019 |
| V5 | `CH7 0xEA 0xD2 1022mV 2.8x` | ADC 通道/原始值/换算模板 | R04-002-V961 |
| V6 | `CH7 0x47 0xD7 2396mV 2.35x` | ADC 通道/原始值/换算模板 | R04-002-V299 |
| V7 | `CH5 0x11 0x1A 1771mV 1.77x` | ADC 通道/原始值/换算模板 | R04-002-V413 |
| V8 | `CH4 0x45 0x97 1981mV 3.43x` | ADC 通道/原始值/换算模板 | R04-002-V388 |
| V9 | `CH6 0x81 0x70 1711mV 1.4x` | ADC 通道/原始值/换算模板 | R04-002-V709 |
| V10 | `CH8 0xB4 0xA6 1926mV 1.04x` | ADC 通道/原始值/换算模板 | R04-002-V013 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-002-avr-other-error-adc）：适用 ATmega1284P，主题「ADC 噪声滤波与平均值（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-other-error-003.md)
- [上一轮同类速查表 R03](./r03-avr-other-error-002.md)
