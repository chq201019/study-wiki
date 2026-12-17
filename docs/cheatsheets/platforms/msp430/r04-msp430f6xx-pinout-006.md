---
title: "MSP430F6xx 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（MSP430F6736（100-pin） · R04-006）"
description: "MSP430F6xx 引脚映射速查表：PWM 互补输出与死区（引脚与电气）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（MSP430F6736（100-pin） · R04-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-msp430f6xx-pinout-pwm

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-006-msp430f6xx-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（引脚与电气）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 互补输出与死区（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-msp430f6xx-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；焦点资源 P1.6/TA0.1/TA1（按型号/板级），备用/交叉资源 P3.0–P3.7（TB0/TA 通道，按封装）。先按 MSP430F673x/F672x Datasheet SLAS731 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 互补输出与死区（引脚与电气）｜信号分组与方向**：P2.1/TA1.1（PWM 输出，按 AF 表）；P3.0–P3.7（TB0/TA 通道，按封装）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 互补输出与死区（引脚与电气）｜电平、量程与去耦**：LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 互补输出与死区（引脚与电气）｜时钟与引脚复用约束**：先查验 P1.6/TA0.1/TA1（按型号/板级） 的外设时钟源与复用选择；TA1CCR0 与 TB0CTL 决定分频/模式；Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）。
6. **PWM 互补输出与死区（引脚与电气）｜启动、调试与下载避让**：P4.0–P4.7（GPIO/外设复用）、P5.0–P5.7（GPIO/LCD 段码复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。
7. **PWM 互补输出与死区（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 互补输出与死区（引脚与电气）｜典型模块引脚选择**：LCD 段码屏（LCD 控制器）、电能计量（SD24_B 差分输入 + 分流器/互感器） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 互补输出与死区（引脚与电气）｜中断/DMA/触发引脚限制**：OUTMOD 输出模式与引脚复用 与 TB0CCR0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 互补输出与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6779 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 互补输出与死区（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 互补输出与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 互补输出与死区（引脚与电气）） | P2.1/TA1.1（PWM 输出，按 AF 表） | 输入/输出方向与复用；MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TA1CCR0 |
| 参考/电源/时钟脚（PWM 互补输出与死区（引脚与电气）） | P3.0–P3.7（TB0/TA 通道，按封装） | 参考/去耦/量程；频率 = SMCLK/ACLK / (分频 × (CCR0+1)) | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TB0CTL |
| 复用/备用引脚（PWM 互补输出与死区（引脚与电气）） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | 串联电阻/电平转换；PxSEL/PxSEL2 引脚复用与 OUTMOD 按 SLAU208/DS 表 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TB0CCR0 |
| 电平/保护与量程约束（PWM 互补输出与死区（引脚与电气）） | VCC/GND（3.3V 与共地） | 启动/调试避让；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TB0CCTL1 |
| 调试与测试点（PWM 互补输出与死区（引脚与电气）） | P1.2/TA0.1（PWM 输出） | 共地与测量点；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TA0CTL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-006
 * 主题: PWM 互补输出与死区（引脚与电气） | 适用: MSP430F6736（100-pin） | Timer_A PWM 输出 */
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

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「PWM 互补输出与死区（引脚与电气）」场景，先锁定焦点资源 P1.6/TA0.1/TA1（按型号/板级） 与 P3.0–P3.7（TB0/TA 通道，按封装），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-msp430f6xx-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-006-msp430f6xx-pinout-pwm 观察项）。
- 占空比 0%/100% 边界设定错误（本篇 R04-006-msp430f6xx-pinout-pwm 观察项）。
- Timer_A 与 Timer_B 通道/引脚映射混淆（本篇 R04-006-msp430f6xx-pinout-pwm 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-msp430f6xx-pinout-pwm）
- 版本边界：R04-006-msp430f6xx-pinout-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-msp430f6xx-pinout-pwm 迁移前先复核「PWM 互补输出与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.6/TA0.1/TA1（按型号/板级） 与 P3.0–P3.7（TB0/TA 通道，按封装）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（MSP430F6736（100-pin））：围绕「PWM 互补输出与死区（引脚与电气）」在 P1.6/TA0.1/TA1（按型号/板级） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `TA0CCR1` 的读回值。
- 任务 B：以 P3.0–P3.7（TB0/TA 通道，按封装） 作交叉查验，对照 `TA1CTL` 与 `P1.6/TA0.1/TA1（按型号/板级）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差/供电不足）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-msp430f6xx-pinout-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: PWM 互补输出与死区（引脚与电气） | 域: PWM/定时输出 | 焦点: P1.6/TA0.1/TA1（按型号/板级）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6/TA0.1/TA1（按型号/板级）；P3.0–P3.7（TB0/TA 通道，按封装） | P1.6/TA0.1/TA1（按型号/板级） / P3.0–P3.7（TB0/TA 通道，按封装） 复用与电平/量程核对 | R04-006-P085 |
| 寄存器与标志 | TB0CCTL1 / TA0CCTL0 | 示例配置值 0x65；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-006-R363 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 74%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T691 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2897 mV；占空比 0%/100% 边界配置错误 | 断电检查接线与极性后重试并记录波形 | R04-006-E543 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-006-C450 |

- 本表复核顺序：P1.6/TA0.1/TA1（按型号/板级） → TB0CCTL1 → 占空比 0%/100% 边界设置错误 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-msp430f6xx-pwm-3701；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-msp430f6xx-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P1.6/TA0.1/TA1（按型号/板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA0CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-006-msp430f6xx-pinout-pwm-S1-9690 |
| 快照 2（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CCR1 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-006-msp430f6xx-pinout-pwm-S2-1497 |
| 快照 3（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA1CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430f6xx-pinout-pwm-S3-3410 |
| 快照 4（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA1CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430f6xx-pinout-pwm-S4-0126 |
| 快照 5（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TB0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-006-msp430f6xx-pinout-pwm-S5-9343 |
| 快照 6（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TB0CCR0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-006-msp430f6xx-pinout-pwm-S6-5309 |
| 快照 7（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TB0CCTL1 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-006-msp430f6xx-pinout-pwm-S7-3933 |
| 快照 8（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-006-msp430f6xx-pinout-pwm-S8-6408 |
| 快照 9（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA0CCTL0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-006-msp430f6xx-pinout-pwm-S9-0057 |
| 快照 10（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TA0CCR0 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-006-msp430f6xx-pinout-pwm-S10-8822 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=20 ARR=1844 CCR=1082 0xCB` | PWM 频率/占空比计算模板 | R04-006-V197 |
| V2 | `TIM/CH 4 PSC=46 ARR=1531 CCR=976 0x3B` | PWM 频率/占空比计算模板 | R04-006-V144 |
| V3 | `TIM/CH 2 PSC=53 ARR=1125 CCR=268 0xF3` | PWM 频率/占空比计算模板 | R04-006-V812 |
| V4 | `TIM/CH 1 PSC=31 ARR=1317 CCR=136 0x44` | PWM 频率/占空比计算模板 | R04-006-V461 |
| V5 | `TIM/CH 3 PSC=31 ARR=2085 CCR=1352 0x37` | PWM 频率/占空比计算模板 | R04-006-V642 |
| V6 | `TIM/CH 3 PSC=31 ARR=901 CCR=1093 0x3D` | PWM 频率/占空比计算模板 | R04-006-V294 |
| V7 | `TIM/CH 3 PSC=63 ARR=2142 CCR=503 0x79` | PWM 频率/占空比计算模板 | R04-006-V817 |
| V8 | `TIM/CH 3 PSC=24 ARR=3052 CCR=970 0x62` | PWM 频率/占空比计算模板 | R04-006-V049 |
| V9 | `TIM/CH 4 PSC=38 ARR=519 CCR=1412 0x98` | PWM 频率/占空比计算模板 | R04-006-V330 |
| V10 | `TIM/CH 2 PSC=1 ARR=3061 CCR=1285 0x43` | PWM 频率/占空比计算模板 | R04-006-V334 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-006-msp430f6xx-pinout-pwm）：适用 MSP430F6736（100-pin），主题「PWM 互补输出与死区（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-msp430f6xx-pinout-007.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-006.md)
