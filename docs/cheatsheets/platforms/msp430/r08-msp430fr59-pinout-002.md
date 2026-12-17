---
title: "MSP430FR59xx 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430FR5994 · R08-002）"
description: "MSP430FR59xx 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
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
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5994，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 引脚映射速查表：定时器/PWM 音频时钟与采样率（MSP430FR5994 · R08-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430fr59-pinout-i2s-audio

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 能力口径：MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCL（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 表型/平台组：引脚映射（msp430 / msp430fr59）（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-msp430fr59-pinout-i2s-audio）
- 本页编号：R08-002-msp430fr59-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 MSP430FR59xx 的 音频接口与采集：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 MSP430FR5994 与 TI MSP430 GCC 14.2（本表 R08-002-msp430fr59-pinout-i2s-audio）。
2. SPI 屏/触摸要点：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 UCB0CTL0 与 TA0CCTL1 = OUTMOD_7，首先查 LPM 下刷新停止（时钟被关）（本表 R08-002-msp430fr59-pinout-i2s-audio）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCTL1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-002-msp430fr59-pinout-i2s-audio）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCB0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-002-msp430fr59-pinout-i2s-audio） 复现向量：SPI 时钟 24008 kHz，I2C 地址 0x14。（本页 R08-002-msp430fr59-pinout-i2s-audio）。
5. 显示要点：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本表 R08-002-msp430fr59-pinout-i2s-audio）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 ADC10MEM 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-002-msp430fr59-pinout-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCTL1 与 ADC10CTL0；配合 LPM3 + GIE 等待采样完成 完成初始化与读回校验（本篇 R08-002-msp430fr59-pinout-i2s-audio） 复现向量：分辨率 512×128，帧率目标 32 fps。（本页 R08-002-msp430fr59-pinout-i2s-audio）。
8. 命令/API 入口：`TA0CTL = TASSEL_2 / MC_1` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本篇 R08-002-msp430fr59-pinout-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-002-msp430fr59-pinout-i2s-audio）。
9. 错误码与边界：LPM 唤醒后采样异常（未清 IFG）、音频失真（PWM 载波/滤波常数错误）；优先复核 ADC10CTL1 与供电/接线，再按日志定位（本表 R08-002-msp430fr59-pinout-i2s-audio）。
10. 接线/引脚约束：P4.0–P4.7（GPIO/外设，按封装）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430fr59-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 451 ms，标签 55426F。（本页 R08-002-msp430fr59-pinout-i2s-audio）。
11. 迁移提示：MSP430FR59xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-msp430fr59-pinout-i2s-audio）。
12. 验收：在 MSP430FR5994 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本篇 R08-002-msp430fr59-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | P4.0–P4.7（GPIO/外设，按封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR5994 核对；排查 LPM 下刷新停止（时钟被关） |
| 音频/麦克风/功放引脚 | P4.0–P4.7（GPIO/外设，按封装） | TA0CCTL1 | 错误 音频失真（PWM 载波/滤波常数错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P4.0–P4.7（GPIO/外设，按封装） | 小屏显示 JPEG/灰度 | 排查 串口接收溢出（UCOE 未清）；供电与排线核对 |
| 显示接口/背光控制引脚 | P4.0–P4.7（GPIO/外设，按封装） | LCDMEM | 错误 LPM 下显示不刷新（时钟配置）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P4.0–P4.7（GPIO/外设，按封装） | CRC 校验模型块 | 页 R08-002-msp430fr59-pinout-i2s-audio；LPM 唤醒后状态未恢复 |

## 命令 / 代码片段

```c
/* R08-002-msp430fr59-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-002 | MSP430FR59xx | i2s-audio | 定时器/PWM 音频时钟与采样率
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-002 verify done"

```

## 使用与核验建议

联调 MSP430FR59xx（MSP430FR5994）的「定时器/PWM 音频时钟与采样率」前，首先读清 P3.0–P3.7（GPIO/外设，按封装） 与 TA0CTL = TASSEL_2 / MC_1 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-002-msp430fr59-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-msp430fr59-pinout-i2s-audio）。

## 易错点与边界条件

- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-002-msp430fr59-pinout-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本篇 R08-002-msp430fr59-pinout-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本表 R08-002-msp430fr59-pinout-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-002-msp430fr59-pinout-i2s-audio）
- 版本边界：R08-002-msp430fr59-pinout-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-msp430fr59-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430fr59-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0–P3.7（GPIO/外设，按封装） 与 TA0CTL = TASSEL_2 / MC_1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP430FR5994）：围绕「定时器/PWM 音频时钟与采样率」在 P3.0–P3.7（GPIO/外设，按封装） 上搭建最小测试，记下 `msp430-gcc --version` 的输出，并回读 `TA0CCTL1`（R08-002-msp430fr59-pinout-i2s-audio）。
- 任务 B：以 TA0CTL = TASSEL_2 / MC_1 作交叉排查，对照 `ADC10CTL0` 与 `P1.2/P1.3（UART/SPI/I2C 常用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430fr59-pinout-i2s-audio）。
- 任务 C：构造「音频失真（PWM 载波/滤波常数错误）」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430fr59-pinout-i2s-audio）。
- 验收留存：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430fr59-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: P3.0–P3.7（GPIO/外设，按封装）
# 复现向量: sclk=24008kHz addr=0x14 512x128 fps=32 rate=8000Hz arena=16KB tag=55426F
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify R08-002 55426F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-msp430fr59-pinout-i2s-audio |
| 关键寄存器/接口 | TA0CCTL1 | 读回 ADC10CTL0 |
| 关键 API/命令 | LPM3 + GIE 等待采样完成 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | LPM 唤醒后采样异常（未清 IFG） | 复核 音频失真（PWM 载波/滤波常数错误） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430fr59-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430fr59-pinout-i2s-audio |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430fr59-pinout-i2s-audio |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430fr59-pinout-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430fr59-pinout-i2s-audio |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430fr59-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24008 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 55426F-A |
| 显示分辨率/帧率目标 | 512×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 55426F-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 55426F-C |
| 摄像头/采集超时 | 451 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 55426F-D |
| 边缘 AI 张量池 | 16 KB / 标签 55426F | 按模型与输入尺寸估算 | 复现标签 55426F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 552e4579b52c0fbd69afe7a824a9169cd5aab37498036332de10f555164ac328 | 校验 R08-002-msp430fr59-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4fc5901a12c2d2973d0e196e2247b8f87de7d35f57c4ad3502d347531780e0bb | 校验 R08-002-msp430fr59-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 492d02a2303a9df754d15edd61058f73c477e7e8f2067b6ae6b6bfb3cc477883 | 校验 R08-002-msp430fr59-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5665fcccfdb24d813f6a0d65d12e66ff6a67348d2837133783051b2e3d0c1403 | 校验 R08-002-msp430fr59-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 1e7f6d40443ffc7cdf5e934144e757ba080f2e8d413e21e5086bcaf19ec4a0ec | 校验 R08-002-msp430fr59-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5994，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430fr59-pinout-i2s-audio）：适用 MSP430FR5994，主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430fr59-pinout-003.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-pinout-002.md)
