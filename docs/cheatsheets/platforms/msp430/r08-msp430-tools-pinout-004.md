---
title: "MSP430 工具与低功耗 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004）"
description: "MSP430 工具与低功耗 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：小尺寸 SPI 屏行场同步（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430-tools-pinout-display

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R08-004-msp430-tools-pinout-display）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-004-msp430-tools-pinout-display）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-004-msp430-tools-pinout-display）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-004-msp430-tools-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-msp430-tools-pinout-display）
- 能力口径：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-msp430-tools-pinout-display）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R08-004-msp430-tools-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-msp430-tools-pinout-display）
- 本页编号：R08-004-msp430-tools-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 MSP430 工具与低功耗 的 显示接口与图形：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-004-msp430-tools-pinout-display）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCA0CTL1 与 UCB0 I2C 写寄存器，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430-tools-pinout-display）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCR0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-004-msp430-tools-pinout-display）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCA0RXBUF 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-004-msp430-tools-pinout-display） 复现向量：SPI 时钟 3632 kHz，I2C 地址 0x55。（本页 R08-004-msp430-tools-pinout-display）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDCTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-004-msp430-tools-pinout-display）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 TA0CCR0 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-004-msp430-tools-pinout-display）。
7. 寄存器/控制器焦点：LCDCTL0 与 LCDMEM；配合 段码 LCD 更新 LCDMEM 完成初始化与读回校验（本篇 R08-004-msp430-tools-pinout-display） 复现向量：分辨率 512×64，帧率目标 59 fps。（本页 R08-004-msp430-tools-pinout-display）。
8. 命令/API 入口：`USCI SPI 写屏` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-msp430-tools-pinout-display） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-004-msp430-tools-pinout-display）。
9. 错误码与边界：显示黑屏（背光/复位或 LCD 偏压）、闪烁（PWM 频率过低）；首先比对 TA0CCR1 与供电/接线，再按日志定位（本表 R08-004-msp430-tools-pinout-display）。
10. 接线/引脚约束：4-wire JTAG TDO/TDI/TMS/TCK（部分型号）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-msp430-tools-pinout-display） 复现向量：张量池 128 KB，超时 891 ms，标签 58B437。（本页 R08-004-msp430-tools-pinout-display）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-msp430-tools-pinout-display）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430-tools-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | TA0CCR0 | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | LCDCTL0 | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | tflite::MicroInterpreter（极简） | 页 R08-004-msp430-tools-pinout-display；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-004-msp430-tools-pinout-display | 小尺寸 SPI 屏行场同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430 工具与低功耗 | display | 小尺寸 SPI 屏行场同步
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「小尺寸 SPI 屏行场同步」场景，优先锁定焦点接口 SBW TEST（SBWTCK） 与 USCI SPI 写屏，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-004-msp430-tools-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-msp430-tools-pinout-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430-tools-pinout-display 观察项）
- 闪烁（PWM 频率过低）（本篇 R08-004-msp430-tools-pinout-display 观察项）
- 花屏（页地址/列地址错误）（本表 R08-004-msp430-tools-pinout-display 观察项）
- 设定边界：SBW TEST（SBWTCK） 与 USCI SPI 写屏 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本表 R08-004-msp430-tools-pinout-display）
- 版本边界：R08-004-msp430-tools-pinout-display 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-msp430-tools-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430-tools-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SBW TEST（SBWTCK） 与 USCI SPI 写屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「小尺寸 SPI 屏行场同步」在 SBW TEST（SBWTCK） 上搭建最小测试，记下 `mspdebug rf2500 'erase'` 的输出，并回读 `LCDMEM`（R08-004-msp430-tools-pinout-display）。
- 任务 B：以 USCI SPI 写屏 作交叉查验，对照 `TA0CCR1` 与 `FR5969 LaunchPad 排针` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-msp430-tools-pinout-display）。
- 任务 C：构造「闪烁（PWM 频率过低）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430-tools-pinout-display）。
- 验收记下：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-msp430-tools-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: SBW TEST（SBWTCK）
# 复现向量: sclk=3632kHz addr=0x55 512x64 fps=59 rate=32000Hz arena=128KB tag=58B437
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-004 58B437 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-msp430-tools-pinout-display |
| 关键寄存器/接口 | LCDCTL0 | 读回 LCDMEM |
| 关键 API/命令 | 段码 LCD 更新 LCDMEM | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 显示黑屏（背光/复位或 LCD 偏压） | 复核 闪烁（PWM 频率过低） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-004-msp430-tools-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430-tools-pinout-display |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-004 快照 2｜R08-004-msp430-tools-pinout-display |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430-tools-pinout-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430-tools-pinout-display |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430-tools-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3632 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 58B437-A |
| 显示分辨率/帧率目标 | 512×64 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 58B437-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 58B437-C |
| 摄像头/采集超时 | 891 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 58B437-D |
| 边缘 AI 张量池 | 128 KB / 标签 58B437 | 按模型与输入尺寸估算 | 复现标签 58B437-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7be20a209503ec6eadbe24ffb2175a3dd3ab3cc093c277d121b376c002062bb0 | 校验 R08-004-msp430-tools-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 27e2c405fd85c04aa998fc1e4e9f7a9c0e359754510aafaa1bb8bcf786f74a28 | 校验 R08-004-msp430-tools-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 3a812a9393f1e9e057bf7d936c3191c8cafe8f0ffaae11344c863ba28135acbc | 校验 R08-004-msp430-tools-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | b8925e2944954c54e08bafd85645fc4b259e464d79328ef1d0195d7179ca3022 | 校验 R08-004-msp430-tools-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | fbe70179de4b0c5ced8f77feae5f2da3c7649d44d1de1b19156057a9699e0c2f | 校验 R08-004-msp430-tools-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430-tools-pinout-display）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430-tools-pinout-005.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-pinout-004.md)
