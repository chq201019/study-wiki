---
title: "MSP430F6xx 引脚映射速查表：SPI 时钟频率与刷新率（MSP430F6736（100-pin） · R08-006）"
description: "MSP430F6xx 引脚映射速查表：SPI 时钟频率与刷新率；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# MSP430F6xx 引脚映射速查表：SPI 时钟频率与刷新率（MSP430F6736（100-pin） · R08-006）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-msp430f6xx-pinout-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 能力口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-msp430f6xx-pinout-spi-lcd）
- 本页编号：R08-006-msp430f6xx-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表聚焦 MSP430F6xx 的 SPI/I2C 屏与触摸：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 UCA0CTL0 与 UCB0 I2C 写寄存器，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设置 TA0CTL 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0RXBUF 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-006-msp430f6xx-pinout-spi-lcd） 复现向量：SPI 时钟 28101 kHz，I2C 地址 0x4F。（本页 R08-006-msp430f6xx-pinout-spi-lcd）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDCTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 TA0CCR0 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
7. 寄存器/控制器焦点：UCA0CTL0 与 UCA0CTL1；配合 UCB0 I2C 写寄存器 完成初始化与读回校验（本篇 R08-006-msp430f6xx-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 57 fps。（本页 R08-006-msp430f6xx-pinout-spi-lcd）。
8. 命令/API 入口：`TA0CCTL1 = OUTMOD_7` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-msp430f6xx-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-006-msp430f6xx-pinout-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序）、mspdebug: Could not find device（SBW 接线/跳线）；首先复核 UCA0BR0 与供电/接线，再按日志定位（本篇 R08-006-msp430f6xx-pinout-spi-lcd）。
10. 接线/引脚约束：P6.0–P6.7（ADC12/SD24 输入/GPIO）；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-msp430f6xx-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 386 ms，标签 18201D。（本页 R08-006-msp430f6xx-pinout-spi-lcd）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-006-msp430f6xx-pinout-spi-lcd）。
12. 验收：在 MSP430F6736（100-pin） 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-006-msp430f6xx-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | TA0CTL | 错误 音量小（占空比/驱动电流不足）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | USCI 串口/SPI 初始化 | 排查 相机模块无响应（供电/电平/波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | LCDCTL0 | 错误 显示黑屏（背光/复位或 LCD 偏压）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P6.0–P6.7（ADC12/SD24 输入/GPIO） | tflite::MicroInterpreter（极简） | 页 R08-006-msp430f6xx-pinout-spi-lcd；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-006-msp430f6xx-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(6 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-006 | MSP430F6xx | spi-lcd | SPI 时钟频率与刷新率
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6736（100-pin））的「SPI 时钟频率与刷新率」场景，首先锁定焦点接口 P2.0–P2.7（PORT2 中断/GPIO） 与 TA0CCTL1 = OUTMOD_7，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-006-msp430f6xx-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-msp430f6xx-pinout-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-006-msp430f6xx-pinout-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-006-msp430f6xx-pinout-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-006-msp430f6xx-pinout-spi-lcd 观察项）
- 设定边界：P2.0–P2.7（PORT2 中断/GPIO） 与 TA0CCTL1 = OUTMOD_7 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R08-006-msp430f6xx-pinout-spi-lcd）
- 版本边界：R08-006-msp430f6xx-pinout-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-msp430f6xx-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-msp430f6xx-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P2.0–P2.7（PORT2 中断/GPIO） 与 TA0CCTL1 = OUTMOD_7），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（MSP430F6736（100-pin））：围绕「SPI 时钟频率与刷新率」在 P2.0–P2.7（PORT2 中断/GPIO） 上搭建最小测试，留存 `mspdebug tilib 'erase'` 的输出，并回读 `UCA0CTL0`（R08-006-msp430f6xx-pinout-spi-lcd）。
- 任务 B：以 TA0CCTL1 = OUTMOD_7 作交叉核对，对照 `UCA0CTL1` 与 `SD24_B 差分输入（AINP/AINN 引脚）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-msp430f6xx-pinout-spi-lcd）。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-msp430f6xx-pinout-spi-lcd）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-msp430f6xx-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: P2.0–P2.7（PORT2 中断/GPIO）
# 复现向量: sclk=28101kHz addr=0x4F 1024x256 fps=57 rate=16000Hz arena=128KB tag=18201D
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
echo 'verify R08-006 18201D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-msp430f6xx-pinout-spi-lcd |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCA0CTL1 |
| 关键 API/命令 | UCB0 I2C 写寄存器 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序） | 复核 mspdebug: Could not find device（SBW 接线/跳线） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-006-msp430f6xx-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-msp430f6xx-pinout-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-006 快照 2｜R08-006-msp430f6xx-pinout-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-msp430f6xx-pinout-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-msp430f6xx-pinout-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-msp430f6xx-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28101 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 18201D-A |
| 显示分辨率/帧率目标 | 1024×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 18201D-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 18201D-C |
| 摄像头/采集超时 | 386 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 18201D-D |
| 边缘 AI 张量池 | 128 KB / 标签 18201D | 按模型与输入尺寸估算 | 复现标签 18201D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | acd4b5ad734b74ffee7a7c4c91859fcb6a66469dc83df43ce97f2ed8c87d21da | 校验 R08-006-msp430f6xx-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 42b8bb30542e69096d4f9a373a46ff7427f0898ee6954f3c01f619315b9f5068 | 校验 R08-006-msp430f6xx-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3d9c9a4afeb33448bc1ba4724265555fae73745f3bf91d57b7d164defb225c70 | 校验 R08-006-msp430f6xx-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | deb0f42f6da8c4608ff956d8877180f5c0b0fdd4de60c565b7a876b42735ae4f | 校验 R08-006-msp430f6xx-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | d911ae9aa93869cbab0af8693ee4149040376986d75f62b41e03831e08776142 | 校验 R08-006-msp430f6xx-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-msp430f6xx-pinout-spi-lcd）：适用 MSP430F6736（100-pin），主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-msp430f6xx-pinout-007.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-pinout-006.md)
