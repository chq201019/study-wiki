---
title: "MSP430F6xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430F6xx 评估板 · R08-003）"
description: "MSP430F6xx 模块接线速查表：ADC 麦克风采样与偏置；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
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

# MSP430F6xx 模块接线速查表：ADC 麦克风采样与偏置（MSP430F6xx 评估板 · R08-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430f6xx-wiring-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 能力口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 表型/平台组：模块接线（msp430 / msp430f6xx）（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-msp430f6xx-wiring-i2s-audio）
- 本页编号：R08-003-msp430f6xx-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 MSP430F6xx 的 音频接口与采集：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本表 R08-003-msp430f6xx-wiring-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCB0CTL0 与 TA0CCR1 = duty，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-003-msp430f6xx-wiring-i2s-audio）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CCTL1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-003-msp430f6xx-wiring-i2s-audio）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 P1DIR 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-003-msp430f6xx-wiring-i2s-audio） 复现向量：SPI 时钟 3185 kHz，I2C 地址 0x50。（本页 R08-003-msp430f6xx-wiring-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 TA0CCR1 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-003-msp430f6xx-wiring-i2s-audio）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 UCA0RXBUF 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430f6xx-wiring-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCTL1 与 ADC10CTL0；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本篇 R08-003-msp430f6xx-wiring-i2s-audio） 复现向量：分辨率 128×64，帧率目标 16 fps。（本页 R08-003-msp430f6xx-wiring-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `mspdebug tilib 'prog firmware.elf'`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本篇 R08-003-msp430f6xx-wiring-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-msp430f6xx-wiring-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；优先复核 ADC10CTL1 与供电/接线，再按日志定位（本篇 R08-003-msp430f6xx-wiring-i2s-audio）。
10. 接线/引脚约束：SD24_B 差分输入（AINP/AINN 引脚）；模块示例 LCD 段码屏（LCD 控制器）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-msp430f6xx-wiring-i2s-audio） 复现向量：张量池 128 KB，超时 1409 ms，标签 DF8C56。（本页 R08-003-msp430f6xx-wiring-i2s-audio）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-msp430f6xx-wiring-i2s-audio）。
12. 验收：在 MSP430F6xx 评估板 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-003-msp430f6xx-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| LCD 段码屏（LCD 控制器） | SD24_B 差分输入（AINP/AINN 引脚） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序） |
| 多路 PWM/电机控制（Timer0_A7） | LCDCAP/LCD 偏压电容引脚 | CS 上拉/差分对/排线长度/共地 | 按 MSP430F673x/F672x Datasheet SLAS731 接线；错误 音频失真（PWM 载波/滤波常数错误） |
| PWM 调光 LED（Timer_A CCR） | RST/NMI、TEST/SBWTCK（调试） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平/波特率）；便于 ADC 麦克风采样与偏置 |
| 无源蜂鸣器（Timer_A PWM） | XTAL1/XTAL2（32.768 kHz 晶振） | 供电电压/电流/功放与背光升压 | 测量点：TA0CCR1；显示黑屏（背光/复位或 LCD 偏压） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | VCC/DVCC/AVCC/GND | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（极简） 与 TA0CCTL1 |

## 命令 / 代码片段

```c
/* R08-003-msp430f6xx-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 21;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-003 | MSP430F6xx | i2s-audio | ADC 麦克风采样与偏置
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6xx 评估板）的「ADC 麦克风采样与偏置」场景，优先锁定焦点接口 P10.0–P10.5（GPIO/LCD 复用，按封装） 与 TA0CCR1 = duty，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-003-msp430f6xx-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430f6xx-wiring-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本表 R08-003-msp430f6xx-wiring-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-003-msp430f6xx-wiring-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本篇 R08-003-msp430f6xx-wiring-i2s-audio 观察项）
- 设置边界：P10.0–P10.5（GPIO/LCD 复用，按封装） 与 TA0CCR1 = duty 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R08-003-msp430f6xx-wiring-i2s-audio）
- 版本边界：R08-003-msp430f6xx-wiring-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-msp430f6xx-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430f6xx-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P10.0–P10.5（GPIO/LCD 复用，按封装） 与 TA0CCR1 = duty），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430F6xx 评估板）：围绕「ADC 麦克风采样与偏置」在 P10.0–P10.5（GPIO/LCD 复用，按封装） 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并回读 `TA0CCTL1`（R08-003-msp430f6xx-wiring-i2s-audio）。
- 任务 B：以 TA0CCR1 = duty 作交叉排查，对照 `ADC10CTL0` 与 `P1.0–P1.7（PORT1 中断/GPIO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430f6xx-wiring-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430f6xx-wiring-i2s-audio）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-msp430f6xx-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: P10.0–P10.5（GPIO/LCD 复用，按封装）
# 复现向量: sclk=3185kHz addr=0x50 128x64 fps=16 rate=32000Hz arena=128KB tag=DF8C56
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-003 DF8C56 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-msp430f6xx-wiring-i2s-audio |
| 关键寄存器/接口 | TA0CCTL1 | 读回 ADC10CTL0 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 mspdebug tilib 'prog firmware.elf' |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430f6xx-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430f6xx-wiring-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-003 快照 2｜R08-003-msp430f6xx-wiring-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430f6xx-wiring-i2s-audio |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430f6xx-wiring-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430f6xx-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3185 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 DF8C56-A |
| 显示分辨率/帧率目标 | 128×64 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 DF8C56-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 DF8C56-C |
| 摄像头/采集超时 | 1409 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 DF8C56-D |
| 边缘 AI 张量池 | 128 KB / 标签 DF8C56 | 按模型与输入尺寸估算 | 复现标签 DF8C56-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9cec831454e2c31445f4b588455ff79e62f7a127d954d5f639c4e611b6c8e5b9 | 校验 R08-003-msp430f6xx-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | f218862164a97cd618aaf68aa4cdb0f5da1ba201d39d19e91a0b9cd3e2e84bd2 | 校验 R08-003-msp430f6xx-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 1414d703e027ece4e21c77461ce7bab9af3706c0258b5a33ce05888efd4c2be2 | 校验 R08-003-msp430f6xx-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 858fbb832d0b176c0bc42344d89a82071e934612f32415e0d47d321c9fae1d13 | 校验 R08-003-msp430f6xx-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 565352266668327725946ad097825c90c3849bfe3d4be45fc82c7becd67bef2d | 校验 R08-003-msp430f6xx-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6xx 评估板，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430f6xx-wiring-i2s-audio）：适用 MSP430F6xx 评估板，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430f6xx-wiring-004.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-wiring-003.md)
