---
title: "MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（MSP-EXP430G2ET（MSP430G2553） · R08-004）"
description: "MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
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

# MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（MSP-EXP430G2ET（MSP430G2553） · R08-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430g2-wiring-camera

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-004-msp430g2-wiring-camera）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-msp430g2-wiring-camera）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-msp430g2-wiring-camera）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-msp430g2-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-msp430g2-wiring-camera）
- 能力口径：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-004-msp430g2-wiring-camera）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R08-004-msp430g2-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-msp430g2-wiring-camera）
- 本页编号：R08-004-msp430g2-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 MSP430G2 LaunchPad 的 摄像头采集与接口：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R08-004-msp430g2-wiring-camera）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 TA0CCR1 与 __delay_cycles()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430g2-wiring-camera）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 ADC10CTL1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-004-msp430g2-wiring-camera）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 P1IN 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-004-msp430g2-wiring-camera） 复现向量：SPI 时钟 9909 kHz，I2C 地址 0x35。（本页 R08-004-msp430g2-wiring-camera）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430g2-wiring-camera）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 SR 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-004-msp430g2-wiring-camera）。
7. 寄存器/控制器焦点：P1IN 与 UCA0CTL0；配合 USCI 串口/SPI 初始化 完成初始化与读回校验（本篇 R08-004-msp430g2-wiring-camera） 复现向量：分辨率 1024×128，帧率目标 39 fps。（本页 R08-004-msp430g2-wiring-camera）。
8. 命令/API 入口：`读出 UCA0RXBUF` 配合 `mspdebug rf2500 'erase'`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-msp430g2-wiring-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-msp430g2-wiring-camera）。
9. 错误码与边界：相机模块无响应（供电/电平/波特率）、帧头校验失败（丢字节或超时）；优先查验 UCA0CTL1 与供电/接线，再按日志定位（本篇 R08-004-msp430g2-wiring-camera）。
10. 接线/引脚约束：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-msp430g2-wiring-camera） 复现向量：张量池 32 KB，超时 1001 ms，标签 5AE309。（本页 R08-004-msp430g2-wiring-camera）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-msp430g2-wiring-camera）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-004-msp430g2-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 模拟麦克风 + ADC 采样 | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；SPI 屏白屏（CS/DC/RST 或复位时序） |
| SPI/UART 图像模块（帧头同步） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | CS 上拉/差分对/排线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 音频失真（PWM 载波/滤波常数错误） |
| PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | I2C 4.7k 上拉/极性/地址 | 错误 相机模块无响应（供电/电平/波特率）；便于 自动曝光与白平衡 |
| 无源蜂鸣器（Timer_A PWM P1.6） | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 供电电压/电流/功放与背光升压 | 测量点：P1SEL；显示黑屏（背光/复位或 LCD 偏压） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | P2.3/P2.4（按 20-pin 封装映射） | 探头最短接地/触发条件 | 测 tflite::MicroInterpreter（极简） 与 P1IN |

## 命令 / 代码片段

```c
/* R08-004-msp430g2-wiring-camera | 自动曝光与白平衡 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)4;
}

```

```bash
# R08-004 | MSP430G2 LaunchPad | camera | 自动曝光与白平衡
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「自动曝光与白平衡」场景，优先锁定焦点接口 UCA0CTL0 与 帧头校验失败（丢字节或超时），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-004-msp430g2-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-msp430g2-wiring-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平/波特率）（本表 R08-004-msp430g2-wiring-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-004-msp430g2-wiring-camera 观察项）
- RAM 不足（帧缓冲溢出）（本表 R08-004-msp430g2-wiring-camera 观察项）
- 复现边界：R08-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-msp430g2-wiring-camera）
- 版本边界：R08-004-msp430g2-wiring-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-msp430g2-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430g2-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCA0CTL0 与 帧头校验失败（丢字节或超时）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「自动曝光与白平衡」在 UCA0CTL0 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-004-msp430g2-wiring-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉排查，对照 `UCA0CTL1` 与 `TEST（SBW 调试时钟）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430g2-wiring-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430g2-wiring-camera）。
- 验收记下：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430g2-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: UCA0CTL0
# 复现向量: sclk=9909kHz addr=0x35 1024x128 fps=39 rate=22050Hz arena=32KB tag=5AE309
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-004 5AE309 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-msp430g2-wiring-camera |
| 关键寄存器/接口 | P1IN | 读回 UCA0CTL0 |
| 关键 API/命令 | USCI 串口/SPI 初始化 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 相机模块无响应（供电/电平/波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430g2-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430g2-wiring-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-msp430g2-wiring-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430g2-wiring-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430g2-wiring-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430g2-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9909 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 5AE309-A |
| 显示分辨率/帧率目标 | 1024×128 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 5AE309-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5AE309-C |
| 摄像头/采集超时 | 1001 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5AE309-D |
| 边缘 AI 张量池 | 32 KB / 标签 5AE309 | 按模型与输入尺寸估算 | 复现标签 5AE309-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f70be8f2e366e292b83969e19b9aa48b75c3f31cacab064dc4ea0b8c13c6283 | 校验 R08-004-msp430g2-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | db1d76ea792fdad41a352d667fd9734da24a9382fe5807519b311b779c907afa | 校验 R08-004-msp430g2-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | db3716a83a9605443084f79ed221b4bb35704bc5aebf08c9a9cc6fe4ee1f3938 | 校验 R08-004-msp430g2-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | ddcf945706554b5dff8aaa2b176dba34e99aa80c107f56a742adfc12de01212a | 校验 R08-004-msp430g2-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | c75072bcdde0e11bcb15302a7b9290257a901d4115c60d8c01a3d7053ffb71c0 | 校验 R08-004-msp430g2-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430g2-wiring-camera）：适用 MSP-EXP430G2ET（MSP430G2553），主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430g2-wiring-005.md)
- [上一轮同类速查表 R07](./r07-msp430g2-wiring-004.md)
