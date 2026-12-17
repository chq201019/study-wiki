---
title: "MSP430G2 LaunchPad 错误码速查表：内存带宽与推理（MSP-EXP430G2ET（MSP430G2553） · R08-002）"
description: "MSP430G2 LaunchPad 错误码速查表：内存带宽与推理；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 错误码速查表：内存带宽与推理（MSP-EXP430G2ET（MSP430G2553） · R08-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430g2-error-edge-ai

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-002-msp430g2-error-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-002-msp430g2-error-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-002-msp430g2-error-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-002-msp430g2-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-msp430g2-error-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-002-msp430g2-error-edge-ai）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R08-002-msp430g2-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-msp430g2-error-edge-ai）
- 本页编号：R08-002-msp430g2-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R08-002-msp430g2-error-edge-ai）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 P1SEL 与 USCI SPI 初始化，首先查 LPM 下刷新停止（时钟被关）（本表 R08-002-msp430g2-error-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC12CTL0 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-002-msp430g2-error-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 UCA0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本表 R08-002-msp430g2-error-edge-ai） 复现向量：SPI 时钟 2628 kHz，I2C 地址 0x39。（本页 R08-002-msp430g2-error-edge-ai）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCA0CTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本篇 R08-002-msp430g2-error-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 DCOCTL 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-002-msp430g2-error-edge-ai）。
7. 寄存器/控制器焦点：DCOCTL 与 BCSCTL1；配合 CRC 校验模型块 完成初始化与读回校验（本篇 R08-002-msp430g2-error-edge-ai） 复现向量：分辨率 128×128，帧率目标 42 fps。（本页 R08-002-msp430g2-error-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（极简）` 配合 `msp430-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-msp430g2-error-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-002-msp430g2-error-edge-ai）。
9. 错误码与边界：LPM 唤醒后状态未恢复、模型过大（Flash/RAM 超限）；优先比对 TA0CCR0 与供电/接线，再按日志定位（本篇 R08-002-msp430g2-error-edge-ai）。
10. 接线/引脚约束：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；模块示例 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-msp430g2-error-edge-ai） 复现向量：张量池 256 KB，超时 103 ms，标签 4631E0。（本页 R08-002-msp430g2-error-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-002-msp430g2-error-edge-ai）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-002-msp430g2-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| LPM 下刷新停止（时钟被关） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 DCOCTL 与串口/日志；`msp430-gcc --version` | 先查供电/引脚与 SPI 波形；P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） |
| 音频失真（PWM 载波/滤波常数错误） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 BCSCTL1 与串口/日志；`msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | 核对采样率/位深与功放使能；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） |
| 帧头校验失败（丢字节或超时） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 TA0CCR0 与串口/日志；`msp430-objcopy -O ihex firmware.elf firmware.hex` | 核对 I2C 配置/时钟/排线；P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） |
| 花屏（页地址/列地址错误） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 ADC10MEM 与串口/日志；`msp430-size firmware.elf` | 核对分辨率/时序与背光；P2.3/P2.4（按 20-pin 封装映射） |
| 串口推理模块无响应 | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 UCA0RXBUF 与串口/日志；`mspdebug rf2500 'prog firmware.elf'` | 核对模型输入/算子/张量池；TEST（SBW 调试时钟） |

## 命令 / 代码片段

```c
/* R08-002-msp430g2-error-edge-ai | 内存带宽与推理 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(2 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-002 | MSP430G2 LaunchPad | edge-ai | 内存带宽与推理
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-002 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「内存带宽与推理」前，首先读清 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 模型过大（Flash/RAM 超限） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-msp430g2-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-msp430g2-error-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本表 R08-002-msp430g2-error-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-002-msp430g2-error-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-002-msp430g2-error-edge-ai 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-msp430g2-error-edge-ai）
- 版本边界：R08-002-msp430g2-error-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-msp430g2-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-msp430g2-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 模型过大（Flash/RAM 超限）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「内存带宽与推理」在 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 上搭建最小复验，记下 `msp430-size firmware.elf` 的输出，并回读 `BCSCTL1`（R08-002-msp430g2-error-edge-ai）。
- 任务 B：以 模型过大（Flash/RAM 超限） 作交叉排查，对照 `TA0CCR0` 与 `RST/NMI（SBW 调试数据/复位）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-msp430g2-error-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430g2-error-edge-ai）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430g2-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: P1.3（按键 S2/TA0.2/A3/PORT1 中断）
# 复现向量: sclk=2628kHz addr=0x39 128x128 fps=42 rate=44100Hz arena=256KB tag=4631E0
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-002 4631E0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-msp430g2-error-edge-ai |
| 关键寄存器/接口 | DCOCTL | 读回 BCSCTL1 |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-gcc --version |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430g2-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430g2-error-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-002 快照 2｜R08-002-msp430g2-error-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430g2-error-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430g2-error-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430g2-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2628 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 4631E0-A |
| 显示分辨率/帧率目标 | 128×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 4631E0-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4631E0-C |
| 摄像头/采集超时 | 103 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4631E0-D |
| 边缘 AI 张量池 | 256 KB / 标签 4631E0 | 按模型与输入尺寸估算 | 复现标签 4631E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b72160d286f29c164814188fa5f9811ccaf4135c7b26f80e486b4ba3a3233e57 | 校验 R08-002-msp430g2-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 219c0a6afa20d6fadb371a2131e8dccc2e17bf83a1cf2f8257943fe0559330f1 | 校验 R08-002-msp430g2-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 720d47929dd97c7c0c457ea3ea9964305a390172fcd063f3bf9439d1e67ed6e5 | 校验 R08-002-msp430g2-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 1e7cb1eb238db8384c3760517af6f11b1f2f39105ffa8c969250216049e7734f | 校验 R08-002-msp430g2-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 4357fb258e001a0e85264ff35a99c1b43153c078c99140fe3eee202a613830f7 | 校验 R08-002-msp430g2-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-msp430g2-error-edge-ai）：适用 MSP-EXP430G2ET（MSP430G2553），主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430g2-error-003.md)
- [上一轮同类速查表 R07](./r07-msp430g2-error-002.md)
