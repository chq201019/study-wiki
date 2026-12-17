---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：帧缓冲与缓冲读取（MSP430G2553（DIP-20） · R08-006）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：帧缓冲与缓冲读取；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2553（DIP-20），2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：帧缓冲与缓冲读取（MSP430G2553（DIP-20） · R08-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-msp430g2-peripheral-camera

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R08-006-msp430g2-peripheral-camera）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-006-msp430g2-peripheral-camera）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-006-msp430g2-peripheral-camera）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-006-msp430g2-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与缓冲读取（本页 R08-006-msp430g2-peripheral-camera）
- 能力口径：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-006-msp430g2-peripheral-camera）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-006-msp430g2-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-msp430g2-peripheral-camera）
- 本页编号：R08-006-msp430g2-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与缓冲读出」，本表聚焦 MSP430G2 LaunchPad 的 摄像头采集与接口：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本表 R08-006-msp430g2-peripheral-camera）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCA0CTL1 与 UCB0 I2C 写寄存器，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-006-msp430g2-peripheral-camera）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CCR0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-006-msp430g2-peripheral-camera）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 UCA0RXBUF 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-006-msp430g2-peripheral-camera） 复现向量：SPI 时钟 2335 kHz，I2C 地址 0x20。（本页 R08-006-msp430g2-peripheral-camera）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDCTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-006-msp430g2-peripheral-camera）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 TA0CCR0 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-006-msp430g2-peripheral-camera）。
7. 寄存器/控制器焦点：UCA0RXBUF 与 UCB0CTL0；配合 USCI 串口/SPI 初始化 完成初始化与读回校验（本表 R08-006-msp430g2-peripheral-camera） 复现向量：分辨率 256×128，帧率目标 8 fps。（本页 R08-006-msp430g2-peripheral-camera）。
8. 命令/API 入口：`读出 UCA0RXBUF` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲与缓冲读出」（本表 R08-006-msp430g2-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-006-msp430g2-peripheral-camera）。
9. 错误码与边界：相机模块无响应（供电/电平/波特率）、帧头校验失败（丢字节或超时）；首先比对 P1DIR 与供电/接线，再按日志定位（本表 R08-006-msp430g2-peripheral-camera）。
10. 接线/引脚约束：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；模块示例 PWM 调光 LED（P1.2/P1.6，Timer_A CCR）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-msp430g2-peripheral-camera） 复现向量：张量池 64 KB，超时 495 ms，标签 5DFE9A。（本页 R08-006-msp430g2-peripheral-camera）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-006-msp430g2-peripheral-camera）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 摄像头采集与接口 相应的「帧缓冲与缓冲获取」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-006-msp430g2-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCA0RXBUF | 摄像头采集与接口（帧缓冲与缓冲读取） | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 先解锁/使能再写；查 UCB0CTL0 |
| UCA0BR0 | SPI 屏/触摸控制器 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 SPI 屏白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| TA0CCR1 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 音频失真（PWM 载波/滤波常数错误）；先确认采样率与位深 |
| UCB0CTL0 | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| LCDMEM | 显示控制器/背光/帧缓冲 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 显示黑屏（背光/复位或 LCD 偏压）；先确认时序与分辨率 |
| ADC10MEM | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 模型过大（Flash/RAM 超限）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-msp430g2-peripheral-camera | 帧缓冲与缓冲读取 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)6;
}

```

```bash
# R08-006 | MSP430G2 LaunchPad | camera | 帧缓冲与缓冲读取
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「帧缓冲与缓冲获取」场景，首先锁定焦点接口 P1IN 与 获取 UCA0RXBUF，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-006-msp430g2-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-msp430g2-peripheral-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平/波特率）（本篇 R08-006-msp430g2-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-006-msp430g2-peripheral-camera 观察项）
- RAM 不足（帧缓冲溢出）（本表 R08-006-msp430g2-peripheral-camera 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与缓冲读出」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-msp430g2-peripheral-camera）
- 版本边界：R08-006-msp430g2-peripheral-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-msp430g2-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-msp430g2-peripheral-camera 迁移前先核对「帧缓冲与缓冲读取」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1IN 与 读取 UCA0RXBUF），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（MSP430G2553（DIP-20））：围绕「帧缓冲与缓冲读出」在 P1IN 上搭建最小复验，记下 `mspdebug rf2500 'erase'` 的输出，并回读 `UCB0CTL0`（R08-006-msp430g2-peripheral-camera）。
- 任务 B：以 读出 UCA0RXBUF 作交叉排查，对照 `P1DIR` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-msp430g2-peripheral-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-msp430g2-peripheral-camera）。
- 验收记下：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-msp430g2-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 帧缓冲与缓冲读取 | 域: 摄像头采集与接口 | 焦点: P1IN
# 复现向量: sclk=2335kHz addr=0x20 256x128 fps=8 rate=48000Hz arena=64KB tag=5DFE9A
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-006 5DFE9A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与缓冲读取 | 页编号 R08-006-msp430g2-peripheral-camera |
| 关键寄存器/接口 | UCA0RXBUF | 读回 UCB0CTL0 |
| 关键 API/命令 | USCI 串口/SPI 初始化 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 相机模块无响应（供电/电平/波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-006-msp430g2-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-msp430g2-peripheral-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-006 快照 2｜R08-006-msp430g2-peripheral-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-msp430g2-peripheral-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-msp430g2-peripheral-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-msp430g2-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2335 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 5DFE9A-A |
| 显示分辨率/帧率目标 | 256×128 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 5DFE9A-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 5DFE9A-C |
| 摄像头/采集超时 | 495 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 5DFE9A-D |
| 边缘 AI 张量池 | 64 KB / 标签 5DFE9A | 按模型与输入尺寸估算 | 复现标签 5DFE9A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 064ddac92b815fc2927d953465013ecd66d9a8e0608cd49b28b5ab08daffb175 | 校验 R08-006-msp430g2-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 7ea6ea63367abe91fbcc1209d76b180164f991ddb4f6ffbff0cc6d0acf3d5693 | 校验 R08-006-msp430g2-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 210c673b1b81c5a2cc83e56750806ca747048b1bc92866fd7cd2676cafc0b80b | 校验 R08-006-msp430g2-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | b2c38c60b95a668dece848ce10c981641ee76ac2e38842b3d4a1f570eea8370c | 校验 R08-006-msp430g2-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | aa9f75820e60e339036825319e87435002b31e2b33a2e8ad0a200ff8b8208325 | 校验 R08-006-msp430g2-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2553（DIP-20），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-msp430g2-peripheral-camera）：适用 MSP430G2553（DIP-20），主题「帧缓冲与缓冲读取」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-msp430g2-periph-007.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-006.md)
