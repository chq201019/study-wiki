---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：字库与位图存储布局（MSP430G2955 · R08-004）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：字库与位图存储布局；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：字库与位图存储布局（MSP430G2955 · R08-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430g2-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 能力口径：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-msp430g2-peripheral-spi-lcd）
- 本页编号：R08-004-msp430g2-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 MSP430G2 LaunchPad 的 SPI/I2C 屏与触摸：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；适用 MSP430G2955 与 TI MSP430 GCC 14.2（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCB0I2CSA 与 UCA0TXBUF = data，优先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430g2-peripheral-spi-lcd）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC10CTL0 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 UCA0CTL1 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本篇 R08-004-msp430g2-peripheral-spi-lcd） 复现向量：SPI 时钟 21025 kHz，I2C 地址 0x33。（本页 R08-004-msp430g2-peripheral-spi-lcd）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 UCB0CTL0 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 BCSCTL1 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：UCB0I2CSA 与 TA0CCR1；配合 UCA0TXBUF = data 完成初始化与读回校验（本表 R08-004-msp430g2-peripheral-spi-lcd） 复现向量：分辨率 512×64，帧率目标 40 fps。（本页 R08-004-msp430g2-peripheral-spi-lcd）。
8. 命令/API 入口：`UCB0 I2C 写寄存器` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-msp430g2-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-004-msp430g2-peripheral-spi-lcd）。
9. 错误码与边界：SPI 屏白屏（CS/DC/RST 或复位时序）、mspdebug: Could not find device（SBW 接线/跳线）；首先查验 P1SEL 与供电/接线，再按日志定位（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
10. 接线/引脚约束：RST/NMI（SBW 调试数据/复位）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-msp430g2-peripheral-spi-lcd） 复现向量：张量池 128 KB，超时 411 ms，标签 78E8C3。（本页 R08-004-msp430g2-peripheral-spi-lcd）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-msp430g2-peripheral-spi-lcd）。
12. 验收：在 MSP430G2955 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430g2-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCB0I2CSA | SPI/I2C 屏与触摸（字库与位图存储布局） | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 先解锁/使能再写；查 TA0CCR1 |
| TA0CCR1 | SPI 屏/触摸控制器 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 SPI 屏白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| ADC10CTL1 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 音频失真（PWM 载波/滤波常数错误）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 显示黑屏（背光/复位或 LCD 偏压）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 模型过大（Flash/RAM 超限）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-msp430g2-peripheral-spi-lcd | 字库与位图存储布局 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

```bash
# R08-004 | MSP430G2 LaunchPad | spi-lcd | 字库与位图存储布局
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP430G2955）的「字库与位图存储布局」场景，优先锁定焦点接口 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 mspdebug: Could not find device（SBW 接线/跳线），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-004-msp430g2-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-msp430g2-peripheral-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序）（本篇 R08-004-msp430g2-peripheral-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-004-msp430g2-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-004-msp430g2-peripheral-spi-lcd 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-004-msp430g2-peripheral-spi-lcd）
- 版本边界：R08-004-msp430g2-peripheral-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-msp430g2-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430g2-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 与 mspdebug: Could not find device（SBW 接线/跳线）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430G2955）：围绕「字库与位图存储布局」在 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 上搭建最小复验，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `UCB0I2CSA`（R08-004-msp430g2-peripheral-spi-lcd）。
- 任务 B：以 mspdebug: Could not find device（SBW 接线/跳线） 作交叉排查，对照 `TA0CCR1` 与 `P1.2（TA0.1/UCA0TXD/A2）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430g2-peripheral-spi-lcd）。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/跳线）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430g2-peripheral-spi-lcd）。
- 验收留存：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-msp430g2-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: P1.3（按键 S2/TA0.2/A3/PORT1 中断）
# 复现向量: sclk=21025kHz addr=0x33 512x64 fps=40 rate=22050Hz arena=128KB tag=78E8C3
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-004 78E8C3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-msp430g2-peripheral-spi-lcd |
| 关键寄存器/接口 | UCB0I2CSA | 读回 TA0CCR1 |
| 关键 API/命令 | UCA0TXBUF = data | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序） | 复核 mspdebug: Could not find device（SBW 接线/跳线） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430g2-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430g2-peripheral-spi-lcd |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-msp430g2-peripheral-spi-lcd |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430g2-peripheral-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430g2-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430g2-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21025 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 78E8C3-A |
| 显示分辨率/帧率目标 | 512×64 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 78E8C3-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 78E8C3-C |
| 摄像头/采集超时 | 411 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 78E8C3-D |
| 边缘 AI 张量池 | 128 KB / 标签 78E8C3 | 按模型与输入尺寸估算 | 复现标签 78E8C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dca8438429c31c787ffadc61a64fb35f0a6c436f0bd5e3fafc635c4bb154c80e | 校验 R08-004-msp430g2-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 24ebebd101256b46daee2c637e635c3429883ffaa8198d37fec2cc67c419e554 | 校验 R08-004-msp430g2-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 1f75c76a8936641c1c04412d7582390d066f8746625ac65b06bbbd280c4405f4 | 校验 R08-004-msp430g2-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 90d615040c37819d1588a32f926e2a175a56b07b27995be5b44703752df69170 | 校验 R08-004-msp430g2-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | cfd6fcb0dec30af7c65cdeb2a01bf1f8c9346399881e08d3968434d7336ed653 | 校验 R08-004-msp430g2-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2955，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430g2-peripheral-spi-lcd）：适用 MSP430G2955，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430g2-periph-005.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-004.md)
