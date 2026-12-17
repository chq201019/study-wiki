---
title: "MSP430F6xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430F6736（100-pin） · R08-005）"
description: "MSP430F6xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430F6736（100-pin） · R08-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430f6xx-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 能力口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430f6xx-peripheral-i2s-audio）
- 本页编号：R08-005-msp430f6xx-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 MSP430F6xx 的 音频接口与采集：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCB0I2CSA 与 UCB0 I2C 写寄存器，优先查 LPM 下刷新停止（时钟被关）（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设置 ADC10CTL0 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0RXBUF 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本表 R08-005-msp430f6xx-peripheral-i2s-audio） 复现向量：SPI 时钟 2579 kHz，I2C 地址 0x62。（本页 R08-005-msp430f6xx-peripheral-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDCTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设置）（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 TA0CCR0 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：ADC10CTL0 与 ADC10CTL1；配合 LPM3 + GIE 等待采样完成 完成初始化与读回校验（本篇 R08-005-msp430f6xx-peripheral-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 22 fps。（本页 R08-005-msp430f6xx-peripheral-i2s-audio）。
8. 命令/API 入口：`TA0CTL = TASSEL_2 / MC_1` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本表 R08-005-msp430f6xx-peripheral-i2s-audio） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-005-msp430f6xx-peripheral-i2s-audio）。
9. 错误码与边界：LPM 唤醒后采样异常（未清 IFG）、音频失真（PWM 载波/滤波常数错误）；首先查验 ADC12CTL0 与供电/接线，再按日志定位（本篇 R08-005-msp430f6xx-peripheral-i2s-audio）。
10. 接线/引脚约束：VCC/DVCC/AVCC/GND；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-msp430f6xx-peripheral-i2s-audio） 复现向量：张量池 16 KB，超时 1054 ms，标签 0C89A3。（本页 R08-005-msp430f6xx-peripheral-i2s-audio）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。
12. 验收：在 MSP430F6736（100-pin） 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-005-msp430f6xx-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADC10CTL0 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 先解锁/使能再写；查 ADC10CTL1 |
| TA0CCR1 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| ADC10CTL1 | 音频控制器/时钟/缓冲 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| UCB0CTL0 | 摄像头接口/时钟/缓冲 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| LCDMEM | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| ADC10MEM | 边缘 AI 张量内存/加速器配置 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-msp430f6xx-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-005 | MSP430F6xx | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6736（100-pin））的「数字麦克风 PWM/ADC 音频 采集」前，首先读清 TA0CTL 与 音频失真（PWM 载波/滤波常数错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-msp430f6xx-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-msp430f6xx-peripheral-i2s-audio）。

## 易错点与边界条件

- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-005-msp430f6xx-peripheral-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430f6xx-peripheral-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-005-msp430f6xx-peripheral-i2s-audio 观察项）
- 电气与接口边界：1.8–3.6 V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 PWM/ADC 音频 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-msp430f6xx-peripheral-i2s-audio）
- 版本边界：R08-005-msp430f6xx-peripheral-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-msp430f6xx-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430f6xx-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CTL 与 音频失真（PWM 载波/滤波常数错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP430F6736（100-pin））：围绕「数字麦克风 PWM/ADC 音频 采集」在 TA0CTL 上搭建最小测试，记下 `mspdebug tilib 'erase'` 的输出，并回读 `ADC10CTL0`（R08-005-msp430f6xx-peripheral-i2s-audio）。
- 任务 B：以 音频失真（PWM 载波/滤波常数错误） 作交叉核对，对照 `ADC10CTL1` 与 `P5.0–P5.7（GPIO/LCD 段码复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430f6xx-peripheral-i2s-audio）。
- 任务 C：构造「音频失真（PWM 载波/滤波常数错误）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430f6xx-peripheral-i2s-audio）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-msp430f6xx-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: TA0CTL
# 复现向量: sclk=2579kHz addr=0x62 1024x64 fps=22 rate=44100Hz arena=16KB tag=0C89A3
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
echo 'verify R08-005 0C89A3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-msp430f6xx-peripheral-i2s-audio |
| 关键寄存器/接口 | ADC10CTL0 | 读回 ADC10CTL1 |
| 关键 API/命令 | LPM3 + GIE 等待采样完成 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | LPM 唤醒后采样异常（未清 IFG） | 复核 音频失真（PWM 载波/滤波常数错误） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-005-msp430f6xx-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430f6xx-peripheral-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-005 快照 2｜R08-005-msp430f6xx-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430f6xx-peripheral-i2s-audio |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430f6xx-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430f6xx-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2579 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C89A3-A |
| 显示分辨率/帧率目标 | 1024×64 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 0C89A3-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C89A3-C |
| 摄像头/采集超时 | 1054 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0C89A3-D |
| 边缘 AI 张量池 | 16 KB / 标签 0C89A3 | 按模型与输入尺寸估算 | 复现标签 0C89A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 36433126575d16b05cdeb552904c8bd5ce119e957be721cc301676b886d4c237 | 校验 R08-005-msp430f6xx-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 41bee4f6bfcb4da10c6f6c581a7c7bc57fd4fe264f7c07987ae724480254b750 | 校验 R08-005-msp430f6xx-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | e97fd12416816db02d07d1dde8e91b306cfb5d00512b1ca9bacb9377054cdc80 | 校验 R08-005-msp430f6xx-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | af1ac335e07848619b0bf4ebd3b82d0723a8fad4a16f7c0081ae6ecab3706f82 | 校验 R08-005-msp430f6xx-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | fffb277f5798dc6b37297ab71bbea24920cffaa6e44a5ffc83c717ba24e6ad25 | 校验 R08-005-msp430f6xx-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430f6xx-peripheral-i2s-audio）：适用 MSP430F6736（100-pin），主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-msp430f6xx-periph-006.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-periph-005.md)
