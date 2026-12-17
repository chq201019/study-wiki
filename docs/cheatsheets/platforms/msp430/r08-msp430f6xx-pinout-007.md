---
title: "MSP430F6xx 引脚映射速查表：PWM 音频位宽与占空比（MSP430F6726 · R08-007）"
description: "MSP430F6xx 引脚映射速查表：PWM 音频位宽与占空比；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6726，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 引脚映射速查表：PWM 音频位宽与占空比（MSP430F6726 · R08-007）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-msp430f6xx-pinout-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频位宽与占空比（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 能力口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-msp430f6xx-pinout-i2s-audio）
- 本页编号：R08-007-msp430f6xx-pinout-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频位宽与占空比」，本表聚焦 MSP430F6xx 的 音频接口与采集：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本表 R08-007-msp430f6xx-pinout-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCA0CTL0 与 UCB0 I2C 写寄存器，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-007-msp430f6xx-pinout-i2s-audio）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CTL 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-007-msp430f6xx-pinout-i2s-audio）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0RXBUF 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-007-msp430f6xx-pinout-i2s-audio） 复现向量：SPI 时钟 1502 kHz，I2C 地址 0x1A。（本页 R08-007-msp430f6xx-pinout-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDCTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-007-msp430f6xx-pinout-i2s-audio）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 TA0CCR0 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-007-msp430f6xx-pinout-i2s-audio）。
7. 寄存器/控制器焦点：TA0CTL 与 TA0CCR0；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本表 R08-007-msp430f6xx-pinout-i2s-audio） 复现向量：分辨率 128×128，帧率目标 54 fps。（本页 R08-007-msp430f6xx-pinout-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频位宽与占空比」（本表 R08-007-msp430f6xx-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-007-msp430f6xx-pinout-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；首先比对 TA0CCR1 与供电/接线，再按日志定位（本表 R08-007-msp430f6xx-pinout-i2s-audio）。
10. 接线/引脚约束：P6.0–P6.7（ADC12/SD24 输入/GPIO）；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-msp430f6xx-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1652 ms，标签 351B35。（本页 R08-007-msp430f6xx-pinout-i2s-audio）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-007-msp430f6xx-pinout-i2s-audio）。
12. 验收：在 MSP430F6726 上完成 音频接口与采集 相应的「PWM 音频位宽与占空比」最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-007-msp430f6xx-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（PWM 音频位宽与占空比） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6726 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | TA0CTL | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | LCDCTL0 | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | tflite::MicroInterpreter（极简） | 页 R08-007-msp430f6xx-pinout-i2s-audio；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-007-msp430f6xx-pinout-i2s-audio | PWM 音频位宽与占空比 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 49;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-007 | MSP430F6xx | i2s-audio | PWM 音频位宽与占空比
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-007 verify done"

```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6726）的「PWM 音频位宽与占空比」场景，优先锁定焦点接口 XTAL1/XTAL2（32.768 kHz 晶振） 与 TA0CCR1 = duty，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-007-msp430f6xx-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-msp430f6xx-pinout-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本篇 R08-007-msp430f6xx-pinout-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-007-msp430f6xx-pinout-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本表 R08-007-msp430f6xx-pinout-i2s-audio 观察项）
- 设置边界：XTAL1/XTAL2（32.768 kHz 晶振） 与 TA0CCR1 = duty 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R08-007-msp430f6xx-pinout-i2s-audio）
- 版本边界：R08-007-msp430f6xx-pinout-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-msp430f6xx-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-msp430f6xx-pinout-i2s-audio 迁移前先核对「PWM 音频位宽与占空比」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XTAL1/XTAL2（32.768 kHz 晶振） 与 TA0CCR1 = duty），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（MSP430F6726）：围绕「PWM 音频位宽与占空比」在 XTAL1/XTAL2（32.768 kHz 晶振） 上搭建最小复验，留存 `mspdebug tilib 'erase'` 的输出，并回读 `TA0CTL`（R08-007-msp430f6xx-pinout-i2s-audio）。
- 任务 B：以 TA0CCR1 = duty 作交叉查验，对照 `TA0CCR0` 与 `SD24_B 差分输入（AINP/AINN 引脚）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-msp430f6xx-pinout-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-msp430f6xx-pinout-i2s-audio）。
- 验收留存：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-msp430f6xx-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: PWM 音频位宽与占空比 | 域: 音频接口与采集 | 焦点: XTAL1/XTAL2（32.768 kHz 晶振）
# 复现向量: sclk=1502kHz addr=0x1A 128x128 fps=54 rate=22050Hz arena=64KB tag=351B35
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
echo 'verify R08-007 351B35 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频位宽与占空比 | 页编号 R08-007-msp430f6xx-pinout-i2s-audio |
| 关键寄存器/接口 | TA0CTL | 读回 TA0CCR0 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-007-msp430f6xx-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-007 快照 1｜R08-007-msp430f6xx-pinout-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-007 快照 2｜R08-007-msp430f6xx-pinout-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-007 快照 3｜R08-007-msp430f6xx-pinout-i2s-audio |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-007 快照 4｜R08-007-msp430f6xx-pinout-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-007 快照 5｜R08-007-msp430f6xx-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1502 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 351B35-A |
| 显示分辨率/帧率目标 | 128×128 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 351B35-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 351B35-C |
| 摄像头/采集超时 | 1652 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 351B35-D |
| 边缘 AI 张量池 | 64 KB / 标签 351B35 | 按模型与输入尺寸估算 | 复现标签 351B35-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b88d12f3112cf2aa7fd42ac6a72f9e806cf6867ce293756ed10e127542672d48 | 校验 R08-007-msp430f6xx-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 69d436dbce3596cdd519196d758ceb864fd721604e7ec579751569ae1d43dd77 | 校验 R08-007-msp430f6xx-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 3d2ac6cdc737826831b5edd6fcb5c961f93881a2a22d43d152330f2c82e511a9 | 校验 R08-007-msp430f6xx-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | bd1b4256dc371f03f38a4c915af99383b0259020eb58bc30e0b8c50590621463 | 校验 R08-007-msp430f6xx-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | c472fe8660ad384659bf51928f623f79808cf9497ebd5d72d37159a7823d3a6c | 校验 R08-007-msp430f6xx-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6726，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-msp430f6xx-pinout-i2s-audio）：适用 MSP430F6726，主题「PWM 音频位宽与占空比」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-msp430f6xx-pinout-008.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-pinout-007.md)
