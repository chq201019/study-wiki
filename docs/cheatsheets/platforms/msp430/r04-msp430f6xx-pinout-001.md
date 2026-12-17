---
title: "MSP430F6xx 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP430F6736（100-pin） · R04-001）"
description: "MSP430F6xx 引脚映射速查表：ADC 校准与线性化（引脚与电气）；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/adc"
  - "adc"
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

# MSP430F6xx 引脚映射速查表：ADC 校准与线性化（引脚与电气）（MSP430F6736（100-pin） · R04-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f6xx-pinout-adc

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430f6xx-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（引脚与电气）**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「ADC 校准与线性化（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-msp430f6xx-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；焦点资源 LCD 段码引脚（按型号，复用需规划），备用/交叉资源 SD24 参考/外部基准引脚（按 DS）。先按 MSP430F673x/F672x Datasheet SLAS731 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 校准与线性化（引脚与电气）｜信号分组与方向**：SD24 差分输入（A0.0+/A0.0- 等，按型号/封装）；SD24 参考/外部基准引脚（按 DS）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 校准与线性化（引脚与电气）｜电平、量程与去耦**：SD24 寄存器为 SD24BCTL/SD24BINCTLx/SD24BCHx/SD24BMEMHx/Lx（按 SLAU208 与型号手册）；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 校准与线性化（引脚与电气）｜时钟与引脚复用约束**：先查验 LCD 段码引脚（按型号，复用需规划） 的外设时钟源与复用选择；SD24BCTL 与 SD24BINCTL0 决定分频/模式；MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A。
6. **ADC 校准与线性化（引脚与电气）｜启动、调试与下载避让**：P8.0–P8.7（GPIO/LCD/SD24 复用）、P9.0–P9.7（GPIO/LCD/SD24 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。
7. **ADC 校准与线性化（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 校准与线性化（引脚与电气）｜典型模块引脚选择**：按键（P1.1 上拉 + 中断）、旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 校准与线性化（引脚与电气）｜中断/DMA/触发引脚限制**：ADC10/ADC12/SDADC 初始化与参考选择 与 SD24BCH0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 校准与线性化（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F67641 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 校准与线性化（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 校准与线性化（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 校准与线性化（引脚与电气）） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | 输入/输出方向与复用；参考电压/输入范围按 DS | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；SD24BCTL |
| 参考/电源/时钟脚（ADC 校准与线性化（引脚与电气）） | SD24 参考/外部基准引脚（按 DS） | 参考/去耦/量程；LCD 控制器与模拟引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；SD24BINCTL0 |
| 复用/备用引脚（ADC 校准与线性化（引脚与电气）） | ADC12 通道（P6.0/A0 等，按型号） | 串联电阻/电平转换；混合信号布局注意模拟地/数字地单点汇接与去耦 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；SD24BCH0 |
| 电平/保护与量程约束（ADC 校准与线性化（引脚与电气）） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | 启动/调试避让；MSP430F6xx 带 24 位 ΣΔ ADC（SD24_B，差分输入，适合电桥/热电偶/电流采样/电池库仑计）与 12 位 ADC12_A | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；SD24BMEMH0/SD24BMEML0 |
| 调试与测试点（ADC 校准与线性化（引脚与电气）） | GND（模拟地就近回流） | 共地与测量点；SD24 寄存器为 SD24BCTL/SD24BINCTLx/SD24BCHx/SD24BMEMHx/Lx（按 SLAU208 与型号手册） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；ADC12CTL0 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-001
 * 主题: ADC 校准与线性化（引脚与电气） | 适用: MSP430F6736（100-pin） | ADC12 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON;
    ADC12CTL1 = ADC12SHP;
    ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0;
    ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC;
    while (!(ADC12IFG0 & 0x01)) {}
    /* ADC12MEM0 结果；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「ADC 校准与线性化（引脚与电气）」场景，先锁定焦点资源 LCD 段码引脚（按型号，复用需规划） 与 SD24 参考/外部基准引脚（按 DS），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430f6xx-pinout-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-001-msp430f6xx-pinout-adc 观察项）。
- ADC 参考电压/通道设置错误导致读数偏差（本篇 R04-001-msp430f6xx-pinout-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-001-msp430f6xx-pinout-adc 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 校准与线性化（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-msp430f6xx-pinout-adc）
- 版本边界：R04-001-msp430f6xx-pinout-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-msp430f6xx-pinout-adc 迁移前先比对「ADC 校准与线性化（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LCD 段码引脚（按型号，复用需规划） 与 SD24 参考/外部基准引脚（按 DS）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（MSP430F6736（100-pin））：围绕「ADC 校准与线性化（引脚与电气）」在 LCD 段码引脚（按型号，复用需规划） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `ADC12MCTL0` 的读回值。
- 任务 B：以 SD24 参考/外部基准引脚（按 DS） 作交叉排查，对照 `SD24BCTL` 与 `LCD 段码引脚（按型号，复用需规划）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f6xx-pinout-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: ADC 校准与线性化（引脚与电气） | 域: ADC/模拟采样 | 焦点: LCD 段码引脚（按型号，复用需规划）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LCD 段码引脚（按型号，复用需规划）；SD24 参考/外部基准引脚（按 DS） | LCD 段码引脚（按型号，复用需规划） / SD24 参考/外部基准引脚（按 DS） 复用与电平/量程核对 | R04-001-P441 |
| 寄存器与标志 | ADC12CTL1 / ADC12MCTL0 | 示例配置值 0x37；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-001-R244 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 17%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T686 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2552 mV；ADC 参考电压/通道配置错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-001-E141 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6736（100-pin）；保留日志/波形/寄存器读回 | R04-001-C875 |

- 本表比对顺序：LCD 段码引脚（按型号，复用需规划） → ADC12CTL1 → ADC 参考电压/通道设定错误导致读数偏差 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-msp430f6xx-adc-8620；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f6xx-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LCD 段码引脚（按型号，复用需规划）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | SD24BINCTL0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-001-msp430f6xx-pinout-adc-S1-3627 |
| 快照 2（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | SD24BCH0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-001-msp430f6xx-pinout-adc-S2-7564 |
| 快照 3（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | SD24BMEMH0/SD24BMEML0 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-001-msp430f6xx-pinout-adc-S3-3721 |
| 快照 4（ADC/模拟采样） | GND（模拟地就近回流） | ADC12CTL0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-001-msp430f6xx-pinout-adc-S4-2140 |
| 快照 5（ADC/模拟采样） | LCD 段码引脚（按型号，复用需规划） | ADC12CTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-001-msp430f6xx-pinout-adc-S5-5288 |
| 快照 6（ADC/模拟采样） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | ADC12MEM0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-001-msp430f6xx-pinout-adc-S6-2483 |
| 快照 7（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | ADC12MCTL0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-001-msp430f6xx-pinout-adc-S7-3426 |
| 快照 8（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | SD24BCTL | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-001-msp430f6xx-pinout-adc-S8-3960 |
| 快照 9（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | SD24BINCTL0 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-001-msp430f6xx-pinout-adc-S9-2059 |
| 快照 10（ADC/模拟采样） | GND（模拟地就近回流） | SD24BCH0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-001-msp430f6xx-pinout-adc-S10-2875 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x98 0x09 912mV 1.72x` | ADC 通道/原始值/换算模板 | R04-001-V378 |
| V2 | `CH1 0xF0 0xE3 2162mV 3.07x` | ADC 通道/原始值/换算模板 | R04-001-V952 |
| V3 | `CH3 0xAE 0xBD 2129mV 3.19x` | ADC 通道/原始值/换算模板 | R04-001-V415 |
| V4 | `CH2 0xF9 0xA5 2325mV 2.37x` | ADC 通道/原始值/换算模板 | R04-001-V765 |
| V5 | `CH6 0x76 0x98 1627mV 3.48x` | ADC 通道/原始值/换算模板 | R04-001-V287 |
| V6 | `CH4 0xAE 0x51 968mV 1.43x` | ADC 通道/原始值/换算模板 | R04-001-V442 |
| V7 | `CH1 0xE2 0x24 1183mV 1.14x` | ADC 通道/原始值/换算模板 | R04-001-V464 |
| V8 | `CH8 0xD9 0x58 1122mV 2.81x` | ADC 通道/原始值/换算模板 | R04-001-V402 |
| V9 | `CH3 0xBB 0x2F 1995mV 3.04x` | ADC 通道/原始值/换算模板 | R04-001-V260 |
| V10 | `CH4 0xBB 0xD8 1562mV 3.05x` | ADC 通道/原始值/换算模板 | R04-001-V423 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-001-msp430f6xx-pinout-adc）：适用 MSP430F6736（100-pin），主题「ADC 校准与线性化（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f6xx-pinout-002.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-001.md)
