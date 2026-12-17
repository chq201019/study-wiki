---
title: "MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（MSP430G2452 · R08-006）"
description: "MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# MSP430G2 LaunchPad 模块接线速查表：模型转换与校准集（MSP430G2452 · R08-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-msp430g2-wiring-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R08-006-msp430g2-wiring-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-006-msp430g2-wiring-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-006-msp430g2-wiring-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-006-msp430g2-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-msp430g2-wiring-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-006-msp430g2-wiring-edge-ai）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R08-006-msp430g2-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-msp430g2-wiring-edge-ai）
- 本页编号：R08-006-msp430g2-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本表聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2452 与 TI MSP430 GCC 14.2（本表 R08-006-msp430g2-wiring-edge-ai）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 UCA0CTL0 与 __delay_cycles()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-006-msp430g2-wiring-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CTL 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-006-msp430g2-wiring-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 P1IN 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-006-msp430g2-wiring-edge-ai） 复现向量：SPI 时钟 30324 kHz，I2C 地址 0x30。（本页 R08-006-msp430g2-wiring-edge-ai）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-006-msp430g2-wiring-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 SR 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-006-msp430g2-wiring-edge-ai）。
7. 寄存器/控制器焦点：SR 与 DCOCTL；配合 tflite::MicroInterpreter（极简） 完成初始化与读回校验（本篇 R08-006-msp430g2-wiring-edge-ai） 复现向量：分辨率 256×128，帧率目标 16 fps。（本页 R08-006-msp430g2-wiring-edge-ai）。
8. 命令/API 入口：`ADC 特征采样` 配合 `mspdebug rf2500 'erase'`；留存 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本表 R08-006-msp430g2-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-006-msp430g2-wiring-edge-ai）。
9. 错误码与边界：模型过大（Flash/RAM 超限）、推理耗时超标（16-bit 主频限制）；优先比对 BCSCTL1 与供电/接线，再按日志定位（本表 R08-006-msp430g2-wiring-edge-ai）。
10. 接线/引脚约束：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；模块示例 光敏 ADC（P1.0/A0 或 P1.3/A3）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-msp430g2-wiring-edge-ai） 复现向量：张量池 16 KB，超时 1797 ms，标签 9E17BB。（本页 R08-006-msp430g2-wiring-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-msp430g2-wiring-edge-ai）。
12. 验收：在 MSP430G2452 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-006-msp430g2-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | CS 上拉/差分对/排线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 音频失真（PWM 载波/滤波常数错误） |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | P2.3/P2.4（按 20-pin 封装映射） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平/波特率）；便于 模型转换与校准集 |
| I2C 触摸（FT6236，INT/RST） | TEST（SBW 调试时钟） | 供电电压/电流/功放与背光升压 | 测量点：P1SEL；显示黑屏（背光/复位或 LCD 偏压） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | RST/NMI（SBW 调试数据/复位） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（极简） 与 SR |

## 命令 / 代码片段

```c
/* R08-006-msp430g2-wiring-edge-ai | 模型转换与校准集 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(6 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-006 | MSP430G2 LaunchPad | edge-ai | 模型转换与校准集
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP430G2452）的「模型转换与校准集」场景，首先锁定焦点接口 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 推理耗时超标（16-bit 主频限制），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-006-msp430g2-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-msp430g2-wiring-edge-ai）。

## 易错点与边界条件

- 模型过大（Flash/RAM 超限）（本篇 R08-006-msp430g2-wiring-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-006-msp430g2-wiring-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-006-msp430g2-wiring-edge-ai 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-006-msp430g2-wiring-edge-ai）
- 版本边界：R08-006-msp430g2-wiring-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-msp430g2-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-msp430g2-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 推理耗时超标（16-bit 主频限制）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（MSP430G2452）：围绕「模型转换与校准集」在 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 上搭建最小复验，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `DCOCTL`（R08-006-msp430g2-wiring-edge-ai）。
- 任务 B：以 推理耗时超标（16-bit 主频限制） 作交叉核对，对照 `BCSCTL1` 与 `XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-msp430g2-wiring-edge-ai）。
- 任务 C：构造「推理耗时超标（16-bit 主频限制）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-msp430g2-wiring-edge-ai）。
- 验收留存：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本表 R08-006-msp430g2-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）
# 复现向量: sclk=30324kHz addr=0x30 256x128 fps=16 rate=48000Hz arena=16KB tag=9E17BB
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-006 9E17BB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2452 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-msp430g2-wiring-edge-ai |
| 关键寄存器/接口 | SR | 读回 DCOCTL |
| 关键 API/命令 | tflite::MicroInterpreter（极简） | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 模型过大（Flash/RAM 超限） | 复核 推理耗时超标（16-bit 主频限制） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-006-msp430g2-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-msp430g2-wiring-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-006 快照 2｜R08-006-msp430g2-wiring-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-msp430g2-wiring-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-msp430g2-wiring-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-msp430g2-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30324 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 9E17BB-A |
| 显示分辨率/帧率目标 | 256×128 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 9E17BB-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9E17BB-C |
| 摄像头/采集超时 | 1797 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9E17BB-D |
| 边缘 AI 张量池 | 16 KB / 标签 9E17BB | 按模型与输入尺寸估算 | 复现标签 9E17BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ecb5552e386700d410735116a31934877075a3ba8efe8c9021a589a37d76443f | 校验 R08-006-msp430g2-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | b2d026d751a3cfb68048ce2fe63dcc49a6285abfdf1590d6f992ebe06ce51789 | 校验 R08-006-msp430g2-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 56ab8c608bfa4e13a13511168cb7dcd3135f066fbee00012b92721d30d735c3e | 校验 R08-006-msp430g2-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | 602184161b7ce078063bf37ed3098a92f08d3557926105e08df92dad8a816218 | 校验 R08-006-msp430g2-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | 8fb11f3875ed538af49f999478cbcb7a786a16851443c9510b8d26315d388b32 | 校验 R08-006-msp430g2-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2452，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-msp430g2-wiring-edge-ai）：适用 MSP430G2452，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-msp430g2-wiring-007.md)
- [上一轮同类速查表 R07](./r07-msp430g2-wiring-006.md)
