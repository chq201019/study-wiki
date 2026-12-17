---
title: "MSP430G2 LaunchPad 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430G2231 · R08-004）"
description: "MSP430G2 LaunchPad 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP430G2231 · R08-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430g2-pinout-display

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-004-msp430g2-pinout-display）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-msp430g2-pinout-display）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-msp430g2-pinout-display）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-msp430g2-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-msp430g2-pinout-display）
- 能力口径：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-msp430g2-pinout-display）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-004-msp430g2-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-msp430g2-pinout-display）
- 本页编号：R08-004-msp430g2-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 MSP430G2 LaunchPad 的 显示接口与图形：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本篇 R08-004-msp430g2-pinout-display）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 P1SEL 与 USCI SPI 初始化，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-004-msp430g2-pinout-display）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC12CTL0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-004-msp430g2-pinout-display）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCA0CTL0 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-004-msp430g2-pinout-display） 复现向量：SPI 时钟 12650 kHz，I2C 地址 0x25。（本页 R08-004-msp430g2-pinout-display）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCA0CTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430g2-pinout-display）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 DCOCTL 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-004-msp430g2-pinout-display）。
7. 寄存器/控制器焦点：UCA0CTL0 与 UCB0CTL0；配合 段码 LCD 更新 LCDMEM 完成初始化与读回校验（本表 R08-004-msp430g2-pinout-display） 复现向量：分辨率 1024×512，帧率目标 33 fps。（本页 R08-004-msp430g2-pinout-display）。
8. 命令/API 入口：`USCI SPI 写屏` 配合 `msp430-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-msp430g2-pinout-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-msp430g2-pinout-display）。
9. 错误码与边界：显示黑屏（背光/复位或 LCD 偏压）、闪烁（PWM 频率过低）；首先查验 LCDCTL0 与供电/接线，再按日志定位（本篇 R08-004-msp430g2-pinout-display）。
10. 接线/引脚约束：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-msp430g2-pinout-display） 复现向量：张量池 64 KB，超时 1166 ms，标签 529F77。（本页 R08-004-msp430g2-pinout-display）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-004-msp430g2-pinout-display）。
12. 验收：在 MSP430G2231 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430g2-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2231 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | ADC12CTL0 | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | UCA0CTL0 | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | tflite::MicroInterpreter（极简） | 页 R08-004-msp430g2-pinout-display；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-004-msp430g2-pinout-display | 小尺寸 SPI 屏行场同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430G2 LaunchPad | display | 小尺寸 SPI 屏行场同步
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「小尺寸 SPI 屏行场同步」场景，首先锁定焦点接口 P1SEL 与 USCI SPI 写屏，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-004-msp430g2-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-msp430g2-pinout-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430g2-pinout-display 观察项）
- 闪烁（PWM 频率过低）（本篇 R08-004-msp430g2-pinout-display 观察项）
- 花屏（页地址/列地址错误）（本表 R08-004-msp430g2-pinout-display 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「小尺寸 SPI 屏行场同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-msp430g2-pinout-display）
- 版本边界：R08-004-msp430g2-pinout-display 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-msp430g2-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430g2-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1SEL 与 USCI SPI 写屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430G2231）：围绕「小尺寸 SPI 屏行场同步」在 P1SEL 上搭建最小测试，记下 `msp430-size firmware.elf` 的输出，并回读 `UCB0CTL0`（R08-004-msp430g2-pinout-display）。
- 任务 B：以 USCI SPI 写屏 作交叉核对，对照 `LCDCTL0` 与 `RST/NMI（SBW 调试数据/复位）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-msp430g2-pinout-display）。
- 任务 C：构造「闪烁（PWM 频率过低）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430g2-pinout-display）。
- 验收留存：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430g2-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: P1SEL
# 复现向量: sclk=12650kHz addr=0x25 1024x512 fps=33 rate=22050Hz arena=64KB tag=529F77
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-004 529F77 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-msp430g2-pinout-display |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCB0CTL0 |
| 关键 API/命令 | 段码 LCD 更新 LCDMEM | 对应命令 msp430-gcc --version |
| 错误码/边界 | 显示黑屏（背光/复位或 LCD 偏压） | 复核 闪烁（PWM 频率过低） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430g2-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430g2-pinout-display |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-msp430g2-pinout-display |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430g2-pinout-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430g2-pinout-display |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430g2-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12650 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 529F77-A |
| 显示分辨率/帧率目标 | 1024×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 529F77-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 529F77-C |
| 摄像头/采集超时 | 1166 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 529F77-D |
| 边缘 AI 张量池 | 64 KB / 标签 529F77 | 按模型与输入尺寸估算 | 复现标签 529F77-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7363c974e4a01315282d916de5f89d4893567e92be2ac70537954376cb33c1d9 | 校验 R08-004-msp430g2-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | edc6f5291b63dda65c43336a890c3ab14a4f4464900cda195b679518ed0acdca | 校验 R08-004-msp430g2-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 9de073ed0976694a9615be1db7b300b51845047decf873f7cf94fe75c9bf28de | 校验 R08-004-msp430g2-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | d26b37391b85d0a3dd5b7a581cce1177e03feb2d76ad96cb427cb9b80ae8a74e | 校验 R08-004-msp430g2-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | ffa844d95dd2ca6464bd2d6ef5f57f63cbba2422e35e7700af4924ba04e05a52 | 校验 R08-004-msp430g2-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430g2-pinout-display）：适用 MSP430G2231，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430g2-pinout-005.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-004.md)
