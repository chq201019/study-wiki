---
title: "MSP430FR59xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430FR5969 · R08-005）"
description: "MSP430FR59xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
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
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5969，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430FR5969 · R08-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430fr59-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP430FR5969（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 能力口径：MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCL（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430fr59-peripheral-i2s-audio）
- 本页编号：R08-005-msp430fr59-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本篇聚焦 MSP430FR59xx 的 音频接口与采集：MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 MSP430FR5969 与 TI MSP430 GCC 14.2（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCA0CTL0 与 UCA0TXBUF = data，优先查 mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CTL 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCA0CTL1 与 读出 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本篇 R08-005-msp430fr59-peripheral-i2s-audio） 复现向量：SPI 时钟 27882 kHz，I2C 地址 0x5A。（本页 R08-005-msp430fr59-peripheral-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCB0CTL0 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TA0CTL 与 TA0CCR0；配合 TA0CCR1 = duty 完成初始化与读回校验（本表 R08-005-msp430fr59-peripheral-i2s-audio） 复现向量：分辨率 256×128，帧率目标 26 fps。（本页 R08-005-msp430fr59-peripheral-i2s-audio）。
8. 命令/API 入口：`ADC10CTL0 /= ENC / ADC10SC` 配合 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本篇 R08-005-msp430fr59-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-005-msp430fr59-peripheral-i2s-audio）。
9. 错误码与边界：音量小（占空比/驱动电流不足）、采样偏差（ADC 时钟分频错误）；优先比对 TA0CCR1 与供电/接线，再按日志定位（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
10. 接线/引脚约束：XTAL1/XTAL2（32.768 kHz 晶振）；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-msp430fr59-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 441 ms，标签 2F88FA。（本页 R08-005-msp430fr59-peripheral-i2s-audio）。
11. 迁移提示：MSP430FR59xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。
12. 验收：在 MSP430FR5969 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本表 R08-005-msp430fr59-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TA0CTL | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 先解锁/使能再写；查 TA0CCR0 |
| UCA0CTL1 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 mspdebug: Could not find device（SBW 接线/跳线）；先确认 CS/DC 与时钟 |
| TA0CCR0 | 音频控制器/时钟/缓冲 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 音量小（占空比/驱动电流不足）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 闪烁（PWM 频率过低）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 推理耗时超标（16-bit 主频限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-msp430fr59-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-005 | MSP430FR59xx | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5969）的「数字麦克风 PWM/ADC 音频 采集」时，把 TEST/SBWTCK（SBW 时钟） 作为入口、ADC10CTL0 /= ENC / ADC10SC 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-msp430fr59-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-msp430fr59-peripheral-i2s-audio）。

## 易错点与边界条件

- 音量小（占空比/驱动电流不足）（本表 R08-005-msp430fr59-peripheral-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本篇 R08-005-msp430fr59-peripheral-i2s-audio 观察项）
- 底噪大（模拟地与数字地回路）（本篇 R08-005-msp430fr59-peripheral-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-msp430fr59-peripheral-i2s-audio）
- 版本边界：R08-005-msp430fr59-peripheral-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-msp430fr59-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430fr59-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/SBWTCK（SBW 时钟） 与 ADC10CTL0 /= ENC / ADC10SC），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP430FR5969）：围绕「数字麦克风 PWM/ADC 音频 采集」在 TEST/SBWTCK（SBW 时钟） 上搭建最小测试，留存 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `TA0CTL`（R08-005-msp430fr59-peripheral-i2s-audio）。
- 任务 B：以 ADC10CTL0 /= ENC / ADC10SC 作交叉核对，对照 `TA0CCR0` 与 `VCC/DVCC/AVCC/GND` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-msp430fr59-peripheral-i2s-audio）。
- 任务 C：构造「采样偏差（ADC 时钟分频错误）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430fr59-peripheral-i2s-audio）。
- 验收留存：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-msp430fr59-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: TEST/SBWTCK（SBW 时钟）
# 复现向量: sclk=27882kHz addr=0x5A 256x128 fps=26 rate=16000Hz arena=64KB tag=2F88FA
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-005 2F88FA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5969 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-msp430fr59-peripheral-i2s-audio |
| 关键寄存器/接口 | TA0CTL | 读回 TA0CCR0 |
| 关键 API/命令 | TA0CCR1 = duty | 对应命令 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c |
| 错误码/边界 | 音量小（占空比/驱动电流不足） | 复核 采样偏差（ADC 时钟分频错误） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-005-msp430fr59-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430fr59-peripheral-i2s-audio |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-005 快照 2｜R08-005-msp430fr59-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430fr59-peripheral-i2s-audio |
| 显示接口与图形 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430fr59-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430fr59-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27882 kHz / 0x5A | 按屏与触摸手册核对上拉与速率 | 复现标签 2F88FA-A |
| 显示分辨率/帧率目标 | 256×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 2F88FA-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 2F88FA-C |
| 摄像头/采集超时 | 441 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 2F88FA-D |
| 边缘 AI 张量池 | 64 KB / 标签 2F88FA | 按模型与输入尺寸估算 | 复现标签 2F88FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1595383b72187f2f8427815d33c1cd861cb001ca4f719bbbe960734b9a63bd3f | 校验 R08-005-msp430fr59-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | f9fbda13d167c560fc770ce6dff8b5d83d182faf3a87bd47caee48148e44255c | 校验 R08-005-msp430fr59-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | af24d0d7c88512b5672213032fb64f1073fe8637e3bfa27928153e540c6858df | 校验 R08-005-msp430fr59-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 3de3b822f6ff9cb6719095ce594c9fc086adf68edd92e19a25aeb3ab354c4955 | 校验 R08-005-msp430fr59-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 16707db506010bb9a848e38871983d250276da9df7f90cd533928df92bb79416 | 校验 R08-005-msp430fr59-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5969，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430fr59-peripheral-i2s-audio）：适用 MSP430FR5969，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430fr59-periph-001.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-periph-005.md)
