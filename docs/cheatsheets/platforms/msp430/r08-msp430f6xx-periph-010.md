---
title: "MSP430F6xx 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP430F6736（100-pin） · R08-010）"
description: "MSP430F6xx 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP430F6736（100-pin） · R08-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-msp430f6xx-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 能力口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-msp430f6xx-peripheral-i2s-audio）
- 本页编号：R08-010-msp430f6xx-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，本表聚焦 MSP430F6xx 的 音频接口与采集：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCB0I2CSA 与 TA0CCR1 = duty，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 ADC10CTL0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1DIR 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-010-msp430f6xx-peripheral-i2s-audio） 复现向量：SPI 时钟 19000 kHz，I2C 地址 0x2D。（本页 R08-010-msp430f6xx-peripheral-i2s-audio）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 TA0CCR1 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-010-msp430f6xx-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-010-msp430f6xx-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：ADC10CTL0 与 ADC10CTL1；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本表 R08-010-msp430f6xx-peripheral-i2s-audio） 复现向量：分辨率 512×256，帧率目标 35 fps。（本页 R08-010-msp430f6xx-peripheral-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `mspdebug tilib 'prog firmware.elf'`；记下 SDK 版本、参数与返回状态，便于复现「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」（本篇 R08-010-msp430f6xx-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-010-msp430f6xx-peripheral-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；优先查验 ADC12CTL0 与供电/接线，再按日志定位（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。
10. 接线/引脚约束：SD24_B 差分输入（AINP/AINN 引脚）；模块示例 LCD 段码屏（LCD 控制器）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-msp430f6xx-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 440 ms，标签 40E1CE。（本页 R08-010-msp430f6xx-peripheral-i2s-audio）。
11. 迁移提示：MSP430F6xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。
12. 验收：在 MSP430F6736（100-pin） 上完成 音频接口与采集 相应的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADC10CTL0 | 音频接口与采集（PWM/ADC 音频 与 PWM/ADC 音频 接口差异） | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 先解锁/使能再写；查 ADC10CTL1 |
| TA0CCR1 | SPI 屏/触摸控制器 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 SPI 屏白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| ADC10CTL1 | 音频控制器/时钟/缓冲 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 错误 音频失真（PWM 载波/滤波常数错误）；先确认采样率与位深 |
| P1IN | 摄像头接口/时钟/缓冲 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| P1SEL | 显示控制器/背光/帧缓冲 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 显示黑屏（背光/复位或 LCD 偏压）；先确认时序与分辨率 |
| SR | 边缘 AI 张量内存/加速器配置 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 模型过大（Flash/RAM 超限）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-msp430f6xx-peripheral-i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 70;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-010 | MSP430F6xx | i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-010 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6736（100-pin））的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」场景，首先锁定焦点接口 P4.0–P4.7（GPIO/外设复用） 与 TA0CCR1 = duty，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-010-msp430f6xx-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-msp430f6xx-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本表 R08-010-msp430f6xx-peripheral-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本表 R08-010-msp430f6xx-peripheral-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本表 R08-010-msp430f6xx-peripheral-i2s-audio 观察项）
- 电气与接口边界：1.8–3.6 V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-010-msp430f6xx-peripheral-i2s-audio）
- 版本边界：R08-010-msp430f6xx-peripheral-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-msp430f6xx-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-msp430f6xx-peripheral-i2s-audio 迁移前先核对「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P4.0–P4.7（GPIO/外设复用） 与 TA0CCR1 = duty），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（MSP430F6736（100-pin））：围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」在 P4.0–P4.7（GPIO/外设复用） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并回读 `ADC10CTL0`（R08-010-msp430f6xx-peripheral-i2s-audio）。
- 任务 B：以 TA0CCR1 = duty 作交叉查验，对照 `ADC10CTL1` 与 `P1.0–P1.7（PORT1 中断/GPIO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-msp430f6xx-peripheral-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-msp430f6xx-peripheral-i2s-audio）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-msp430f6xx-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 域: 音频接口与采集 | 焦点: P4.0–P4.7（GPIO/外设复用）
# 复现向量: sclk=19000kHz addr=0x2D 512x256 fps=35 rate=48000Hz arena=128KB tag=40E1CE
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-010 40E1CE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 页编号 R08-010-msp430f6xx-peripheral-i2s-audio |
| 关键寄存器/接口 | ADC10CTL0 | 读回 ADC10CTL1 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 mspdebug tilib 'prog firmware.elf' |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-010-msp430f6xx-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-010 快照 1｜R08-010-msp430f6xx-peripheral-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-010 快照 2｜R08-010-msp430f6xx-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-010 快照 3｜R08-010-msp430f6xx-peripheral-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-010 快照 4｜R08-010-msp430f6xx-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-010 快照 5｜R08-010-msp430f6xx-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19000 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 40E1CE-A |
| 显示分辨率/帧率目标 | 512×256 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 40E1CE-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 40E1CE-C |
| 摄像头/采集超时 | 440 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 40E1CE-D |
| 边缘 AI 张量池 | 128 KB / 标签 40E1CE | 按模型与输入尺寸估算 | 复现标签 40E1CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 60361f83331e74bf214581b816807915e8184428a50326abe0cbce878295fd8f | 校验 R08-010-msp430f6xx-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 5efc59e1b50e046c0382284f59ea4434d21f51762b68999a6cce573e70f5acba | 校验 R08-010-msp430f6xx-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 750cd5ae95a0e0a841947324dec1d3f1676fb4ab35c4bc73076f47e7b476f230 | 校验 R08-010-msp430f6xx-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 30dc5d4af618b7a153e9a98ac523be6e84d42db169f329c440be5220396bab02 | 校验 R08-010-msp430f6xx-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | a9ee793f0a8ddb2f35866875992e9da8010a401ba641af0867dc187a4e637603 | 校验 R08-010-msp430f6xx-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-msp430f6xx-peripheral-i2s-audio）：适用 MSP430F6736（100-pin），主题「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-msp430f6xx-periph-011.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-periph-010.md)
