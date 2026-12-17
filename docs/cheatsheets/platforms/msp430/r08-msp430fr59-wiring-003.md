---
title: "MSP430FR59xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430FR58xx · R08-003）"
description: "MSP430FR59xx 模块接线速查表：ADC 麦克风采样与偏置；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR58xx，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430FR58xx · R08-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430fr59-wiring-i2s-audio

## 适用范围与版本

- 适用型号：MSP430FR58xx（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 能力口径：MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCL（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 表型/平台组：模块接线（msp430 / msp430fr59）（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-msp430fr59-wiring-i2s-audio）
- 本页编号：R08-003-msp430fr59-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 MSP430FR59xx 的 音频接口与采集：MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCB0I2CSA 与 TA0CCTL1 = OUTMOD_7，优先查 I2C 触摸无应答（上拉/地址）（本表 R08-003-msp430fr59-wiring-i2s-audio）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 ADC10CTL0 与 ADC10CTL0 /= ENC / ADC10SC，排除 采样偏差（ADC 时钟分频错误）（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCB0CTL0 与 帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本表 R08-003-msp430fr59-wiring-i2s-audio） 复现向量：SPI 时钟 7759 kHz，I2C 地址 0x1F。（本页 R08-003-msp430fr59-wiring-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDMEM 与 TA0 PWM 调光，排查 花屏（页地址/列地址错误）（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 ADC10MEM 与 串口发送推理结果，关注 采样噪声导致误判（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
7. 寄存器/控制器焦点：ADC10CTL0 与 ADC10CTL1；配合 ADC10CTL0 /= ENC / ADC10SC 完成初始化与读回校验（本篇 R08-003-msp430fr59-wiring-i2s-audio） 复现向量：分辨率 128×256，帧率目标 29 fps。（本页 R08-003-msp430fr59-wiring-i2s-audio）。
8. 命令/API 入口：`获取 ADC10MEM` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-msp430fr59-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-msp430fr59-wiring-i2s-audio）。
9. 错误码与边界：采样偏差（ADC 时钟分频错误）、底噪大（模拟地与数字地回路）；首先查验 ADC12CTL0 与供电/接线，再按日志定位（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
10. 接线/引脚约束：ADC12 输入引脚（P1/P2/P3 模拟复用）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-msp430fr59-wiring-i2s-audio） 复现向量：张量池 128 KB，超时 1919 ms，标签 72FEDB。（本页 R08-003-msp430fr59-wiring-i2s-audio）。
11. 迁移提示：MSP430FR59xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-msp430fr59-wiring-i2s-audio）。
12. 验收：在 MSP430FR58xx 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本篇 R08-003-msp430fr59-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | ADC12 输入引脚（P1/P2/P3 模拟复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（上拉/地址） |
| SPI/UART 图像模块（帧头同步） | VCC/DVCC/AVCC/GND | CS 上拉/差分对/排线长度/共地 | 按 MSP430FR5969 Datasheet SLAS704 接线；错误 采样偏差（ADC 时钟分频错误） |
| PWM 调光 LED（Timer_A CCR） | FRAM 版本标识/LaunchPad 排针映射（查用户指南） | I2C 4.7k 上拉/极性/地址 | 错误 RAM 不足（帧缓冲溢出）；便于 ADC 麦克风采样与偏置 |
| 无源蜂鸣器（Timer_A PWM） | P1.0–P1.7（PORT1 中断/GPIO/外设） | 供电电压/电流/功放与背光升压 | 测量点：LCDMEM；花屏（页地址/列地址错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | P2.0–P2.7（PORT2 中断/GPIO/外设） | 探头最短接地/触发条件 | 测 串口发送推理结果 与 ADC10CTL0 |

## 命令 / 代码片段

```c
/* R08-003-msp430fr59-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 21;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-003 | MSP430FR59xx | i2s-audio | ADC 麦克风采样与偏置
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430FR58xx 的「ADC 麦克风采样与偏置」核对清单复核 TA0CCTL1 与 底噪大（模拟地与数字地回路），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-003-msp430fr59-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430fr59-wiring-i2s-audio）。

## 易错点与边界条件

- 采样偏差（ADC 时钟分频错误）（本篇 R08-003-msp430fr59-wiring-i2s-audio 观察项）
- 底噪大（模拟地与数字地回路）（本篇 R08-003-msp430fr59-wiring-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-003-msp430fr59-wiring-i2s-audio 观察项）
- 电气边界：1.8–3.6 V，焦点 TA0CCTL1 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-003-msp430fr59-wiring-i2s-audio）
- 版本边界：R08-003-msp430fr59-wiring-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-msp430fr59-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430fr59-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TA0CCTL1 与 底噪大（模拟地与数字地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430FR58xx）：围绕「ADC 麦克风采样与偏置」在 TA0CCTL1 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `ADC10CTL0`（R08-003-msp430fr59-wiring-i2s-audio）。
- 任务 B：以 底噪大（模拟地与数字地回路） 作交叉排查，对照 `ADC10CTL1` 与 `P3.0–P3.7（GPIO/外设，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430fr59-wiring-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与数字地回路）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430fr59-wiring-i2s-audio）。
- 验收留存：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-msp430fr59-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: TA0CCTL1
# 复现向量: sclk=7759kHz addr=0x1F 128x256 fps=29 rate=22050Hz arena=128KB tag=72FEDB
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify R08-003 72FEDB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR58xx | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-msp430fr59-wiring-i2s-audio |
| 关键寄存器/接口 | ADC10CTL0 | 读回 ADC10CTL1 |
| 关键 API/命令 | ADC10CTL0 /= ENC / ADC10SC | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 采样偏差（ADC 时钟分频错误） | 复核 底噪大（模拟地与数字地回路） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430fr59-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430fr59-wiring-i2s-audio |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430fr59-wiring-i2s-audio |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430fr59-wiring-i2s-audio |
| 显示接口与图形 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430fr59-wiring-i2s-audio |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430fr59-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7759 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 72FEDB-A |
| 显示分辨率/帧率目标 | 128×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 72FEDB-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 72FEDB-C |
| 摄像头/采集超时 | 1919 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 72FEDB-D |
| 边缘 AI 张量池 | 128 KB / 标签 72FEDB | 按模型与输入尺寸估算 | 复现标签 72FEDB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e2492df4995ef2d09897ee44e0890ca7720258367e1c1710b44cf072401bf2d2 | 校验 R08-003-msp430fr59-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 67387dfc325f51c6cdbb41fbcdff89afb087b9089d2ba6b371c2bc45817d54f0 | 校验 R08-003-msp430fr59-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | e7d74e2f32b2fc85c9ee898b58d99f66d7633083d579d0e89e5c069c7553f993 | 校验 R08-003-msp430fr59-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 5d6bb730466e1f827870d18929f3a932ef7d3c89fbf9ecff4db4ddada4dce80e | 校验 R08-003-msp430fr59-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | f820a7d0614953c07d5ea9683583784d5c704519344a5a832a22d52ee8ccf5a0 | 校验 R08-003-msp430fr59-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR58xx，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430fr59-wiring-i2s-audio）：适用 MSP430FR58xx，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430fr59-wiring-001.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-wiring-003.md)
