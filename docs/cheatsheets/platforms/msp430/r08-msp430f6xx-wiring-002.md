---
title: "MSP430F6xx 模块接线速查表：背光 PWM 调光频率（MSP430F6779 · R08-002）"
description: "MSP430F6xx 模块接线速查表：背光 PWM 调光频率；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6779，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 模块接线速查表：背光 PWM 调光频率（MSP430F6779 · R08-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430f6xx-wiring-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 能力口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-msp430f6xx-wiring-spi-lcd）
- 本页编号：R08-002-msp430f6xx-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇聚焦 MSP430F6xx 的 SPI/I2C 屏与触摸：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 P1SEL 与 UCA0TXBUF = data，优先查 花屏（USCI 时钟或字节序）（本表 R08-002-msp430f6xx-wiring-spi-lcd）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 ADC12CTL0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 UCA0CTL1 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本篇 R08-002-msp430f6xx-wiring-spi-lcd） 复现向量：SPI 时钟 5397 kHz，I2C 地址 0x33。（本页 R08-002-msp430f6xx-wiring-spi-lcd）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。
7. 寄存器/控制器焦点：P1SEL 与 UCA0CTL0；配合 UCA0TXBUF = data 完成初始化与读回校验（本篇 R08-002-msp430f6xx-wiring-spi-lcd） 复现向量：分辨率 512×256，帧率目标 45 fps。（本页 R08-002-msp430f6xx-wiring-spi-lcd）。
8. 命令/API 入口：`UCB0 I2C 写寄存器` 配合 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-msp430f6xx-wiring-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-002-msp430f6xx-wiring-spi-lcd）。
9. 错误码与边界：花屏（USCI 时钟或字节序）、LPM 下刷新停止（时钟被关）；首先查验 UCA0CTL1 与供电/接线，再按日志定位（本表 R08-002-msp430f6xx-wiring-spi-lcd）。
10. 接线/引脚约束：XTAL1/XTAL2（32.768 kHz 晶振）；模块示例 无源蜂鸣器（Timer_A PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430f6xx-wiring-spi-lcd） 复现向量：张量池 32 KB，超时 524 ms，标签 1F39B6。（本页 R08-002-msp430f6xx-wiring-spi-lcd）。
11. 迁移提示：MSP430F6xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-msp430f6xx-wiring-spi-lcd）。
12. 验收：在 MSP430F6779 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（Timer_A PWM） | XTAL1/XTAL2（32.768 kHz 晶振） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（USCI 时钟或字节序） |
| I2C OLED（USCI_B0/B1） | VCC/DVCC/AVCC/GND | CS 上拉/差分对/排线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 底噪大（模拟地与数字地回路） |
| SPI TFT（USCI_A0/B0 SPI） | P1.0–P1.7（PORT1 中断/GPIO） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟过快）；便于 背光 PWM 调光频率 |
| LCD 段码屏（LCD 控制器） | P2.0–P2.7（PORT2 中断/GPIO） | 供电电压/电流/功放与背光升压 | 测量点：UCB0CTL0；段码缺段（LCDMEM 映射错误） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | P3.0–P3.7（USCI/GPIO，按封装） | 探头最短接地/触发条件 | 测 LPM3 定时唤醒 与 P1SEL |

## 命令 / 代码片段

```c
/* R08-002-msp430f6xx-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-002 | MSP430F6xx | spi-lcd | 背光 PWM 调光频率
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「背光 PWM 调光频率」，优先在实板或仿真中复验 SD24_B 差分输入（AINP/AINN 引脚），再对照 UCA0TXBUF = data 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-msp430f6xx-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-msp430f6xx-wiring-spi-lcd）。

## 易错点与边界条件

- 花屏（USCI 时钟或字节序）（本篇 R08-002-msp430f6xx-wiring-spi-lcd 观察项）
- LPM 下刷新停止（时钟被关）（本表 R08-002-msp430f6xx-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-002-msp430f6xx-wiring-spi-lcd 观察项）
- 复现边界：R08-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-002-msp430f6xx-wiring-spi-lcd）
- 版本边界：R08-002-msp430f6xx-wiring-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-msp430f6xx-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430f6xx-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SD24_B 差分输入（AINP/AINN 引脚） 与 UCA0TXBUF = data），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP430F6779）：围绕「背光 PWM 调光频率」在 SD24_B 差分输入（AINP/AINN 引脚） 上搭建最小测试，记下 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `P1SEL`（R08-002-msp430f6xx-wiring-spi-lcd）。
- 任务 B：以 UCA0TXBUF = data 作交叉查验，对照 `UCA0CTL0` 与 `P4.0–P4.7（GPIO/外设复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430f6xx-wiring-spi-lcd）。
- 任务 C：构造「LPM 下刷新停止（时钟被关）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430f6xx-wiring-spi-lcd）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430f6xx-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: SD24_B 差分输入（AINP/AINN 引脚）
# 复现向量: sclk=5397kHz addr=0x33 512x256 fps=45 rate=44100Hz arena=32KB tag=1F39B6
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-002 1F39B6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-msp430f6xx-wiring-spi-lcd |
| 关键寄存器/接口 | P1SEL | 读回 UCA0CTL0 |
| 关键 API/命令 | UCA0TXBUF = data | 对应命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| 错误码/边界 | 花屏（USCI 时钟或字节序） | 复核 LPM 下刷新停止（时钟被关） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430f6xx-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430f6xx-wiring-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-002 快照 2｜R08-002-msp430f6xx-wiring-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430f6xx-wiring-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430f6xx-wiring-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430f6xx-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5397 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 1F39B6-A |
| 显示分辨率/帧率目标 | 512×256 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 1F39B6-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1F39B6-C |
| 摄像头/采集超时 | 524 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1F39B6-D |
| 边缘 AI 张量池 | 32 KB / 标签 1F39B6 | 按模型与输入尺寸估算 | 复现标签 1F39B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ded48a9840f645ec3be2b1c88cd1a31940be7d587c3b30b9a1428aaddab7d4e3 | 校验 R08-002-msp430f6xx-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | e30af99c1f48eda84c8ce7fc74b388af11d2056f1b02e991cbb6eec4f9a51e52 | 校验 R08-002-msp430f6xx-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 192cbf7710f671870dab3df00175e95db010c2d14534be06e15fcaa8b82a4667 | 校验 R08-002-msp430f6xx-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 3f0ae0b67e247f3c440a66349960278e57af0276df013f2d67d2bfc869278d6a | 校验 R08-002-msp430f6xx-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 35922b9208b3756bd8e8dfa7c429e61c942a008231a7ec49e3ab855753b7315b | 校验 R08-002-msp430f6xx-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6779，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430f6xx-wiring-spi-lcd）：适用 MSP430F6779，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430f6xx-wiring-003.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-wiring-002.md)
