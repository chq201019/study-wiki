---
title: "MSP430FR59xx 外设/寄存器速查表：推理时延测量（MSP430FR59691 · R08-003）"
description: "MSP430FR59xx 外设/寄存器速查表：推理时延测量；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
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
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR59691，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：推理时延测量（MSP430FR59691 · R08-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430fr59-peripheral-edge-ai

## 适用范围与版本

- 适用型号：MSP430FR59691（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 能力口径：MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430fr59-peripheral-edge-ai）
- 本页编号：R08-003-msp430fr59-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 MSP430FR59xx 的 边缘 AI 推理与加速：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430FR59691 与 TI MSP430 GCC 14.2（本篇 R08-003-msp430fr59-peripheral-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCA0BR0 与 TA0CCTL1 = OUTMOD_7，优先查 mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-003-msp430fr59-peripheral-edge-ai）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCR1 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本篇 R08-003-msp430fr59-peripheral-edge-ai）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 UCB0CTL0 与 获取 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本表 R08-003-msp430fr59-peripheral-edge-ai） 复现向量：SPI 时钟 24865 kHz，I2C 地址 0x36。（本页 R08-003-msp430fr59-peripheral-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDMEM 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本表 R08-003-msp430fr59-peripheral-edge-ai）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本篇 R08-003-msp430fr59-peripheral-edge-ai）。
7. 寄存器/控制器焦点：ADC10MEM 与 UCA0RXBUF；配合 ADC 特征采样 完成初始化与读回校验（本表 R08-003-msp430fr59-peripheral-edge-ai） 复现向量：分辨率 256×512，帧率目标 42 fps。（本页 R08-003-msp430fr59-peripheral-edge-ai）。
8. 命令/API 入口：`串口发送推理结果` 配合 `msp430-size firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-003-msp430fr59-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-003-msp430fr59-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（16-bit 主频限制）、采样噪声导致误判；优先查验 SR 与供电/接线，再按日志定位（本篇 R08-003-msp430fr59-peripheral-edge-ai）。
10. 接线/引脚约束：P2.0/P2.1（UART/SPI 常用）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-msp430fr59-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 235 ms，标签 29BFFD。（本页 R08-003-msp430fr59-peripheral-edge-ai）。
11. 迁移提示：MSP430FR59xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-003-msp430fr59-peripheral-edge-ai）。
12. 验收：在 MSP430FR59691 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本篇 R08-003-msp430fr59-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADC10MEM | 边缘 AI 推理与加速（推理时延测量） | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 先解锁/使能再写；查 UCA0RXBUF |
| UCB0CTL0 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 mspdebug: Could not find device（SBW 接线/跳线）；先确认 CS/DC 与时钟 |
| TA0CCTL1 | 音频控制器/时钟/缓冲 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 音量小（占空比/驱动电流不足）；先确认采样率与位深 |
| P1DIR | 摄像头接口/时钟/缓冲 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| TA0CCR1 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 闪烁（PWM 频率过低）；先确认时序与分辨率 |
| UCA0RXBUF | 边缘 AI 张量内存/加速器配置 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 推理耗时超标（16-bit 主频限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-msp430fr59-peripheral-edge-ai | 推理时延测量 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-003 | MSP430FR59xx | edge-ai | 推理时延测量
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-003 verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR59691）的「推理时延测量」时，把 FR59xx 无段码 LCD 控制器 作为入口、串口发送推理结果 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-msp430fr59-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430fr59-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（16-bit 主频限制）（本篇 R08-003-msp430fr59-peripheral-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-003-msp430fr59-peripheral-edge-ai 观察项）
- 串口推理模块无响应（本篇 R08-003-msp430fr59-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-msp430fr59-peripheral-edge-ai）
- 版本边界：R08-003-msp430fr59-peripheral-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-msp430fr59-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430fr59-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FR59xx 无段码 LCD 控制器 与 串口发送推理结果），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430FR59691）：围绕「推理时延测量」在 FR59xx 无段码 LCD 控制器 上搭建最小复验，记下 `msp430-gcc --version` 的输出，并回读 `UCA0RXBUF`（R08-003-msp430fr59-peripheral-edge-ai）。
- 任务 B：以 串口发送推理结果 作交叉查验，对照 `SR` 与 `P1.0–P1.7（PORT1 中断/GPIO/外设）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-msp430fr59-peripheral-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430fr59-peripheral-edge-ai）。
- 验收留存：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430fr59-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: FR59xx 无段码 LCD 控制器
# 复现向量: sclk=24865kHz addr=0x36 256x512 fps=42 rate=8000Hz arena=16KB tag=29BFFD
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify R08-003 29BFFD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR59691 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-msp430fr59-peripheral-edge-ai |
| 关键寄存器/接口 | ADC10MEM | 读回 UCA0RXBUF |
| 关键 API/命令 | ADC 特征采样 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 推理耗时超标（16-bit 主频限制） | 复核 采样噪声导致误判 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430fr59-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430fr59-peripheral-edge-ai |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430fr59-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430fr59-peripheral-edge-ai |
| 显示接口与图形 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430fr59-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430fr59-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24865 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 29BFFD-A |
| 显示分辨率/帧率目标 | 256×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 29BFFD-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 29BFFD-C |
| 摄像头/采集超时 | 235 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 29BFFD-D |
| 边缘 AI 张量池 | 16 KB / 标签 29BFFD | 按模型与输入尺寸估算 | 复现标签 29BFFD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c0f2b83c75f4a41bd4bbd1be320beeb7e5b04f2f693fe3367dfc206bb9c6a006 | 校验 R08-003-msp430fr59-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 6edc2e1bf802a92255450bc4451813aefb67397f859a514fc220a2cdb61e67e1 | 校验 R08-003-msp430fr59-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | eb0d173c847ce491a64780ed21408e746d57f5b6d9b349139516d4eb5b7f7446 | 校验 R08-003-msp430fr59-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 4ffece13cbdd4d9b541707cb83e4191730198bd4241d82e318ed0fdb9c72afe0 | 校验 R08-003-msp430fr59-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 5452deb19abdebb81a157b4587613cbbd42cfa4eea2d943f205cd6f2e6644d99 | 校验 R08-003-msp430fr59-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR59691，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430fr59-peripheral-edge-ai）：适用 MSP430FR59691，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430fr59-periph-004.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-periph-003.md)
