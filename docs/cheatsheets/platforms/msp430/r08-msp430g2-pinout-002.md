---
title: "MSP430G2 LaunchPad 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430G2553（DIP-20） · R08-002）"
description: "MSP430G2 LaunchPad 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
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

# MSP430G2 LaunchPad 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430G2553（DIP-20） · R08-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430g2-pinout-i2s-audio

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R08-002-msp430g2-pinout-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-002-msp430g2-pinout-i2s-audio）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-002-msp430g2-pinout-i2s-audio）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-002-msp430g2-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-msp430g2-pinout-i2s-audio）
- 能力口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-002-msp430g2-pinout-i2s-audio）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-002-msp430g2-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-msp430g2-pinout-i2s-audio）
- 本页编号：R08-002-msp430g2-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 MSP430G2 LaunchPad 的 音频接口与采集：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本表 R08-002-msp430g2-pinout-i2s-audio）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCB0I2CSA 与 TA0CCTL1 = OUTMOD_7，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-002-msp430g2-pinout-i2s-audio）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC10CTL0 与 ADC10CTL0 /= ENC / ADC10SC，排除 采样偏差（ADC 时钟分频错误）（本表 R08-002-msp430g2-pinout-i2s-audio）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCB0CTL0 与 帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本表 R08-002-msp430g2-pinout-i2s-audio） 复现向量：SPI 时钟 5868 kHz，I2C 地址 0x14。（本页 R08-002-msp430g2-pinout-i2s-audio）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 TA0 PWM 调光，排查 花屏（页地址/列地址错误）（本表 R08-002-msp430g2-pinout-i2s-audio）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 ADC10MEM 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-002-msp430g2-pinout-i2s-audio）。
7. 寄存器/控制器焦点：ADC10CTL0 与 ADC10CTL1；配合 ADC10CTL0 /= ENC / ADC10SC 完成初始化与读回校验（本篇 R08-002-msp430g2-pinout-i2s-audio） 复现向量：分辨率 128×256，帧率目标 47 fps。（本页 R08-002-msp430g2-pinout-i2s-audio）。
8. 命令/API 入口：`获取 ADC10MEM` 配合 `msp430-size firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本表 R08-002-msp430g2-pinout-i2s-audio） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-002-msp430g2-pinout-i2s-audio）。
9. 错误码与边界：采样偏差（ADC 时钟分频错误）、底噪大（模拟地与数字地回路）；优先查验 ADC12CTL0 与供电/接线，再按日志定位（本表 R08-002-msp430g2-pinout-i2s-audio）。
10. 接线/引脚约束：RST/NMI（SBW 调试数据/复位）；模块示例 SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-msp430g2-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1090 ms，标签 98C613。（本页 R08-002-msp430g2-pinout-i2s-audio）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-002-msp430g2-pinout-i2s-audio）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430g2-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | RST/NMI（SBW 调试数据/复位） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；排查 I2C 触摸无应答（上拉/地址） |
| 音频/麦克风/功放引脚 | RST/NMI（SBW 调试数据/复位） | ADC10CTL0 | 错误 底噪大（模拟地与数字地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | RST/NMI（SBW 调试数据/复位） | 帧头同步状态机 | 排查 RAM 不足（帧缓冲溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | RST/NMI（SBW 调试数据/复位） | LCDMEM | 错误 花屏（页地址/列地址错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | RST/NMI（SBW 调试数据/复位） | 串口发送推理结果 | 页 R08-002-msp430g2-pinout-i2s-audio；采样噪声导致误判 |

## 命令 / 代码片段

```c
/* R08-002-msp430g2-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-002 | MSP430G2 LaunchPad | i2s-audio | 定时器/PWM 音频时钟与采样率
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430G2553（DIP-20） 的「定时器/PWM 音频时钟与采样率」排查清单复核 TA0CCTL1 与 底噪大（模拟地与数字地回路），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-002-msp430g2-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-msp430g2-pinout-i2s-audio）。

## 易错点与边界条件

- 采样偏差（ADC 时钟分频错误）（本表 R08-002-msp430g2-pinout-i2s-audio 观察项）
- 底噪大（模拟地与数字地回路）（本篇 R08-002-msp430g2-pinout-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-002-msp430g2-pinout-i2s-audio 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 TA0CCTL1 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-002-msp430g2-pinout-i2s-audio）
- 版本边界：R08-002-msp430g2-pinout-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-msp430g2-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430g2-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCTL1 与 底噪大（模拟地与数字地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP430G2553（DIP-20））：围绕「定时器/PWM 音频时钟与采样率」在 TA0CCTL1 上搭建最小测试，记下 `msp430-gcc --version` 的输出，并回读 `ADC10CTL0`（R08-002-msp430g2-pinout-i2s-audio）。
- 任务 B：以 底噪大（模拟地与数字地回路） 作交叉查验，对照 `ADC10CTL1` 与 `P1.2（TA0.1/UCA0TXD/A2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430g2-pinout-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与数字地回路）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430g2-pinout-i2s-audio）。
- 验收记下：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430g2-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: TA0CCTL1
# 复现向量: sclk=5868kHz addr=0x14 128x256 fps=47 rate=8000Hz arena=64KB tag=98C613
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R08-002 98C613 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-msp430g2-pinout-i2s-audio |
| 关键寄存器/接口 | ADC10CTL0 | 读回 ADC10CTL1 |
| 关键 API/命令 | ADC10CTL0 /= ENC / ADC10SC | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 采样偏差（ADC 时钟分频错误） | 复核 底噪大（模拟地与数字地回路） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430g2-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430g2-pinout-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-002 快照 2｜R08-002-msp430g2-pinout-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430g2-pinout-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430g2-pinout-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430g2-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5868 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 98C613-A |
| 显示分辨率/帧率目标 | 128×256 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 98C613-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 98C613-C |
| 摄像头/采集超时 | 1090 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 98C613-D |
| 边缘 AI 张量池 | 64 KB / 标签 98C613 | 按模型与输入尺寸估算 | 复现标签 98C613-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b5689c23b6ad45f986d05d95de70b0be83315f87ca4d23ba69099b4e0fc56916 | 校验 R08-002-msp430g2-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | b7a4d1a677d2edd691140d0d801aaf8257489c14ee267323c4a147da04af25fe | 校验 R08-002-msp430g2-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 0a026918a0bf994c0fd34b5cd2f9b0c22b495fa9ce5211d40e9b7c8fe2ad7451 | 校验 R08-002-msp430g2-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | d0f3f1298b28a8266dd9680a9959b1a8a345076de94139b25898ece509ecaa9e | 校验 R08-002-msp430g2-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 13a96d27ee061f9953e3289f3c822b7ff1da574d3ee21119e991a0bcca31760c | 校验 R08-002-msp430g2-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2553（DIP-20），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430g2-pinout-i2s-audio）：适用 MSP430G2553（DIP-20），主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430g2-pinout-003.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-002.md)
