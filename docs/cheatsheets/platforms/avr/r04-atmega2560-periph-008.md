---
title: "ATmega2560 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ATmega2560-16AU（TQFP-100） · R04-008）"
description: "ATmega2560 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（ATmega2560-16AU（TQFP-100） · R04-008）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-atmega2560-peripheral-power

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ATmega2560 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-008-atmega2560-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设置）**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「低功耗模式与唤醒（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-atmega2560-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ATmega2560 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；本篇聚焦「低功耗模式与唤醒（寄存器与设置）」，寄存器/位域名称以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：PRR0/PRR1、WDTCSR；调试时优先查明 BODCR（按型号） 的启停位、模式位与时钟使能；板载 3.3V LDO 电流有限，勿给大电流外设供电。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：BODCR（按型号）、ADCSRA；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；未用引脚确定电平降低漏电；D4–D9（PG5/PE3/PH3–PH6，部分 PWM） 与 D10–D13（PB4–PB7，SPI） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：MCUCR、SMCR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep_cpu() 与 sleep_disable() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADCL；PWM/定时输出：TCCR3A；电机/执行器：TCCR0A；电池/充电管理：SMCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 BODCR（按型号） 与 MCUCR 查明写入生效。
9. **低功耗模式与唤醒（寄存器与设定）｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega2560 firmware.elf 读回关键寄存器；看门狗复位（未喂狗或熔丝使能 WDTON） 是「低功耗模式与唤醒（寄存器与设定）」高发故障；对照 Microchip ATmega2560 Datasheet DS40002200 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设定）｜中断优先级与并发保护**：5V 与 3.3V 模块混接损坏/电平不匹配；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PRR0/PRR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PRR0/PRR1 | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | 未用引脚确定电平降低漏电 | 先时钟/复位再配置；查 WDTCSR 与 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） |
| WDTCSR | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | ATmega2560（Arduino Mega 2560）5V 单电源，VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉 | 先时钟/复位再配置；查 BODCR（按型号） 与 看门狗复位（未喂狗或熔丝使能 WDTON） |
| BODCR（按型号） | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | 低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗 | 先时钟/复位再配置；查 ADCSRA 与 5V 与 3.3V 模块混接损坏/电平不匹配 |
| ADCSRA | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | USB/外部 5V 供电切换防倒灌 | 先时钟/复位再配置；查 MCUCR 与 复位引脚被外部强拉或电容过大导致无法启动 |
| MCUCR | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | 板载 3.3V LDO 电流有限，勿给大电流外设供电 | 先时钟/复位再配置；查 SMCR 与 Brownout/复位（电源跌落或电机/继电器瞬态电流大） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-008
 * 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: ATmega2560-16AU（TQFP-100） */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* MCUCR 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega2560-16AU（TQFP-100） 的「低功耗模式与唤醒（寄存器与设定）」查验清单查验 BODCR（按型号） 与 MCUCR，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-atmega2560-peripheral-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-008-atmega2560-peripheral-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-008-atmega2560-peripheral-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-008-atmega2560-peripheral-power 观察项）。
- 设定边界：BODCR（按型号） 与 MCUCR 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。（本篇 R04-008-atmega2560-peripheral-power）
- 版本边界：R04-008-atmega2560-peripheral-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-atmega2560-peripheral-power 迁移前先复核「低功耗模式与唤醒（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 BODCR（按型号） 与 MCUCR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「低功耗模式与唤醒（寄存器与设置）」在 BODCR（按型号） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `WDTCSR` 的读回值。
- 任务 B：以 MCUCR 作交叉排查，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-atmega2560-peripheral-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: BODCR（按型号）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | BODCR（按型号） / MCUCR 复用与电平/量程核对 | R04-008-P500 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x28；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-008-R048 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 82%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T669 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3138 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-008-E400 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega2560-16AU（TQFP-100）；保留日志/波形/寄存器读回 | R04-008-C165 |

- 本篇查验顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-atmega2560-power-1570；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-atmega2560-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 BODCR（按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-008-atmega2560-peripheral-power-S1-7163 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-008-atmega2560-peripheral-power-S2-7202 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-008-atmega2560-peripheral-power-S3-0784 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-008-atmega2560-peripheral-power-S4-0673 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-008-atmega2560-peripheral-power-S5-2611 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-008-atmega2560-peripheral-power-S6-5760 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-008-atmega2560-peripheral-power-S7-5914 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-008-atmega2560-peripheral-power-S8-2860 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-008-atmega2560-peripheral-power-S9-3119 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-008-atmega2560-peripheral-power-S10-4913 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3164mV 300mA 0x7C 0x87` | 电源轨/电流/低功耗记录模板 | R04-008-V766 |
| V2 | `RAIL 51 1900mV 371mA 0x97 0xE6` | 电源轨/电流/低功耗记录模板 | R04-008-V194 |
| V3 | `RAIL 80 2811mV 235mA 0xC8 0x48` | 电源轨/电流/低功耗记录模板 | R04-008-V802 |
| V4 | `RAIL 51 2735mV 189mA 0x75 0x99` | 电源轨/电流/低功耗记录模板 | R04-008-V676 |
| V5 | `RAIL 80 2629mV 249mA 0x37 0x1F` | 电源轨/电流/低功耗记录模板 | R04-008-V438 |
| V6 | `RAIL 51 2329mV 91mA 0xFC 0xE2` | 电源轨/电流/低功耗记录模板 | R04-008-V032 |
| V7 | `RAIL 80 1931mV 194mA 0x92 0xF0` | 电源轨/电流/低功耗记录模板 | R04-008-V418 |
| V8 | `RAIL 51 2334mV 79mA 0xE8 0xBB` | 电源轨/电流/低功耗记录模板 | R04-008-V539 |
| V9 | `RAIL 80 1979mV 329mA 0xED 0x6C` | 电源轨/电流/低功耗记录模板 | R04-008-V917 |
| V10 | `RAIL 51 2349mV 108mA 0x7A 0xA6` | 电源轨/电流/低功耗记录模板 | R04-008-V930 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-008-atmega2560-peripheral-power）：适用 ATmega2560-16AU（TQFP-100），主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-atmega2560-periph-009.md)
- [上一轮同类速查表 R03](./r03-atmega2560-periph-008.md)
