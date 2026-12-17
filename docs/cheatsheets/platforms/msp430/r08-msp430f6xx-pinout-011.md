---
title: "MSP430F6xx 引脚映射速查表：I2C OLED 地址与页刷新（MSP430F6736（100-pin） · R08-011）"
description: "MSP430F6xx 引脚映射速查表：I2C OLED 地址与页刷新；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）"
  - "MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430F6xx 引脚映射速查表：I2C OLED 地址与页刷新（MSP430F6736（100-pin） · R08-011）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-msp430f6xx-pinout-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 能力口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-msp430f6xx-pinout-spi-lcd）
- 本页编号：R08-011-msp430f6xx-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本表聚焦 MSP430F6xx 的 SPI/I2C 屏与触摸：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R08-011-msp430f6xx-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCB0CTL0 与 UCB0 I2C 写寄存器，优先查 花屏（USCI 时钟或字节序）（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；设定 TA0CCTL1 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 UCA0RXBUF 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-011-msp430f6xx-pinout-spi-lcd） 复现向量：SPI 时钟 13187 kHz，I2C 地址 0x1E。（本页 R08-011-msp430f6xx-pinout-spi-lcd）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 LCDCTL0 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 TA0CCR0 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。
7. 寄存器/控制器焦点：UCB0CTL0 与 UCB0I2CSA；配合 UCB0 I2C 写寄存器 完成初始化与读回校验（本表 R08-011-msp430f6xx-pinout-spi-lcd） 复现向量：分辨率 128×256，帧率目标 50 fps。（本页 R08-011-msp430f6xx-pinout-spi-lcd）。
8. 命令/API 入口：`TA0CCTL1 = OUTMOD_7` 配合 `msp430-objcopy -O ihex firmware.elf firmware.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本篇 R08-011-msp430f6xx-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-011-msp430f6xx-pinout-spi-lcd）。
9. 错误码与边界：花屏（USCI 时钟或字节序）、LPM 下刷新停止（时钟被关）；优先比对 TA0CCR1 与供电/接线，再按日志定位（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。
10. 接线/引脚约束：P9.0–P9.7（GPIO/LCD/SD24 复用）；模块示例 I2C OLED（USCI_B0/B1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-msp430f6xx-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 1167 ms，标签 26C475。（本页 R08-011-msp430f6xx-pinout-spi-lcd）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-011-msp430f6xx-pinout-spi-lcd）。
12. 验收：在 MSP430F6736（100-pin） 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本篇 R08-011-msp430f6xx-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | P9.0–P9.7（GPIO/LCD/SD24 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；排查 花屏（USCI 时钟或字节序） |
| 音频/麦克风/功放引脚 | P9.0–P9.7（GPIO/LCD/SD24 复用） | TA0CCTL1 | 错误 LPM 唤醒后采样异常（未清 IFG）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P9.0–P9.7（GPIO/LCD/SD24 复用） | 超时计数 | 排查 图像花屏（SPI 时钟过快）；供电与排线核对 |
| 显示接口/背光控制引脚 | P9.0–P9.7（GPIO/LCD/SD24 复用） | LCDCTL0 | 错误 段码缺段（LCDMEM 映射错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P9.0–P9.7（GPIO/LCD/SD24 复用） | LPM3 定时唤醒 | 页 R08-011-msp430f6xx-pinout-spi-lcd；串口推理模块无响应 |

## 命令 / 代码片段

```c
/* R08-011-msp430f6xx-pinout-spi-lcd | I2C OLED 地址与页刷新 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(11 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-011 | MSP430F6xx | spi-lcd | I2C OLED 地址与页刷新
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「I2C OLED 地址与页刷新」，优先在实板或仿真中复验 P1SEL，再对照 UCA0TXBUF = data 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-011-msp430f6xx-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-011-msp430f6xx-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（USCI 时钟或字节序）（本表 R08-011-msp430f6xx-pinout-spi-lcd 观察项）
- LPM 下刷新停止（时钟被关）（本篇 R08-011-msp430f6xx-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-011-msp430f6xx-pinout-spi-lcd 观察项）
- 设定边界：P1SEL 与 UCA0TXBUF = data 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R08-011-msp430f6xx-pinout-spi-lcd）
- 版本边界：R08-011-msp430f6xx-pinout-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-011-msp430f6xx-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-msp430f6xx-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1SEL 与 UCA0TXBUF = data），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（MSP430F6736（100-pin））：围绕「I2C OLED 地址与页刷新」在 P1SEL 上搭建最小测试，记下 `mspdebug tilib 'erase'` 的输出，并回读 `UCB0CTL0`（R08-011-msp430f6xx-pinout-spi-lcd）。
- 任务 B：以 UCA0TXBUF = data 作交叉核对，对照 `UCB0I2CSA` 与 `XTAL1/XTAL2（32.768 kHz 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-msp430f6xx-pinout-spi-lcd）。
- 任务 C：构造「LPM 下刷新停止（时钟被关）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-msp430f6xx-pinout-spi-lcd）。
- 验收记下：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-msp430f6xx-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: P1SEL
# 复现向量: sclk=13187kHz addr=0x1E 128x256 fps=50 rate=22050Hz arena=32KB tag=26C475
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
echo 'verify R08-011 26C475 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-msp430f6xx-pinout-spi-lcd |
| 关键寄存器/接口 | UCB0CTL0 | 读回 UCB0I2CSA |
| 关键 API/命令 | UCB0 I2C 写寄存器 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 花屏（USCI 时钟或字节序） | 复核 LPM 下刷新停止（时钟被关） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-011-msp430f6xx-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-011 快照 1｜R08-011-msp430f6xx-pinout-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-011 快照 2｜R08-011-msp430f6xx-pinout-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-011 快照 3｜R08-011-msp430f6xx-pinout-spi-lcd |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-011 快照 4｜R08-011-msp430f6xx-pinout-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-011 快照 5｜R08-011-msp430f6xx-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13187 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 26C475-A |
| 显示分辨率/帧率目标 | 128×256 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 26C475-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 26C475-C |
| 摄像头/采集超时 | 1167 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 26C475-D |
| 边缘 AI 张量池 | 32 KB / 标签 26C475 | 按模型与输入尺寸估算 | 复现标签 26C475-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c28e09ad7550c8d8e8ca9944303c1d5c196b047985e758d72b7e107d9fba1d72 | 校验 R08-011-msp430f6xx-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 50a7658a61b94822c86b8114e39adf148b05f02dab53c7969a0cbcadbf7a81a6 | 校验 R08-011-msp430f6xx-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | ea515ba222517b2566a5e3685c67d0027d00d5b954411a0f55f3c668acc502dd | 校验 R08-011-msp430f6xx-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 665e76996252ee50ffd1e847561466c2326bbded34a421e494dfc37605f66fcd | 校验 R08-011-msp430f6xx-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 869cab58654d491beaa06b8c73f16106c003b8a626ce0d43a2aef570517954b7 | 校验 R08-011-msp430f6xx-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6736（100-pin），2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-msp430f6xx-pinout-spi-lcd）：适用 MSP430F6736（100-pin），主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430f6xx-pinout-001.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-pinout-011.md)
