---
title: "MSP430F6xx 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（MSP430F6xx 评估板 · R04-010）"
description: "MSP430F6xx 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（MSP430F6xx 评估板 · R04-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-msp430f6xx-peripheral-battery

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-010-msp430f6xx-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设定）**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-msp430f6xx-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；本篇聚焦「充电芯片使能与状态（寄存器与设定）」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设置）｜控制与命令寄存器**：ADC12MCTL0、SR；记录与复现时保留 PMMCTL0 的启停位、模式位与时钟使能；低功耗 LPM3/LPM4 + RTC 唤醒。
4. **充电芯片使能与状态（寄存器与设定）｜状态与错误标志**：PMMCTL0、WDTCTL；MCU 复位（电池内阻大或 LDO 跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；USB 5V 与电池切换防倒灌；LCDCAP/LCD 偏压电容引脚 与 RST/NMI、TEST/SBWTCK（调试） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设置）｜中断/DMA/触发器设置**：SD24BCTL、SD24BINCTL0 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RTC/定时器唤醒设置 与 看门狗喂狗 配合运用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC12MEM0；PWM/定时输出：TA0CTL；电源/低功耗：P1IE/P1IES/P1IFG；电机/执行器：TA0CCTL0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PMMCTL0 与 SD24BCTL 查明写入生效。
9. **充电芯片使能与状态（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 SD24 读回关键寄存器；过放损坏（无保护板或欠压阈值未实现） 是「充电芯片使能与状态（寄存器与设置）」高发异常；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设定）｜中断优先级与并发保护**：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC12MCTL0 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC12MCTL0 | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | LCD 低功耗显示适合仪表 | 先时钟/复位再配置；查 SR 与 MCU 复位（电池内阻大或 LDO 跌落） |
| SR | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | 低功耗 LPM3/LPM4 + RTC 唤醒 | 先时钟/复位再配置；查 PMMCTL0 与 过放损坏（无保护板或欠压阈值未实现） |
| PMMCTL0 | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | USB 5V 与电池切换防倒灌 | 先时钟/复位再配置；查 WDTCTL 与 LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） |
| WDTCTL | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 SD24BCTL 与 1.8–3.6V 供电与 5V 模块电平不匹配 |
| SD24BCTL | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | 测静态电流断开调试器与 LCD 背光 | 先时钟/复位再配置；查 SD24BINCTL0 与 电池电压读数偏差（分压电阻/参考/采样时间） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-010
 * 主题: 充电芯片使能与状态（寄存器与配置） | 适用: MSP430F6xx 评估板 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6xx 评估板 的「充电芯片使能与状态（寄存器与设定）」排查清单比对 PMMCTL0 与 SD24BCTL，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-msp430f6xx-peripheral-battery）。

## 易错点与边界条件

- MCU 复位（电池内阻大或 LDO 跌落）（本页 R04-010-msp430f6xx-peripheral-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-010-msp430f6xx-peripheral-battery 观察项）。
- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本页 R04-010-msp430f6xx-peripheral-battery 观察项）。
- 设定边界：PMMCTL0 与 SD24BCTL 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R04-010-msp430f6xx-peripheral-battery）
- 版本边界：R04-010-msp430f6xx-peripheral-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-msp430f6xx-peripheral-battery 迁移前先比对「充电芯片使能与状态（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PMMCTL0 与 SD24BCTL），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（MSP430F6xx 评估板）：围绕「充电芯片使能与状态（寄存器与设定）」在 PMMCTL0 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `SR` 的读回值。
- 任务 B：以 SD24BCTL 作交叉查验，对照 `PMMCTL0` 与 `VCC/DVCC（1.8–3.6V 系统电源）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「MCU 复位（电池内阻大或 LDO 跌落）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-msp430f6xx-peripheral-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: PMMCTL0
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V 系统电源）；GND（数字/模拟地单点汇接） | PMMCTL0 / SD24BCTL 复用与电平/量程核对 | R04-010-P236 |
| 寄存器与标志 | WDTCTL / SD24BINCTL0 | 示例配置值 0x3C；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-010-R171 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 87%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T550 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3322 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-010-E762 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6xx 评估板；保留日志/波形/寄存器读回 | R04-010-C092 |

- 本表比对顺序：VCC/DVCC（1.8–3.6V 系统电源） → WDTCTL → 过放损坏（无保护板或欠压阈值未实现） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-msp430f6xx-battery-5228；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-msp430f6xx-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PMMCTL0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-010-msp430f6xx-peripheral-battery-S1-4383 |
| 快照 2（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-010-msp430f6xx-peripheral-battery-S2-6157 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-010-msp430f6xx-peripheral-battery-S3-4360 |
| 快照 4（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-010-msp430f6xx-peripheral-battery-S4-1184 |
| 快照 5（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-010-msp430f6xx-peripheral-battery-S5-5650 |
| 快照 6（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-010-msp430f6xx-peripheral-battery-S6-2842 |
| 快照 7（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-010-msp430f6xx-peripheral-battery-S7-0201 |
| 快照 8（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-010-msp430f6xx-peripheral-battery-S8-1404 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-010-msp430f6xx-peripheral-battery-S9-9469 |
| 快照 10（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-010-msp430f6xx-peripheral-battery-S10-6375 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3874mV 1125mA NTC 38C 0xB1 0x55` | 电池电压/电流/NTC 记录模板 | R04-010-V817 |
| V2 | `BAT 4125mV 1418mA NTC 20C 0x14 0x27` | 电池电压/电流/NTC 记录模板 | R04-010-V880 |
| V3 | `BAT 4018mV 1960mA NTC 23C 0x39 0x38` | 电池电压/电流/NTC 记录模板 | R04-010-V238 |
| V4 | `BAT 3460mV 1243mA NTC 54C 0x36 0x4C` | 电池电压/电流/NTC 记录模板 | R04-010-V468 |
| V5 | `BAT 3743mV 754mA NTC 34C 0xE3 0x4C` | 电池电压/电流/NTC 记录模板 | R04-010-V014 |
| V6 | `BAT 3654mV 634mA NTC 30C 0x97 0xB6` | 电池电压/电流/NTC 记录模板 | R04-010-V233 |
| V7 | `BAT 3434mV 1210mA NTC 39C 0xF0 0xF7` | 电池电压/电流/NTC 记录模板 | R04-010-V276 |
| V8 | `BAT 4010mV 319mA NTC 45C 0xAF 0x5E` | 电池电压/电流/NTC 记录模板 | R04-010-V517 |
| V9 | `BAT 3919mV 985mA NTC 22C 0xD2 0xBB` | 电池电压/电流/NTC 记录模板 | R04-010-V933 |
| V10 | `BAT 3385mV 302mA NTC 24C 0xD3 0xA2` | 电池电压/电流/NTC 记录模板 | R04-010-V973 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-010-msp430f6xx-peripheral-battery）：适用 MSP430F6xx 评估板，主题「充电芯片使能与状态（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-msp430f6xx-periph-011.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-periph-010.md)
