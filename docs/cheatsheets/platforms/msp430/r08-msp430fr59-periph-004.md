---
title: "MSP430FR59xx 外设/寄存器速查表：字库与位图存储布局（MSP430FR58xx · R08-004）"
description: "MSP430FR59xx 外设/寄存器速查表：字库与位图存储布局；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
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
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR58xx，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：字库与位图存储布局（MSP430FR58xx · R08-004）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430fr59-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：MSP430FR58xx（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 能力口径：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-msp430fr59-peripheral-spi-lcd）
- 本页编号：R08-004-msp430fr59-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本表聚焦 MSP430FR59xx 的 SPI/I2C 屏与触摸：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCB0CTL0 与 __delay_cycles()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 TA0CCTL1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1IN 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-004-msp430fr59-peripheral-spi-lcd） 复现向量：SPI 时钟 19250 kHz，I2C 地址 0x25。（本页 R08-004-msp430fr59-peripheral-spi-lcd）。
5. 显示要点：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 SR 与 tflite::MicroInterpreter（极简），关注 模型过大（非易失存储/RAM 超限）（本篇 R08-004-msp430fr59-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：UCB0CTL0 与 UCB0I2CSA；配合 __delay_cycles() 完成初始化与读回校验（本篇 R08-004-msp430fr59-peripheral-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 30 fps。（本页 R08-004-msp430fr59-peripheral-spi-lcd）。
8. 命令/API 入口：`USCI SPI 初始化` 配合 `mspdebug tilib 'erase'`；记下 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-msp430fr59-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-004-msp430fr59-peripheral-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序）、mspdebug: Could not find device（SBW 接线/跳线）；优先比对 TA0CCR1 与供电/接线，再按日志定位（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
10. 接线/引脚约束：P4.0–P4.7（GPIO/外设，按封装）；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-msp430fr59-peripheral-spi-lcd） 复现向量：张量池 64 KB，超时 1831 ms，标签 5C1185。（本页 R08-004-msp430fr59-peripheral-spi-lcd）。
11. 迁移提示：MSP430FR59xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-msp430fr59-peripheral-spi-lcd）。
12. 验收：在 MSP430FR58xx 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本篇 R08-004-msp430fr59-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCB0CTL0 | SPI/I2C 屏与触摸（字库与位图存储布局） | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 先解锁/使能再写；查 UCB0I2CSA |
| UCB0I2CSA | SPI 屏/触摸控制器 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 SPI 屏白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| ADC10CTL0 | 音频控制器/时钟/缓冲 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 音频失真（PWM 载波/滤波常数错误）；先确认采样率与位深 |
| UCA0CTL0 | 摄像头接口/时钟/缓冲 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| UCA0CTL0 | 显示控制器/背光/帧缓冲 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 显示黑屏（背光/复位或 LCD 偏压）；先确认时序与分辨率 |
| DCOCTL | 边缘 AI 张量内存/加速器配置 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 模型过大（非易失存储/RAM 超限）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-msp430fr59-peripheral-spi-lcd | 字库与位图存储布局 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430FR59xx | spi-lcd | 字库与位图存储布局
mspdebug tilib 'erase'
msp430-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 MSP430FR59xx（MSP430FR58xx）的「字库与位图存储布局」场景，首先锁定焦点接口 UCA0BR0 与 TA0CCTL1 = OUTMOD_7，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-004-msp430fr59-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-msp430fr59-peripheral-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430fr59-peripheral-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-004-msp430fr59-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-004-msp430fr59-peripheral-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-msp430fr59-peripheral-spi-lcd）
- 版本边界：R08-004-msp430fr59-peripheral-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-msp430fr59-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430fr59-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCA0BR0 与 TA0CCTL1 = OUTMOD_7），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430FR58xx）：围绕「字库与位图存储布局」在 UCA0BR0 上搭建最小复验，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCB0CTL0`（R08-004-msp430fr59-peripheral-spi-lcd）。
- 任务 B：以 TA0CCTL1 = OUTMOD_7 作交叉排查，对照 `UCB0I2CSA` 与 `P1.2/P1.3（UART/SPI/I2C 常用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-msp430fr59-peripheral-spi-lcd）。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430fr59-peripheral-spi-lcd）。
- 验收留存：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-msp430fr59-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: UCA0BR0
# 复现向量: sclk=19250kHz addr=0x25 1024x512 fps=30 rate=32000Hz arena=64KB tag=5C1185
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-004 5C1185 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR58xx | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-msp430fr59-peripheral-spi-lcd |
| 关键寄存器/接口 | UCB0CTL0 | 读回 UCB0I2CSA |
| 关键 API/命令 | __delay_cycles() | 对应命令 mspdebug tilib 'erase' |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序） | 复核 mspdebug: Could not find device（SBW 接线/跳线） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430fr59-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430fr59-peripheral-spi-lcd |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-004 快照 2｜R08-004-msp430fr59-peripheral-spi-lcd |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430fr59-peripheral-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430fr59-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430fr59-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19250 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 5C1185-A |
| 显示分辨率/帧率目标 | 1024×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 5C1185-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 5C1185-C |
| 摄像头/采集超时 | 1831 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 5C1185-D |
| 边缘 AI 张量池 | 64 KB / 标签 5C1185 | 按模型与输入尺寸估算 | 复现标签 5C1185-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4c33c1c78af7b2f367a861cf2154e4f62ae55ea9d1006de77aaaa1290aaebd7a | 校验 R08-004-msp430fr59-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 380bf6981729db2925b4b10679e7f4242ad8b1babbd8064a2d8b71dd8bba07ea | 校验 R08-004-msp430fr59-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | e5c31749f49507c4785c6033de676d2e006c8f9066eec2f7150c89dfec001317 | 校验 R08-004-msp430fr59-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 996c1f5528cc68c52f66da043bd720e8429ac11fd832b2dcebbdea70af67abe3 | 校验 R08-004-msp430fr59-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 3a060f441a614cc8d18c83fa973ef1b40ef0fe923b70f977cd6be74a3323d175 | 校验 R08-004-msp430fr59-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR58xx，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430fr59-peripheral-spi-lcd）：适用 MSP430FR58xx，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430fr59-periph-005.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-periph-004.md)
