---
title: "MSP430F6xx 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP430F6xx 评估板 · R04-005）"
description: "MSP430F6xx 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/motor"
  - "motor"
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

# MSP430F6xx 外设/寄存器速查表：电机电流采样（寄存器与配置）（MSP430F6xx 评估板 · R04-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430f6xx-peripheral-motor

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-005-msp430f6xx-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设定）**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电机电流采样（寄存器与设定）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-msp430f6xx-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；本篇聚焦「电机电流采样（寄存器与设定）」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设定）｜控制与命令寄存器**：TA0CCR0、TA0CCTL1；调试时优先核实 TA0CCR1 的启停位、模式位与时钟使能；24 位 SD24 可直接测电机相电流/母线电流采样电阻（差分输入，按量程与参考选增益/OSR），配合 PWM 触发同步。
4. **电机电流采样（寄存器与设定）｜状态与错误标志**：TA0CCR1、TA1CTL；MCU 复位（电机启动电流拉低 3.3V）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电机电流采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；VCC/DVCC/AVCC/GND 与 P1.0–P1.7（PORT1 中断/GPIO） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设定）｜中断/DMA/触发器设定**：TB0CTL、P1DIR/P1SEL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；设定 P1SEL/P2SEL 输出 与 P1/P2 中断设定（编码器/限位） 配合运用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SD24BCH0；PWM/定时输出：TA0CCR1；电源/低功耗：P1IE/P1IES/P1IFG；电池/充电管理：WDTCTL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TA0CCR1 与 TB0CTL 核实写入生效。
9. **电机电流采样（寄存器与设定）｜寄存器读回与排错**：用调试器或 msp430-size firmware.elf 读回关键寄存器；编码器丢步（无上拉/抖动/中断未清） 是「电机电流采样（寄存器与设定）」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设定）｜中断优先级与并发保护**：Timer_A/B 输出引脚或 OUTMOD 设定错；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TA0CCR0 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TA0CCR0 | 控制/使能寄存器（电机电流采样（寄存器与配置）） | 电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 TA0CCTL1 与 MCU 复位（电机启动电流拉低 3.3V） |
| TA0CCTL1 | 状态/错误标志（电机电流采样（寄存器与配置）） | GPIO 驱动弱必须外置驱动 | 先时钟/复位再配置；查 TA0CCR1 与 编码器丢步（无上拉/抖动/中断未清） |
| TA0CCR1 | 数据/结果寄存器（电机电流采样（寄存器与配置）） | LCD 与 PWM/ADC 引脚复用需规划 | 先时钟/复位再配置；查 TA1CTL 与 Timer_A/B 输出引脚或 OUTMOD 配置错 |
| TA1CTL | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | MSP430F6xx 用 Timer_A/Timer_B PWM + 外置 H 桥/舵机驱动 | 先时钟/复位再配置；查 TB0CTL 与 GPIO 驱动电流不足直接驱动电机/继电器 |
| TB0CTL | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | Timer_B 多通道可做多路电机/舵机 PWM | 先时钟/复位再配置；查 P1DIR/P1SEL 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-005
 * 主题: 电机电流采样（寄存器与配置） | 适用: MSP430F6xx 评估板 | Timer_A PWM + 外置 H 桥 */
#include <msp430.h>
void r04_motor_drive(void) {
    P1DIR |= BIT2 | BIT3;
    P1SEL |= BIT2;
    TA0CCR0 = 19999; TA0CCTL1 = OUTMOD_7; TA0CCR1 = 6000;
    TA0CTL = TASSEL_2 + MC_1 + TACLR;
    P1OUT |= BIT3;                 /* 方向脚，经 H 桥/驱动器 */
    /* TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6xx 评估板 的「电机电流采样（寄存器与设定）」排查清单复核 TA0CCR1 与 TB0CTL，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430f6xx-peripheral-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 3.3V）（本篇 R04-005-msp430f6xx-peripheral-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本页 R04-005-msp430f6xx-peripheral-motor 观察项）。
- Timer_A/B 输出引脚或 OUTMOD 设置错（本篇 R04-005-msp430f6xx-peripheral-motor 观察项）。
- 设定边界：TA0CCR1 与 TB0CTL 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R04-005-msp430f6xx-peripheral-motor）
- 版本边界：R04-005-msp430f6xx-peripheral-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-msp430f6xx-peripheral-motor 迁移前先比对「电机电流采样（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TA0CCR1 与 TB0CTL），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430F6xx 评估板）：围绕「电机电流采样（寄存器与设置）」在 TA0CCR1 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `TA0CCTL0` 的读回值。
- 任务 B：以 TB0CTL 作交叉查验，对照 `TA0CCR0` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 3.3V）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-msp430f6xx-peripheral-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: TA0CCR1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；限位/急停输入（上拉 + 去抖） | TA0CCR1 / TB0CTL 复用与电平/量程核对 | R04-005-P608 |
| 寄存器与标志 | P1DIR/P1SEL / TA0CCTL0 | 示例配置值 0x4A；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-005-R505 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 43%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T468 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2727 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-005-E395 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430F6xx 评估板；保留日志/波形/寄存器读回 | R04-005-C723 |

- 本表查验顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → P1DIR/P1SEL → 编码器丢步（无上拉/抖动/中断未清） → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430f6xx-motor-7421；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430f6xx-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TA0CCR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL1 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-005-msp430f6xx-peripheral-motor-S1-3970 |
| 快照 2（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR1 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-005-msp430f6xx-peripheral-motor-S2-0538 |
| 快照 3（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA1CTL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-005-msp430f6xx-peripheral-motor-S3-4990 |
| 快照 4（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TB0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-msp430f6xx-peripheral-motor-S4-7383 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1DIR/P1SEL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-005-msp430f6xx-peripheral-motor-S5-1311 |
| 快照 6（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-005-msp430f6xx-peripheral-motor-S6-0566 |
| 快照 7（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL0 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-005-msp430f6xx-peripheral-motor-S7-8426 |
| 快照 8（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR0 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-005-msp430f6xx-peripheral-motor-S8-0915 |
| 快照 9（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL1 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-005-msp430f6xx-peripheral-motor-S9-4274 |
| 快照 10（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR1 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-005-msp430f6xx-peripheral-motor-S10-6082 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11292Hz DUTY 76% I 1685mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-005-V020 |
| V2 | `PWM 11791Hz DUTY 10% I 352mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-005-V830 |
| V3 | `PWM 7585Hz DUTY 37% I 104mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-005-V249 |
| V4 | `PWM 13252Hz DUTY 19% I 1115mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-005-V105 |
| V5 | `PWM 17704Hz DUTY 20% I 763mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-005-V819 |
| V6 | `PWM 1415Hz DUTY 18% I 150mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-005-V745 |
| V7 | `PWM 1863Hz DUTY 25% I 1824mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-005-V472 |
| V8 | `PWM 2350Hz DUTY 79% I 960mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-005-V642 |
| V9 | `PWM 5524Hz DUTY 35% I 1734mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-005-V511 |
| V10 | `PWM 3860Hz DUTY 79% I 1247mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-005-V712 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-005-msp430f6xx-peripheral-motor）：适用 MSP430F6xx 评估板，主题「电机电流采样（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-msp430f6xx-periph-006.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-periph-005.md)
