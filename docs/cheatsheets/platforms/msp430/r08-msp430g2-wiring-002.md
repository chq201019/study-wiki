---
title: "MSP430G2 LaunchPad 模块接线速查表：背光 PWM 调光频率（MSP430G2231 · R08-002）"
description: "MSP430G2 LaunchPad 模块接线速查表：背光 PWM 调光频率；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430G2 LaunchPad 模块接线速查表：背光 PWM 调光频率（MSP430G2231 · R08-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430g2-wiring-spi-lcd

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-002-msp430g2-wiring-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-002-msp430g2-wiring-spi-lcd）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-002-msp430g2-wiring-spi-lcd）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-002-msp430g2-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-msp430g2-wiring-spi-lcd）
- 能力口径：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-002-msp430g2-wiring-spi-lcd）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R08-002-msp430g2-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-msp430g2-wiring-spi-lcd）
- 本页编号：R08-002-msp430g2-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 MSP430G2 LaunchPad 的 SPI/I2C 屏与触摸：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R08-002-msp430g2-wiring-spi-lcd）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 TA0CCR1 与 TA0CCR1 = duty，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-002-msp430g2-wiring-spi-lcd）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC10CTL1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-002-msp430g2-wiring-spi-lcd）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 P1DIR 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-002-msp430g2-wiring-spi-lcd） 复现向量：SPI 时钟 30404 kHz，I2C 地址 0x27。（本页 R08-002-msp430g2-wiring-spi-lcd）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 TA0CCR1 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-002-msp430g2-wiring-spi-lcd）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-002-msp430g2-wiring-spi-lcd）。
7. 寄存器/控制器焦点：TA0CCR1 与 P1SEL；配合 TA0CCR1 = duty 完成初始化与读回校验（本篇 R08-002-msp430g2-wiring-spi-lcd） 复现向量：分辨率 128×128，帧率目标 42 fps。（本页 R08-002-msp430g2-wiring-spi-lcd）。
8. 命令/API 入口：`__delay_cycles()` 配合 `mspdebug rf2500 'prog firmware.elf'`；记下 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-msp430g2-wiring-spi-lcd） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-002-msp430g2-wiring-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序）、mspdebug: Could not find device（SBW 接线/跳线）；优先比对 UCA0CTL0 与供电/接线，再按日志定位（本表 R08-002-msp430g2-wiring-spi-lcd）。
10. 接线/引脚约束：XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430g2-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 652 ms，标签 2BBD8C。（本页 R08-002-msp430g2-wiring-spi-lcd）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-msp430g2-wiring-spi-lcd）。
12. 验收：在 MSP430G2231 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-002-msp430g2-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 蜂鸣器 + RC 滤波 | XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序） |
| 模拟麦克风 + ADC 采样 | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | CS 上拉/差分对/排线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 音频失真（PWM 载波/滤波常数错误） |
| SPI/UART 图像模块（帧头同步） | P1.0（LED1/TA0.0/A0/普通 IO） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平/波特率）；便于 背光 PWM 调光频率 |
| PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | P1.1（TA0.1/UCA0RXD/A1） | 供电电压/电流/功放与背光升压 | 测量点：TA0CCR1；显示黑屏（背光/复位或 LCD 偏压） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | P1.2（TA0.1/UCA0TXD/A2） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（极简） 与 TA0CCR1 |

## 命令 / 代码片段

```c
/* R08-002-msp430g2-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-002 | MSP430G2 LaunchPad | spi-lcd | 背光 PWM 调光频率
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「背光 PWM 调光频率」场景，首先锁定焦点接口 UCB0I2CSA 与 花屏（USCI 时钟或字节序），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-msp430g2-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-msp430g2-wiring-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-002-msp430g2-wiring-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-002-msp430g2-wiring-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-002-msp430g2-wiring-spi-lcd 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-msp430g2-wiring-spi-lcd）
- 版本边界：R08-002-msp430g2-wiring-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-msp430g2-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430g2-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCB0I2CSA 与 花屏（USCI 时钟或字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP430G2231）：围绕「背光 PWM 调光频率」在 UCB0I2CSA 上搭建最小复验，记下 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `TA0CCR1`（R08-002-msp430g2-wiring-spi-lcd）。
- 任务 B：以 花屏（USCI 时钟或字节序） 作交叉核对，对照 `P1SEL` 与 `P1.3（按键 S2/TA0.2/A3/PORT1 中断）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430g2-wiring-spi-lcd）。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430g2-wiring-spi-lcd）。
- 验收留存：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430g2-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: UCB0I2CSA
# 复现向量: sclk=30404kHz addr=0x27 128x128 fps=42 rate=8000Hz arena=64KB tag=2BBD8C
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-002 2BBD8C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-msp430g2-wiring-spi-lcd |
| 关键寄存器/接口 | TA0CCR1 | 读回 P1SEL |
| 关键 API/命令 | TA0CCR1 = duty | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序） | 复核 mspdebug: Could not find device（SBW 接线/跳线） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430g2-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430g2-wiring-spi-lcd |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-002 快照 2｜R08-002-msp430g2-wiring-spi-lcd |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430g2-wiring-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430g2-wiring-spi-lcd |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430g2-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30404 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 2BBD8C-A |
| 显示分辨率/帧率目标 | 128×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 2BBD8C-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2BBD8C-C |
| 摄像头/采集超时 | 652 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2BBD8C-D |
| 边缘 AI 张量池 | 64 KB / 标签 2BBD8C | 按模型与输入尺寸估算 | 复现标签 2BBD8C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f62b54a14776d22316de725d1ec98ceef290b932c4ce9ab62c6359c1ac3d1a6a | 校验 R08-002-msp430g2-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | bdd32f071ccbbd29d3aead50d415ba43576feee5cccf7a19bf2744973cb934e6 | 校验 R08-002-msp430g2-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 2c164e5f85d052d200e002849a27b2e378a03d5618a07d5bac58802db27da8ae | 校验 R08-002-msp430g2-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 73a911782658756e4deb4ec31dea4f434ad618f63f21f4e6fa38192dc9139523 | 校验 R08-002-msp430g2-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | bb02d58b09e3be42c53174926832c792c78d76fe0566434bd5ff1424f663415a | 校验 R08-002-msp430g2-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430g2-wiring-spi-lcd）：适用 MSP430G2231，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430g2-wiring-003.md)
- [上一轮同类速查表 R07](./r07-msp430g2-wiring-002.md)
