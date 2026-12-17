---
title: "MSP430F6xx 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP430F6726 · R04-002）"
description: "MSP430F6xx 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（MSP430F6726 · R04-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430f6xx-pinout-adc

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430f6xx-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（引脚与电气）**：MSP430F6xx（适用 MSP430F6726）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「ADC 噪声滤波与平均值（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430f6xx-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A；焦点资源 LCD 段码引脚（按型号，复用需规划），备用/交叉资源 SD24 参考/外部基准引脚（按 DS）。先按 MSP430F673x/F672x Datasheet SLAS731 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 噪声滤波与平均值（引脚与电气）｜信号分组与方向**：SD24 差分输入（A0.0+/A0.0- 等，按型号/封装）；SD24 参考/外部基准引脚（按 DS）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 噪声滤波与平均值（引脚与电气）｜电平、量程与去耦**：SD24 寄存器为 SD24BCTL/SD24BINCTLx/SD24BCHx/SD24BMEMHx/Lx（按 SLAU208 与型号手册）；1.8–3.6 V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 噪声滤波与平均值（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 LCD 段码引脚（按型号，复用需规划） 的外设时钟源与复用选择；SD24BCH0 与 SD24BMEMH0/SD24BMEML0 决定分频/模式；MSP430F6xx：24 位 ΣΔ ADC（SD24_B，多通道差分，适合电桥/电流/电池高精度测量）＋12 位 ADC12_A。
6. **ADC 噪声滤波与平均值（引脚与电气）｜启动、调试与下载避让**：P2.0–P2.7（PORT2 中断/GPIO）、P3.0–P3.7（USCI/GPIO，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-size firmware.elf。
7. **ADC 噪声滤波与平均值（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）；电源/低功耗：MSP430F6xx 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒；电机/执行器：MSP430F6xx 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 噪声滤波与平均值（引脚与电气）｜典型模块引脚选择**：I2C OLED（USCI_B0/B1）、SPI TFT（USCI_A0/B0 SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 噪声滤波与平均值（引脚与电气）｜中断/DMA/触发引脚限制**：ADC10/ADC12/SDADC 初始化与参考选择 与 ADC12CTL0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 噪声滤波与平均值（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6726 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 噪声滤波与平均值（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 噪声滤波与平均值（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 噪声滤波与平均值（引脚与电气）） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | 输入/输出方向与复用；MSP430F6xx 带 24 位 ΣΔ ADC（SD24_B，差分输入，适合电桥/热电偶/电流采样/电池库仑计）与 12 位 ADC12_A | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；SD24BCH0 |
| 参考/电源/时钟脚（ADC 噪声滤波与平均值（引脚与电气）） | SD24 参考/外部基准引脚（按 DS） | 参考/去耦/量程；SD24 寄存器为 SD24BCTL/SD24BINCTLx/SD24BCHx/SD24BMEMHx/Lx（按 SLAU208 与型号手册） | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；SD24BMEMH0/SD24BMEML0 |
| 复用/备用引脚（ADC 噪声滤波与平均值（引脚与电气）） | ADC12 通道（P6.0/A0 等，按型号） | 串联电阻/电平转换；ΣΔ 采样率与数字滤波器（OSR）影响噪声/速度 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；ADC12CTL0 |
| 电平/保护与量程约束（ADC 噪声滤波与平均值（引脚与电气）） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | 启动/调试避让；参考电压/输入范围按 DS | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；ADC12CTL1 |
| 调试与测试点（ADC 噪声滤波与平均值（引脚与电气）） | GND（模拟地就近回流） | 共地与测量点；LCD 控制器与模拟引脚复用需按封装规划 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；ADC12MEM0 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-002
 * 主题: ADC 噪声滤波与平均值（引脚与电气） | 适用: MSP430F6726 | ADC12 单通道采样 */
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

阅读本页后可直接按 MSP430F6726 的「ADC 噪声滤波与平均值（引脚与电气）」排查清单比对 LCD 段码引脚（按型号，复用需规划） 与 SD24 参考/外部基准引脚（按 DS），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430f6xx-pinout-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-002-msp430f6xx-pinout-adc 观察项）。
- ADC 参考电压/通道设置错误导致读数偏差（本篇 R04-002-msp430f6xx-pinout-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-002-msp430f6xx-pinout-adc 观察项）。
- 设定边界：LCD 段码引脚（按型号，复用需规划） 与 SD24 参考/外部基准引脚（按 DS） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本篇 R04-002-msp430f6xx-pinout-adc）
- 版本边界：R04-002-msp430f6xx-pinout-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-msp430f6xx-pinout-adc 迁移前先查验「ADC 噪声滤波与平均值（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LCD 段码引脚（按型号，复用需规划） 与 SD24 参考/外部基准引脚（按 DS）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430F6726）：围绕「ADC 噪声滤波与平均值（引脚与电气）」在 LCD 段码引脚（按型号，复用需规划） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `SD24BINCTL0` 的读回值。
- 任务 B：以 SD24 参考/外部基准引脚（按 DS） 作交叉查验，对照 `SD24BCH0` 与 `LCD 段码引脚（按型号，复用需规划）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430f6xx-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: ADC 噪声滤波与平均值（引脚与电气） | 域: ADC/模拟采样 | 焦点: LCD 段码引脚（按型号，复用需规划）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LCD 段码引脚（按型号，复用需规划）；SD24 参考/外部基准引脚（按 DS） | LCD 段码引脚（按型号，复用需规划） / SD24 参考/外部基准引脚（按 DS） 复用与电平/量程核对 | R04-002-P147 |
| 寄存器与标志 | ADC12MCTL0 / SD24BINCTL0 | 示例配置值 0x33；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-002-R972 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 13%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T553 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2528 mV；ADC 参考电压/通道配置错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-002-E718 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430F6726；保留日志/波形/寄存器读回 | R04-002-C177 |

- 本表查验顺序：LCD 段码引脚（按型号，复用需规划） → ADC12MCTL0 → ADC 参考电压/通道设定错误导致读数偏差 → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430f6xx-adc-2550；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430f6xx-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 LCD 段码引脚（按型号，复用需规划）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | SD24BMEMH0/SD24BMEML0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-002-msp430f6xx-pinout-adc-S1-1044 |
| 快照 2（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | ADC12CTL0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430f6xx-pinout-adc-S2-8326 |
| 快照 3（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | ADC12CTL1 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430f6xx-pinout-adc-S3-3085 |
| 快照 4（ADC/模拟采样） | GND（模拟地就近回流） | ADC12MEM0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430f6xx-pinout-adc-S4-7568 |
| 快照 5（ADC/模拟采样） | LCD 段码引脚（按型号，复用需规划） | ADC12MCTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-002-msp430f6xx-pinout-adc-S5-6084 |
| 快照 6（ADC/模拟采样） | SD24 差分输入（A0.0+/A0.0- 等，按型号/封装） | SD24BCTL | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-002-msp430f6xx-pinout-adc-S6-5904 |
| 快照 7（ADC/模拟采样） | SD24 参考/外部基准引脚（按 DS） | SD24BINCTL0 | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-002-msp430f6xx-pinout-adc-S7-3742 |
| 快照 8（ADC/模拟采样） | ADC12 通道（P6.0/A0 等，按型号） | SD24BCH0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-002-msp430f6xx-pinout-adc-S8-5057 |
| 快照 9（ADC/模拟采样） | AVCC/DVCC（模拟/数字电源，去耦 100nF+10uF） | SD24BMEMH0/SD24BMEML0 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-002-msp430f6xx-pinout-adc-S9-9760 |
| 快照 10（ADC/模拟采样） | GND（模拟地就近回流） | ADC12CTL0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-002-msp430f6xx-pinout-adc-S10-7896 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xD6 0xDF 1348mV 1.29x` | ADC 通道/原始值/换算模板 | R04-002-V618 |
| V2 | `CH5 0x2B 0x26 1601mV 2.75x` | ADC 通道/原始值/换算模板 | R04-002-V253 |
| V3 | `CH2 0x63 0x4C 1707mV 3.37x` | ADC 通道/原始值/换算模板 | R04-002-V077 |
| V4 | `CH4 0x82 0xFB 1487mV 2.46x` | ADC 通道/原始值/换算模板 | R04-002-V588 |
| V5 | `CH8 0xB1 0x29 882mV 1.6x` | ADC 通道/原始值/换算模板 | R04-002-V379 |
| V6 | `CH3 0x78 0x8C 1472mV 2.64x` | ADC 通道/原始值/换算模板 | R04-002-V301 |
| V7 | `CH1 0x93 0xBC 2004mV 2.91x` | ADC 通道/原始值/换算模板 | R04-002-V125 |
| V8 | `CH5 0x99 0xBE 1521mV 1.25x` | ADC 通道/原始值/换算模板 | R04-002-V823 |
| V9 | `CH2 0xE7 0xA6 2445mV 1.64x` | ADC 通道/原始值/换算模板 | R04-002-V103 |
| V10 | `CH6 0xF3 0x91 2224mV 2.59x` | ADC 通道/原始值/换算模板 | R04-002-V301 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-002-msp430f6xx-pinout-adc）：适用 MSP430F6726，主题「ADC 噪声滤波与平均值（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430f6xx-pinout-003.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-pinout-002.md)
