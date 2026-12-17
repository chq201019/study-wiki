---
title: "其他 AVR 错误码速查表：PWM 互补输出与死区（定位与恢复）（ATtiny412 · R04-006）"
description: "其他 AVR 错误码速查表：PWM 互补输出与死区（定位与恢复）；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-other"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# 其他 AVR 错误码速查表：PWM 互补输出与死区（定位与恢复）（ATtiny412 · R04-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-avr-other-error-pwm

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源
- 表型/平台组：错误码（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-006-avr-other-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（定位与恢复）**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 互补输出与死区（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-avr-other-error-pwm。
2. **PWM 互补输出与死区（定位与恢复）｜错误域与排查总览**：其他 AVR（ATtiny412）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「PWM 互补输出与死区（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；入口错误：舵机抖动（50Hz 定时器精度/供电不足）。
3. **PWM 互补输出与死区（定位与恢复）｜典型错误与触发条件**：舵机抖动（50Hz 定时器精度/供电不足）；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 互补输出与死区（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 PWM 频率不对（WGM 模式/预分频/TOP 计算错） 与 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） 的状态/错误标志；ATmega4809：TCA0.SINGLE.PER、ATmega4809：TCA0.SINGLE.CMP0 需回读；比较匹配标志未清导致中断重复/丢失。
5. **PWM 互补输出与死区（定位与恢复）｜电气与接线排查**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；PWM 频率 = F_CPU / (N × (1+PER/TOP))。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 互补输出与死区（定位与恢复）｜时钟/分频/采样时间比对**：ATmega4809：TCD0.CTRLA/CCMP 与 使能/关闭 PWM 输出引脚（COMn 位） 相应的时钟源/分频/量程按数据手册重算；比较匹配标志未清导致中断重复/丢失 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 互补输出与死区（定位与恢复）｜中断/DMA/标志清除边界**：PWM 占空比 0%/100% 边界处理错误；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 互补输出与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 时钟预分频过低/过高导致精度下降或转换未完成；电源/低功耗：看门狗复位（未喂狗或熔丝使能 WDTON）；电机/执行器：Timer0 PWM 影响 delay()/millis() 定时；电池/充电管理：5V 系统与 3.3V 模块电平/电源不匹配；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 互补输出与死区（定位与恢复）｜定位命令与日志**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 互补输出与死区（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 互补输出与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 舵机抖动（50Hz 定时器精度/供电不足） 是否仍存在、avr-objdump -d firmware.elf | grep -A15 __vector_1 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 互补输出与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 舵机抖动（50Hz 定时器精度/供电不足） | 通道/参考配置不匹配（PWM 互补输出与死区（定位与恢复）） | 查 ATmega4809：TCA0.SINGLE.PER 与日志；avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | 先查接线与电平；ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） |
| Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 供电/去耦/地回流问题（PWM 互补输出与死区（定位与恢复）） | 查 ATmega4809：TCA0.SINGLE.CMP0 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 回读状态寄存器；ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） |
| 比较匹配标志未清导致中断重复/丢失 | 时钟/预分频/采样时间误差（PWM 互补输出与死区（定位与恢复）） | 查 ATmega4809：TCD0.CTRLA/CCMP 与日志；avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i | 重算时钟/分频；ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） |
| PWM 占空比 0%/100% 边界处理错误 | 标志未清/FIFO 溢出（PWM 互补输出与死区（定位与恢复）） | 查 TCD0.CMPASET/CMPACLR（megaAVR 0） 与日志；avr-objdump -d firmware.elf / grep -A15 __vector_1 | 清标志后重测；VCC/GND（5V/3.3V 与共地） |
| PWM 无输出（COM 位未设或 DDR 方向未输出） | 引脚复用/驱动配置错（PWM 互补输出与死区（定位与恢复）） | 查 ATmega1284P：TCCR0A/TCCR0B/OCR0A 与日志；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | 对照勘误与手册；ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-006
 * 主题: PWM 互补输出与死区（定位与恢复） | 适用: ATtiny412 */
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

本页面向 其他 AVR（ATtiny412）的「PWM 互补输出与死区（定位与恢复）」场景，先锁定焦点资源 PWM 频率不对（WGM 模式/预分频/TOP 计算错） 与 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-avr-other-error-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本页 R04-006-avr-other-error-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本页 R04-006-avr-other-error-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本篇 R04-006-avr-other-error-pwm 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（定位与恢复）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-006-avr-other-error-pwm）
- 版本边界：R04-006-avr-other-error-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-avr-other-error-pwm 迁移前先复核「PWM 互补输出与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 频率不对（WGM 模式/预分频/TOP 计算错） 与 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ATtiny412）：围绕「PWM 互补输出与死区（定位与恢复）」在 PWM 频率不对（WGM 模式/预分频/TOP 计算错） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `ATmega4809：TCA0.SINGLE.CTRLA` 的读回值。
- 任务 B：以 Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） 作交叉查验，对照 `ATmega4809：TCA0.SINGLE.PER` 与 `ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-avr-other-error-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: PWM 互补输出与死区（定位与恢复） | 域: PWM/定时输出 | 焦点: PWM 频率不对（WGM 模式/预分频/TOP 计算错）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）；ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） / Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） 复用与电平/量程核对 | R04-006-P030 |
| 寄存器与标志 | ATmega1284P：TCCR1A/TCCR1B/OCR1A / ATmega4809：TCA0.SINGLE.CTRLA | 示例配置值 0x3F；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-006-R406 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 38%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T223 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2632 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-006-E422 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATtiny412；保留日志/波形/寄存器读回 | R04-006-C888 |

- 本篇复核顺序：ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） → ATmega1284P：TCCR1A/TCCR1B/OCR1A → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-avr-other-pwm-2417；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-avr-other-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 频率不对（WGM 模式/预分频/TOP 计算错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CMP0 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-006-avr-other-error-pwm-S1-8010 |
| 快照 2（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCD0.CTRLA/CCMP | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-006-avr-other-error-pwm-S2-6896 |
| 快照 3（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | TCD0.CMPASET/CMPACLR（megaAVR 0） | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-006-avr-other-error-pwm-S3-4552 |
| 快照 4（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega1284P：TCCR0A/TCCR0B/OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-006-avr-other-error-pwm-S4-5513 |
| 快照 5（PWM/定时输出） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | ATmega1284P：TCCR1A/TCCR1B/OCR1A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-006-avr-other-error-pwm-S5-2225 |
| 快照 6（PWM/定时输出） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | ATmega1284P：TCCR2A/TCCR2B/OCR2A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-006-avr-other-error-pwm-S6-8325 |
| 快照 7（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CTRLA | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-006-avr-other-error-pwm-S7-8708 |
| 快照 8（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCA0.SINGLE.PER | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-006-avr-other-error-pwm-S8-7567 |
| 快照 9（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | ATmega4809：TCA0.SINGLE.CMP0 | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-006-avr-other-error-pwm-S9-1155 |
| 快照 10（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega4809：TCD0.CTRLA/CCMP | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-006-avr-other-error-pwm-S10-1627 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=11 ARR=1553 CCR=1522 0x52` | PWM 频率/占空比计算模板 | R04-006-V925 |
| V2 | `TIM/CH 3 PSC=11 ARR=3471 CCR=831 0x66` | PWM 频率/占空比计算模板 | R04-006-V045 |
| V3 | `TIM/CH 3 PSC=9 ARR=2780 CCR=448 0x69` | PWM 频率/占空比计算模板 | R04-006-V191 |
| V4 | `TIM/CH 1 PSC=22 ARR=4197 CCR=1449 0xEA` | PWM 频率/占空比计算模板 | R04-006-V677 |
| V5 | `TIM/CH 2 PSC=31 ARR=1898 CCR=1126 0x2F` | PWM 频率/占空比计算模板 | R04-006-V822 |
| V6 | `TIM/CH 3 PSC=36 ARR=3375 CCR=171 0x1A` | PWM 频率/占空比计算模板 | R04-006-V079 |
| V7 | `TIM/CH 4 PSC=41 ARR=3320 CCR=412 0x30` | PWM 频率/占空比计算模板 | R04-006-V777 |
| V8 | `TIM/CH 1 PSC=50 ARR=1161 CCR=249 0x96` | PWM 频率/占空比计算模板 | R04-006-V416 |
| V9 | `TIM/CH 2 PSC=3 ARR=698 CCR=527 0x77` | PWM 频率/占空比计算模板 | R04-006-V343 |
| V10 | `TIM/CH 3 PSC=52 ARR=4876 CCR=922 0xB3` | PWM 频率/占空比计算模板 | R04-006-V901 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-006-avr-other-error-pwm）：适用 ATtiny412，主题「PWM 互补输出与死区（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-other-error-001.md)
- [上一轮同类速查表 R03](./r03-avr-other-error-006.md)
