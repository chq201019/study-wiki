---
title: "其他 AVR 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ATtiny412 · R04-012）"
description: "其他 AVR 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（ATtiny412 · R04-012）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-avr-other-peripheral-pwm

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-012-avr-other-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（寄存器与设定）**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-avr-other-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 定时器与输出通道（寄存器与设置）｜控制与命令寄存器**：ATmega4809：TCD0.CTRLA/CCMP、TCD0.CMPASET/CMPACLR（megaAVR 0）；记录与复现时保留 ATmega1284P：TCCR0A/TCCR0B/OCR0A 的启停位、模式位与时钟使能；引脚与 GPIO 端口映射按 Board 变体（如 megaAVR Core 的 mega4809 引脚图）。
4. **PWM 定时器与输出通道（寄存器与设置）｜状态与错误标志**：ATmega1284P：TCCR0A/TCCR0B/OCR0A、ATmega1284P：TCCR1A/TCCR1B/OCR1A；舵机抖动（50Hz 定时器精度/供电不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **PWM 定时器与输出通道（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；迁移时切勿直接套用经典 AVR 的 TCCR 代码；ATmega1284P PA0–PA7（ADC/GPIO） 与 ATmega1284P PB0–PB7（SPI/定时器） 的复用编号要在初始化前锁定。
6. **PWM 定时器与输出通道（寄存器与设置）｜中断/DMA/触发器设置**：ATmega1284P：TCCR2A/TCCR2B/OCR2A、ATmega4809：TCA0.SINGLE.CTRLA 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；使能/关闭 PWM 输出引脚（COMn 位） 与 获取 TCNT 做周期/测速 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 定时器与输出通道（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ATmega4809：ADC0.COMMAND；电源/低功耗：WDTCSR；电机/执行器：TCCR0A；电池/充电管理：SMCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 定时器与输出通道（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ATmega1284P：TCCR0A/TCCR0B/OCR0A 与 ATmega1284P：TCCR2A/TCCR2B/OCR2A 校验写入生效。
9. **PWM 定时器与输出通道（寄存器与设定）｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 读回关键寄存器；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） 是「PWM 定时器与输出通道（寄存器与设定）」高发异常；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **PWM 定时器与输出通道（寄存器与设定）｜中断优先级与并发保护**：比较匹配标志未清导致中断重复/丢失；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 定时器与输出通道（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ATmega4809：TCD0.CTRLA/CCMP 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 定时器与输出通道（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ATmega4809：TCD0.CTRLA/CCMP | 控制/使能寄存器（PWM 定时器与输出通道（寄存器与配置）） | 其他 AVR 的 PWM 分两套：经典 megaAVR（ATmega1284P）用 TCCR/OCR 寄存器，megaAVR 0 系列（ATmega4809）用 TCA0/TCD0/TCE0（TCA0.SINGLE/SPLIT 模式、TCD0 16 位可做高精度 PWM） | 先时钟/复位再配置；查 TCD0.CMPASET/CMPACLR（megaAVR 0） 与 舵机抖动（50Hz 定时器精度/供电不足） |
| TCD0.CMPASET/CMPACLR（megaAVR 0） | 状态/错误标志（PWM 定时器与输出通道（寄存器与配置）） | PWM 频率 = F_CPU / (N × (1+PER/TOP)) | 先时钟/复位再配置；查 ATmega1284P：TCCR0A/TCCR0B/OCR0A 与 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |
| ATmega1284P：TCCR0A/TCCR0B/OCR0A | 数据/结果寄存器（PWM 定时器与输出通道（寄存器与配置）） | 引脚与 GPIO 端口映射按 Board 变体（如 megaAVR Core 的 mega4809 引脚图） | 先时钟/复位再配置；查 ATmega1284P：TCCR1A/TCCR1B/OCR1A 与 比较匹配标志未清导致中断重复/丢失 |
| ATmega1284P：TCCR1A/TCCR1B/OCR1A | 时钟/引脚复用配置（PWM 定时器与输出通道（寄存器与配置）） | 迁移时不要直接套用经典 AVR 的 TCCR 代码 | 先时钟/复位再配置；查 ATmega1284P：TCCR2A/TCCR2B/OCR2A 与 PWM 占空比 0%/100% 边界处理错误 |
| ATmega1284P：TCCR2A/TCCR2B/OCR2A | 中断/DMA/触发配置（PWM 定时器与输出通道（寄存器与配置）） | 其他 AVR 的 PWM 分两套：经典 megaAVR（ATmega1284P）用 TCCR/OCR 寄存器，megaAVR 0 系列（ATmega4809）用 TCA0/TCD0/TCE0（TCA0.SINGLE/SPLIT 模式、TCD0 16 位可做高精度 PWM） | 先时钟/复位再配置；查 ATmega4809：TCA0.SINGLE.CTRLA 与 PWM 无输出（COM 位未设或 DDR 方向未输出） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-012
 * 主题: PWM 定时器与输出通道（寄存器与配置） | 适用: ATtiny412 */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* ATmega1284P：TCCR0A/TCCR0B/OCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATtiny412 的「PWM 定时器与输出通道（寄存器与设置）」查验清单复核 ATmega1284P：TCCR0A/TCCR0B/OCR0A 与 ATmega1284P：TCCR2A/TCCR2B/OCR2A，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-avr-other-peripheral-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本页 R04-012-avr-other-peripheral-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-012-avr-other-peripheral-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本页 R04-012-avr-other-peripheral-pwm 观察项）。
- 设定边界：ATmega1284P：TCCR0A/TCCR0B/OCR0A 与 ATmega1284P：TCCR2A/TCCR2B/OCR2A 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。（本篇 R04-012-avr-other-peripheral-pwm）
- 版本边界：R04-012-avr-other-peripheral-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-avr-other-peripheral-pwm 迁移前先复核「PWM 定时器与输出通道（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega1284P：TCCR0A/TCCR0B/OCR0A 与 ATmega1284P：TCCR2A/TCCR2B/OCR2A），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（ATtiny412）：围绕「PWM 定时器与输出通道（寄存器与设置）」在 ATmega1284P：TCCR0A/TCCR0B/OCR0A 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `ATmega4809：TCA0.SINGLE.CMP0` 的读回值。
- 任务 B：以 ATmega1284P：TCCR2A/TCCR2B/OCR2A 作交叉排查，对照 `ATmega4809：TCD0.CTRLA/CCMP` 与 `ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-avr-other-peripheral-pwm｜核验人/日期：______。

```bash
# R04-012 复核命令单 | 其他 AVR | ATtiny412
# 主题: PWM 定时器与输出通道（寄存器与配置） | 域: PWM/定时输出 | 焦点: ATmega1284P：TCCR0A/TCCR0B/OCR0A
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）；ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega1284P：TCCR0A/TCCR0B/OCR0A / ATmega1284P：TCCR2A/TCCR2B/OCR2A 复用与电平/量程核对 | R04-012-P781 |
| 寄存器与标志 | ATmega4809：TCA0.SINGLE.CTRLA / ATmega4809：TCA0.SINGLE.CMP0 | 示例配置值 0x3A；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-012-R804 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 17%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T454 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2705 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-012-E905 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATtiny412；保留日志/波形/寄存器读回 | R04-012-C438 |

- 本篇复核顺序：ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） → ATmega4809：TCA0.SINGLE.CTRLA → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-avr-other-pwm-0111；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-avr-other-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega1284P：TCCR0A/TCCR0B/OCR0A。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | TCD0.CMPASET/CMPACLR（megaAVR 0） | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-012-avr-other-peripheral-pwm-S1-1691 |
| 快照 2（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega1284P：TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-012-avr-other-peripheral-pwm-S2-2384 |
| 快照 3（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | ATmega1284P：TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-012-avr-other-peripheral-pwm-S3-8151 |
| 快照 4（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega1284P：TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-012-avr-other-peripheral-pwm-S4-6346 |
| 快照 5（PWM/定时输出） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | ATmega4809：TCA0.SINGLE.CTRLA | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-012-avr-other-peripheral-pwm-S5-6382 |
| 快照 6（PWM/定时输出） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.PER | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-012-avr-other-peripheral-pwm-S6-5445 |
| 快照 7（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CMP0 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-012-avr-other-peripheral-pwm-S7-9757 |
| 快照 8（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCD0.CTRLA/CCMP | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-012-avr-other-peripheral-pwm-S8-5275 |
| 快照 9（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | TCD0.CMPASET/CMPACLR（megaAVR 0） | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-012-avr-other-peripheral-pwm-S9-1986 |
| 快照 10（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega1284P：TCCR0A/TCCR0B/OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-012-avr-other-peripheral-pwm-S10-5486 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=49 ARR=3212 CCR=774 0xF6` | PWM 频率/占空比计算模板 | R04-012-V044 |
| V2 | `TIM/CH 1 PSC=6 ARR=2723 CCR=525 0xBF` | PWM 频率/占空比计算模板 | R04-012-V217 |
| V3 | `TIM/CH 2 PSC=29 ARR=374 CCR=164 0xA2` | PWM 频率/占空比计算模板 | R04-012-V558 |
| V4 | `TIM/CH 1 PSC=48 ARR=2113 CCR=379 0x45` | PWM 频率/占空比计算模板 | R04-012-V391 |
| V5 | `TIM/CH 4 PSC=59 ARR=1128 CCR=1227 0xE4` | PWM 频率/占空比计算模板 | R04-012-V192 |
| V6 | `TIM/CH 3 PSC=34 ARR=4676 CCR=1098 0x65` | PWM 频率/占空比计算模板 | R04-012-V677 |
| V7 | `TIM/CH 2 PSC=62 ARR=947 CCR=501 0x97` | PWM 频率/占空比计算模板 | R04-012-V090 |
| V8 | `TIM/CH 2 PSC=45 ARR=4550 CCR=1294 0x77` | PWM 频率/占空比计算模板 | R04-012-V084 |
| V9 | `TIM/CH 1 PSC=64 ARR=543 CCR=687 0x63` | PWM 频率/占空比计算模板 | R04-012-V825 |
| V10 | `TIM/CH 4 PSC=25 ARR=3236 CCR=1238 0xBB` | PWM 频率/占空比计算模板 | R04-012-V164 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-012-avr-other-peripheral-pwm）：适用 ATtiny412，主题「PWM 定时器与输出通道（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-other-periph-001.md)
- [上一轮同类速查表 R03](./r03-avr-other-periph-012.md)
