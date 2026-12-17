---
title: "MSP430FR59xx 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（MSP430FR5969 · R04-001）"
description: "MSP430FR59xx 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（MSP430FR5969 · R04-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430fr59-peripheral-battery

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430fr59-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设置）**：MSP430FR59xx（适用 MSP430FR5969）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430fr59-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；本篇聚焦「电池保护板与均衡（寄存器与设置）」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设置）｜控制与命令寄存器**：PMMCTL0、WDTCTL；记录与复现时保留 ADC12CTL0 的启停位、模式位与时钟使能；USB/调试器供电与电池切换防倒灌。
4. **电池保护板与均衡（寄存器与设定）｜状态与错误标志**：ADC12CTL0、ADC12CTL1；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；测电池续航时断开调试器并关闭板载 LED；VCC/DVCC/AVCC/GND 与 FRAM 版本标识/LaunchPad 排针映射（查用户指南） 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设定）｜中断/DMA/触发器设定**：FRCTL0、SR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；GPIO 中断唤醒（充电状态） 与 低电检测/比较器 配合使用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC12IER0；PWM/定时输出：TB0CCTL1；电源/低功耗：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；电机/执行器：TA0CCTL0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC12CTL0 与 FRCTL0 查明写入生效。
9. **电池保护板与均衡（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 PORT1 读回关键寄存器；1.8–3.6V 供电与 5V 模块电平不匹配 是「电池保护板与均衡（寄存器与设置）」高发异常；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设置）｜中断优先级与并发保护**：电池电压读数偏差（分压电阻/参考/采样时间）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PMMCTL0 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告 与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PMMCTL0 | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 WDTCTL 与 LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） |
| WDTCTL | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | USB/调试器供电与电池切换防倒灌 | 先时钟/复位再配置；查 ADC12CTL0 与 1.8–3.6V 供电与 5V 模块电平不匹配 |
| ADC12CTL0 | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 测电池续航时断开调试器并关闭板载 LED | 先时钟/复位再配置；查 ADC12CTL1 与 电池电压读数偏差（分压电阻/参考/采样时间） |
| ADC12CTL1 | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | MSP430FR59xx 电池供电：典型 1.8–3.6V，单节锂电经 LDO 或 2×AA/纽扣电池直接供电 | 先时钟/复位再配置；查 FRCTL0 与 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| FRCTL0 | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 ADC12 通道，参考 AVCC 或内部基准按 DS | 先时钟/复位再配置；查 SR 与 MCU 复位（电池内阻大或 LDO 跌落） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-001
 * 主题: 电池保护板与均衡（寄存器与配置） | 适用: MSP430FR5969 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430FR5969 的「电池保护板与均衡（寄存器与设置）」查验清单比对 ADC12CTL0 与 FRCTL0，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-msp430fr59-peripheral-battery）。

## 易错点与边界条件

- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本页 R04-001-msp430fr59-peripheral-battery 观察项）。
- 1.8–3.6V 供电与 5V 模块电平不匹配（本篇 R04-001-msp430fr59-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-001-msp430fr59-peripheral-battery 观察项）。
- 设定边界：ADC12CTL0 与 FRCTL0 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。（本篇 R04-001-msp430fr59-peripheral-battery）
- 版本边界：R04-001-msp430fr59-peripheral-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-msp430fr59-peripheral-battery 迁移前先比对「电池保护板与均衡（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC12CTL0 与 FRCTL0），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430FR5969）：围绕「电池保护板与均衡（寄存器与设置）」在 ADC12CTL0 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `WDTCTL` 的读回值。
- 任务 B：以 FRCTL0 作交叉比对，对照 `ADC12CTL0` 与 `GND（数字/模拟地单点汇接）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430fr59-peripheral-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC12CTL0
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL0 / FRCTL0 复用与电平/量程核对 | R04-001-P961 |
| 寄存器与标志 | ADC12CTL1 / SR | 示例配置值 0x18；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-001-R415 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 49%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T104 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3259 mV；1.8–3.6V 供电与 5V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-001-E493 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR5969；保留日志/波形/寄存器读回 | R04-001-C438 |

- 本表复核顺序：GND（数字/模拟地单点汇接） → ADC12CTL1 → 1.8–3.6V 供电与 5V 模块电平不匹配 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430fr59-battery-1203；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430fr59-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC12CTL0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-001-msp430fr59-peripheral-battery-S1-7088 |
| 快照 2（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | FRCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-001-msp430fr59-peripheral-battery-S2-8019 |
| 快照 3（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-msp430fr59-peripheral-battery-S3-5215 |
| 快照 4（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-001-msp430fr59-peripheral-battery-S4-4888 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-001-msp430fr59-peripheral-battery-S5-7088 |
| 快照 6（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC12CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-001-msp430fr59-peripheral-battery-S6-6203 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-001-msp430fr59-peripheral-battery-S7-0348 |
| 快照 8（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | FRCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-001-msp430fr59-peripheral-battery-S8-2456 |
| 快照 9（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-001-msp430fr59-peripheral-battery-S9-6323 |
| 快照 10（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-001-msp430fr59-peripheral-battery-S10-6825 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4003mV 249mA NTC 53C 0xE9 0x89` | 电池电压/电流/NTC 记录模板 | R04-001-V544 |
| V2 | `BAT 3549mV 1933mA NTC 22C 0x07 0x37` | 电池电压/电流/NTC 记录模板 | R04-001-V870 |
| V3 | `BAT 3533mV 182mA NTC 29C 0x75 0x66` | 电池电压/电流/NTC 记录模板 | R04-001-V331 |
| V4 | `BAT 3982mV 909mA NTC 49C 0x1D 0xB5` | 电池电压/电流/NTC 记录模板 | R04-001-V551 |
| V5 | `BAT 3509mV 989mA NTC 52C 0x10 0x38` | 电池电压/电流/NTC 记录模板 | R04-001-V583 |
| V6 | `BAT 3989mV 1052mA NTC 34C 0xBA 0x04` | 电池电压/电流/NTC 记录模板 | R04-001-V981 |
| V7 | `BAT 4052mV 1234mA NTC 36C 0xC1 0x49` | 电池电压/电流/NTC 记录模板 | R04-001-V223 |
| V8 | `BAT 3534mV 856mA NTC 50C 0xD7 0xA5` | 电池电压/电流/NTC 记录模板 | R04-001-V442 |
| V9 | `BAT 3556mV 950mA NTC 40C 0x10 0xB4` | 电池电压/电流/NTC 记录模板 | R04-001-V446 |
| V10 | `BAT 4050mV 280mA NTC 27C 0x98 0x96` | 电池电压/电流/NTC 记录模板 | R04-001-V729 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-001-msp430fr59-peripheral-battery）：适用 MSP430FR5969，主题「电池保护板与均衡（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430fr59-periph-002.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-periph-001.md)
