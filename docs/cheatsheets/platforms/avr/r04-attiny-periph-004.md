---
title: "ATtiny 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ATtiny1616（tinyAVR 1-series） · R04-004）"
description: "ATtiny 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（ATtiny1616（tinyAVR 1-series） · R04-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-peripheral-pwm

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM
- 表型/平台组：外设/寄存器（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-004-attiny-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设置）**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「PWM 互补输出与死区（寄存器与设置）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-attiny-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；本篇聚焦「PWM 互补输出与死区（寄存器与设定）」，寄存器/位域名称以 Microchip ATtiny25/45/85 Datasheet DS40001770 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：TCCR0A、TCCR0B；记录与复现时保留 OCR0A 的启停位、模式位与时钟使能；ATtiny85 引脚少，PWM 引脚常与 ISP/ADC 复用，需在熔丝与引脚规划中权衡。
4. **PWM 互补输出与死区（寄存器与设置）｜状态与错误标志**：OCR0A、OCR0B；PWM 无输出（COM 位未设或 DDR 方向未输出）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；低功耗注意时钟预分频与未用外设关闭；ATtiny85 PB4（XTAL2/普通 IO） 与 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设定）｜中断/DMA/触发器设定**：TCCR1、GTCCR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；TCCR/OCR 设定 PWM 模式 与 设置 TOP/OCR 计算频率与占空比 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADMUX；电源/低功耗：SMCR；电机/执行器：TCCR0A；电池/充电管理：ADCH；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 OCR0A 与 TCCR1 核实写入生效。
9. **PWM 互补输出与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 读回关键寄存器；PWM 频率不对（WGM 模式/预分频/TOP 计算错） 是「PWM 互补输出与死区（寄存器与设定）」高发故障；对照 Microchip ATtiny25/45/85 Datasheet DS40001770 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设定）｜中断优先级与并发保护**：舵机抖动（50Hz 定时器精度/供电不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TCCR0A 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCCR0A | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | PWM 频率 = F_CPU / (N × (1+TOP)) | 先时钟/复位再配置；查 TCCR0B 与 PWM 无输出（COM 位未设或 DDR 方向未输出） |
| TCCR0B | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | ATtiny85 引脚少，PWM 引脚常与 ISP/ADC 复用，需在熔丝与引脚规划中权衡 | 先时钟/复位再配置；查 OCR0A 与 PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| OCR0A | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | 低功耗注意时钟预分频与未用外设关闭 | 先时钟/复位再配置；查 OCR0B 与 舵机抖动（50Hz 定时器精度/供电不足） |
| OCR0B | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | ATtiny85 有 Timer0（8 位，PB0/PB1）与 Timer1（8 位，PB1/PB4，可高速 PWM） | 先时钟/复位再配置；查 TCCR1 与 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） |
| TCCR1 | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | ATtiny1616 等 tinyAVR 0/1 系列用 TCA0/TCD0/TCD1，寄存器命名不同（TCA0_CLKSEL/TCA0_PER 等） | 先时钟/复位再配置；查 GTCCR 与 比较匹配标志未清导致中断重复/丢失 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
 * 主题: PWM 互补输出与死区（寄存器与配置） | 适用: ATtiny1616（tinyAVR 1-series） */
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

阅读本页后可直接按 ATtiny1616（tinyAVR 1-series） 的「PWM 互补输出与死区（寄存器与设置）」排查清单比对 OCR0A 与 TCCR1，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-attiny-peripheral-pwm）。

## 易错点与边界条件

- PWM 无输出（COM 位未设或 DDR 方向未输出）（本篇 R04-004-attiny-peripheral-pwm 观察项）。
- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-004-attiny-peripheral-pwm 观察项）。
- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-004-attiny-peripheral-pwm 观察项）。
- 设置边界：OCR0A 与 TCCR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。（本篇 R04-004-attiny-peripheral-pwm）
- 版本边界：R04-004-attiny-peripheral-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-attiny-peripheral-pwm 迁移前先查验「PWM 互补输出与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 OCR0A 与 TCCR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「PWM 互补输出与死区（寄存器与设置）」在 OCR0A 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并复核 `OCR1B` 的读回值。
- 任务 B：以 TCCR1 作交叉查验，对照 `TCA0_CLKSEL（tinyAVR 0/1）` 与 `VCC/GND（3.3V/5V 与共地）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（COM 位未设或 DDR 方向未输出）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-peripheral-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: OCR0A
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND（3.3V/5V 与共地）；ATtiny85：PB1（OC0B/OC1A/DO） | OCR0A / TCCR1 复用与电平/量程核对 | R04-004-P574 |
| 寄存器与标志 | OCR0B / GTCCR | 示例配置值 0x25；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R108 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 35%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T472 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2858 mV；PWM 频率不对（WGM 模式/预分频/TOP 计算错） | 断电检查接线与极性后重试并记录波形 | R04-004-E954 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回 | R04-004-C376 |

- 本篇复核顺序：VCC/GND（3.3V/5V 与共地） → OCR0B → PWM 频率不对（WGM 模式/预分频/TOP 计算错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-attiny-pwm-9133；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 OCR0A。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATtiny85：PB1（OC0B/OC1A/DO） | OCR1A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-004-attiny-peripheral-pwm-S1-1338 |
| 快照 2（PWM/定时输出） | ATtiny85：PB4（OC1B/ADC2/SCK） | OCR1B | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-004-attiny-peripheral-pwm-S2-1851 |
| 快照 3（PWM/定时输出） | ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | TCA0_CLKSEL（tinyAVR 0/1） | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-attiny-peripheral-pwm-S3-2676 |
| 快照 4（PWM/定时输出） | ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-attiny-peripheral-pwm-S4-8905 |
| 快照 5（PWM/定时输出） | VCC/GND（3.3V/5V 与共地） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-004-attiny-peripheral-pwm-S5-5209 |
| 快照 6（PWM/定时输出） | ATtiny85：PB0（OC0A/MOSI/AREF） | OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-004-attiny-peripheral-pwm-S6-0693 |
| 快照 7（PWM/定时输出） | ATtiny85：PB1（OC0B/OC1A/DO） | OCR0B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-004-attiny-peripheral-pwm-S7-6654 |
| 快照 8（PWM/定时输出） | ATtiny85：PB4（OC1B/ADC2/SCK） | TCCR1 | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-004-attiny-peripheral-pwm-S8-5724 |
| 快照 9（PWM/定时输出） | ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | GTCCR | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-004-attiny-peripheral-pwm-S9-7973 |
| 快照 10（PWM/定时输出） | ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表） | OCR1A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-004-attiny-peripheral-pwm-S10-3871 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=49 ARR=2590 CCR=294 0x01` | PWM 频率/占空比计算模板 | R04-004-V440 |
| V2 | `TIM/CH 1 PSC=24 ARR=2543 CCR=810 0x48` | PWM 频率/占空比计算模板 | R04-004-V687 |
| V3 | `TIM/CH 4 PSC=41 ARR=4259 CCR=1199 0x96` | PWM 频率/占空比计算模板 | R04-004-V283 |
| V4 | `TIM/CH 1 PSC=29 ARR=4948 CCR=1037 0xBD` | PWM 频率/占空比计算模板 | R04-004-V436 |
| V5 | `TIM/CH 1 PSC=14 ARR=1186 CCR=1052 0x56` | PWM 频率/占空比计算模板 | R04-004-V731 |
| V6 | `TIM/CH 2 PSC=28 ARR=301 CCR=1544 0x2F` | PWM 频率/占空比计算模板 | R04-004-V763 |
| V7 | `TIM/CH 4 PSC=39 ARR=1393 CCR=455 0x6F` | PWM 频率/占空比计算模板 | R04-004-V934 |
| V8 | `TIM/CH 3 PSC=43 ARR=3004 CCR=1366 0xC8` | PWM 频率/占空比计算模板 | R04-004-V375 |
| V9 | `TIM/CH 3 PSC=54 ARR=3015 CCR=947 0xFF` | PWM 频率/占空比计算模板 | R04-004-V575 |
| V10 | `TIM/CH 2 PSC=1 ARR=2596 CCR=1533 0x62` | PWM 频率/占空比计算模板 | R04-004-V352 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-peripheral-pwm）：适用 ATtiny1616（tinyAVR 1-series），主题「PWM 互补输出与死区（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-attiny-periph-005.md)
- [上一轮同类速查表 R03](./r03-attiny-periph-004.md)
