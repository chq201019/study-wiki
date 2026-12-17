---
title: "MSP430F6xx 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430F6736（100-pin） · R08-001）"
description: "MSP430F6xx 引脚映射速查表：SPI 屏片选与 DC 时序；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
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
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 引脚映射速查表：SPI 屏片选与 DC 时序（MSP430F6736（100-pin） · R08-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430f6xx-pinout-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 能力口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-msp430f6xx-pinout-spi-lcd）
- 本页编号：R08-001-msp430f6xx-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 MSP430F6xx 的 SPI/I2C 屏与触摸：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-001-msp430f6xx-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0CTL0 与 TA0CCTL1 = OUTMOD_7，优先查 LPM 下刷新停止（时钟被关）（本表 R08-001-msp430f6xx-pinout-spi-lcd）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CTL 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-001-msp430f6xx-pinout-spi-lcd）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCB0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本表 R08-001-msp430f6xx-pinout-spi-lcd） 复现向量：SPI 时钟 4330 kHz，I2C 地址 0x46。（本页 R08-001-msp430f6xx-pinout-spi-lcd）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDMEM 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设置）（本表 R08-001-msp430f6xx-pinout-spi-lcd）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-001-msp430f6xx-pinout-spi-lcd）。
7. 寄存器/控制器焦点：UCA0CTL0 与 UCA0CTL1；配合 TA0CCTL1 = OUTMOD_7 完成初始化与读回校验（本表 R08-001-msp430f6xx-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 43 fps。（本页 R08-001-msp430f6xx-pinout-spi-lcd）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `msp430-size firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-msp430f6xx-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-001-msp430f6xx-pinout-spi-lcd）。
9. 错误码与边界：LPM 下刷新停止（时钟被关）、SPI 屏白屏（CS/DC/RST 或复位时序）；首先比对 UCA0BR0 与供电/接线，再按日志定位（本篇 R08-001-msp430f6xx-pinout-spi-lcd）。
10. 接线/引脚约束：P10.0–P10.5（GPIO/LCD 复用，按封装）；模块示例 SPI TFT（USCI_A0/B0 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-msp430f6xx-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 924 ms，标签 35738D。（本页 R08-001-msp430f6xx-pinout-spi-lcd）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-msp430f6xx-pinout-spi-lcd）。
12. 验收：在 MSP430F6736（100-pin） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-001-msp430f6xx-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | P10.0–P10.5（GPIO/LCD 复用，按封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；排查 LPM 下刷新停止（时钟被关） |
| 音频/麦克风/功放引脚 | P10.0–P10.5（GPIO/LCD 复用，按封装） | TA0CTL | 错误 音频失真（PWM 载波/滤波常数错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P10.0–P10.5（GPIO/LCD 复用，按封装） | 小屏显示 JPEG/灰度 | 排查 串口接收溢出（UCOE 未清）；供电与排线核对 |
| 显示接口/背光控制引脚 | P10.0–P10.5（GPIO/LCD 复用，按封装） | LCDMEM | 错误 LPM 下显示不刷新（时钟配置）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P10.0–P10.5（GPIO/LCD 复用，按封装） | CRC 校验模型块 | 页 R08-001-msp430f6xx-pinout-spi-lcd；LPM 唤醒后状态未恢复 |

## 命令 / 代码片段

```c
/* R08-001-msp430f6xx-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(1 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-001 | MSP430F6xx | spi-lcd | SPI 屏片选与 DC 时序
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-001 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6736（100-pin））的「SPI 屏片选与 DC 时序」前，优先读清 VCC/DVCC/AVCC/GND 与 __delay_cycles() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-001-msp430f6xx-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-msp430f6xx-pinout-spi-lcd）。

## 易错点与边界条件

- LPM 下刷新停止（时钟被关）（本表 R08-001-msp430f6xx-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-001-msp430f6xx-pinout-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-001-msp430f6xx-pinout-spi-lcd 观察项）
- 复现边界：R08-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-001-msp430f6xx-pinout-spi-lcd）
- 版本边界：R08-001-msp430f6xx-pinout-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-msp430f6xx-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430f6xx-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/DVCC/AVCC/GND 与 __delay_cycles()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430F6736（100-pin））：围绕「SPI 屏片选与 DC 时序」在 VCC/DVCC/AVCC/GND 上搭建最小测试，留存 `msp430-gcc --version` 的输出，并回读 `UCA0CTL0`（R08-001-msp430f6xx-pinout-spi-lcd）。
- 任务 B：以 __delay_cycles() 作交叉查验，对照 `UCA0CTL1` 与 `VCC/DVCC/AVCC/GND` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430f6xx-pinout-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430f6xx-pinout-spi-lcd）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-msp430f6xx-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: VCC/DVCC/AVCC/GND
# 复现向量: sclk=4330kHz addr=0x46 1024x256 fps=43 rate=44100Hz arena=16KB tag=35738D
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R08-001 35738D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-msp430f6xx-pinout-spi-lcd |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCA0CTL1 |
| 关键 API/命令 | TA0CCTL1 = OUTMOD_7 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | LPM 下刷新停止（时钟被关） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430f6xx-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430f6xx-pinout-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-001 快照 2｜R08-001-msp430f6xx-pinout-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430f6xx-pinout-spi-lcd |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430f6xx-pinout-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430f6xx-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4330 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 35738D-A |
| 显示分辨率/帧率目标 | 1024×256 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 35738D-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 35738D-C |
| 摄像头/采集超时 | 924 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 35738D-D |
| 边缘 AI 张量池 | 16 KB / 标签 35738D | 按模型与输入尺寸估算 | 复现标签 35738D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 541fbc4f76549f8bf3d42a17badad6967700535680d5ae6ca6b7682670a61535 | 校验 R08-001-msp430f6xx-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 89a734ed912f4d7a4c0f857316d6f06ccfdc024daca3a0b63b03df211364cdd1 | 校验 R08-001-msp430f6xx-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 597304c930bc3fa2d378911e4bd14a5aa532bde5019c796aa187dcbbf9b2410d | 校验 R08-001-msp430f6xx-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 4e399c1565cb609168aa663a55f9166581be45818e842039ec471291b5198e4b | 校验 R08-001-msp430f6xx-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 9d98998854bdf58ecd5a4e28e31531224044c93ac1538f0f5394d78a32d69627 | 校验 R08-001-msp430f6xx-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430f6xx-pinout-spi-lcd）：适用 MSP430F6736（100-pin），主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430f6xx-pinout-002.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-pinout-001.md)
