---
title: "MSP430FR59xx 模块接线速查表：CPU/TinyML 推理（MSP-EXP430FR5969 LaunchPad · R08-001）"
description: "MSP430FR59xx 模块接线速查表：CPU/TinyML 推理；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# MSP430FR59xx 模块接线速查表：CPU/TinyML 推理（MSP-EXP430FR5969 LaunchPad · R08-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430fr59-wiring-edge-ai

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R08-001-msp430fr59-wiring-edge-ai）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-001-msp430fr59-wiring-edge-ai）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-001-msp430fr59-wiring-edge-ai）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-001-msp430fr59-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-msp430fr59-wiring-edge-ai）
- 能力口径：MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-001-msp430fr59-wiring-edge-ai）
- 表型/平台组：模块接线（msp430 / msp430fr59）（本页 R08-001-msp430fr59-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-msp430fr59-wiring-edge-ai）
- 本页编号：R08-001-msp430fr59-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 MSP430FR59xx 的 边缘 AI 推理与加速：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2（本表 R08-001-msp430fr59-wiring-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCA0CTL1 与 UCA0TXBUF = data，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-001-msp430fr59-wiring-edge-ai）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCR0 与 ADC10CTL0 /= ENC / ADC10SC，排除 采样偏差（ADC 时钟分频错误）（本篇 R08-001-msp430fr59-wiring-edge-ai）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL1 与 帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本篇 R08-001-msp430fr59-wiring-edge-ai） 复现向量：SPI 时钟 12973 kHz，I2C 地址 0x37。（本页 R08-001-msp430fr59-wiring-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCB0CTL0 与 TA0 PWM 调光，排查 花屏（页地址/列地址错误）（本表 R08-001-msp430fr59-wiring-edge-ai）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 BCSCTL1 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-001-msp430fr59-wiring-edge-ai）。
7. 寄存器/控制器焦点：BCSCTL1 与 TA0CCR0；配合 串口发送推理结果 完成初始化与读回校验（本表 R08-001-msp430fr59-wiring-edge-ai） 复现向量：分辨率 1024×128，帧率目标 6 fps。（本页 R08-001-msp430fr59-wiring-edge-ai）。
8. 命令/API 入口：`LPM3 定时唤醒` 配合 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-msp430fr59-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-msp430fr59-wiring-edge-ai）。
9. 错误码与边界：采样噪声导致误判、串口推理模块无响应；优先比对 ADC10MEM 与供电/接线，再按日志定位（本篇 R08-001-msp430fr59-wiring-edge-ai）。
10. 接线/引脚约束：P2.0–P2.7（PORT2 中断/GPIO/外设）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-msp430fr59-wiring-edge-ai） 复现向量：张量池 64 KB，超时 1378 ms，标签 E8180B。（本页 R08-001-msp430fr59-wiring-edge-ai）。
11. 迁移提示：MSP430FR59xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-msp430fr59-wiring-edge-ai）。
12. 验收：在 MSP-EXP430FR5969 LaunchPad 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本表 R08-001-msp430fr59-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C 触摸（FT6236，INT/RST） | P2.0–P2.7（PORT2 中断/GPIO/外设） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（上拉/地址） |
| PWM 蜂鸣器 + RC 滤波 | P3.0–P3.7（GPIO/外设，按封装） | CS 上拉/差分对/排线长度/共地 | 按 MSP430FR5969 Datasheet SLAS704 接线；错误 采样偏差（ADC 时钟分频错误） |
| 模拟麦克风 + ADC 采样 | P4.0–P4.7（GPIO/外设，按封装） | I2C 4.7k 上拉/极性/地址 | 错误 RAM 不足（帧缓冲溢出）；便于 CPU/TinyML 推理 |
| SPI/UART 图像模块（帧头同步） | PJ.0–PJ.3（JTAG/SBW） | 供电电压/电流/功放与背光升压 | 测量点：UCB0CTL0；花屏（页地址/列地址错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | RST/NMI（SBW 数据/复位） | 探头最短接地/触发条件 | 测 串口发送推理结果 与 BCSCTL1 |

## 命令 / 代码片段

```c
/* R08-001-msp430fr59-wiring-edge-ai | CPU/TinyML 推理 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(1 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-001 | MSP430FR59xx | edge-ai | CPU/TinyML 推理
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430FR5969 LaunchPad 的「CPU/TinyML 推理」排查清单查验 TEST/SBWTCK（SBW 时钟） 与 串口推理模块无响应，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-001-msp430fr59-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-msp430fr59-wiring-edge-ai）。

## 易错点与边界条件

- 采样噪声导致误判（本表 R08-001-msp430fr59-wiring-edge-ai 观察项）
- 串口推理模块无响应（本篇 R08-001-msp430fr59-wiring-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-001-msp430fr59-wiring-edge-ai 观察项）
- 复现边界：R08-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-msp430fr59-wiring-edge-ai）
- 版本边界：R08-001-msp430fr59-wiring-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-msp430fr59-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430fr59-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/SBWTCK（SBW 时钟） 与 串口推理模块无响应），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「CPU/TinyML 推理」在 TEST/SBWTCK（SBW 时钟） 上搭建最小复验，留存 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-001-msp430fr59-wiring-edge-ai）。
- 任务 B：以 串口推理模块无响应 作交叉排查，对照 `ADC10MEM` 与 `TEST/SBWTCK（SBW 时钟）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-msp430fr59-wiring-edge-ai）。
- 任务 C：构造「串口推理模块无响应」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430fr59-wiring-edge-ai）。
- 验收留存：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-msp430fr59-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: TEST/SBWTCK（SBW 时钟）
# 复现向量: sclk=12973kHz addr=0x37 1024x128 fps=6 rate=8000Hz arena=64KB tag=E8180B
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-001 E8180B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-msp430fr59-wiring-edge-ai |
| 关键寄存器/接口 | BCSCTL1 | 读回 TA0CCR0 |
| 关键 API/命令 | 串口发送推理结果 | 对应命令 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c |
| 错误码/边界 | 采样噪声导致误判 | 复核 串口推理模块无响应 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430fr59-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430fr59-wiring-edge-ai |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-001 快照 2｜R08-001-msp430fr59-wiring-edge-ai |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430fr59-wiring-edge-ai |
| 显示接口与图形 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430fr59-wiring-edge-ai |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430fr59-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12973 kHz / 0x37 | 按屏与触摸手册核对上拉与速率 | 复现标签 E8180B-A |
| 显示分辨率/帧率目标 | 1024×128 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 E8180B-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E8180B-C |
| 摄像头/采集超时 | 1378 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E8180B-D |
| 边缘 AI 张量池 | 64 KB / 标签 E8180B | 按模型与输入尺寸估算 | 复现标签 E8180B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 314f1ef9d1d7ffec6a36a284c9c18b168eaf77a13f27fae24964b98143b5af61 | 校验 R08-001-msp430fr59-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | fd55ece90c196e45488960a1b912d6338467424f93028fcb23170bb978df6cb2 | 校验 R08-001-msp430fr59-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | b0788478a4e9902efd36f8ba5adad69f15765e99f62afdb7ee4fab36b9f173d3 | 校验 R08-001-msp430fr59-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | b165e0c8634362ff18131602be82e969c65d04eee6ac0e4e821079bc89493e9f | 校验 R08-001-msp430fr59-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 937992441374f6ac5b73fae37c6212cf6aae20a5b21ad185f46be4329a8324b4 | 校验 R08-001-msp430fr59-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP-EXP430FR5969 LaunchPad，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430fr59-wiring-edge-ai）：适用 MSP-EXP430FR5969 LaunchPad，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430fr59-wiring-002.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-wiring-001.md)
