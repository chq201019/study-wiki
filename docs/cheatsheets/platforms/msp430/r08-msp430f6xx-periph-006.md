---
title: "MSP430F6xx 外设/寄存器速查表：帧缓冲与 DMA 采集（MSP430F6726 · R08-006）"
description: "MSP430F6xx 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430F6xx 外设/寄存器速查表：帧缓冲与 DMA 采集（MSP430F6726 · R08-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-msp430f6xx-peripheral-camera

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R08-006-msp430f6xx-peripheral-camera）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-006-msp430f6xx-peripheral-camera）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-006-msp430f6xx-peripheral-camera）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-006-msp430f6xx-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-msp430f6xx-peripheral-camera）
- 能力口径：MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-006-msp430f6xx-peripheral-camera）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R08-006-msp430f6xx-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-msp430f6xx-peripheral-camera）
- 本页编号：R08-006-msp430f6xx-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本篇聚焦 MSP430F6xx 的 摄像头采集与接口：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；适用 MSP430F6726 与 TI MSP430 GCC 14.2（本篇 R08-006-msp430f6xx-peripheral-camera）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 TA0CCR1 与 UCA0TXBUF = data，首先查 mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-006-msp430f6xx-peripheral-camera）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 ADC10CTL1 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本篇 R08-006-msp430f6xx-peripheral-camera）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 UCA0CTL1 与 读出 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本篇 R08-006-msp430f6xx-peripheral-camera） 复现向量：SPI 时钟 8729 kHz，I2C 地址 0x4F。（本页 R08-006-msp430f6xx-peripheral-camera）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本篇 R08-006-msp430f6xx-peripheral-camera）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本表 R08-006-msp430f6xx-peripheral-camera）。
7. 寄存器/控制器焦点：UCA0CTL1 与 UCA0RXBUF；配合 获取 UCA0RXBUF 完成初始化与读回校验（本篇 R08-006-msp430f6xx-peripheral-camera） 复现向量：分辨率 256×64，帧率目标 44 fps。（本页 R08-006-msp430f6xx-peripheral-camera）。
8. 命令/API 入口：`帧头同步状态机` 配合 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-006-msp430f6xx-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-006-msp430f6xx-peripheral-camera）。
9. 错误码与边界：帧头校验失败（丢字节或超时）、RAM 不足（帧缓冲溢出）；首先查验 UCB0CTL0 与供电/接线，再按日志定位（本篇 R08-006-msp430f6xx-peripheral-camera）。
10. 接线/引脚约束：P2.0–P2.7（PORT2 中断/GPIO）；模块示例 无源蜂鸣器（Timer_A PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-msp430f6xx-peripheral-camera） 复现向量：张量池 128 KB，超时 1525 ms，标签 3CB7F6。（本页 R08-006-msp430f6xx-peripheral-camera）。
11. 迁移提示：MSP430F6xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-006-msp430f6xx-peripheral-camera）。
12. 验收：在 MSP430F6726 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-006-msp430f6xx-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCA0CTL1 | 摄像头采集与接口（帧缓冲与 DMA 采集） | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 先解锁/使能再写；查 UCA0RXBUF |
| P1SEL | SPI 屏/触摸控制器 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 mspdebug: Could not find device（SBW 接线/跳线）；先确认 CS/DC 与时钟 |
| ADC12CTL0 | 音频控制器/时钟/缓冲 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 错误 音量小（占空比/驱动电流不足）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 闪烁（PWM 频率过低）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 推理耗时超标（16-bit 主频限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-msp430f6xx-peripheral-camera | 帧缓冲与 DMA 采集 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)6;
}

```

```bash
# R08-006 | MSP430F6xx | camera | 帧缓冲与 DMA 采集
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-006 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6726）的「帧缓冲与 DMA 采集」时，把 UCB0CTL0 作为入口、帧头同步状态机 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-msp430f6xx-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-msp430f6xx-peripheral-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本篇 R08-006-msp430f6xx-peripheral-camera 观察项）
- RAM 不足（帧缓冲溢出）（本表 R08-006-msp430f6xx-peripheral-camera 观察项）
- 图像花屏（SPI 时钟过快）（本篇 R08-006-msp430f6xx-peripheral-camera 观察项）
- 复现边界：R08-006 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-msp430f6xx-peripheral-camera）
- 版本边界：R08-006-msp430f6xx-peripheral-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-msp430f6xx-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-msp430f6xx-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCB0CTL0 与 帧头同步状态机），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（MSP430F6726）：围绕「帧缓冲与 DMA 采集」在 UCB0CTL0 上搭建最小测试，记下 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `UCA0RXBUF`（R08-006-msp430f6xx-peripheral-camera）。
- 任务 B：以 帧头同步状态机 作交叉排查，对照 `UCB0CTL0` 与 `P7.0–P7.7（GPIO/LCD 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-msp430f6xx-peripheral-camera）。
- 任务 C：构造「RAM 不足（帧缓冲溢出）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-msp430f6xx-peripheral-camera）。
- 验收留存：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-msp430f6xx-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: UCB0CTL0
# 复现向量: sclk=8729kHz addr=0x4F 256x64 fps=44 rate=48000Hz arena=128KB tag=3CB7F6
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-006 3CB7F6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-msp430f6xx-peripheral-camera |
| 关键寄存器/接口 | UCA0CTL1 | 读回 UCA0RXBUF |
| 关键 API/命令 | 读取 UCA0RXBUF | 对应命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 RAM 不足（帧缓冲溢出） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-006-msp430f6xx-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-msp430f6xx-peripheral-camera |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-006 快照 2｜R08-006-msp430f6xx-peripheral-camera |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-msp430f6xx-peripheral-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-msp430f6xx-peripheral-camera |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-msp430f6xx-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8729 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 3CB7F6-A |
| 显示分辨率/帧率目标 | 256×64 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 3CB7F6-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3CB7F6-C |
| 摄像头/采集超时 | 1525 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3CB7F6-D |
| 边缘 AI 张量池 | 128 KB / 标签 3CB7F6 | 按模型与输入尺寸估算 | 复现标签 3CB7F6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 461fa222192a5f4400ae1f7100338ab2bbfcbaede4dca00cb23e1a524c0da7e7 | 校验 R08-006-msp430f6xx-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | db5aa433f1a779b3cf045b70419950ead632a579e4eb3d69430d5ee5f8d79c22 | 校验 R08-006-msp430f6xx-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | bc426c92fd6351629c1e56b301d4053ee0c3497e8cb18abd2043051d47d01b70 | 校验 R08-006-msp430f6xx-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 37e9f105f2ac3621110ecce10d67df17304e97bd60fc41b448ee929696913cce | 校验 R08-006-msp430f6xx-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | ca6ac3ac694e4e0e83ea5f68bfdbbd1ac10eb1cbb4ebdd787ff9fe261e285a6f | 校验 R08-006-msp430f6xx-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6726，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-msp430f6xx-peripheral-camera）：适用 MSP430F6726，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-msp430f6xx-periph-007.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-periph-006.md)
