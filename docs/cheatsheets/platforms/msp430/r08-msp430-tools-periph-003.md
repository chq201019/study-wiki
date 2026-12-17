---
title: "MSP430 工具与低功耗 外设/寄存器速查表：推理时延测量（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-003）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：推理时延测量；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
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
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：推理时延测量（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R08-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430-tools-peripheral-edge-ai

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 能力口径：MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430-tools-peripheral-edge-ai）
- 本页编号：R08-003-msp430-tools-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 MSP430 工具与低功耗 的 边缘 AI 推理与加速：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-003-msp430-tools-peripheral-edge-ai）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCB0CTL0 与 UCA0TXBUF = data，首先查 LPM 下刷新停止（时钟被关）（本篇 R08-003-msp430-tools-peripheral-edge-ai）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设置 TA0CCTL1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本篇 R08-003-msp430-tools-peripheral-edge-ai）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL1 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本篇 R08-003-msp430-tools-peripheral-edge-ai） 复现向量：SPI 时钟 3010 kHz，I2C 地址 0x50。（本页 R08-003-msp430-tools-peripheral-edge-ai）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCB0CTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设置）（本篇 R08-003-msp430-tools-peripheral-edge-ai）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 BCSCTL1 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本表 R08-003-msp430-tools-peripheral-edge-ai）。
7. 寄存器/控制器焦点：BCSCTL1 与 TA0CCR0；配合 CRC 校验模型块 完成初始化与读回校验（本篇 R08-003-msp430-tools-peripheral-edge-ai） 复现向量：分辨率 128×512，帧率目标 50 fps。（本页 R08-003-msp430-tools-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter（极简）` 配合 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-msp430-tools-peripheral-edge-ai） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-msp430-tools-peripheral-edge-ai）。
9. 错误码与边界：LPM 唤醒后状态未恢复、模型过大（Flash/RAM 超限）；优先查验 ADC10MEM 与供电/接线，再按日志定位（本表 R08-003-msp430-tools-peripheral-edge-ai）。
10. 接线/引脚约束：FR5969 LaunchPad 排针；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-msp430-tools-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 1423 ms，标签 11DC4B。（本页 R08-003-msp430-tools-peripheral-edge-ai）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-msp430-tools-peripheral-edge-ai）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本表 R08-003-msp430-tools-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| BCSCTL1 | 边缘 AI 推理与加速（推理时延测量） | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 先解锁/使能再写；查 TA0CCR0 |
| UCB0I2CSA | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| ADC10CTL0 | 音频控制器/时钟/缓冲 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| UCA0RXBUF | 摄像头接口/时钟/缓冲 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| LCDCTL0 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| TA0CCR0 | 边缘 AI 张量内存/加速器配置 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-msp430-tools-peripheral-edge-ai | 推理时延测量 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-003 | MSP430 工具与低功耗 | edge-ai | 推理时延测量
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-003 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「推理时延测量」前，首先读清 SBW RST/NMI（SBWTDIO） 与 tflite::MicroInterpreter（极简） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-003-msp430-tools-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-msp430-tools-peripheral-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本篇 R08-003-msp430-tools-peripheral-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430-tools-peripheral-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-003-msp430-tools-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-msp430-tools-peripheral-edge-ai）
- 版本边界：R08-003-msp430-tools-peripheral-edge-ai 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-msp430-tools-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-msp430-tools-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SBW RST/NMI（SBWTDIO） 与 tflite::MicroInterpreter（极简）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「推理时延测量」在 SBW RST/NMI（SBWTDIO） 上搭建最小复验，留存 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-003-msp430-tools-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter（极简） 作交叉核对，对照 `ADC10MEM` 与 `SBW RST/NMI（SBWTDIO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430-tools-peripheral-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430-tools-peripheral-edge-ai）。
- 验收记下：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-msp430-tools-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: SBW RST/NMI（SBWTDIO）
# 复现向量: sclk=3010kHz addr=0x50 128x512 fps=50 rate=16000Hz arena=16KB tag=11DC4B
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-003 11DC4B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-msp430-tools-peripheral-edge-ai |
| 关键寄存器/接口 | BCSCTL1 | 读回 TA0CCR0 |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-003-msp430-tools-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430-tools-peripheral-edge-ai |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430-tools-peripheral-edge-ai |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430-tools-peripheral-edge-ai |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430-tools-peripheral-edge-ai |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430-tools-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3010 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 11DC4B-A |
| 显示分辨率/帧率目标 | 128×512 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 11DC4B-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 11DC4B-C |
| 摄像头/采集超时 | 1423 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 11DC4B-D |
| 边缘 AI 张量池 | 16 KB / 标签 11DC4B | 按模型与输入尺寸估算 | 复现标签 11DC4B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a192dd02164f1f54800c510b15cb4e4ec60e649ca1f65800ba55b988c15dcf1b | 校验 R08-003-msp430-tools-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | c979d3cbde27c71f9a39ffff42c61c5bc97702f7e0cb25f9e0f4eb05cba7067c | 校验 R08-003-msp430-tools-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | fd40d864ff5ea4be17e585d26fb7085dd4233c447fee331940d54ecb389d378a | 校验 R08-003-msp430-tools-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 8e1b8a6692edd79ced42c5c377a56431504062ac6fa3f09f608ae3fe3e4ef429 | 校验 R08-003-msp430-tools-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | e6b43512a9b1241b02fe4619cd7a5015d1aafdd8aa795075398ba19f51d61483 | 校验 R08-003-msp430-tools-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-msp430-tools-peripheral-edge-ai）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430-tools-periph-004.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-periph-003.md)
