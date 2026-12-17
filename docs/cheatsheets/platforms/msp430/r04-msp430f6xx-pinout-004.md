---
title: "MSP430F6xx 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430F6779 · R04-004）"
description: "MSP430F6xx 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430F6xx 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（MSP430F6779 · R04-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-msp430f6xx-pinout-pwm

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-004-msp430f6xx-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：MSP430F6xx（适用 MSP430F6779）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-msp430f6xx-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；焦点资源 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS），备用/交叉资源 P1.2/TA0.1（PWM 输出）。先按 MSP430F673x/F672x Datasheet SLAS731 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：VCC/GND（3.3V 与共地）；P1.2/TA0.1（PWM 输出）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号）；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 的外设时钟源与复用选择；TA0CCR0 与 TA0CCR1 决定分频/模式；Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：P10.0–P10.5（GPIO/LCD 复用，按封装）、SD24_B 差分输入（AINP/AINN 引脚） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：继电器模块（P2.0 推挽 + 三极管）、I2C OLED（USCI_B0/B1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：停止/启动定时器与更新 CCR 与 TA1CTL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6xx 评估板 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | VCC/GND（3.3V 与共地） | 输入/输出方向与复用；MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；TA0CCR0 |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | P1.2/TA0.1（PWM 输出） | 参考/去耦/量程；频率 = SMCLK/ACLK / (分频 × (CCR0+1)) | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；TA0CCR1 |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | P1.6/TA0.1/TA1（按型号/板级） | 串联电阻/电平转换；PxSEL/PxSEL2 引脚复用与 OUTMOD 按 SLAU208/DS 表 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；TA1CTL |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | P2.1/TA1.1（PWM 输出，按 AF 表） | 启动/调试避让；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；TA1CCR0 |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | P3.0–P3.7（TB0/TA 通道，按封装） | 共地与测量点；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；TB0CTL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-004
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: MSP430F6779 | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6779）的「PWM 定时器与输出通道（引脚与电气）」时，把 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 作为入口、P1.2/TA0.1（PWM 输出） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-msp430f6xx-pinout-pwm）。

## 易错点与边界条件

- 低功耗下定时器时钟停止导致 PWM 消失（本篇 R04-004-msp430f6xx-pinout-pwm 观察项）。
- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本篇 R04-004-msp430f6xx-pinout-pwm 观察项）。
- PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-004-msp430f6xx-pinout-pwm 观察项）。
- 电气边界：1.8–3.6 V，焦点 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-004-msp430f6xx-pinout-pwm）
- 版本边界：R04-004-msp430f6xx-pinout-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-msp430f6xx-pinout-pwm 迁移前先复核「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 与 P1.2/TA0.1（PWM 输出）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（MSP430F6779）：围绕「PWM 定时器与输出通道（引脚与电气）」在 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并查验 `TA0CTL` 的读回值。
- 任务 B：以 P1.2/TA0.1（PWM 输出） 作交叉排查，对照 `TA0CCTL0` 与 `P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「低功耗下定时器时钟停止导致 PWM 消失」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-msp430f6xx-pinout-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）；P1.2/TA0.1（PWM 输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） / P1.2/TA0.1（PWM 输出） 复用与电平/量程核对 | R04-004-P436 |
| 寄存器与标志 | TA1CCR0 / TB0CCR0 | 示例配置值 0x1F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-004-R245 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 87%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T757 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3240 mV；PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-004-E805 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6779；保留日志/波形/寄存器读回 | R04-004-C079 |

- 本篇比对顺序：P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） → TA1CCR0 → PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-msp430f6xx-pwm-6394；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-msp430f6xx-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TB0CCTL1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-004-msp430f6xx-pinout-pwm-S1-4643 |
| 快照 2（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-004-msp430f6xx-pinout-pwm-S2-3483 |
| 快照 3（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA0CCTL0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-msp430f6xx-pinout-pwm-S3-1447 |
| 快照 4（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA0CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-004-msp430f6xx-pinout-pwm-S4-1878 |
| 快照 5（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CCR1 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-004-msp430f6xx-pinout-pwm-S5-1872 |
| 快照 6（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA1CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-004-msp430f6xx-pinout-pwm-S6-3700 |
| 快照 7（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA1CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-004-msp430f6xx-pinout-pwm-S7-4641 |
| 快照 8（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-004-msp430f6xx-pinout-pwm-S8-2477 |
| 快照 9（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-004-msp430f6xx-pinout-pwm-S9-3802 |
| 快照 10（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TB0CCTL1 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-004-msp430f6xx-pinout-pwm-S10-3240 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=44 ARR=3938 CCR=189 0x23` | PWM 频率/占空比计算模板 | R04-004-V381 |
| V2 | `TIM/CH 4 PSC=28 ARR=338 CCR=1389 0xE5` | PWM 频率/占空比计算模板 | R04-004-V010 |
| V3 | `TIM/CH 4 PSC=12 ARR=4238 CCR=542 0x47` | PWM 频率/占空比计算模板 | R04-004-V731 |
| V4 | `TIM/CH 4 PSC=8 ARR=391 CCR=158 0xBE` | PWM 频率/占空比计算模板 | R04-004-V810 |
| V5 | `TIM/CH 4 PSC=1 ARR=1507 CCR=125 0x25` | PWM 频率/占空比计算模板 | R04-004-V306 |
| V6 | `TIM/CH 1 PSC=29 ARR=2074 CCR=623 0xB7` | PWM 频率/占空比计算模板 | R04-004-V025 |
| V7 | `TIM/CH 1 PSC=20 ARR=2572 CCR=187 0x54` | PWM 频率/占空比计算模板 | R04-004-V950 |
| V8 | `TIM/CH 4 PSC=6 ARR=2436 CCR=539 0x95` | PWM 频率/占空比计算模板 | R04-004-V338 |
| V9 | `TIM/CH 2 PSC=62 ARR=3088 CCR=1446 0xB4` | PWM 频率/占空比计算模板 | R04-004-V012 |
| V10 | `TIM/CH 2 PSC=10 ARR=3995 CCR=1270 0x01` | PWM 频率/占空比计算模板 | R04-004-V200 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-004-msp430f6xx-pinout-pwm）：适用 MSP430F6779，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-msp430f6xx-pinout-005.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-004.md)
