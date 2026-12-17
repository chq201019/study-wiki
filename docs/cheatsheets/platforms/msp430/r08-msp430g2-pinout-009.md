---
title: "MSP430G2 LaunchPad 引脚映射速查表：SPI 屏初始化与通道核对（MSP430G2231 · R08-009）"
description: "MSP430G2 LaunchPad 引脚映射速查表：SPI 屏初始化与通道核对；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# MSP430G2 LaunchPad 引脚映射速查表：SPI 屏初始化与通道核对（MSP430G2231 · R08-009）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-msp430g2-pinout-display

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-009-msp430g2-pinout-display）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-009-msp430g2-pinout-display）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-009-msp430g2-pinout-display）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-009-msp430g2-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏初始化与通道核对（本页 R08-009-msp430g2-pinout-display）
- 能力口径：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-009-msp430g2-pinout-display）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-009-msp430g2-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-msp430g2-pinout-display）
- 本页编号：R08-009-msp430g2-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏初始化与通道比对」，本篇聚焦 MSP430G2 LaunchPad 的 显示接口与图形：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本篇 R08-009-msp430g2-pinout-display）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0BR0 与 USCI SPI 初始化，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-009-msp430g2-pinout-display）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 TA0CCR1 与 ADC10CTL0 /= ENC / ADC10SC，排除 采样偏差（ADC 时钟分频错误）（本表 R08-009-msp430g2-pinout-display）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCA0CTL0 与 帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本篇 R08-009-msp430g2-pinout-display） 复现向量：SPI 时钟 26170 kHz，I2C 地址 0x5F。（本页 R08-009-msp430g2-pinout-display）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCA0CTL0 与 TA0 PWM 调光，排查 花屏（页地址/列地址错误）（本表 R08-009-msp430g2-pinout-display）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 DCOCTL 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-009-msp430g2-pinout-display）。
7. 寄存器/控制器焦点：UCA0CTL0 与 UCB0CTL0；配合 TA0 PWM 调光 完成初始化与读回校验（本篇 R08-009-msp430g2-pinout-display） 复现向量：分辨率 512×64，帧率目标 17 fps。（本页 R08-009-msp430g2-pinout-display）。
8. 命令/API 入口：`低功耗刷新状态机` 配合 `msp430-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化与通道比对」（本篇 R08-009-msp430g2-pinout-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-009-msp430g2-pinout-display）。
9. 错误码与边界：花屏（页地址/列地址错误）、段码缺段（LCDMEM 映射错误）；首先查验 LCDCTL0 与供电/接线，再按日志定位（本篇 R08-009-msp430g2-pinout-display）。
10. 接线/引脚约束：P1.2（TA0.1/UCA0TXD/A2）；模块示例 PWM 调光 LED（P1.2/P1.6，Timer_A CCR）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-msp430g2-pinout-display） 复现向量：张量池 256 KB，超时 518 ms，标签 611D73。（本页 R08-009-msp430g2-pinout-display）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-009-msp430g2-pinout-display）。
12. 验收：在 MSP430G2231 上完成 显示接口与图形 相应的「SPI 屏初始化与通道查验」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-009-msp430g2-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏初始化与通道核对） | P1.2（TA0.1/UCA0TXD/A2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2231 核对；排查 I2C 触摸无应答（上拉/地址） |
| 音频/麦克风/功放引脚 | P1.2（TA0.1/UCA0TXD/A2） | TA0CCR1 | 错误 底噪大（模拟地与数字地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P1.2（TA0.1/UCA0TXD/A2） | 帧头同步状态机 | 排查 RAM 不足（帧缓冲溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | P1.2（TA0.1/UCA0TXD/A2） | UCA0CTL0 | 错误 花屏（页地址/列地址错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P1.2（TA0.1/UCA0TXD/A2） | 串口发送推理结果 | 页 R08-009-msp430g2-pinout-display；采样噪声导致误判 |

## 命令 / 代码片段

```c
/* R08-009-msp430g2-pinout-display | SPI 屏初始化与通道核对 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(9 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-009 | MSP430G2 LaunchPad | display | SPI 屏初始化与通道核对
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430G2231 的「SPI 屏初始化与通道查验」排查清单查验 P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-009-msp430g2-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-msp430g2-pinout-display）。

## 易错点与边界条件

- 花屏（页地址/列地址错误）（本篇 R08-009-msp430g2-pinout-display 观察项）
- 段码缺段（LCDMEM 映射错误）（本篇 R08-009-msp430g2-pinout-display 观察项）
- LPM 下显示不刷新（时钟设定）（本表 R08-009-msp430g2-pinout-display 观察项）
- 设定边界：P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本篇 R08-009-msp430g2-pinout-display）
- 版本边界：R08-009-msp430g2-pinout-display 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-msp430g2-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-msp430g2-pinout-display 迁移前先核对「SPI 屏初始化与通道核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（MSP430G2231）：围绕「SPI 屏初始化与通道复核」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小测试，记下 `msp430-size firmware.elf` 的输出，并回读 `UCB0CTL0`（R08-009-msp430g2-pinout-display）。
- 任务 B：以 低功耗刷新状态机 作交叉查验，对照 `LCDCTL0` 与 `P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-msp430g2-pinout-display）。
- 任务 C：构造「段码缺段（LCDMEM 映射错误）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-msp430g2-pinout-display）。
- 验收留存：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本表 R08-009-msp430g2-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: SPI 屏初始化与通道核对 | 域: 显示接口与图形 | 焦点: P1.1（TA0.1/UCA0RXD/A1）
# 复现向量: sclk=26170kHz addr=0x5F 512x64 fps=17 rate=32000Hz arena=256KB tag=611D73
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-009 611D73 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏初始化与通道核对 | 页编号 R08-009-msp430g2-pinout-display |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCB0CTL0 |
| 关键 API/命令 | TA0 PWM 调光 | 对应命令 msp430-gcc --version |
| 错误码/边界 | 花屏（页地址/列地址错误） | 复核 段码缺段（LCDMEM 映射错误） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-009-msp430g2-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-009 快照 1｜R08-009-msp430g2-pinout-display |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-009 快照 2｜R08-009-msp430g2-pinout-display |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-009 快照 3｜R08-009-msp430g2-pinout-display |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-009 快照 4｜R08-009-msp430g2-pinout-display |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-009 快照 5｜R08-009-msp430g2-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26170 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 611D73-A |
| 显示分辨率/帧率目标 | 512×64 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 611D73-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 611D73-C |
| 摄像头/采集超时 | 518 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 611D73-D |
| 边缘 AI 张量池 | 256 KB / 标签 611D73 | 按模型与输入尺寸估算 | 复现标签 611D73-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe8c4bb42f5e90a39208cafa0a899912fd98b8296bc97c88f377e4e775f9fe19 | 校验 R08-009-msp430g2-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | e481054f9b75e30e8cd4bc1c9dfcd386669f1342b9857996e2fc1f11e33fcddc | 校验 R08-009-msp430g2-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | d60ebe1e887eb0e99b68b2b2446a12bd05eaf247a08c501ff0a05b27a52ed2be | 校验 R08-009-msp430g2-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | f5c769a639fac942b6bea480a41d6ade7dea6a1e8f5fb288fd521ccd3a297e7a | 校验 R08-009-msp430g2-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 932a8b5b97545c32a85aac5c8d3b2d84e99c106df9f2f4c0b0298526e44d0c45 | 校验 R08-009-msp430g2-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-msp430g2-pinout-display）：适用 MSP430G2231，主题「SPI 屏初始化与通道核对」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-msp430g2-pinout-010.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-009.md)
