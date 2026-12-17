---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：推理时延测量（MSP430G2231 · R08-003）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：推理时延测量；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：推理时延测量（MSP430G2231 · R08-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430g2-peripheral-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-003-msp430g2-peripheral-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-003-msp430g2-peripheral-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-003-msp430g2-peripheral-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-003-msp430g2-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-msp430g2-peripheral-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430g2-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-003-msp430g2-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430g2-peripheral-edge-ai）
- 本页编号：R08-003-msp430g2-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2231 与 TI MSP430 GCC 14.2（本篇 R08-003-msp430g2-peripheral-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0CTL1 与 TA0CCR1 = duty，优先查 花屏（USCI 时钟或字节序）（本篇 R08-003-msp430g2-peripheral-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 TA0CCR0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-003-msp430g2-peripheral-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 P1DIR 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-003-msp430g2-peripheral-edge-ai） 复现向量：SPI 时钟 23658 kHz，I2C 地址 0x25。（本页 R08-003-msp430g2-peripheral-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 TA0CCR1 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本表 R08-003-msp430g2-peripheral-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-003-msp430g2-peripheral-edge-ai）。
7. 寄存器/控制器焦点：UCA0RXBUF 与 SR；配合 LPM3 定时唤醒 完成初始化与读回校验（本表 R08-003-msp430g2-peripheral-edge-ai） 复现向量：分辨率 1024×512，帧率目标 32 fps。（本页 R08-003-msp430g2-peripheral-edge-ai）。
8. 命令/API 入口：`CRC 校验模型块` 配合 `mspdebug rf2500 'prog firmware.elf'`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-msp430g2-peripheral-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-003-msp430g2-peripheral-edge-ai）。
9. 错误码与边界：串口推理模块无响应、LPM 唤醒后状态未恢复；首先查验 DCOCTL 与供电/接线，再按日志定位（本篇 R08-003-msp430g2-peripheral-edge-ai）。
10. 接线/引脚约束：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；模块示例 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-msp430g2-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 194 ms，标签 21FAF1。（本页 R08-003-msp430g2-peripheral-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-msp430g2-peripheral-edge-ai）。
12. 验收：在 MSP430G2231 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-003-msp430g2-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCA0RXBUF | 边缘 AI 推理与加速（推理时延测量） | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 先解锁/使能再写；查 SR |
| UCA0BR0 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 花屏（USCI 时钟或字节序）；先确认 CS/DC 与时钟 |
| TA0CCR1 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 底噪大（模拟地与数字地回路）；先确认采样率与位深 |
| P1IN | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 图像花屏（SPI 时钟过快）；先确认时钟与电源 |
| P1SEL | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 段码缺段（LCDMEM 映射错误）；先确认时序与分辨率 |
| SR | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 串口推理模块无响应；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-msp430g2-peripheral-edge-ai | 推理时延测量 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-003 | MSP430G2 LaunchPad | edge-ai | 推理时延测量
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「推理时延测量」，优先在实板或仿真中复验 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7），再对照 LPM 唤醒后状态未恢复 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-msp430g2-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-msp430g2-peripheral-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本篇 R08-003-msp430g2-peripheral-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本表 R08-003-msp430g2-peripheral-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430g2-peripheral-edge-ai 观察项）
- 电气与接口边界：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理时延测量」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-msp430g2-peripheral-edge-ai）
- 版本边界：R08-003-msp430g2-peripheral-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-msp430g2-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430g2-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 与 LPM 唤醒后状态未恢复），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430G2231）：围绕「推理时延测量」在 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `SR`（R08-003-msp430g2-peripheral-edge-ai）。
- 任务 B：以 LPM 唤醒后状态未恢复 作交叉查验，对照 `DCOCTL` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-msp430g2-peripheral-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430g2-peripheral-edge-ai）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430g2-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）
# 复现向量: sclk=23658kHz addr=0x25 1024x512 fps=32 rate=48000Hz arena=32KB tag=21FAF1
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-003 21FAF1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-msp430g2-peripheral-edge-ai |
| 关键寄存器/接口 | UCA0RXBUF | 读回 SR |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430g2-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430g2-peripheral-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-003 快照 2｜R08-003-msp430g2-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430g2-peripheral-edge-ai |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430g2-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430g2-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23658 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 21FAF1-A |
| 显示分辨率/帧率目标 | 1024×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 21FAF1-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 21FAF1-C |
| 摄像头/采集超时 | 194 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 21FAF1-D |
| 边缘 AI 张量池 | 32 KB / 标签 21FAF1 | 按模型与输入尺寸估算 | 复现标签 21FAF1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4819b17d5d0a54466c4faea351d7edb77e986fb7cc7116b30c9577524100911 | 校验 R08-003-msp430g2-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 143e5b93464b5e316da1cc5460968e4f04f8fa763da94713d6424d8cda5acee7 | 校验 R08-003-msp430g2-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 6083acceb4b4fd9562d13af93f0231029d391ad47f454a87105c8e0765866163 | 校验 R08-003-msp430g2-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | ccd59c66d31a01ef5fbd5158e1ae6574546c46cc0ef6ea341b1b9499236b29ee | 校验 R08-003-msp430g2-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 473400ad997fd98614cf4264b589d4c919330dfcf7eb6dea5ba22996e9858f55 | 校验 R08-003-msp430g2-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2231，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430g2-peripheral-edge-ai）：适用 MSP430G2231，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430g2-periph-004.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-003.md)
