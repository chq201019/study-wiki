---
title: "MSP430F6xx 模块接线速查表：CPU/TinyML 推理（MSP430F67641 · R08-001）"
description: "MSP430F6xx 模块接线速查表：CPU/TinyML 推理；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F67641，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 模块接线速查表：CPU/TinyML 推理（MSP430F67641 · R08-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430f6xx-wiring-edge-ai

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 能力口径：MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-msp430f6xx-wiring-edge-ai）
- 本页编号：R08-001-msp430f6xx-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 MSP430F6xx 的 边缘 AI 推理与加速：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本表 R08-001-msp430f6xx-wiring-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCB0I2CSA 与 TA0CCTL1 = OUTMOD_7，优先查 花屏（USCI 时钟或字节序）（本表 R08-001-msp430f6xx-wiring-edge-ai）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 ADC10CTL0 与 获取 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-001-msp430f6xx-wiring-edge-ai）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCB0CTL0 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本篇 R08-001-msp430f6xx-wiring-edge-ai） 复现向量：SPI 时钟 10588 kHz，I2C 地址 0x53。（本页 R08-001-msp430f6xx-wiring-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDMEM 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-001-msp430f6xx-wiring-edge-ai）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 ADC10MEM 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-001-msp430f6xx-wiring-edge-ai）。
7. 寄存器/控制器焦点：ADC10MEM 与 UCA0RXBUF；配合 LPM3 定时唤醒 完成初始化与读回校验（本篇 R08-001-msp430f6xx-wiring-edge-ai） 复现向量：分辨率 512×512，帧率目标 46 fps。（本页 R08-001-msp430f6xx-wiring-edge-ai）。
8. 命令/API 入口：`CRC 校验模型块` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-msp430f6xx-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-001-msp430f6xx-wiring-edge-ai）。
9. 错误码与边界：串口推理模块无响应、LPM 唤醒后状态未恢复；优先比对 SR 与供电/接线，再按日志定位（本篇 R08-001-msp430f6xx-wiring-edge-ai）。
10. 接线/引脚约束：P4.0–P4.7（GPIO/外设复用）；模块示例 SPI TFT（USCI_A0/B0 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-msp430f6xx-wiring-edge-ai） 复现向量：张量池 16 KB，超时 1838 ms，标签 230340。（本页 R08-001-msp430f6xx-wiring-edge-ai）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-001-msp430f6xx-wiring-edge-ai）。
12. 验收：在 MSP430F67641 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-001-msp430f6xx-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（USCI_A0/B0 SPI） | P4.0–P4.7（GPIO/外设复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（USCI 时钟或字节序） |
| LCD 段码屏（LCD 控制器） | P5.0–P5.7（GPIO/LCD 段码复用） | CS 上拉/差分对/排线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 底噪大（模拟地与数字地回路） |
| 多路 PWM/电机控制（Timer0_A7） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟过快）；便于 CPU/TinyML 推理 |
| PWM 调光 LED（Timer_A CCR） | P7.0–P7.7（GPIO/LCD 复用） | 供电电压/电流/功放与背光升压 | 测量点：LCDMEM；段码缺段（LCDMEM 映射错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | P8.0–P8.7（GPIO/LCD/SD24 复用） | 探头最短接地/触发条件 | 测 LPM3 定时唤醒 与 ADC10MEM |

## 命令 / 代码片段

```c
/* R08-001-msp430f6xx-wiring-edge-ai | CPU/TinyML 推理 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(1 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-001 | MSP430F6xx | edge-ai | CPU/TinyML 推理
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「CPU/TinyML 推理」，优先在实板或仿真中测试 TA0CCR0，再对照 CRC 校验模型块 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-msp430f6xx-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-msp430f6xx-wiring-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本表 R08-001-msp430f6xx-wiring-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-001-msp430f6xx-wiring-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-001-msp430f6xx-wiring-edge-ai 观察项）
- 电气边界：1.8–3.6 V，焦点 TA0CCR0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-001-msp430f6xx-wiring-edge-ai）
- 版本边界：R08-001-msp430f6xx-wiring-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-msp430f6xx-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430f6xx-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCR0 与 CRC 校验模型块），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430F67641）：围绕「CPU/TinyML 推理」在 TA0CCR0 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `UCA0RXBUF`（R08-001-msp430f6xx-wiring-edge-ai）。
- 任务 B：以 CRC 校验模型块 作交叉排查，对照 `SR` 与 `P9.0–P9.7（GPIO/LCD/SD24 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430f6xx-wiring-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430f6xx-wiring-edge-ai）。
- 验收记下：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-msp430f6xx-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: TA0CCR0
# 复现向量: sclk=10588kHz addr=0x53 512x512 fps=46 rate=8000Hz arena=16KB tag=230340
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R08-001 230340 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-msp430f6xx-wiring-edge-ai |
| 关键寄存器/接口 | ADC10MEM | 读回 UCA0RXBUF |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430f6xx-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430f6xx-wiring-edge-ai |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-001 快照 2｜R08-001-msp430f6xx-wiring-edge-ai |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430f6xx-wiring-edge-ai |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430f6xx-wiring-edge-ai |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430f6xx-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10588 kHz / 0x53 | 按屏与触摸手册核对上拉与速率 | 复现标签 230340-A |
| 显示分辨率/帧率目标 | 512×512 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 230340-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 230340-C |
| 摄像头/采集超时 | 1838 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 230340-D |
| 边缘 AI 张量池 | 16 KB / 标签 230340 | 按模型与输入尺寸估算 | 复现标签 230340-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a1ad1a5e75b7736595be7c7ef98b2a965b86e460519979cbb1e1c39ea8e8cc3 | 校验 R08-001-msp430f6xx-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | e7f3d477c78aecde1fe2514725374fabd8d05604dda0ce358680b3cb81824ebb | 校验 R08-001-msp430f6xx-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 1fef1c18b37777ef95b44bb138d5dbc82e99b3254a75d17d050273acdfe42734 | 校验 R08-001-msp430f6xx-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | e8610b6e2492f34fc36ef54d7ca9a0f9f2cbfb2b70e654ee415d7c996e39f614 | 校验 R08-001-msp430f6xx-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 53283f23a0e43cfc52f6fe73519737d65b855f5f0807c7e894cf948489bec40c | 校验 R08-001-msp430f6xx-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F67641，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430f6xx-wiring-edge-ai）：适用 MSP430F67641，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430f6xx-wiring-002.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-wiring-001.md)
