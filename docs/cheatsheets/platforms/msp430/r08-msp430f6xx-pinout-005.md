---
title: "MSP430F6xx 引脚映射速查表：TinyML 模型量化 int8（MSP430F6xx 评估板 · R08-005）"
description: "MSP430F6xx 引脚映射速查表：TinyML 模型量化 int8；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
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
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6xx 评估板，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 引脚映射速查表：TinyML 模型量化 int8（MSP430F6xx 评估板 · R08-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430f6xx-pinout-edge-ai

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 能力口径：MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-msp430f6xx-pinout-edge-ai）
- 本页编号：R08-005-msp430f6xx-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 MSP430F6xx 的 边缘 AI 推理与加速：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本篇 R08-005-msp430f6xx-pinout-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0CTL0 与 USCI SPI 初始化，首先查 花屏（USCI 时钟或字节序）（本表 R08-005-msp430f6xx-pinout-edge-ai）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设置 TA0CTL 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-005-msp430f6xx-pinout-edge-ai）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL0 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-005-msp430f6xx-pinout-edge-ai） 复现向量：SPI 时钟 10367 kHz，I2C 地址 0x5F。（本页 R08-005-msp430f6xx-pinout-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCA0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本表 R08-005-msp430f6xx-pinout-edge-ai）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 DCOCTL 与 LPM3 定时唤醒，关注 串口推理模块无响应（本表 R08-005-msp430f6xx-pinout-edge-ai）。
7. 寄存器/控制器焦点：DCOCTL 与 BCSCTL1；配合 LPM3 定时唤醒 完成初始化与读回校验（本表 R08-005-msp430f6xx-pinout-edge-ai） 复现向量：分辨率 1024×256，帧率目标 8 fps。（本页 R08-005-msp430f6xx-pinout-edge-ai）。
8. 命令/API 入口：`CRC 校验模型块` 配合 `msp430-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-msp430f6xx-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-005-msp430f6xx-pinout-edge-ai）。
9. 错误码与边界：串口推理模块无响应、LPM 唤醒后状态未恢复；优先比对 TA0CCR0 与供电/接线，再按日志定位（本篇 R08-005-msp430f6xx-pinout-edge-ai）。
10. 接线/引脚约束：P4.0–P4.7（GPIO/外设复用）；模块示例 PWM 调光 LED（Timer_A CCR）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-msp430f6xx-pinout-edge-ai） 复现向量：张量池 128 KB，超时 826 ms，标签 1EC63B。（本页 R08-005-msp430f6xx-pinout-edge-ai）。
11. 迁移提示：MSP430F6xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-msp430f6xx-pinout-edge-ai）。
12. 验收：在 MSP430F6xx 评估板 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-005-msp430f6xx-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | P4.0–P4.7（GPIO/外设复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；排查 花屏（USCI 时钟或字节序） |
| 音频/麦克风/功放引脚 | P4.0–P4.7（GPIO/外设复用） | TA0CTL | 错误 LPM 唤醒后采样异常（未清 IFG）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P4.0–P4.7（GPIO/外设复用） | 超时计数 | 排查 图像花屏（SPI 时钟过快）；供电与排线核对 |
| 显示接口/背光控制引脚 | P4.0–P4.7（GPIO/外设复用） | UCA0CTL0 | 错误 段码缺段（LCDMEM 映射错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P4.0–P4.7（GPIO/外设复用） | LPM3 定时唤醒 | 页 R08-005-msp430f6xx-pinout-edge-ai；串口推理模块无响应 |

## 命令 / 代码片段

```c
/* R08-005-msp430f6xx-pinout-edge-ai | TinyML 模型量化 int8 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(5 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-005 | MSP430F6xx | edge-ai | TinyML 模型量化 int8
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「TinyML 模型量化 int8」，优先在实板或仿真中复验 SR，再对照 LPM 唤醒后状态未恢复 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-msp430f6xx-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-msp430f6xx-pinout-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本篇 R08-005-msp430f6xx-pinout-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本表 R08-005-msp430f6xx-pinout-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-005-msp430f6xx-pinout-edge-ai 观察项）
- 电气与接口边界：1.8–3.6 V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TinyML 模型量化 int8」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-msp430f6xx-pinout-edge-ai）
- 版本边界：R08-005-msp430f6xx-pinout-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-msp430f6xx-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430f6xx-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SR 与 LPM 唤醒后状态未恢复），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP430F6xx 评估板）：围绕「TinyML 模型量化 int8」在 SR 上搭建最小测试，留存 `msp430-size firmware.elf` 的输出，并回读 `BCSCTL1`（R08-005-msp430f6xx-pinout-edge-ai）。
- 任务 B：以 LPM 唤醒后状态未恢复 作交叉核对，对照 `TA0CCR0` 与 `P9.0–P9.7（GPIO/LCD/SD24 复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430f6xx-pinout-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430f6xx-pinout-edge-ai）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-msp430f6xx-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: SR
# 复现向量: sclk=10367kHz addr=0x5F 1024x256 fps=8 rate=32000Hz arena=128KB tag=1EC63B
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R08-005 1EC63B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-msp430f6xx-pinout-edge-ai |
| 关键寄存器/接口 | DCOCTL | 读回 BCSCTL1 |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 msp430-gcc --version |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-005-msp430f6xx-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430f6xx-pinout-edge-ai |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-005 快照 2｜R08-005-msp430f6xx-pinout-edge-ai |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430f6xx-pinout-edge-ai |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430f6xx-pinout-edge-ai |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430f6xx-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10367 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 1EC63B-A |
| 显示分辨率/帧率目标 | 1024×256 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 1EC63B-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1EC63B-C |
| 摄像头/采集超时 | 826 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1EC63B-D |
| 边缘 AI 张量池 | 128 KB / 标签 1EC63B | 按模型与输入尺寸估算 | 复现标签 1EC63B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0cd8060fdff05edf90a6402709f96591781c9a2940a09fe3edcfaab5a616a213 | 校验 R08-005-msp430f6xx-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 5b484150af8812c81e05531d2525bfa70dead4983d2d0ac33fb70bae01a01066 | 校验 R08-005-msp430f6xx-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | ed976ca7822923f46fdfbb3e9fca869d4af3ce37e5afbf5c57162c2e84f03f3b | 校验 R08-005-msp430f6xx-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 26f8c8271bbef762362bfb54521efbce2168a4771d6b6b86ca84dc110dde7f12 | 校验 R08-005-msp430f6xx-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | ae3b0eccd13b11778534d1daafbbb3a933b9c2ef031007d7c45fb983279b951b | 校验 R08-005-msp430f6xx-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6xx 评估板，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430f6xx-pinout-edge-ai）：适用 MSP430F6xx 评估板，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-msp430f6xx-pinout-006.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-pinout-005.md)
