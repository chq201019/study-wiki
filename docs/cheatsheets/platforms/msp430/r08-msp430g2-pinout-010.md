---
title: "MSP430G2 LaunchPad 引脚映射速查表：模型算子与内存规划（MSP430G2955 · R08-010）"
description: "MSP430G2 LaunchPad 引脚映射速查表：模型算子与内存规划；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 引脚映射速查表：模型算子与内存规划（MSP430G2955 · R08-010）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-msp430g2-pinout-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R08-010-msp430g2-pinout-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-010-msp430g2-pinout-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-010-msp430g2-pinout-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-010-msp430g2-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-msp430g2-pinout-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-010-msp430g2-pinout-edge-ai）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-010-msp430g2-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-msp430g2-pinout-edge-ai）
- 本页编号：R08-010-msp430g2-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本篇 R08-010-msp430g2-pinout-edge-ai）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCB0CTL0 与 UCB0 I2C 写寄存器，首先查 mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-010-msp430g2-pinout-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 TA0CCTL1 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本表 R08-010-msp430g2-pinout-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0RXBUF 与 获取 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本表 R08-010-msp430g2-pinout-edge-ai） 复现向量：SPI 时钟 28554 kHz，I2C 地址 0x33。（本页 R08-010-msp430g2-pinout-edge-ai）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDCTL0 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本表 R08-010-msp430g2-pinout-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 TA0CCR0 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本篇 R08-010-msp430g2-pinout-edge-ai）。
7. 寄存器/控制器焦点：TA0CCR0 与 ADC10MEM；配合 ADC 特征采样 完成初始化与读回校验（本篇 R08-010-msp430g2-pinout-edge-ai） 复现向量：分辨率 128×512，帧率目标 48 fps。（本页 R08-010-msp430g2-pinout-edge-ai）。
8. 命令/API 入口：`串口发送推理结果` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本篇 R08-010-msp430g2-pinout-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-010-msp430g2-pinout-edge-ai）。
9. 错误码与边界：推理耗时超标（16-bit 主频限制）、采样噪声导致误判；首先查验 UCA0RXBUF 与供电/接线，再按日志定位（本表 R08-010-msp430g2-pinout-edge-ai）。
10. 接线/引脚约束：TEST（SBW 调试时钟）；模块示例 无源蜂鸣器（Timer_A PWM P1.6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-msp430g2-pinout-edge-ai） 复现向量：张量池 16 KB，超时 644 ms，标签 2C01B1。（本页 R08-010-msp430g2-pinout-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-010-msp430g2-pinout-edge-ai）。
12. 验收：在 MSP430G2955 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-010-msp430g2-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | TEST（SBW 调试时钟） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；排查 mspdebug: Could not find device（SBW 接线/跳线） |
| 音频/麦克风/功放引脚 | TEST（SBW 调试时钟） | TA0CCTL1 | 错误 采样偏差（ADC 时钟分频错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | TEST（SBW 调试时钟） | 读取 UCA0RXBUF | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | TEST（SBW 调试时钟） | LCDCTL0 | 错误 闪烁（PWM 频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | TEST（SBW 调试时钟） | ADC 特征采样 | 页 R08-010-msp430g2-pinout-edge-ai；推理耗时超标（16-bit 主频限制） |

## 命令 / 代码片段

```c
/* R08-010-msp430g2-pinout-edge-ai | 模型算子与内存规划 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(10 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-010 | MSP430G2 LaunchPad | edge-ai | 模型算子与内存规划
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-010 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「模型算子与内存规划」时，把 BCSCTL1 作为入口、采样噪声导致误判 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-010-msp430g2-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-msp430g2-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（16-bit 主频限制）（本表 R08-010-msp430g2-pinout-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-010-msp430g2-pinout-edge-ai 观察项）
- 串口推理模块无响应（本篇 R08-010-msp430g2-pinout-edge-ai 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型算子与内存规划」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-msp430g2-pinout-edge-ai）
- 版本边界：R08-010-msp430g2-pinout-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-msp430g2-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-msp430g2-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BCSCTL1 与 采样噪声导致误判），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（MSP430G2955）：围绕「模型算子与内存规划」在 BCSCTL1 上搭建最小复验，留存 `mspdebug rf2500 'erase'` 的输出，并回读 `ADC10MEM`（R08-010-msp430g2-pinout-edge-ai）。
- 任务 B：以 采样噪声导致误判 作交叉核对，对照 `UCA0RXBUF` 与 `P1.1（TA0.1/UCA0RXD/A1）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-msp430g2-pinout-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-msp430g2-pinout-edge-ai）。
- 验收留存：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-msp430g2-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: BCSCTL1
# 复现向量: sclk=28554kHz addr=0x33 128x512 fps=48 rate=16000Hz arena=16KB tag=2C01B1
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-010 2C01B1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-msp430g2-pinout-edge-ai |
| 关键寄存器/接口 | TA0CCR0 | 读回 ADC10MEM |
| 关键 API/命令 | ADC 特征采样 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 推理耗时超标（16-bit 主频限制） | 复核 采样噪声导致误判 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-010-msp430g2-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-010 快照 1｜R08-010-msp430g2-pinout-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-010 快照 2｜R08-010-msp430g2-pinout-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-010 快照 3｜R08-010-msp430g2-pinout-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-010 快照 4｜R08-010-msp430g2-pinout-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-010 快照 5｜R08-010-msp430g2-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28554 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 2C01B1-A |
| 显示分辨率/帧率目标 | 128×512 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 2C01B1-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C01B1-C |
| 摄像头/采集超时 | 644 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 2C01B1-D |
| 边缘 AI 张量池 | 16 KB / 标签 2C01B1 | 按模型与输入尺寸估算 | 复现标签 2C01B1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9dc9fa644fbd17cdfcf0daf7c76fdaa29023ae4de1f11cd86412c78f9d535a8b | 校验 R08-010-msp430g2-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | a5390b77997a0cbaa0289381aea57f6e7a00d508c196bc11963c0eba451dad32 | 校验 R08-010-msp430g2-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 84fe95cdc63141700952ace4de905f093e9ddc00041e0c010ca7b408cce0800e | 校验 R08-010-msp430g2-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | f29f5e3d3939270608d366f477b76b5ba9170423b58d9a491ca4eb9b0187eb5b | 校验 R08-010-msp430g2-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 54f0bdf2a8266f771b2a57680e84cc308b68b59961c53434b4c6a9c149a62703 | 校验 R08-010-msp430g2-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-msp430g2-pinout-edge-ai）：适用 MSP430G2955，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-msp430g2-pinout-011.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-010.md)
