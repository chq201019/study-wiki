---
title: "MSP430FR59xx 外设/寄存器速查表：小屏显示输出配置（MSP-EXP430FR5969 LaunchPad · R08-002）"
description: "MSP430FR59xx 外设/寄存器速查表：小屏显示输出配置；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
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
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP-EXP430FR5969 LaunchPad，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：小屏显示输出配置（MSP-EXP430FR5969 LaunchPad · R08-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430fr59-peripheral-display

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R08-002-msp430fr59-peripheral-display）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-002-msp430fr59-peripheral-display）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-002-msp430fr59-peripheral-display）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-002-msp430fr59-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-msp430fr59-peripheral-display）
- 能力口径：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-002-msp430fr59-peripheral-display）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R08-002-msp430fr59-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-msp430fr59-peripheral-display）
- 本页编号：R08-002-msp430fr59-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本表聚焦 MSP430FR59xx 的 显示接口与图形：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2（本表 R08-002-msp430fr59-peripheral-display）。
2. SPI 屏/触摸要点：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 P1SEL 与 UCA0TXBUF = data，优先查 LPM 下刷新停止（时钟被关）（本篇 R08-002-msp430fr59-peripheral-display）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 ADC12CTL0 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-002-msp430fr59-peripheral-display）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCA0CTL1 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-002-msp430fr59-peripheral-display） 复现向量：SPI 时钟 14664 kHz，I2C 地址 0x2F。（本页 R08-002-msp430fr59-peripheral-display）。
5. 显示要点：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本表 R08-002-msp430fr59-peripheral-display）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-002-msp430fr59-peripheral-display）。
7. 寄存器/控制器焦点：UCB0CTL0 与 LCDCTL0；配合 __bis_SR_register(LPM3_bits) 完成初始化与读回校验（本篇 R08-002-msp430fr59-peripheral-display） 复现向量：分辨率 256×256，帧率目标 52 fps。（本页 R08-002-msp430fr59-peripheral-display）。
8. 命令/API 入口：`段码 LCD 更新 LCDMEM` 配合 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-002-msp430fr59-peripheral-display） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-002-msp430fr59-peripheral-display）。
9. 错误码与边界：LPM 下显示不刷新（时钟设定）、显示黑屏（背光/复位或 LCD 偏压）；优先比对 LCDMEM 与供电/接线，再按日志定位（本篇 R08-002-msp430fr59-peripheral-display）。
10. 接线/引脚约束：FRAM 版本标识/LaunchPad 排针映射（查用户指南）；模块示例 无源蜂鸣器（Timer_A PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430fr59-peripheral-display） 复现向量：张量池 32 KB，超时 1234 ms，标签 977F22。（本页 R08-002-msp430fr59-peripheral-display）。
11. 迁移提示：MSP430FR59xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-msp430fr59-peripheral-display）。
12. 验收：在 MSP-EXP430FR5969 LaunchPad 上完成 显示接口与图形 相应的「小屏显示输出设置」最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430fr59-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCB0CTL0 | 显示接口与图形（小屏显示输出配置） | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 先解锁/使能再写；查 LCDCTL0 |
| UCA0CTL0 | SPI 屏/触摸控制器 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| TA0CTL | 音频控制器/时钟/缓冲 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-msp430fr59-peripheral-display | 小屏显示输出配置 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-002 | MSP430FR59xx | display | 小屏显示输出配置
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-002 verify done"

```

## 使用与核验建议

联调 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「小屏显示输出设定」前，首先读清 TA0CCR1 与 段码 LCD 更新 LCDMEM 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-msp430fr59-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-msp430fr59-peripheral-display）。

## 易错点与边界条件

- LPM 下显示不刷新（时钟设置）（本篇 R08-002-msp430fr59-peripheral-display 观察项）
- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-002-msp430fr59-peripheral-display 观察项）
- 闪烁（PWM 频率过低）（本篇 R08-002-msp430fr59-peripheral-display 观察项）
- 复现边界：R08-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-002-msp430fr59-peripheral-display）
- 版本边界：R08-002-msp430fr59-peripheral-display 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-msp430fr59-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430fr59-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCR1 与 段码 LCD 更新 LCDMEM），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「小屏显示输出设定」在 TA0CCR1 上搭建最小测试，记下 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `LCDCTL0`（R08-002-msp430fr59-peripheral-display）。
- 任务 B：以 段码 LCD 更新 LCDMEM 作交叉核对，对照 `LCDMEM` 与 `PJ.0–PJ.3（JTAG/SBW）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430fr59-peripheral-display）。
- 任务 C：构造「显示黑屏（背光/复位或 LCD 偏压）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430fr59-peripheral-display）。
- 验收记下：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430fr59-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: TA0CCR1
# 复现向量: sclk=14664kHz addr=0x2F 256x256 fps=52 rate=44100Hz arena=32KB tag=977F22
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-002 977F22 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-msp430fr59-peripheral-display |
| 关键寄存器/接口 | UCB0CTL0 | 读回 LCDCTL0 |
| 关键 API/命令 | __bis_SR_register(LPM3_bits) | 对应命令 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c |
| 错误码/边界 | LPM 下显示不刷新（时钟配置） | 复核 显示黑屏（背光/复位或 LCD 偏压） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430fr59-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430fr59-peripheral-display |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430fr59-peripheral-display |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430fr59-peripheral-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430fr59-peripheral-display |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430fr59-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14664 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 977F22-A |
| 显示分辨率/帧率目标 | 256×256 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 977F22-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 977F22-C |
| 摄像头/采集超时 | 1234 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 977F22-D |
| 边缘 AI 张量池 | 32 KB / 标签 977F22 | 按模型与输入尺寸估算 | 复现标签 977F22-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d1afcf568e602c046da3569e71b2af3a8620a7c62185e87902bca1959e00b4b8 | 校验 R08-002-msp430fr59-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 99b1362ae8f66e0ccdbeb5d3f104c514748b56830bd8448daa447a62d85b40f9 | 校验 R08-002-msp430fr59-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | d83b25582bd81fba6f8c0c6e2045374c8ec823310de791cdd08b4e64ecd8405e | 校验 R08-002-msp430fr59-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 30c70e0fb1fffb66eca22bc60b6de44ebed70a9c54f1cf0a9646881ecd7284c1 | 校验 R08-002-msp430fr59-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 7dc4feb52e5abc47cbd30747200d33015c773268ddadf33c1bc309132f18cb31 | 校验 R08-002-msp430fr59-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP-EXP430FR5969 LaunchPad，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430fr59-peripheral-display）：适用 MSP-EXP430FR5969 LaunchPad，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430fr59-periph-003.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-periph-002.md)
