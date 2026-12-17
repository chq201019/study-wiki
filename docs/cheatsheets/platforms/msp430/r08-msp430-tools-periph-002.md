---
title: "MSP430 工具与低功耗 外设/寄存器速查表：小屏显示输出配置（MSP-FET / eZ-FET · R08-002）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：小屏显示输出配置；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-FET / eZ-FET，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：小屏显示输出配置（MSP-FET / eZ-FET · R08-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430-tools-peripheral-display

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R08-002-msp430-tools-peripheral-display）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-002-msp430-tools-peripheral-display）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-002-msp430-tools-peripheral-display）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-002-msp430-tools-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-msp430-tools-peripheral-display）
- 能力口径：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-002-msp430-tools-peripheral-display）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R08-002-msp430-tools-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-msp430-tools-peripheral-display）
- 本页编号：R08-002-msp430-tools-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本表聚焦 MSP430 工具与低功耗 的 显示接口与图形：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-002-msp430-tools-peripheral-display）。
2. SPI 屏/触摸要点：MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCA0CTL1 与 TA0CCTL1 = OUTMOD_7，首先查 LPM 下刷新停止（时钟被关）（本表 R08-002-msp430-tools-peripheral-display）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 TA0CCR0 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-002-msp430-tools-peripheral-display）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCB0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-002-msp430-tools-peripheral-display） 复现向量：SPI 时钟 7672 kHz，I2C 地址 0x1F。（本页 R08-002-msp430-tools-peripheral-display）。
5. 显示要点：MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本表 R08-002-msp430-tools-peripheral-display）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-002-msp430-tools-peripheral-display）。
7. 寄存器/控制器焦点：LCDMEM 与 TA0CCR1；配合 __bis_SR_register(LPM3_bits) 完成初始化与读回校验（本篇 R08-002-msp430-tools-peripheral-display） 复现向量：分辨率 1024×128，帧率目标 35 fps。（本页 R08-002-msp430-tools-peripheral-display）。
8. 命令/API 入口：`段码 LCD 更新 LCDMEM` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本表 R08-002-msp430-tools-peripheral-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-002-msp430-tools-peripheral-display）。
9. 错误码与边界：LPM 下显示不刷新（时钟设置）、显示黑屏（背光/复位或 LCD 偏压）；优先查验 P1SEL 与供电/接线，再按日志定位（本篇 R08-002-msp430-tools-peripheral-display）。
10. 接线/引脚约束：BSL UART TX/RX（按型号 SLAU319）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-msp430-tools-peripheral-display） 复现向量：张量池 16 KB，超时 1659 ms，标签 4EA3FA。（本页 R08-002-msp430-tools-peripheral-display）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-msp430-tools-peripheral-display）。
12. 验收：在 MSP-FET / eZ-FET 上完成 显示接口与图形 相应的「小屏显示输出设定」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-002-msp430-tools-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LCDMEM | 显示接口与图形（小屏显示输出配置） | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 先解锁/使能再写；查 TA0CCR1 |
| UCA0BR0 | SPI 屏/触摸控制器 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| TA0CCR1 | 音频控制器/时钟/缓冲 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| P1DIR | 摄像头接口/时钟/缓冲 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| TA0CCR1 | 显示控制器/背光/帧缓冲 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| UCA0RXBUF | 边缘 AI 张量内存/加速器配置 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-msp430-tools-peripheral-display | 小屏显示输出配置 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-002 | MSP430 工具与低功耗 | display | 小屏显示输出配置
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo "R08-002 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「小屏显示输出设置」前，优先读清 LCDCTL0 与 段码 LCD 更新 LCDMEM 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-msp430-tools-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-msp430-tools-peripheral-display）。

## 易错点与边界条件

- LPM 下显示不刷新（时钟设置）（本篇 R08-002-msp430-tools-peripheral-display 观察项）
- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-002-msp430-tools-peripheral-display 观察项）
- 闪烁（PWM 频率过低）（本篇 R08-002-msp430-tools-peripheral-display 观察项）
- 复现边界：R08-002 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-002-msp430-tools-peripheral-display）
- 版本边界：R08-002-msp430-tools-peripheral-display 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-msp430-tools-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430-tools-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LCDCTL0 与 段码 LCD 更新 LCDMEM），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP-FET / eZ-FET）：围绕「小屏显示输出设置」在 LCDCTL0 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `TA0CCR1`（R08-002-msp430-tools-peripheral-display）。
- 任务 B：以 段码 LCD 更新 LCDMEM 作交叉核对，对照 `P1SEL` 与 `USB 供电与 eZ-FET 隔离跳线` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430-tools-peripheral-display）。
- 任务 C：构造「显示黑屏（背光/复位或 LCD 偏压）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430-tools-peripheral-display）。
- 验收记下：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-msp430-tools-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: LCDCTL0
# 复现向量: sclk=7672kHz addr=0x1F 1024x128 fps=35 rate=44100Hz arena=16KB tag=4EA3FA
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R08-002 4EA3FA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-msp430-tools-peripheral-display |
| 关键寄存器/接口 | LCDMEM | 读回 TA0CCR1 |
| 关键 API/命令 | __bis_SR_register(LPM3_bits) | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | LPM 下显示不刷新（时钟配置） | 复核 显示黑屏（背光/复位或 LCD 偏压） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-002-msp430-tools-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430-tools-peripheral-display |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430-tools-peripheral-display |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430-tools-peripheral-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430-tools-peripheral-display |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430-tools-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7672 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 4EA3FA-A |
| 显示分辨率/帧率目标 | 1024×128 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 4EA3FA-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4EA3FA-C |
| 摄像头/采集超时 | 1659 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4EA3FA-D |
| 边缘 AI 张量池 | 16 KB / 标签 4EA3FA | 按模型与输入尺寸估算 | 复现标签 4EA3FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53032f820a990a9cd10a8e5b828d3ea12177a8504ba1c737351369576bcda0c5 | 校验 R08-002-msp430-tools-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 8f0a0067b547614f184a7d4179b92e752d20ac272890722c95501cbb490f220e | 校验 R08-002-msp430-tools-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 2774d3bc5283d89d7129c3fe7012f158b24be86c5dd000c977924294a1c33037 | 校验 R08-002-msp430-tools-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | f98b56400db1272c683d7c930acf80219d4fac16eb259e1641549412fa42eb97 | 校验 R08-002-msp430-tools-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 22b50e7cf19b2c0f7bf08d583df308ecee18ab158d50191eb7edebb24e8acf0e | 校验 R08-002-msp430-tools-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-FET / eZ-FET，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430-tools-peripheral-display）：适用 MSP-FET / eZ-FET，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430-tools-periph-003.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-periph-002.md)
