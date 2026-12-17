---
title: "MSP430F6xx 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（MSP430F6779 · R04-009）"
description: "MSP430F6xx 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（MSP430F6779 · R04-009）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-msp430f6xx-peripheral-battery

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-009-msp430f6xx-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设定）**：MSP430F6xx（适用 MSP430F6779）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电池电压采样与分压（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-msp430f6xx-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；本篇聚焦「电池电压采样与分压（寄存器与设置）」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设定）｜控制与命令寄存器**：SD24BCTL、SD24BINCTL0；先比对 ADC12MCTL0 的启停位、模式位与时钟使能；USB 5V 与电池切换防倒灌。
4. **电池电压采样与分压（寄存器与设定）｜状态与错误标志**：ADC12MCTL0、SR；电池电压读数偏差（分压电阻/参考/采样时间）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；充电板/保护板按电池规格选型；P4.0–P4.7（GPIO/外设复用） 与 P5.0–P5.7（GPIO/LCD 段码复用） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设定）｜中断/DMA/触发器设定**：PMMCTL0、WDTCTL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ADC 采样与换算 与 LPM3/LPM4 进入与定时唤醒 配合运用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SD24BCTL；PWM/定时输出：TB0CCR0；电源/低功耗：PMMCTL0/PMMCTL1；电机/执行器：TA0CCTL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC12MCTL0 与 PMMCTL0 查明写入生效。
9. **电池电压采样与分压（寄存器与设置）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 读回关键寄存器；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 是「电池电压采样与分压（寄存器与设置）」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设定）｜中断优先级与并发保护**：MCU 复位（电池内阻大或 LDO 跌落）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SD24BCTL 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SD24BCTL | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | 测静态电流断开调试器与 LCD 背光 | 先时钟/复位再配置；查 SD24BINCTL0 与 电池电压读数偏差（分压电阻/参考/采样时间） |
| SD24BINCTL0 | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | MSP430F6xx 电池供电：典型 1.8–3.6V，单节锂电经 LDO 或 2×AA/纽扣电池直接供电（按型号） | 先时钟/复位再配置；查 ADC12MCTL0 与 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| ADC12MCTL0 | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | 电池电压可用 ADC12 分压测量（100k/100k + 100nF），电流可用 SD24 差分测采样电阻做库仑计 | 先时钟/复位再配置；查 SR 与 MCU 复位（电池内阻大或 LDO 跌落） |
| SR | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | LCD 低功耗显示适合仪表 | 先时钟/复位再配置；查 PMMCTL0 与 过放损坏（无保护板或欠压阈值未实现） |
| PMMCTL0 | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | 低功耗 LPM3/LPM4 + RTC 唤醒 | 先时钟/复位再配置；查 WDTCTL 与 LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-009
 * 主题: 电池电压采样与分压（寄存器与配置） | 适用: MSP430F6779 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6779）的「电池电压采样与分压（寄存器与设定）」场景，先锁定焦点资源 ADC12MCTL0 与 PMMCTL0，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-msp430f6xx-peripheral-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-009-msp430f6xx-peripheral-battery 观察项）。
- 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-009-msp430f6xx-peripheral-battery 观察项）。
- MCU 复位（电池内阻大或 LDO 跌落）（本页 R04-009-msp430f6xx-peripheral-battery 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-009-msp430f6xx-peripheral-battery）
- 版本边界：R04-009-msp430f6xx-peripheral-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-msp430f6xx-peripheral-battery 迁移前先复核「电池电压采样与分压（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC12MCTL0 与 PMMCTL0），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（MSP430F6779）：围绕「电池电压采样与分压（寄存器与设定）」在 ADC12MCTL0 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `SD24BINCTL0` 的读回值。
- 任务 B：以 PMMCTL0 作交叉查验，对照 `ADC12MCTL0` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-msp430f6xx-peripheral-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC12MCTL0
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；VCC/DVCC（1.8–3.6V 系统电源） | ADC12MCTL0 / PMMCTL0 复用与电平/量程核对 | R04-009-P850 |
| 寄存器与标志 | SR / WDTCTL | 示例配置值 0x55；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-009-R527 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 27%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T005 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2646 mV；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-009-E182 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6779；保留日志/波形/寄存器读回 | R04-009-C069 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → SR → 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-msp430f6xx-battery-4590；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-msp430f6xx-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC12MCTL0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-009-msp430f6xx-peripheral-battery-S1-6695 |
| 快照 2（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-009-msp430f6xx-peripheral-battery-S2-8206 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-009-msp430f6xx-peripheral-battery-S3-5934 |
| 快照 4（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-009-msp430f6xx-peripheral-battery-S4-6884 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-009-msp430f6xx-peripheral-battery-S5-2943 |
| 快照 6（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-009-msp430f6xx-peripheral-battery-S6-4693 |
| 快照 7（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-009-msp430f6xx-peripheral-battery-S7-5962 |
| 快照 8（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-009-msp430f6xx-peripheral-battery-S8-7769 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-009-msp430f6xx-peripheral-battery-S9-9861 |
| 快照 10（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-009-msp430f6xx-peripheral-battery-S10-7626 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3603mV 358mA NTC 34C 0x22 0xF7` | 电池电压/电流/NTC 记录模板 | R04-009-V800 |
| V2 | `BAT 3358mV 434mA NTC 44C 0xD3 0x6A` | 电池电压/电流/NTC 记录模板 | R04-009-V427 |
| V3 | `BAT 3434mV 1624mA NTC 31C 0xE6 0x4E` | 电池电压/电流/NTC 记录模板 | R04-009-V593 |
| V4 | `BAT 3424mV 751mA NTC 26C 0x43 0x1D` | 电池电压/电流/NTC 记录模板 | R04-009-V745 |
| V5 | `BAT 4051mV 346mA NTC 50C 0xFE 0x64` | 电池电压/电流/NTC 记录模板 | R04-009-V847 |
| V6 | `BAT 3846mV 1190mA NTC 49C 0x03 0x0F` | 电池电压/电流/NTC 记录模板 | R04-009-V526 |
| V7 | `BAT 3990mV 1569mA NTC 48C 0x7E 0x4E` | 电池电压/电流/NTC 记录模板 | R04-009-V177 |
| V8 | `BAT 3369mV 308mA NTC 33C 0xA0 0x16` | 电池电压/电流/NTC 记录模板 | R04-009-V178 |
| V9 | `BAT 3708mV 413mA NTC 56C 0x2C 0x28` | 电池电压/电流/NTC 记录模板 | R04-009-V107 |
| V10 | `BAT 3813mV 1756mA NTC 27C 0x64 0xDE` | 电池电压/电流/NTC 记录模板 | R04-009-V534 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-009-msp430f6xx-peripheral-battery）：适用 MSP430F6779，主题「电池电压采样与分压（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-msp430f6xx-periph-010.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-periph-009.md)
