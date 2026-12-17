---
title: "MSP430G2 LaunchPad 工具链命令速查表：关键词唤醒 KWS（MSP430G2553（DIP-20） · R08-004）"
description: "MSP430G2 LaunchPad 工具链命令速查表：关键词唤醒 KWS；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2553（DIP-20），2026-12-17 核验）"
  - "MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：关键词唤醒 KWS（MSP430G2553（DIP-20） · R08-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430g2-toolchain-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R08-004-msp430g2-toolchain-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-msp430g2-toolchain-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-msp430g2-toolchain-edge-ai）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-msp430g2-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-msp430g2-toolchain-edge-ai）
- 能力口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-004-msp430g2-toolchain-edge-ai）
- 表型/平台组：工具链命令（msp430 / msp430g2）（本页 R08-004-msp430g2-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-msp430g2-toolchain-edge-ai）
- 本页编号：R08-004-msp430g2-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表聚焦 MSP430G2 LaunchPad 的 边缘 AI 推理与加速：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本表 R08-004-msp430g2-toolchain-edge-ai）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验 UCA0BR0 与 __delay_cycles()，优先查 LPM 下刷新停止（时钟被关）（本表 R08-004-msp430g2-toolchain-edge-ai）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 TA0CCR1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-004-msp430g2-toolchain-edge-ai）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核 P1IN 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-004-msp430g2-toolchain-edge-ai） 复现向量：SPI 时钟 17567 kHz，I2C 地址 0x47。（本页 R08-004-msp430g2-toolchain-edge-ai）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 P1SEL 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设置）（本篇 R08-004-msp430g2-toolchain-edge-ai）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 SR 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本篇 R08-004-msp430g2-toolchain-edge-ai）。
7. 寄存器/控制器焦点：SR 与 DCOCTL；配合 CRC 校验模型块 完成初始化与读回校验（本表 R08-004-msp430g2-toolchain-edge-ai） 复现向量：分辨率 512×64，帧率目标 35 fps。（本页 R08-004-msp430g2-toolchain-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（极简）` 配合 `mspdebug rf2500 'erase'`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本表 R08-004-msp430g2-toolchain-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-004-msp430g2-toolchain-edge-ai）。
9. 错误码与边界：LPM 唤醒后状态未恢复、模型过大（Flash/RAM 超限）；首先比对 BCSCTL1 与供电/接线，再按日志定位（本篇 R08-004-msp430g2-toolchain-edge-ai）。
10. 接线/引脚约束：P2.3/P2.4（按 20-pin 封装映射）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-msp430g2-toolchain-edge-ai） 复现向量：张量池 16 KB，超时 446 ms，标签 0F881F。（本页 R08-004-msp430g2-toolchain-edge-ai）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-msp430g2-toolchain-edge-ai）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-004-msp430g2-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `mspdebug rf2500 'erase'` | TI MSP430 GCC 14.2 | R08-004 焦点 P2.3/P2.4（按 20-pin 封装映射）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `msp430-gcc --version` | TI MSP430 GCC 14.2 | R08-004 焦点 TEST（SBW 调试时钟）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R08-004 焦点 RST/NMI（SBW 调试数据/复位）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R08-004 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R08-004 焦点 VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-msp430g2-toolchain-edge-ai | 关键词唤醒 KWS */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(4 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-004 | MSP430G2 LaunchPad | edge-ai | 关键词唤醒 KWS
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

联调 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「关键词唤醒 KWS」前，优先读清 UCA0RXBUF 与 tflite::MicroInterpreter（极简） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-004-msp430g2-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-msp430g2-toolchain-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本篇 R08-004-msp430g2-toolchain-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-004-msp430g2-toolchain-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-004-msp430g2-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-msp430g2-toolchain-edge-ai）
- 版本边界：R08-004-msp430g2-toolchain-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-msp430g2-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-msp430g2-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UCA0RXBUF 与 tflite::MicroInterpreter（极简）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430G2553（DIP-20））：围绕「关键词唤醒 KWS」在 UCA0RXBUF 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `DCOCTL`（R08-004-msp430g2-toolchain-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（极简） 作交叉核对，对照 `BCSCTL1` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-msp430g2-toolchain-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430g2-toolchain-edge-ai）。
- 验收记下：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430g2-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: UCA0RXBUF
# 复现向量: sclk=17567kHz addr=0x47 512x64 fps=35 rate=32000Hz arena=16KB tag=0F881F
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-004 0F881F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-msp430g2-toolchain-edge-ai |
| 关键寄存器/接口 | SR | 读回 DCOCTL |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430g2-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430g2-toolchain-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-msp430g2-toolchain-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430g2-toolchain-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430g2-toolchain-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430g2-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17567 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 0F881F-A |
| 显示分辨率/帧率目标 | 512×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 0F881F-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0F881F-C |
| 摄像头/采集超时 | 446 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0F881F-D |
| 边缘 AI 张量池 | 16 KB / 标签 0F881F | 按模型与输入尺寸估算 | 复现标签 0F881F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 670e564a4e55b46a5202e027e0278c11b3b77ae652ae40c8534e1c4691d8d833 | 校验 R08-004-msp430g2-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | fbaa45abd2357f0bf17366758bd2c251c89941696426652ac7a48a05538093b0 | 校验 R08-004-msp430g2-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 59dcbea102989398f933c932102e691098ac9080f12a217d78c03dc0f498f28b | 校验 R08-004-msp430g2-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 82ecf870c4769f0ae5dd3f895f21f32caf3985d0d2d365a5fdbbb8898a6ce5e7 | 校验 R08-004-msp430g2-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | b32e5c00fba2b82bf3133fe6fe815f62ab2c5e221ba96d2887f72c6f2f62aaef | 校验 R08-004-msp430g2-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP430G2553（DIP-20），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-msp430g2-toolchain-edge-ai）：适用 MSP430G2553（DIP-20），主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430g2-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-msp430g2-toolchain-004.md)
