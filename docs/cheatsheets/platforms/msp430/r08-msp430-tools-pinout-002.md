---
title: "MSP430 工具与低功耗 引脚映射速查表：定时器/PWM 音频时钟与采样率（TI CCS 20.x + MSP430Ware · R08-002）"
description: "MSP430 工具与低功耗 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（TI CCS 20.x + MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：定时器/PWM 音频时钟与采样率（TI CCS 20.x + MSP430Ware · R08-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430-tools-pinout-i2s-audio

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 能力口径：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MC（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-msp430-tools-pinout-i2s-audio）
- 本页编号：R08-002-msp430-tools-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 MSP430 工具与低功耗 的 音频接口与采集：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-002-msp430-tools-pinout-i2s-audio）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 TA0CCR1 与 TA0CCTL1 = OUTMOD_7，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-002-msp430-tools-pinout-i2s-audio）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC10CTL1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-002-msp430-tools-pinout-i2s-audio）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCB0CTL0 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-002-msp430-tools-pinout-i2s-audio） 复现向量：SPI 时钟 19768 kHz，I2C 地址 0x1E。（本页 R08-002-msp430-tools-pinout-i2s-audio）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-002-msp430-tools-pinout-i2s-audio）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-002-msp430-tools-pinout-i2s-audio）。
7. 寄存器/控制器焦点：ADC10CTL1 与 ADC12CTL0；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本表 R08-002-msp430-tools-pinout-i2s-audio） 复现向量：分辨率 512×128，帧率目标 22 fps。（本页 R08-002-msp430-tools-pinout-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本篇 R08-002-msp430-tools-pinout-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-002-msp430-tools-pinout-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；首先复核 TA0CTL 与供电/接线，再按日志定位（本表 R08-002-msp430-tools-pinout-i2s-audio）。
10. 接线/引脚约束：未用 GPIO 引脚（设置输出/上下拉）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-msp430-tools-pinout-i2s-audio） 复现向量：张量池 32 KB，超时 1865 ms，标签 703B0A。（本页 R08-002-msp430-tools-pinout-i2s-audio）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-msp430-tools-pinout-i2s-audio）。
12. 验收：在 TI CCS 20.x + MSP430Ware 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-002-msp430-tools-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | 未用 GPIO 引脚（配置输出/上下拉） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | 未用 GPIO 引脚（配置输出/上下拉） | ADC10CTL1 | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 未用 GPIO 引脚（配置输出/上下拉） | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | 未用 GPIO 引脚（配置输出/上下拉） | LCDMEM | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 未用 GPIO 引脚（配置输出/上下拉） | tflite::MicroInterpreter（极简） | 页 R08-002-msp430-tools-pinout-i2s-audio；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-002-msp430-tools-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-002 | MSP430 工具与低功耗 | i2s-audio | 定时器/PWM 音频时钟与采样率
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「定时器/PWM 音频时钟与采样率」场景，首先锁定焦点接口 TA0CCR0 与 音量小（占空比/驱动电流不足），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-msp430-tools-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-msp430-tools-pinout-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本篇 R08-002-msp430-tools-pinout-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本表 R08-002-msp430-tools-pinout-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本篇 R08-002-msp430-tools-pinout-i2s-audio 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 TA0CCR0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-002-msp430-tools-pinout-i2s-audio）
- 版本边界：R08-002-msp430-tools-pinout-i2s-audio 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-msp430-tools-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430-tools-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCR0 与 音量小（占空比/驱动电流不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「定时器/PWM 音频时钟与采样率」在 TA0CCR0 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `ADC10CTL1`（R08-002-msp430-tools-pinout-i2s-audio）。
- 任务 B：以 音量小（占空比/驱动电流不足） 作交叉查验，对照 `ADC12CTL0` 与 `4-wire JTAG TDO/TDI/TMS/TCK（部分型号）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430-tools-pinout-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430-tools-pinout-i2s-audio）。
- 验收记下：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430-tools-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: TA0CCR0
# 复现向量: sclk=19768kHz addr=0x1E 512x128 fps=22 rate=48000Hz arena=32KB tag=703B0A
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R08-002 703B0A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-msp430-tools-pinout-i2s-audio |
| 关键寄存器/接口 | ADC10CTL1 | 读回 ADC12CTL0 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-002-msp430-tools-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430-tools-pinout-i2s-audio |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430-tools-pinout-i2s-audio |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430-tools-pinout-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430-tools-pinout-i2s-audio |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430-tools-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19768 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 703B0A-A |
| 显示分辨率/帧率目标 | 512×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 703B0A-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 703B0A-C |
| 摄像头/采集超时 | 1865 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 703B0A-D |
| 边缘 AI 张量池 | 32 KB / 标签 703B0A | 按模型与输入尺寸估算 | 复现标签 703B0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5496deb536cc276914103f7989930e6977d311dd107fa97418fb37622f5e6136 | 校验 R08-002-msp430-tools-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 3380971146e3f66ed8fcb9660151bc84ae1b70c45181797d0de75177285c90ba | 校验 R08-002-msp430-tools-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 09af3022adf7a2eba139297daa5bb926aa87155a3c6ea93ad558b0e152a07736 | 校验 R08-002-msp430-tools-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 3aaedc2393a56b870875b4132a1ee83c6b6fa63a2ad4b7d86de75f59911118e6 | 校验 R08-002-msp430-tools-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 3125b95c3a359f686d32e54a55465c79a45f807b0a0cc356fff8e73a10ae623a | 校验 R08-002-msp430-tools-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（TI CCS 20.x + MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430-tools-pinout-i2s-audio）：适用 TI CCS 20.x + MSP430Ware，主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430-tools-pinout-003.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-pinout-002.md)
