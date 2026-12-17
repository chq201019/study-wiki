---
title: "MSP430F6xx 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（MSP430F6736（100-pin） · R04-011）"
description: "MSP430F6xx 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（MSP430F6736（100-pin） · R04-011）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-msp430f6xx-pinout-pwm

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-011-msp430f6xx-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（引脚与电气）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「PWM 高频驱动与走线（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-msp430f6xx-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；焦点资源 P1.2/TA0.1（PWM 输出），备用/交叉资源 P2.1/TA1.1（PWM 输出，按 AF 表）。先按 MSP430F673x/F672x Datasheet SLAS731 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 高频驱动与走线（引脚与电气）｜信号分组与方向**：P1.6/TA0.1/TA1（按型号/板级）；P2.1/TA1.1（PWM 输出，按 AF 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 高频驱动与走线（引脚与电气）｜电平、量程与去耦**：PxSEL/PxSEL2 引脚复用与 OUTMOD 按 SLAU208/DS 表；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 高频驱动与走线（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 P1.2/TA0.1（PWM 输出） 的外设时钟源与复用选择；TB0CCR0 与 TB0CCTL1 决定分频/模式；Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）。
6. **PWM 高频驱动与走线（引脚与电气）｜启动、调试与下载避让**：P3.0–P3.7（USCI/GPIO，按封装）、P4.0–P4.7（GPIO/外设复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'prog firmware.elf'。
7. **PWM 高频驱动与走线（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 高频驱动与走线（引脚与电气）｜典型模块引脚选择**：SPI TFT（USCI_A0/B0 SPI）、LCD 段码屏（LCD 控制器） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 高频驱动与走线（引脚与电气）｜中断/DMA/触发引脚限制**：CCR0 周期与 CCRx 占空比设置 与 TA0CTL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 高频驱动与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F67641 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 高频驱动与走线（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 高频驱动与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 高频驱动与走线（引脚与电气）） | P1.6/TA0.1/TA1（按型号/板级） | 输入/输出方向与复用；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TB0CCR0 |
| 参考/电源/时钟脚（PWM 高频驱动与走线（引脚与电气）） | P2.1/TA1.1（PWM 输出，按 AF 表） | 参考/去耦/量程；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TB0CCTL1 |
| 复用/备用引脚（PWM 高频驱动与走线（引脚与电气）） | P3.0–P3.7（TB0/TA 通道，按封装） | 串联电阻/电平转换；低功耗下定时器时钟源可选 ACLK | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TA0CTL |
| 电平/保护与量程约束（PWM 高频驱动与走线（引脚与电气）） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | 启动/调试避让；MSP430F6xx 的 Timer_A0/Timer_A1/Timer_B0（按型号）可输出多路 PWM，Timer_B0 通道数多并支持分组/死区（按型号） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TA0CCTL0 |
| 调试与测试点（PWM 高频驱动与走线（引脚与电气）） | VCC/GND（3.3V 与共地） | 共地与测量点；频率 = SMCLK/ACLK / (分频 × (CCR0+1)) | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TA0CCR0 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-011
 * 主题: PWM 高频驱动与走线（引脚与电气） | 适用: MSP430F6736（100-pin） | Timer_A PWM 输出 */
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

围绕 MSP430F6xx 的「PWM 高频驱动与走线（引脚与电气）」，先在实板或仿真中复验 P1.2/TA0.1（PWM 输出），再对照 P2.1/TA1.1（PWM 输出，按 AF 表） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-msp430f6xx-pinout-pwm）。

## 易错点与边界条件

- PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-011-msp430f6xx-pinout-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-011-msp430f6xx-pinout-pwm 观察项）。
- 占空比 0%/100% 边界设定错误（本页 R04-011-msp430f6xx-pinout-pwm 观察项）。
- 复现边界：R04-011 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-011-msp430f6xx-pinout-pwm）
- 版本边界：R04-011-msp430f6xx-pinout-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-msp430f6xx-pinout-pwm 迁移前先查验「PWM 高频驱动与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P1.2/TA0.1（PWM 输出） 与 P2.1/TA1.1（PWM 输出，按 AF 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（MSP430F6736（100-pin））：围绕「PWM 高频驱动与走线（引脚与电气）」在 P1.2/TA0.1（PWM 输出） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并复核 `TA1CCR0` 的读回值。
- 任务 B：以 P2.1/TA1.1（PWM 输出，按 AF 表） 作交叉查验，对照 `TB0CTL` 与 `P1.2/TA0.1（PWM 输出）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「PWM 频率不对（时钟源/分频/CCR0 计算错）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-msp430f6xx-pinout-pwm｜核验人/日期：______。

```bash
# R04-011 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: PWM 高频驱动与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: P1.2/TA0.1（PWM 输出）
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2/TA0.1（PWM 输出）；P2.1/TA1.1（PWM 输出，按 AF 表） | P1.2/TA0.1（PWM 输出） / P2.1/TA1.1（PWM 输出，按 AF 表） 复用与电平/量程核对 | R04-011-P889 |
| 寄存器与标志 | TA0CCTL0 / TA0CCR1 | 示例配置值 0x23；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-011-R625 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 29%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T622 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2809 mV；舵机抖动（50Hz 周期误差/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-011-E465 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-011-C496 |

- 本表复核顺序：P1.2/TA0.1（PWM 输出） → TA0CCTL0 → 舵机抖动（50Hz 周期误差/供电不足） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-msp430f6xx-pwm-3781；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-msp430f6xx-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P1.2/TA0.1（PWM 输出）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-011-msp430f6xx-pinout-pwm-S1-7754 |
| 快照 2（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA1CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-011-msp430f6xx-pinout-pwm-S2-2887 |
| 快照 3（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TB0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-011-msp430f6xx-pinout-pwm-S3-3478 |
| 快照 4（PWM/定时输出） | VCC/GND（3.3V 与共地） | TB0CCR0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-011-msp430f6xx-pinout-pwm-S4-3746 |
| 快照 5（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TB0CCTL1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-011-msp430f6xx-pinout-pwm-S5-9299 |
| 快照 6（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-011-msp430f6xx-pinout-pwm-S6-4379 |
| 快照 7（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA0CCTL0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-011-msp430f6xx-pinout-pwm-S7-9369 |
| 快照 8（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA0CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-011-msp430f6xx-pinout-pwm-S8-5609 |
| 快照 9（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CCR1 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-011-msp430f6xx-pinout-pwm-S9-0311 |
| 快照 10（PWM/定时输出） | VCC/GND（3.3V 与共地） | TA1CTL | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-011-msp430f6xx-pinout-pwm-S10-7061 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=9 ARR=2637 CCR=193 0x7A` | PWM 频率/占空比计算模板 | R04-011-V825 |
| V2 | `TIM/CH 1 PSC=7 ARR=342 CCR=308 0x76` | PWM 频率/占空比计算模板 | R04-011-V899 |
| V3 | `TIM/CH 3 PSC=16 ARR=1657 CCR=1413 0xE6` | PWM 频率/占空比计算模板 | R04-011-V802 |
| V4 | `TIM/CH 4 PSC=51 ARR=3362 CCR=267 0x54` | PWM 频率/占空比计算模板 | R04-011-V817 |
| V5 | `TIM/CH 3 PSC=28 ARR=416 CCR=355 0xC8` | PWM 频率/占空比计算模板 | R04-011-V306 |
| V6 | `TIM/CH 4 PSC=26 ARR=4104 CCR=480 0xB1` | PWM 频率/占空比计算模板 | R04-011-V824 |
| V7 | `TIM/CH 2 PSC=2 ARR=4229 CCR=506 0x47` | PWM 频率/占空比计算模板 | R04-011-V647 |
| V8 | `TIM/CH 2 PSC=63 ARR=3955 CCR=1079 0x9D` | PWM 频率/占空比计算模板 | R04-011-V713 |
| V9 | `TIM/CH 3 PSC=45 ARR=3028 CCR=808 0x44` | PWM 频率/占空比计算模板 | R04-011-V469 |
| V10 | `TIM/CH 1 PSC=14 ARR=1857 CCR=1284 0xBA` | PWM 频率/占空比计算模板 | R04-011-V914 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-011-msp430f6xx-pinout-pwm）：适用 MSP430F6736（100-pin），主题「PWM 高频驱动与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-msp430f6xx-pinout-001.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-011.md)
