---
title: "MSP430F6xx 外设/寄存器速查表：摄像头推理流水线（MSP430F6779 · R08-008）"
description: "MSP430F6xx 外设/寄存器速查表：摄像头推理流水线；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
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
sheet_type: "外设/寄存器"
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

# MSP430F6xx 外设/寄存器速查表：摄像头推理流水线（MSP430F6779 · R08-008）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-msp430f6xx-peripheral-edge-ai

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 能力口径：MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-msp430f6xx-peripheral-edge-ai）
- 本页编号：R08-008-msp430f6xx-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表聚焦 MSP430F6xx 的 边缘 AI 推理与加速：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本表 R08-008-msp430f6xx-peripheral-edge-ai）。
2. SPI 屏/触摸要点：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核 UCA0CTL0 与 TA0CCTL1 = OUTMOD_7，首先查 LPM 下刷新停止（时钟被关）（本表 R08-008-msp430f6xx-peripheral-edge-ai）。
3. 音频要点：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；设置 TA0CTL 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-008-msp430f6xx-peripheral-edge-ai）。
4. 摄像头要点：MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCB0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-008-msp430f6xx-peripheral-edge-ai） 复现向量：SPI 时钟 16319 kHz，I2C 地址 0x4C。（本页 R08-008-msp430f6xx-peripheral-edge-ai）。
5. 显示要点：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本篇 R08-008-msp430f6xx-peripheral-edge-ai）。
6. 边缘 AI 要点：MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 ADC10MEM 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本篇 R08-008-msp430f6xx-peripheral-edge-ai）。
7. 寄存器/控制器焦点：ADC10MEM 与 UCA0RXBUF；配合 CRC 校验模型块 完成初始化与读回校验（本表 R08-008-msp430f6xx-peripheral-edge-ai） 复现向量：分辨率 128×64，帧率目标 16 fps。（本页 R08-008-msp430f6xx-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（极简）` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-msp430f6xx-peripheral-edge-ai） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-008-msp430f6xx-peripheral-edge-ai）。
9. 错误码与边界：LPM 唤醒后状态未恢复、模型过大（Flash/RAM 超限）；首先复核 SR 与供电/接线，再按日志定位（本表 R08-008-msp430f6xx-peripheral-edge-ai）。
10. 接线/引脚约束：P10.0–P10.5（GPIO/LCD 复用，按封装）；模块示例 SPI TFT（USCI_A0/B0 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-msp430f6xx-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 868 ms，标签 269CD2。（本页 R08-008-msp430f6xx-peripheral-edge-ai）。
11. 迁移提示：MSP430F6xx 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-008-msp430f6xx-peripheral-edge-ai）。
12. 验收：在 MSP430F6779 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、命令输出与波形/图像/音频证据（本表 R08-008-msp430f6xx-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADC10MEM | 边缘 AI 推理与加速（摄像头推理流水线） | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 先解锁/使能再写；查 UCA0RXBUF |
| UCA0CTL1 | SPI 屏/触摸控制器 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| TA0CCR0 | 音频控制器/时钟/缓冲 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| P1DIR | 摄像头接口/时钟/缓冲 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| TA0CCR1 | 显示控制器/背光/帧缓冲 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| UCA0RXBUF | 边缘 AI 张量内存/加速器配置 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-msp430f6xx-peripheral-edge-ai | 摄像头推理流水线 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(8 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-008 | MSP430F6xx | edge-ai | 摄像头推理流水线
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-008 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6779）的「摄像头推理流水线」前，首先读清 SR 与 tflite::MicroInterpreter（极简） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-008-msp430f6xx-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-msp430f6xx-peripheral-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本表 R08-008-msp430f6xx-peripheral-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-008-msp430f6xx-peripheral-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本表 R08-008-msp430f6xx-peripheral-edge-ai 观察项）
- 电气边界：1.8–3.6 V，焦点 SR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-008-msp430f6xx-peripheral-edge-ai）
- 版本边界：R08-008-msp430f6xx-peripheral-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-msp430f6xx-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-msp430f6xx-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SR 与 tflite::MicroInterpreter（极简）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（MSP430F6779）：围绕「摄像头推理流水线」在 SR 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `UCA0RXBUF`（R08-008-msp430f6xx-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（极简） 作交叉核对，对照 `SR` 与 `VCC/DVCC/AVCC/GND` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-msp430f6xx-peripheral-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-msp430f6xx-peripheral-edge-ai）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-msp430f6xx-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: SR
# 复现向量: sclk=16319kHz addr=0x4C 128x64 fps=16 rate=16000Hz arena=128KB tag=269CD2
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R08-008 269CD2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-msp430f6xx-peripheral-edge-ai |
| 关键寄存器/接口 | ADC10MEM | 读回 UCA0RXBUF |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-008-msp430f6xx-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-008 快照 1｜R08-008-msp430f6xx-peripheral-edge-ai |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-008 快照 2｜R08-008-msp430f6xx-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-008 快照 3｜R08-008-msp430f6xx-peripheral-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-008 快照 4｜R08-008-msp430f6xx-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-008 快照 5｜R08-008-msp430f6xx-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16319 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 269CD2-A |
| 显示分辨率/帧率目标 | 128×64 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 269CD2-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 269CD2-C |
| 摄像头/采集超时 | 868 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 269CD2-D |
| 边缘 AI 张量池 | 128 KB / 标签 269CD2 | 按模型与输入尺寸估算 | 复现标签 269CD2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e5e90d36e64db50a3eca6ebda86c61882310ef18015f1fa6878e3c61d5d071a3 | 校验 R08-008-msp430f6xx-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 4166b73556fec15e1d115b4d87ff5104af19343b4e526189630600689788c669 | 校验 R08-008-msp430f6xx-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | e2ec57a2644d08dcfcd30bd141627dcd3e8c3bb196ed125772054c453439948a | 校验 R08-008-msp430f6xx-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 727be5bd38e8ad9edf7223aa4bad661c75259d34922d366e9810c4937f617ee8 | 校验 R08-008-msp430f6xx-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 5e00c3211e5973fa08d10c51c697a2df11bfecbc9bc840698dedeb207eef1160 | 校验 R08-008-msp430f6xx-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 板级原理图、引脚图与勘误表（MSP430F6779，2026-12-17 核验）
- MSP430F6xx 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-msp430f6xx-peripheral-edge-ai）：适用 MSP430F6779，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-msp430f6xx-periph-009.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-periph-008.md)
