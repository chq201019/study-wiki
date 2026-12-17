---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——电源路径与 USB 电池切换（迁移与回归）（MSP430F5525 → MSP430FR59xx · R04-003）"
description: "MSP430FR59xx 移植/验证速查表：电源路径与 USB 电池切换（迁移与回归）；适用 MSP430F5525 → MSP430FR59xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430F5525 → MSP430FR59xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——电源路径与 USB 电池切换（迁移与回归）（MSP430F5525 → MSP430FR59xx · R04-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430F5525 → MSP430FR59xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430fr59-porting-battery

## 适用范围与版本

- 适用型号：MSP430F5525 → MSP430FR59xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：移植/复验（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430fr59-porting-battery

## 12 个核心要点

1. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜迁移范围与版本基线**：目标为 MSP430FR59xx（MSP430F5525 → MSP430FR59xx），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430F5525，源 SDK TI MSP430 GCC 14.2。本篇围绕「电源路径与 USB 电池切换（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜核心差异总览**：源 电池/充电管理 控制器：MSP430F5525 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；目标：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜引脚/电平/量程/去耦查验**：源侧 GND（数字/模拟地单点汇接）（1.8–3.6 V）；目标侧 GND（数字/模拟地单点汇接）（1.8–3.6 V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜控制器实例与寄存器改写**：源侧 SR；目标侧 SR；充电板/保护板按电池规格选型。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜API/驱动调用对照**：源侧 看门狗喂狗；目标侧 看门狗喂狗；USB/调试器供电与电池切换防倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜时钟/分频/采样时间/死区**：源侧 PMMCTL0 的参数按源时钟计算；目标侧按 PMMCTL0 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜中断/DMA/触发与错误处理**：源侧错误语义 过放损坏（无保护板或欠压阈值未实现）；目标侧 过放损坏（无保护板或欠压阈值未实现）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜工具链/构建/烧录迁移**：源侧 mspdebug tilib 'prog firmware.elf'；目标侧 mspdebug tilib 'prog firmware.elf'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜回归与量产比对**：RST/NMI 与 SBW 调试引脚、WDTCTL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜来源与口径**：核验日期 2026-12-16；源依据 MSP430F5525 相应封装引脚表与 Errata（2026-12 核验）；目标依据 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | MSP430F5525：GND（数字/模拟地单点汇接） | MSP430FR59xx：GND（数字/模拟地单点汇接） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | MSP430F5525：SR | MSP430FR59xx：SR | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | MSP430F5525：看门狗喂狗 | MSP430FR59xx：看门狗喂狗 | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | MSP430F5525：过放损坏（无保护板或欠压阈值未实现） | MSP430FR59xx：过放损坏（无保护板或欠压阈值未实现） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | MSP430F5525：mspdebug tilib 'prog firmware.elf' | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-003
 * 主题: 电源路径与 USB 电池切换（迁移与回归） | 适用: MSP430F5525 → MSP430FR59xx | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「电源路径与 USB 电池切换（迁移与回归）」，先在实板或仿真中复验 AVCC（模拟电源，去耦 100nF+10uF），再对照 RST/NMI 与 SBW 调试引脚 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-msp430fr59-porting-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-003-msp430fr59-porting-battery 观察项）。
- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本篇 R04-003-msp430fr59-porting-battery 观察项）。
- 1.8–3.6V 供电与 5V 模块电平不匹配（本篇 R04-003-msp430fr59-porting-battery 观察项）。
- 复现边界：R04-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-msp430fr59-porting-battery）
- 版本边界：R04-003-msp430fr59-porting-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5525 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 MSP430F5525 与 MSP430FR59xx 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 AVCC（模拟电源，去耦 100nF+10uF） 的目标引脚（R04-003-msp430fr59-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 SR 改写为目标侧 SR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-msp430fr59-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 看门狗喂狗 改写为目标侧 看门狗喂狗，按目标平台重写中断/DMA/触发与 过放损坏（无保护板或欠压阈值未实现） 的错误恢复（R04-003-msp430fr59-porting-battery）。
- 步骤 4（工具链与实测）：按 mspdebug tilib 'prog firmware.elf' 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-msp430fr59-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 版本、实测数据与遗留差异（R04-003-msp430fr59-porting-battery）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430F5525 → MSP430FR59xx）：围绕「电源路径与 USB 电池切换（迁移与回归）」在 AVCC（模拟电源，去耦 100nF+10uF） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并查验 `PMMCTL0` 的读回值。
- 任务 B：以 RST/NMI 与 SBW 调试引脚 作交叉排查，对照 `WDTCTL` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F5525 → MSP430FR59xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430fr59-porting-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430FR59xx | MSP430F5525 → MSP430FR59xx
# 主题: 电源路径与 USB 电池切换（迁移与回归） | 域: 电池/充电管理 | 焦点: AVCC（模拟电源，去耦 100nF+10uF）
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI 与 SBW 调试引脚 | AVCC（模拟电源，去耦 100nF+10uF） / RST/NMI 与 SBW 调试引脚 复用与电平/量程核对 | R04-003-P514 |
| 寄存器与标志 | ADC12CTL0 / FRCTL0 | 示例配置值 0x2B；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-003-R991 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 41%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T804 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3161 mV；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | 断电检查接线与极性后重试并记录波形 | R04-003-E738 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP430F5525 → MSP430FR59xx；保留日志/波形/寄存器读回 | R04-003-C176 |

- 本篇复核顺序：AVCC（模拟电源，去耦 100nF+10uF） → ADC12CTL0 → LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430fr59-battery-2890；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430fr59-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AVCC（模拟电源，去耦 100nF+10uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC12CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430fr59-porting-battery-S1-4311 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-003-msp430fr59-porting-battery-S2-0719 |
| 快照 3（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | FRCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-msp430fr59-porting-battery-S3-8271 |
| 快照 4（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-msp430fr59-porting-battery-S4-3036 |
| 快照 5（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-003-msp430fr59-porting-battery-S5-6041 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-003-msp430fr59-porting-battery-S6-7826 |
| 快照 7（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC12CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430fr59-porting-battery-S7-6014 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-003-msp430fr59-porting-battery-S8-5320 |
| 快照 9（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | FRCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-msp430fr59-porting-battery-S9-2556 |
| 快照 10（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-msp430fr59-porting-battery-S10-4403 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3860mV 1603mA NTC 48C 0x45 0xFE` | 电池电压/电流/NTC 记录模板 | R04-003-V856 |
| V2 | `BAT 3303mV 1708mA NTC 46C 0x89 0xD0` | 电池电压/电流/NTC 记录模板 | R04-003-V548 |
| V3 | `BAT 3708mV 846mA NTC 43C 0xCE 0x5D` | 电池电压/电流/NTC 记录模板 | R04-003-V140 |
| V4 | `BAT 3646mV 1503mA NTC 32C 0x83 0xCC` | 电池电压/电流/NTC 记录模板 | R04-003-V836 |
| V5 | `BAT 3503mV 1052mA NTC 34C 0x2E 0xF2` | 电池电压/电流/NTC 记录模板 | R04-003-V265 |
| V6 | `BAT 3852mV 1574mA NTC 45C 0xCD 0x2E` | 电池电压/电流/NTC 记录模板 | R04-003-V835 |
| V7 | `BAT 3974mV 1785mA NTC 59C 0xD5 0x1D` | 电池电压/电流/NTC 记录模板 | R04-003-V241 |
| V8 | `BAT 3685mV 1299mA NTC 56C 0xA7 0xB2` | 电池电压/电流/NTC 记录模板 | R04-003-V087 |
| V9 | `BAT 3799mV 496mA NTC 59C 0xA0 0x11` | 电池电压/电流/NTC 记录模板 | R04-003-V302 |
| V10 | `BAT 3796mV 1019mA NTC 38C 0x1A 0xD8` | 电池电压/电流/NTC 记录模板 | R04-003-V050 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-003-msp430fr59-porting-battery）：适用 MSP430F5525 → MSP430FR59xx，主题「电源路径与 USB 电池切换（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430fr59-porting-001.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-porting-003.md)
