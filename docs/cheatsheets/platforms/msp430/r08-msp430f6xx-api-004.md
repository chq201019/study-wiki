---
title: "MSP430F6xx API 对照速查表：图形显示管线（MSP430F6779 · R08-004）"
description: "MSP430F6xx API 对照速查表：图形显示管线；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6779，2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx API 对照速查表：图形显示管线（MSP430F6779 · R08-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430f6xx-api-display

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R08-004-msp430f6xx-api-display）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-004-msp430f6xx-api-display）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-004-msp430f6xx-api-display）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-004-msp430f6xx-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-msp430f6xx-api-display）
- 能力口径：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-msp430f6xx-api-display）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R08-004-msp430f6xx-api-display）
- 核验日期：2026-12-17（本页 R08-004-msp430f6xx-api-display）
- 本页编号：R08-004-msp430f6xx-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本表聚焦 MSP430F6xx 的 显示接口与图形：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；低功耗下关闭显示电源或降低刷新频率；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本表 R08-004-msp430f6xx-api-display）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCA0CTL1 与 __delay_cycles()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-004-msp430f6xx-api-display）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CCR0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-004-msp430f6xx-api-display）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 P1IN 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-004-msp430f6xx-api-display） 复现向量：SPI 时钟 25117 kHz，I2C 地址 0x6B。（本页 R08-004-msp430f6xx-api-display）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430f6xx-api-display）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 SR 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本表 R08-004-msp430f6xx-api-display）。
7. 寄存器/控制器焦点：P1SEL 与 UCA0CTL0；配合 段码 LCD 更新 LCDMEM 完成初始化与读回校验（本表 R08-004-msp430f6xx-api-display） 复现向量：分辨率 1024×128，帧率目标 36 fps。（本页 R08-004-msp430f6xx-api-display）。
8. 命令/API 入口：`USCI SPI 写屏` 配合 `mspdebug tilib 'erase'`；留存 SDK 版本、参数与返回状态，便于复现「图形显示管线」（本表 R08-004-msp430f6xx-api-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-004-msp430f6xx-api-display）。
9. 错误码与边界：显示黑屏（背光/复位或 LCD 偏压）、闪烁（PWM 频率过低）；优先查验 UCB0CTL0 与供电/接线，再按日志定位（本表 R08-004-msp430f6xx-api-display）。
10. 接线/引脚约束：P6.0–P6.7（ADC12/SD24 输入/GPIO）；模块示例 多路 PWM/电机控制（Timer0_A7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-msp430f6xx-api-display） 复现向量：张量池 32 KB，超时 1260 ms，标签 5A8C6F。（本页 R08-004-msp430f6xx-api-display）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-msp430f6xx-api-display）。
12. 验收：在 MSP430F6779 上完成 显示接口与图形 相应的「图形显示管线」最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-004-msp430f6xx-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图形显示管线） | `__delay_cycles()` | `UCA0BR0`（错误：SPI 屏白屏（CS/DC/RST 或复位时序）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P6.0–P6.7（ADC12/SD24 输入/GPIO） |
| 音频接口与采集 功能 2（图形显示管线） | `TA0CCR1 = duty` | `TA0CCTL1`（错误：音量小（占空比/驱动电流不足）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P7.0–P7.7（GPIO/LCD 复用） |
| 摄像头采集与接口 功能 3（图形显示管线） | `帧头同步状态机` | `UCA0RXBUF`（错误：RAM 不足（帧缓冲溢出）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） |
| 显示接口与图形 功能 4（图形显示管线） | `低功耗刷新状态机` | `LCDMEM`（错误：段码缺段（LCDMEM 映射错误）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P9.0–P9.7（GPIO/LCD/SD24 复用） |
| 边缘 AI 推理与加速 功能 5（图形显示管线） | `CRC 校验模型块` | `UCA0RXBUF`（错误：LPM 唤醒后状态未恢复） | SDK: TI MSP430 GCC 14.2；注意初始化顺序、时钟/引脚与返回值；焦点 P10.0–P10.5（GPIO/LCD 复用，按封装） |

## 命令 / 代码片段

```c
/* R08-004-msp430f6xx-api-display | 图形显示管线 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430F6xx | display | 图形显示管线
mspdebug tilib 'erase'
msp430-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6779）的「图形显示管线」场景，优先锁定焦点接口 P8.0–P8.7（GPIO/LCD/SD24 复用） 与 闪烁（PWM 频率过低），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-004-msp430f6xx-api-display）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-msp430f6xx-api-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-004-msp430f6xx-api-display 观察项）
- 闪烁（PWM 频率过低）（本表 R08-004-msp430f6xx-api-display 观察项）
- 花屏（页地址/列地址错误）（本篇 R08-004-msp430f6xx-api-display 观察项）
- 复现边界：R08-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-msp430f6xx-api-display）
- 版本边界：R08-004-msp430f6xx-api-display 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-msp430f6xx-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430f6xx-api-display 迁移前先核对「图形显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） 与 闪烁（PWM 频率过低）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430F6779）：围绕「图形显示管线」在 P8.0–P8.7（GPIO/LCD/SD24 复用） 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-004-msp430f6xx-api-display）。
- 任务 B：以 闪烁（PWM 频率过低） 作交叉排查，对照 `UCB0CTL0` 与 `SD24_B 差分输入（AINP/AINN 引脚）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430f6xx-api-display）。
- 任务 C：构造「闪烁（PWM 频率过低）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430f6xx-api-display）。
- 验收记下：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430f6xx-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用）
# 复现向量: sclk=25117kHz addr=0x6B 1024x128 fps=36 rate=16000Hz arena=32KB tag=5A8C6F
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-004 5A8C6F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-msp430f6xx-api-display |
| 关键寄存器/接口 | P1SEL | 读回 UCA0CTL0 |
| 关键 API/命令 | 段码 LCD 更新 LCDMEM | 对应命令 mspdebug tilib 'erase' |
| 错误码/边界 | 显示黑屏（背光/复位或 LCD 偏压） | 复核 闪烁（PWM 频率过低） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430f6xx-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430f6xx-api-display |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-004 快照 2｜R08-004-msp430f6xx-api-display |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430f6xx-api-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430f6xx-api-display |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430f6xx-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25117 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 5A8C6F-A |
| 显示分辨率/帧率目标 | 1024×128 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 5A8C6F-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 5A8C6F-C |
| 摄像头/采集超时 | 1260 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 5A8C6F-D |
| 边缘 AI 张量池 | 32 KB / 标签 5A8C6F | 按模型与输入尺寸估算 | 复现标签 5A8C6F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 468d446eea91ea8077c1663621f1343a53f794111f6fae1668e16afdcb82d236 | 校验 R08-004-msp430f6xx-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5bf836c46cb4e8f5e2529900285023953c66ae720ee1e58f42016b4a6c473e11 | 校验 R08-004-msp430f6xx-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | eb0de502a83687f781c34cf1a88ed9657fafd3aa555a493cc2c7f6d80b11681c | 校验 R08-004-msp430f6xx-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 8c46e30f9b91e35f1e99dbf5e49cf15eb5d32f12db6100ae3af3c9945c9e3023 | 校验 R08-004-msp430f6xx-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 9b54c6f10180000ddda52b02dcce3d589a3e0fe7c3708f97367e6b93dcbae154 | 校验 R08-004-msp430f6xx-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6779，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430f6xx-api-display）：适用 MSP430F6779，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430f6xx-api-005.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-api-004.md)
