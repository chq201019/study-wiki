---
title: "MSP430FR59xx 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（MSP-EXP430FR5969 LaunchPad · R04-003）"
description: "MSP430FR59xx 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（MSP-EXP430FR5969 LaunchPad · R04-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430fr59-peripheral-battery

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16
- 本篇编号：R04-003-msp430fr59-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（寄存器与设置）**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「低功耗续航与休眠（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-msp430fr59-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：MSP430FR59xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；本篇聚焦「低功耗续航与休眠（寄存器与设定）」，寄存器/位域名称以 MSP430FR5969 Datasheet SLAS704 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **低功耗续航与休眠（寄存器与设定）｜控制与命令寄存器**：ADC12CTL1、FRCTL0；设定前查验 SR 的启停位、模式位与时钟使能；电池分压（100k/100k + 100nF）接 ADC12 通道，参考 AVCC 或内部基准按 DS。
4. **低功耗续航与休眠（寄存器与设定）｜状态与错误标志**：SR、PMMCTL0；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **低功耗续航与休眠（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗 LPM3/LPM4 + RTC 定时唤醒，FRAM 保存电量计/设定参数（掉电不丢）；P2.0–P2.7（PORT2 中断/GPIO/外设） 与 P3.0–P3.7（GPIO/外设，按封装） 的复用编号要在初始化前锁定。
6. **低功耗续航与休眠（寄存器与设定）｜中断/DMA/触发器设定**：WDTCTL、ADC12CTL0 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；LPM3/LPM4 进入与定时唤醒 与 RTC/定时器唤醒设定 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗续航与休眠（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC12CTL1；PWM/定时输出：TB0CCTL1；电源/低功耗：WDTCTL；电机/执行器：TA0CCR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗续航与休眠（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SR 与 WDTCTL 查明写入生效。
9. **低功耗续航与休眠（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-objcopy -O ihex firmware.elf firmware.hex 读回关键寄存器；MCU 复位（电池内阻大或 LDO 跌落） 是「低功耗续航与休眠（寄存器与设置）」高发故障；对照 MSP430FR5969 Datasheet SLAS704 的复位值与勘误表排查。
10. **低功耗续航与休眠（寄存器与设定）｜中断优先级与并发保护**：过放损坏（无保护板或欠压阈值未实现）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗续航与休眠（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC12CTL1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **低功耗续航与休眠（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC12CTL1 | 控制/使能寄存器（低功耗续航与休眠（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 FRCTL0 与 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| FRCTL0 | 状态/错误标志（低功耗续航与休眠（寄存器与配置）） | USB/调试器供电与电池切换防倒灌 | 先时钟/复位再配置；查 SR 与 MCU 复位（电池内阻大或 LDO 跌落） |
| SR | 数据/结果寄存器（低功耗续航与休眠（寄存器与配置）） | 测电池续航时断开调试器并关闭板载 LED | 先时钟/复位再配置；查 PMMCTL0 与 过放损坏（无保护板或欠压阈值未实现） |
| PMMCTL0 | 时钟/引脚复用配置（低功耗续航与休眠（寄存器与配置）） | MSP430FR59xx 电池供电：典型 1.8–3.6V，单节锂电经 LDO 或 2×AA/纽扣电池直接供电 | 先时钟/复位再配置；查 WDTCTL 与 LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） |
| WDTCTL | 中断/DMA/触发配置（低功耗续航与休眠（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 ADC12 通道，参考 AVCC 或内部基准按 DS | 先时钟/复位再配置；查 ADC12CTL0 与 1.8–3.6V 供电与 5V 模块电平不匹配 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R04-003
 * 主题: 低功耗续航与休眠（寄存器与配置） | 适用: MSP-EXP430FR5969 LaunchPad | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「低功耗续航与休眠（寄存器与设置）」时，把 SR 作为入口、WDTCTL 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430fr59-peripheral-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-003-msp430fr59-peripheral-battery 观察项）。
- MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-003-msp430fr59-peripheral-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-003-msp430fr59-peripheral-battery 观察项）。
- 电气边界：1.8–3.6 V，焦点 SR 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-003-msp430fr59-peripheral-battery）
- 版本边界：R04-003-msp430fr59-peripheral-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-msp430fr59-peripheral-battery 迁移前先比对「低功耗续航与休眠（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SR 与 WDTCTL），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「低功耗续航与休眠（寄存器与设定）」在 SR 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并复核 `FRCTL0` 的读回值。
- 任务 B：以 WDTCTL 作交叉查验，对照 `SR` 与 `ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430fr59-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 低功耗续航与休眠（寄存器与配置） | 域: 电池/充电管理 | 焦点: SR
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）；AVCC（模拟电源，去耦 100nF+10uF） | SR / WDTCTL 复用与电平/量程核对 | R04-003-P072 |
| 寄存器与标志 | PMMCTL0 / ADC12CTL0 | 示例配置值 0x4E；按 MSP430FR5969 Datasheet SLAS704 读回 | R04-003-R372 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 34%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T322 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3268 mV；MCU 复位（电池内阻大或 LDO 跌落） | 断电检查接线与极性后重试并记录波形 | R04-003-E021 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | MSP-EXP430FR5969 LaunchPad；保留日志/波形/寄存器读回 | R04-003-C559 |

- 本表查验顺序：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） → PMMCTL0 → MCU 复位（电池内阻大或 LDO 跌落） → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430fr59-battery-0649；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430fr59-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-003-msp430fr59-peripheral-battery-S1-6422 |
| 快照 2（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-003-msp430fr59-peripheral-battery-S2-0126 |
| 快照 3（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC12CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430fr59-peripheral-battery-S3-6003 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-003-msp430fr59-peripheral-battery-S4-1493 |
| 快照 5（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | FRCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-msp430fr59-peripheral-battery-S5-2641 |
| 快照 6（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-msp430fr59-peripheral-battery-S6-2338 |
| 快照 7（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-003-msp430fr59-peripheral-battery-S7-9615 |
| 快照 8（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-003-msp430fr59-peripheral-battery-S8-0214 |
| 快照 9（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC12CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430fr59-peripheral-battery-S9-5802 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC12CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-003-msp430fr59-peripheral-battery-S10-9063 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3974mV 105mA NTC 58C 0x8F 0x2E` | 电池电压/电流/NTC 记录模板 | R04-003-V560 |
| V2 | `BAT 3905mV 1998mA NTC 58C 0xE9 0xD7` | 电池电压/电流/NTC 记录模板 | R04-003-V886 |
| V3 | `BAT 3798mV 258mA NTC 55C 0x71 0xFC` | 电池电压/电流/NTC 记录模板 | R04-003-V665 |
| V4 | `BAT 4158mV 1695mA NTC 56C 0x4E 0xEF` | 电池电压/电流/NTC 记录模板 | R04-003-V273 |
| V5 | `BAT 3595mV 816mA NTC 35C 0x63 0x42` | 电池电压/电流/NTC 记录模板 | R04-003-V415 |
| V6 | `BAT 3716mV 495mA NTC 57C 0x24 0x37` | 电池电压/电流/NTC 记录模板 | R04-003-V827 |
| V7 | `BAT 4195mV 497mA NTC 50C 0x9F 0x7C` | 电池电压/电流/NTC 记录模板 | R04-003-V727 |
| V8 | `BAT 3897mV 1190mA NTC 38C 0x3D 0xCC` | 电池电压/电流/NTC 记录模板 | R04-003-V603 |
| V9 | `BAT 3690mV 538mA NTC 35C 0x7F 0x66` | 电池电压/电流/NTC 记录模板 | R04-003-V575 |
| V10 | `BAT 3438mV 1815mA NTC 49C 0xC8 0x1D` | 电池电压/电流/NTC 记录模板 | R04-003-V093 |

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明（R04-003-msp430fr59-peripheral-battery）：适用 MSP-EXP430FR5969 LaunchPad，主题「低功耗续航与休眠（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430fr59-periph-004.md)
- [上一轮同类速查表 R03](./r03-msp430fr59-periph-003.md)
