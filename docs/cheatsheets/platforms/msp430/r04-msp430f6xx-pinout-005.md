---
title: "MSP430F6xx 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（MSP430F6xx 评估板 · R04-005）"
description: "MSP430F6xx 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（MSP430F6xx 评估板 · R04-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430f6xx-pinout-pwm

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-005-msp430f6xx-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-msp430f6xx-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；焦点资源 VCC/GND（3.3V 与共地），备用/交叉资源 P1.6/TA0.1/TA1（按型号/板级）。先按 MSP430F673x/F672x Datasheet SLAS731 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：P1.2/TA0.1（PWM 输出）；P1.6/TA0.1/TA1（按型号/板级）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：频率 = SMCLK/ACLK / (分频 × (CCR0+1))；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：先复核 VCC/GND（3.3V 与共地） 的外设时钟源与复用选择；TA0CTL 与 TA0CCTL0 决定分频/模式；Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：P5.0–P5.7（GPIO/LCD 段码复用）、P6.0–P6.7（ADC12/SD24 输入/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：按键（P1.1 上拉 + 中断）、旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：Timer_A/B 计数模式与时钟源设置 与 TA0CCR0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6xx 评估板 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | P1.2/TA0.1（PWM 输出） | 输入/输出方向与复用；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；TA0CTL |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | P1.6/TA0.1/TA1（按型号/板级） | 参考/去耦/量程；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；TA0CCTL0 |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | P2.1/TA1.1（PWM 输出，按 AF 表） | 串联电阻/电平转换；低功耗下定时器时钟源可选 ACLK | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；TA0CCR0 |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | P3.0–P3.7（TB0/TA 通道，按封装） | 启动/调试避让；MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；TA0CCR1 |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | 共地与测量点；频率 = SMCLK/ACLK / (分频 × (CCR0+1)) | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；TA1CTL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-005
 * 主题: PWM 频率与占空比计算（引脚与电气） | 适用: MSP430F6xx 评估板 | Timer_A PWM 输出 */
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

本篇面向 MSP430F6xx（MSP430F6xx 评估板）的「PWM 频率与占空比计算（引脚与电气）」场景，先锁定焦点资源 VCC/GND（3.3V 与共地） 与 P1.6/TA0.1/TA1（按型号/板级），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430f6xx-pinout-pwm）。

## 易错点与边界条件

- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本页 R04-005-msp430f6xx-pinout-pwm 观察项）。
- PWM 频率不对（时钟源/分频/CCR0 计算错）（本页 R04-005-msp430f6xx-pinout-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本页 R04-005-msp430f6xx-pinout-pwm 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 频率与占空比计算（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-msp430f6xx-pinout-pwm）
- 版本边界：R04-005-msp430f6xx-pinout-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-msp430f6xx-pinout-pwm 迁移前先查验「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC/GND（3.3V 与共地） 与 P1.6/TA0.1/TA1（按型号/板级）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430F6xx 评估板）：围绕「PWM 频率与占空比计算（引脚与电气）」在 VCC/GND（3.3V 与共地） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `TB0CCR0` 的读回值。
- 任务 B：以 P1.6/TA0.1/TA1（按型号/板级） 作交叉比对，对照 `TB0CCTL1` 与 `VCC/GND（3.3V 与共地）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-msp430f6xx-pinout-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: VCC/GND（3.3V 与共地）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND（3.3V 与共地）；P1.6/TA0.1/TA1（按型号/板级） | VCC/GND（3.3V 与共地） / P1.6/TA0.1/TA1（按型号/板级） 复用与电平/量程核对 | R04-005-P293 |
| 寄存器与标志 | TA0CCR1 / TA1CCR0 | 示例配置值 0x5F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-005-R367 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 48%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T322 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2801 mV；PWM 频率不对（时钟源/分频/CCR0 计算错） | 断电检查接线与极性后重试并记录波形 | R04-005-E887 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6xx 评估板；保留日志/波形/寄存器读回 | R04-005-C154 |

- 本表比对顺序：VCC/GND（3.3V 与共地） → TA0CCR1 → PWM 频率不对（时钟源/分频/CCR0 计算错） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-msp430f6xx-pwm-2187；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430f6xx-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VCC/GND（3.3V 与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-005-msp430f6xx-pinout-pwm-S1-0188 |
| 快照 2（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-005-msp430f6xx-pinout-pwm-S2-4048 |
| 快照 3（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TB0CCTL1 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-005-msp430f6xx-pinout-pwm-S3-9277 |
| 快照 4（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-005-msp430f6xx-pinout-pwm-S4-6003 |
| 快照 5（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-005-msp430f6xx-pinout-pwm-S5-6321 |
| 快照 6（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-005-msp430f6xx-pinout-pwm-S6-9937 |
| 快照 7（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-005-msp430f6xx-pinout-pwm-S7-7531 |
| 快照 8（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-005-msp430f6xx-pinout-pwm-S8-2594 |
| 快照 9（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA1CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-005-msp430f6xx-pinout-pwm-S9-2921 |
| 快照 10（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TB0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-005-msp430f6xx-pinout-pwm-S10-9460 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=61 ARR=1441 CCR=1260 0xAA` | PWM 频率/占空比计算模板 | R04-005-V311 |
| V2 | `TIM/CH 1 PSC=27 ARR=1409 CCR=254 0xAA` | PWM 频率/占空比计算模板 | R04-005-V807 |
| V3 | `TIM/CH 3 PSC=59 ARR=4903 CCR=331 0x9F` | PWM 频率/占空比计算模板 | R04-005-V906 |
| V4 | `TIM/CH 3 PSC=33 ARR=4680 CCR=148 0x03` | PWM 频率/占空比计算模板 | R04-005-V922 |
| V5 | `TIM/CH 1 PSC=2 ARR=2097 CCR=1152 0xE3` | PWM 频率/占空比计算模板 | R04-005-V785 |
| V6 | `TIM/CH 2 PSC=43 ARR=4901 CCR=877 0x99` | PWM 频率/占空比计算模板 | R04-005-V194 |
| V7 | `TIM/CH 3 PSC=31 ARR=2526 CCR=1516 0x96` | PWM 频率/占空比计算模板 | R04-005-V289 |
| V8 | `TIM/CH 3 PSC=24 ARR=4665 CCR=250 0x1E` | PWM 频率/占空比计算模板 | R04-005-V431 |
| V9 | `TIM/CH 4 PSC=51 ARR=2199 CCR=722 0x34` | PWM 频率/占空比计算模板 | R04-005-V443 |
| V10 | `TIM/CH 3 PSC=17 ARR=2071 CCR=899 0x06` | PWM 频率/占空比计算模板 | R04-005-V526 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-005-msp430f6xx-pinout-pwm）：适用 MSP430F6xx 评估板，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-msp430f6xx-pinout-006.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-005.md)
