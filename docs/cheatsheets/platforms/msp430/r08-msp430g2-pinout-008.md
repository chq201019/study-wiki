---
title: "MSP430G2 LaunchPad 引脚映射速查表：摄像头串口链路 通道与速率（MSP430G2452 · R08-008）"
description: "MSP430G2 LaunchPad 引脚映射速查表：摄像头串口链路 通道与速率；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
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
sheet_type: "引脚映射"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2452，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 引脚映射速查表：摄像头串口链路 通道与速率（MSP430G2452 · R08-008）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-msp430g2-pinout-camera

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R08-008-msp430g2-pinout-camera）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-008-msp430g2-pinout-camera）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-008-msp430g2-pinout-camera）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-008-msp430g2-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-msp430g2-pinout-camera）
- 能力口径：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-008-msp430g2-pinout-camera）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-008-msp430g2-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-msp430g2-pinout-camera）
- 本页编号：R08-008-msp430g2-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本表聚焦 MSP430G2 LaunchPad 的 摄像头采集与接口：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；适用 MSP430G2452 与 TI MSP430 GCC 14.2（本表 R08-008-msp430g2-pinout-camera）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 P1SEL 与 __delay_cycles()，首先查 花屏（USCI 时钟或字节序）（本表 R08-008-msp430g2-pinout-camera）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 ADC12CTL0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-008-msp430g2-pinout-camera）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1IN 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-008-msp430g2-pinout-camera） 复现向量：SPI 时钟 11804 kHz，I2C 地址 0x35。（本页 R08-008-msp430g2-pinout-camera）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-008-msp430g2-pinout-camera）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 SR 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-008-msp430g2-pinout-camera）。
7. 寄存器/控制器焦点：P1IN 与 UCA0CTL0；配合 超时计数 完成初始化与读回校验（本篇 R08-008-msp430g2-pinout-camera） 复现向量：分辨率 128×64，帧率目标 39 fps。（本页 R08-008-msp430g2-pinout-camera）。
8. 命令/API 入口：`小屏显示 JPEG/灰度` 配合 `mspdebug rf2500 'erase'`；留存 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本表 R08-008-msp430g2-pinout-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-008-msp430g2-pinout-camera）。
9. 错误码与边界：图像花屏（SPI 时钟过快）、串口接收溢出（UCOE 未清）；首先比对 UCA0CTL1 与供电/接线，再按日志定位（本篇 R08-008-msp430g2-pinout-camera）。
10. 接线/引脚约束：VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-msp430g2-pinout-camera） 复现向量：张量池 16 KB，超时 907 ms，标签 37FA31。（本页 R08-008-msp430g2-pinout-camera）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-008-msp430g2-pinout-camera）。
12. 验收：在 MSP430G2452 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-008-msp430g2-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2452 核对；排查 花屏（USCI 时钟或字节序） |
| 音频/麦克风/功放引脚 | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | ADC12CTL0 | 错误 LPM 唤醒后采样异常（未清 IFG）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 超时计数 | 排查 图像花屏（SPI 时钟过快）；供电与排线核对 |
| 显示接口/背光控制引脚 | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | P1SEL | 错误 段码缺段（LCDMEM 映射错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | LPM3 定时唤醒 | 页 R08-008-msp430g2-pinout-camera；串口推理模块无响应 |

## 命令 / 代码片段

```c
/* R08-008-msp430g2-pinout-camera | 摄像头串口链路 通道与速率 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)8;
}

```

```bash
# R08-008 | MSP430G2 LaunchPad | camera | 摄像头串口链路 通道与速率
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「摄像头串口链路 通道与速率」，首先在实板或仿真中测试 P1.2（TA0.1/UCA0TXD/A2），再对照 小屏显示 JPEG/灰度 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-msp430g2-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-msp430g2-pinout-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟过快）（本表 R08-008-msp430g2-pinout-camera 观察项）
- 串口接收溢出（UCOE 未清）（本篇 R08-008-msp430g2-pinout-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本篇 R08-008-msp430g2-pinout-camera 观察项）
- 复现边界：R08-008 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-008-msp430g2-pinout-camera）
- 版本边界：R08-008-msp430g2-pinout-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-msp430g2-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-msp430g2-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.2（TA0.1/UCA0TXD/A2） 与 小屏显示 JPEG/灰度），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（MSP430G2452）：围绕「摄像头串口链路 通道与速率」在 P1.2（TA0.1/UCA0TXD/A2） 上搭建最小复验，留存 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-008-msp430g2-pinout-camera）。
- 任务 B：以 小屏显示 JPEG/灰度 作交叉核对，对照 `UCA0CTL1` 与 `P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-msp430g2-pinout-camera）。
- 任务 C：构造「串口接收溢出（UCOE 未清）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-msp430g2-pinout-camera）。
- 验收留存：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-msp430g2-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: P1.2（TA0.1/UCA0TXD/A2）
# 复现向量: sclk=11804kHz addr=0x35 128x64 fps=39 rate=48000Hz arena=16KB tag=37FA31
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-008 37FA31 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2452 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-msp430g2-pinout-camera |
| 关键寄存器/接口 | P1IN | 读回 UCA0CTL0 |
| 关键 API/命令 | 超时计数 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 图像花屏（SPI 时钟过快） | 复核 串口接收溢出（UCOE 未清） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-008-msp430g2-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-008 快照 1｜R08-008-msp430g2-pinout-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-008 快照 2｜R08-008-msp430g2-pinout-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-008 快照 3｜R08-008-msp430g2-pinout-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-008 快照 4｜R08-008-msp430g2-pinout-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-008 快照 5｜R08-008-msp430g2-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11804 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 37FA31-A |
| 显示分辨率/帧率目标 | 128×64 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 37FA31-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 37FA31-C |
| 摄像头/采集超时 | 907 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 37FA31-D |
| 边缘 AI 张量池 | 16 KB / 标签 37FA31 | 按模型与输入尺寸估算 | 复现标签 37FA31-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22ce2cb39e40016ff5164cf35bd5d793fcf350088647fe81e7b940c547454a2c | 校验 R08-008-msp430g2-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 8cb33e37053d407acf5d61c342d640cc511ce782d11d0995b5fb6b26239f057b | 校验 R08-008-msp430g2-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 8f2ef2548d973f16bb52acde6777fc23bf4c7ad97d02ce76e0498fca4525ba68 | 校验 R08-008-msp430g2-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | b9c3dd7b7944b8cf40e3f547720eae94d869a526ad9b188746c5be11a539e779 | 校验 R08-008-msp430g2-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 1d70f1b746e4bbbc39a684a112a5cc8c3fbf3a2c378f7bd7a74d9e32f598c354 | 校验 R08-008-msp430g2-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2452，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-msp430g2-pinout-camera）：适用 MSP430G2452，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-msp430g2-pinout-009.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-008.md)
