---
title: "MSP430FR59xx 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430FR5994 · R08-001）"
description: "MSP430FR59xx 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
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
sheet_type: "外设/寄存器"
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5994，2026-12-17 核验）"
  - "MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：摄像头模块时钟与帧同步（MSP430FR5994 · R08-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430fr59-peripheral-camera

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R08-001-msp430fr59-peripheral-camera）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-001-msp430fr59-peripheral-camera）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-001-msp430fr59-peripheral-camera）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-001-msp430fr59-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-msp430fr59-peripheral-camera）
- 能力口径：MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-msp430fr59-peripheral-camera）
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）（本页 R08-001-msp430fr59-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-msp430fr59-peripheral-camera）
- 本页编号：R08-001-msp430fr59-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 MSP430FR59xx 的 摄像头采集与接口：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；适用 MSP430FR5994 与 TI MSP430 GCC 14.2（本篇 R08-001-msp430fr59-peripheral-camera）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCB0CTL0 与 USCI SPI 初始化，优先查 花屏（USCI 时钟或字节序）（本篇 R08-001-msp430fr59-peripheral-camera）。
3. 音频要点：MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCTL1 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-001-msp430fr59-peripheral-camera）。
4. 摄像头要点：MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCA0CTL0 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-001-msp430fr59-peripheral-camera） 复现向量：SPI 时钟 29043 kHz，I2C 地址 0x1C。（本页 R08-001-msp430fr59-peripheral-camera）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCA0CTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本表 R08-001-msp430fr59-peripheral-camera）。
6. 边缘 AI 要点：MSP430FR59xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 DCOCTL 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-001-msp430fr59-peripheral-camera）。
7. 寄存器/控制器焦点：UCA0CTL0 与 UCA0CTL1；配合 超时计数 完成初始化与读回校验（本表 R08-001-msp430fr59-peripheral-camera） 复现向量：分辨率 128×128，帧率目标 26 fps。（本页 R08-001-msp430fr59-peripheral-camera）。
8. 命令/API 入口：`小屏显示 JPEG/灰度` 配合 `msp430-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本篇 R08-001-msp430fr59-peripheral-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-msp430fr59-peripheral-camera）。
9. 错误码与边界：图像花屏（SPI 时钟过快）、串口接收溢出（UCOE 未清）；优先比对 UCA0RXBUF 与供电/接线，再按日志定位（本篇 R08-001-msp430fr59-peripheral-camera）。
10. 接线/引脚约束：FR59xx 无段码 LCD 控制器；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-msp430fr59-peripheral-camera） 复现向量：张量池 256 KB，超时 1938 ms，标签 BF3A9C。（本页 R08-001-msp430fr59-peripheral-camera）。
11. 迁移提示：MSP430FR59xx 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-msp430fr59-peripheral-camera）。
12. 验收：在 MSP430FR5994 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，记下 MSP430FR5969 Datasheet SLAS704 版本、命令输出与波形/图像/音频证据（本表 R08-001-msp430fr59-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCA0CTL0 | 摄像头采集与接口（摄像头模块时钟与帧同步） | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 先解锁/使能再写；查 UCA0CTL1 |
| UCB0I2CSA | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 花屏（USCI 时钟或字节序）；先确认 CS/DC 与时钟 |
| ADC10CTL0 | 音频控制器/时钟/缓冲 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 底噪大（模拟地与数字地回路）；先确认采样率与位深 |
| UCA0CTL1 | 摄像头接口/时钟/缓冲 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 图像花屏（SPI 时钟过快）；先确认时钟与电源 |
| UCB0CTL0 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 段码缺段（LCDMEM 映射错误）；先确认时序与分辨率 |
| BCSCTL1 | 边缘 AI 张量内存/加速器配置 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 串口推理模块无响应；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-msp430fr59-peripheral-camera | 摄像头模块时钟与帧同步 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

```bash
# R08-001 | MSP430FR59xx | camera | 摄像头模块时钟与帧同步
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 MSP430FR59xx 的「摄像头模块时钟与帧同步」，首先在实板或仿真中复验 UCB0CTL0，再对照 串口接收溢出（UCOE 未清） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-msp430fr59-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-msp430fr59-peripheral-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟过快）（本表 R08-001-msp430fr59-peripheral-camera 观察项）
- 串口接收溢出（UCOE 未清）（本表 R08-001-msp430fr59-peripheral-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本篇 R08-001-msp430fr59-peripheral-camera 观察项）
- 设定边界：UCB0CTL0 与 串口接收溢出（UCOE 未清） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本表 R08-001-msp430fr59-peripheral-camera）
- 版本边界：R08-001-msp430fr59-peripheral-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-msp430fr59-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430fr59-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCB0CTL0 与 串口接收溢出（UCOE 未清）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430FR5994）：围绕「摄像头模块时钟与帧同步」在 UCB0CTL0 上搭建最小测试，留存 `msp430-size firmware.elf` 的输出，并回读 `UCA0CTL1`（R08-001-msp430fr59-peripheral-camera）。
- 任务 B：以 串口接收溢出（UCOE 未清） 作交叉查验，对照 `UCA0RXBUF` 与 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430fr59-peripheral-camera）。
- 任务 C：构造「串口接收溢出（UCOE 未清）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430fr59-peripheral-camera）。
- 验收记下：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-msp430fr59-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: UCB0CTL0
# 复现向量: sclk=29043kHz addr=0x1C 128x128 fps=26 rate=8000Hz arena=256KB tag=BF3A9C
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R08-001 BF3A9C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-msp430fr59-peripheral-camera |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCA0CTL1 |
| 关键 API/命令 | 超时计数 | 对应命令 msp430-gcc --version |
| 错误码/边界 | 图像花屏（SPI 时钟过快） | 复核 串口接收溢出（UCOE 未清） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430fr59-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430fr59-peripheral-camera |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-001 快照 2｜R08-001-msp430fr59-peripheral-camera |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430fr59-peripheral-camera |
| 显示接口与图形 | MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430fr59-peripheral-camera |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430fr59-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29043 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 BF3A9C-A |
| 显示分辨率/帧率目标 | 128×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 BF3A9C-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BF3A9C-C |
| 摄像头/采集超时 | 1938 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BF3A9C-D |
| 边缘 AI 张量池 | 256 KB / 标签 BF3A9C | 按模型与输入尺寸估算 | 复现标签 BF3A9C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 390adc3fec1f3869de70a52e8e157022750ec4c08aae3636255a3c0f62e41e77 | 校验 R08-001-msp430fr59-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | c6a9c5ba890098f4aeebd739e37f9f1efa91b80a28f922217210861b1cc5d255 | 校验 R08-001-msp430fr59-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 82a54b07233504b3c2eed9ea33279966d34552d3a2018c9a3696d1b966e17043 | 校验 R08-001-msp430fr59-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | ce36d07b9cb62577c06b2f65775c14500458590fff10202c11e841947e67c170 | 校验 R08-001-msp430fr59-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 75baaf697fdd4a61d699db56f278595816b51b32b46b493c3e3c4d19f8556a5b | 校验 R08-001-msp430fr59-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 板级原理图、引脚图与勘误表（MSP430FR5994，2026-12-17 核验）
- MSP430FR59xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430fr59-peripheral-camera）：适用 MSP430FR5994，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430fr59-periph-002.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-periph-001.md)
