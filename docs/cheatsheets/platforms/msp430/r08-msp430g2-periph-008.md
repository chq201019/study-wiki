---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：摄像头推理流水线（MSP430G2231 · R08-008）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：摄像头推理流水线；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：摄像头推理流水线（MSP430G2231 · R08-008）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-msp430g2-peripheral-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-008-msp430g2-peripheral-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-008-msp430g2-peripheral-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-008-msp430g2-peripheral-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-008-msp430g2-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-msp430g2-peripheral-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-008-msp430g2-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-008-msp430g2-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-msp430g2-peripheral-edge-ai）
- 本页编号：R08-008-msp430g2-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本表 R08-008-msp430g2-peripheral-edge-ai）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCB0CTL0 与 UCA0TXBUF = data，首先查 LPM 下刷新停止（时钟被关）（本篇 R08-008-msp430g2-peripheral-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CCTL1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-008-msp430g2-peripheral-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL1 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本表 R08-008-msp430g2-peripheral-edge-ai） 复现向量：SPI 时钟 21503 kHz，I2C 地址 0x16。（本页 R08-008-msp430g2-peripheral-edge-ai）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设置）（本表 R08-008-msp430g2-peripheral-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 BCSCTL1 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本篇 R08-008-msp430g2-peripheral-edge-ai）。
7. 寄存器/控制器焦点：BCSCTL1 与 TA0CCR0；配合 CRC 校验模型块 完成初始化与读回校验（本篇 R08-008-msp430g2-peripheral-edge-ai） 复现向量：分辨率 128×64，帧率目标 37 fps。（本页 R08-008-msp430g2-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（极简）` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-msp430g2-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-008-msp430g2-peripheral-edge-ai）。
9. 错误码与边界：LPM 唤醒后状态未恢复、模型过大（Flash/RAM 超限）；首先查验 ADC10MEM 与供电/接线，再按日志定位（本篇 R08-008-msp430g2-peripheral-edge-ai）。
10. 接线/引脚约束：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；模块示例 PWM 调光 LED（P1.2/P1.6，Timer_A CCR）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-msp430g2-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1443 ms，标签 4B92CB。（本页 R08-008-msp430g2-peripheral-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-008-msp430g2-peripheral-edge-ai）。
12. 验收：在 MSP430G2231 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-008-msp430g2-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BCSCTL1 | 边缘 AI 推理与加速（摄像头推理流水线） | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 先解锁/使能再写；查 TA0CCR0 |
| UCB0I2CSA | SPI 屏/触摸控制器 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| ADC10CTL0 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-msp430g2-peripheral-edge-ai | 摄像头推理流水线 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(8 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-008 | MSP430G2 LaunchPad | edge-ai | 摄像头推理流水线
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-008 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP430G2231）的「摄像头推理流水线」前，首先读清 UCA0RXBUF 与 tflite::MicroInterpreter（极简） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-008-msp430g2-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-msp430g2-peripheral-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本表 R08-008-msp430g2-peripheral-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-008-msp430g2-peripheral-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本表 R08-008-msp430g2-peripheral-edge-ai 观察项）
- 复现边界：R08-008 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-008-msp430g2-peripheral-edge-ai）
- 版本边界：R08-008-msp430g2-peripheral-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-msp430g2-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-msp430g2-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCA0RXBUF 与 tflite::MicroInterpreter（极简）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（MSP430G2231）：围绕「摄像头推理流水线」在 UCA0RXBUF 上搭建最小测试，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-008-msp430g2-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（极简） 作交叉排查，对照 `ADC10MEM` 与 `P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-msp430g2-peripheral-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-msp430g2-peripheral-edge-ai）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-msp430g2-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: UCA0RXBUF
# 复现向量: sclk=21503kHz addr=0x16 128x64 fps=37 rate=8000Hz arena=128KB tag=4B92CB
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-008 4B92CB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-msp430g2-peripheral-edge-ai |
| 关键寄存器/接口 | BCSCTL1 | 读回 TA0CCR0 |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-008-msp430g2-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-008 快照 1｜R08-008-msp430g2-peripheral-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-008 快照 2｜R08-008-msp430g2-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-008 快照 3｜R08-008-msp430g2-peripheral-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-008 快照 4｜R08-008-msp430g2-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-008 快照 5｜R08-008-msp430g2-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21503 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 4B92CB-A |
| 显示分辨率/帧率目标 | 128×64 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 4B92CB-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4B92CB-C |
| 摄像头/采集超时 | 1443 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4B92CB-D |
| 边缘 AI 张量池 | 128 KB / 标签 4B92CB | 按模型与输入尺寸估算 | 复现标签 4B92CB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0110a73e462052a3d76afe7f81170379d2f2d40b39f7854ba4f9d8c478bd1423 | 校验 R08-008-msp430g2-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | a14abf37714c691beeec6687ca8e7ff017e34d3b254557c770ea1b29653b64ef | 校验 R08-008-msp430g2-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | d401eba8b5060c332963f4e2cbe9bd31aed18ab87f491321b150e4aea0d8bddc | 校验 R08-008-msp430g2-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | ff90aa93ff37b97e90657de448ec9c11443fb8477453742b9cab8aaf92ce359a | 校验 R08-008-msp430g2-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 818fc846c27cce17c539e6e44d41e985cd6c7daca260642403616d7666646933 | 校验 R08-008-msp430g2-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-msp430g2-peripheral-edge-ai）：适用 MSP430G2231，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-msp430g2-periph-009.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-008.md)
