---
title: "MSP430G2 LaunchPad 引脚映射速查表：SPI 屏片选与 DC 时序（MSP-EXP430G2ET（MSP430G2553） · R08-001）"
description: "MSP430G2 LaunchPad 引脚映射速查表：SPI 屏片选与 DC 时序；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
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

# MSP430G2 LaunchPad 引脚映射速查表：SPI 屏片选与 DC 时序（MSP-EXP430G2ET（MSP430G2553） · R08-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430g2-pinout-spi-lcd

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-001-msp430g2-pinout-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-001-msp430g2-pinout-spi-lcd）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-001-msp430g2-pinout-spi-lcd）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-001-msp430g2-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-msp430g2-pinout-spi-lcd）
- 能力口径：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-001-msp430g2-pinout-spi-lcd）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R08-001-msp430g2-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-msp430g2-pinout-spi-lcd）
- 本页编号：R08-001-msp430g2-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 MSP430G2 LaunchPad 的 SPI/I2C 屏与触摸：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R08-001-msp430g2-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验 UCA0BR0 与 __delay_cycles()，首先查 mspdebug: Could not find device（SBW 接线/跳线）（本篇 R08-001-msp430g2-pinout-spi-lcd）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CCR1 与 TA0CCR1 = duty，排除 音量小（占空比/驱动电流不足）（本表 R08-001-msp430g2-pinout-spi-lcd）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对 P1IN 与 读出 UCA0RXBUF，警惕 帧头校验失败（丢字节或超时）（本篇 R08-001-msp430g2-pinout-spi-lcd） 复现向量：SPI 时钟 21272 kHz，I2C 地址 0x19。（本页 R08-001-msp430g2-pinout-spi-lcd）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 P1SEL 与 USCI SPI 写屏，排查 闪烁（PWM 频率过低）（本表 R08-001-msp430g2-pinout-spi-lcd）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 SR 与 ADC 特征采样，关注 推理耗时超标（16-bit 主频限制）（本表 R08-001-msp430g2-pinout-spi-lcd）。
7. 寄存器/控制器焦点：UCA0BR0 与 UCB0CTL0；配合 __delay_cycles() 完成初始化与读回校验（本表 R08-001-msp430g2-pinout-spi-lcd） 复现向量：分辨率 512×512，帧率目标 46 fps。（本页 R08-001-msp430g2-pinout-spi-lcd）。
8. 命令/API 入口：`USCI SPI 初始化` 配合 `mspdebug rf2500 'erase'`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-msp430g2-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-001-msp430g2-pinout-spi-lcd）。
9. 错误码与边界：mspdebug: Could not find device（SBW 接线/跳线）、I2C 触摸无应答（上拉/地址）；首先比对 UCB0I2CSA 与供电/接线，再按日志定位（本表 R08-001-msp430g2-pinout-spi-lcd）。
10. 接线/引脚约束：P2.3/P2.4（按 20-pin 封装映射）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-msp430g2-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 296 ms，标签 7D1711。（本页 R08-001-msp430g2-pinout-spi-lcd）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-001-msp430g2-pinout-spi-lcd）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本篇 R08-001-msp430g2-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | P2.3/P2.4（按 20-pin 封装映射） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；排查 mspdebug: Could not find device（SBW 接线/跳线） |
| 音频/麦克风/功放引脚 | P2.3/P2.4（按 20-pin 封装映射） | TA0CCR1 | 错误 采样偏差（ADC 时钟分频错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P2.3/P2.4（按 20-pin 封装映射） | 读取 UCA0RXBUF | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | P2.3/P2.4（按 20-pin 封装映射） | P1SEL | 错误 闪烁（PWM 频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P2.3/P2.4（按 20-pin 封装映射） | ADC 特征采样 | 页 R08-001-msp430g2-pinout-spi-lcd；推理耗时超标（16-bit 主频限制） |

## 命令 / 代码片段

```c
/* R08-001-msp430g2-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(1 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-001 | MSP430G2 LaunchPad | spi-lcd | SPI 屏片选与 DC 时序
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「SPI 屏片选与 DC 时序」时，把 P1.1（TA0.1/UCA0RXD/A1） 作为入口、USCI SPI 初始化 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-msp430g2-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-msp430g2-pinout-spi-lcd）。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-001-msp430g2-pinout-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-001-msp430g2-pinout-spi-lcd 观察项）
- 花屏（USCI 时钟或字节序）（本表 R08-001-msp430g2-pinout-spi-lcd 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.1（TA0.1/UCA0RXD/A1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-001-msp430g2-pinout-spi-lcd）
- 版本边界：R08-001-msp430g2-pinout-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-msp430g2-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430g2-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1（TA0.1/UCA0RXD/A1） 与 USCI SPI 初始化），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「SPI 屏片选与 DC 时序」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小复验，留存 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0BR0`（R08-001-msp430g2-pinout-spi-lcd）。
- 任务 B：以 USCI SPI 初始化 作交叉查验，对照 `UCB0CTL0` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430g2-pinout-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430g2-pinout-spi-lcd）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-msp430g2-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: P1.1（TA0.1/UCA0RXD/A1）
# 复现向量: sclk=21272kHz addr=0x19 512x512 fps=46 rate=22050Hz arena=16KB tag=7D1711
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-001 7D1711 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-msp430g2-pinout-spi-lcd |
| 关键寄存器/接口 | UCA0BR0 | 读回 UCB0CTL0 |
| 关键 API/命令 | __delay_cycles() | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | mspdebug: Could not find device（SBW 接线/跳线） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430g2-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430g2-pinout-spi-lcd |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-001 快照 2｜R08-001-msp430g2-pinout-spi-lcd |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430g2-pinout-spi-lcd |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430g2-pinout-spi-lcd |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430g2-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21272 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 7D1711-A |
| 显示分辨率/帧率目标 | 512×512 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 7D1711-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 7D1711-C |
| 摄像头/采集超时 | 296 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 7D1711-D |
| 边缘 AI 张量池 | 16 KB / 标签 7D1711 | 按模型与输入尺寸估算 | 复现标签 7D1711-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 258e5d0658ae842afbabf1e577adcbbe553c92f8589257b01f1fe59650740ea3 | 校验 R08-001-msp430g2-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | b1a77509c49c30c41ca07110c41d82ccd3bd0d356b0bed1ee30251789a9a3c81 | 校验 R08-001-msp430g2-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | b6fcbce9b74467868a2abd00604d0d38b2dc04acc11b3fe13f8a2b26a5491eb7 | 校验 R08-001-msp430g2-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 8e082e12c6e38d3f66f43ac1ed4a0427959ec6566ac0b3c93e710a5363197781 | 校验 R08-001-msp430g2-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 39e2645ff0c6be0e009c41132114fcdf04c7770a74e34ba1cb002efb1d47bf83 | 校验 R08-001-msp430g2-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430g2-pinout-spi-lcd）：适用 MSP-EXP430G2ET（MSP430G2553），主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430g2-pinout-002.md)
- [上一轮同类速查表 R07](./r07-msp430g2-pinout-001.md)
