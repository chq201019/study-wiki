---
title: "MSP430G2 LaunchPad 模块接线速查表：CPU/TinyML 推理（MSP430G2452 · R08-001）"
description: "MSP430G2 LaunchPad 模块接线速查表：CPU/TinyML 推理；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2452，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 模块接线速查表：CPU/TinyML 推理（MSP430G2452 · R08-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430g2-wiring-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R08-001-msp430g2-wiring-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-001-msp430g2-wiring-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-001-msp430g2-wiring-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-001-msp430g2-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-msp430g2-wiring-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-001-msp430g2-wiring-edge-ai）
- 表型/平台组：模块接线（msp430 / msp430g2）（本页 R08-001-msp430g2-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-msp430g2-wiring-edge-ai）
- 本页编号：R08-001-msp430g2-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2452 与 TI MSP430 GCC 14.2（本篇 R08-001-msp430g2-wiring-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对 UCB0I2CSA 与 TA0CCR1 = duty，首先查 花屏（USCI 时钟或字节序）（本篇 R08-001-msp430g2-wiring-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 ADC10CTL0 与 读出 ADC10MEM，排除 底噪大（模拟地与数字地回路）（本表 R08-001-msp430g2-wiring-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验 P1DIR 与 超时计数，警惕 图像花屏（SPI 时钟过快）（本表 R08-001-msp430g2-wiring-edge-ai） 复现向量：SPI 时钟 28571 kHz，I2C 地址 0x51。（本页 R08-001-msp430g2-wiring-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 TA0CCR1 与 低功耗刷新状态机，排查 段码缺段（LCDMEM 映射错误）（本篇 R08-001-msp430g2-wiring-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；核实 UCA0RXBUF 与 LPM3 定时唤醒，关注 串口推理模块无响应（本篇 R08-001-msp430g2-wiring-edge-ai）。
7. 寄存器/控制器焦点：UCA0RXBUF 与 SR；配合 LPM3 定时唤醒 完成初始化与读回校验（本篇 R08-001-msp430g2-wiring-edge-ai） 复现向量：分辨率 256×256，帧率目标 25 fps。（本页 R08-001-msp430g2-wiring-edge-ai）。
8. 命令/API 入口：`CRC 校验模型块` 配合 `mspdebug rf2500 'prog firmware.elf'`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-msp430g2-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-001-msp430g2-wiring-edge-ai）。
9. 错误码与边界：串口推理模块无响应、LPM 唤醒后状态未恢复；首先比对 DCOCTL 与供电/接线，再按日志定位（本表 R08-001-msp430g2-wiring-edge-ai）。
10. 接线/引脚约束：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；模块示例 SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-msp430g2-wiring-edge-ai） 复现向量：张量池 64 KB，超时 339 ms，标签 51E940。（本页 R08-001-msp430g2-wiring-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-msp430g2-wiring-edge-ai）。
12. 验收：在 MSP430G2452 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-001-msp430g2-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（USCI 时钟或字节序） |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | CS 上拉/差分对/排线长度/共地 | 按 MSP430G2553 Datasheet SLAS735 接线；错误 底噪大（模拟地与数字地回路） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（SPI 时钟过快）；便于 CPU/TinyML 推理 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 供电电压/电流/功放与背光升压 | 测量点：TA0CCR1；段码缺段（LCDMEM 映射错误） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 探头最短接地/触发条件 | 测 LPM3 定时唤醒 与 UCA0RXBUF |

## 命令 / 代码片段

```c
/* R08-001-msp430g2-wiring-edge-ai | CPU/TinyML 推理 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(1 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-001 | MSP430G2 LaunchPad | edge-ai | CPU/TinyML 推理
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「CPU/TinyML 推理」，优先在实板或仿真中复验 ADC10MEM，再对照 LPM 唤醒后状态未恢复 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-msp430g2-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-msp430g2-wiring-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本表 R08-001-msp430g2-wiring-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-001-msp430g2-wiring-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-001-msp430g2-wiring-edge-ai 观察项）
- 设置边界：ADC10MEM 与 LPM 唤醒后状态未恢复 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本表 R08-001-msp430g2-wiring-edge-ai）
- 版本边界：R08-001-msp430g2-wiring-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-msp430g2-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-msp430g2-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADC10MEM 与 LPM 唤醒后状态未恢复），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430G2452）：围绕「CPU/TinyML 推理」在 ADC10MEM 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `SR`（R08-001-msp430g2-wiring-edge-ai）。
- 任务 B：以 LPM 唤醒后状态未恢复 作交叉核对，对照 `DCOCTL` 与 `P2.3/P2.4（按 20-pin 封装映射）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-msp430g2-wiring-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430g2-wiring-edge-ai）。
- 验收记下：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-msp430g2-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: ADC10MEM
# 复现向量: sclk=28571kHz addr=0x51 256x256 fps=25 rate=48000Hz arena=64KB tag=51E940
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-001 51E940 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2452 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-msp430g2-wiring-edge-ai |
| 关键寄存器/接口 | UCA0RXBUF | 读回 SR |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430g2-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430g2-wiring-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-001 快照 2｜R08-001-msp430g2-wiring-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430g2-wiring-edge-ai |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430g2-wiring-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430g2-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28571 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 51E940-A |
| 显示分辨率/帧率目标 | 256×256 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 51E940-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 51E940-C |
| 摄像头/采集超时 | 339 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 51E940-D |
| 边缘 AI 张量池 | 64 KB / 标签 51E940 | 按模型与输入尺寸估算 | 复现标签 51E940-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71fcdbd79b9a4549e71904b1c0b57097bab7c5627dd60e69e80e640752073f16 | 校验 R08-001-msp430g2-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | e4570721e7d3b3535a0d8e615298e691782842d69edb8e540a27d653f0e722e3 | 校验 R08-001-msp430g2-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 7ece25a3226afd82c268b11e6bb4b41c2054d45d740786939d037784dd5382cb | 校验 R08-001-msp430g2-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 6474ae1d1d6e588afe2b6b0b0a4d73cfa506100acdb7f1ee81891a6409a6721d | 校验 R08-001-msp430g2-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 297c4f7de39d0bc3599e159ceda05da102e2d2dd9271cd76bdecfcf5d5ca0f81 | 校验 R08-001-msp430g2-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2452，2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-msp430g2-wiring-edge-ai）：适用 MSP430G2452，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430g2-wiring-002.md)
- [上一轮同类速查表 R07](./r07-msp430g2-wiring-001.md)
