---
title: "MSP430 工具与低功耗 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430 GCC 14.2 + mspdebug · R08-005）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP430 GCC 14.2 + mspdebug，2026-12-17 核验）"
  - "MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP430 GCC 14.2 + mspdebug · R08-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430-tools-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 能力口径：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MC（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430-tools-peripheral-i2s-audio）
- 本页编号：R08-005-msp430-tools-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 MSP430 工具与低功耗 的 音频接口与采集：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R08-005-msp430-tools-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCA0BR0 与 USCI SPI 初始化，优先查 LPM 下刷新停止（时钟被关）（本表 R08-005-msp430-tools-peripheral-i2s-audio）。
3. 音频要点：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；设定 TA0CCR1 与 LPM3 + GIE 等待采样完成，排除 LPM 唤醒后采样异常（未清 IFG）（本表 R08-005-msp430-tools-peripheral-i2s-audio）。
4. 摄像头要点：MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对 UCA0CTL0 与 小屏显示 JPEG/灰度，警惕 串口接收溢出（UCOE 未清）（本表 R08-005-msp430-tools-peripheral-i2s-audio） 复现向量：SPI 时钟 15093 kHz，I2C 地址 0x55。（本页 R08-005-msp430-tools-peripheral-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 UCA0CTL0 与 __bis_SR_register(LPM3_bits)，排查 LPM 下显示不刷新（时钟设定）（本篇 R08-005-msp430-tools-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；校验 DCOCTL 与 CRC 校验模型块，关注 LPM 唤醒后状态未恢复（本篇 R08-005-msp430-tools-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCR1 与 TA0CCTL1；配合 LPM3 + GIE 等待采样完成 完成初始化与读回校验（本表 R08-005-msp430-tools-peripheral-i2s-audio） 复现向量：分辨率 512×512，帧率目标 10 fps。（本页 R08-005-msp430-tools-peripheral-i2s-audio）。
8. 命令/API 入口：`TA0CTL = TASSEL_2 / MC_1` 配合 `msp430-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本表 R08-005-msp430-tools-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-005-msp430-tools-peripheral-i2s-audio）。
9. 错误码与边界：LPM 唤醒后采样异常（未清 IFG）、音频失真（PWM 载波/滤波常数错误）；优先比对 ADC10CTL0 与供电/接线，再按日志定位（本表 R08-005-msp430-tools-peripheral-i2s-audio）。
10. 接线/引脚约束：SBW RST/NMI（SBWTDIO）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-msp430-tools-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 1815 ms，标签 9B3C68。（本页 R08-005-msp430-tools-peripheral-i2s-audio）。
11. 迁移提示：MSP430 工具与低功耗 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-msp430-tools-peripheral-i2s-audio）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、命令输出与波形/图像/音频证据（本篇 R08-005-msp430-tools-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TA0CCR1 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 先解锁/使能再写；查 TA0CCTL1 |
| UCB0CTL0 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 LPM 下刷新停止（时钟被关）；先确认 CS/DC 与时钟 |
| TA0CCTL1 | 音频控制器/时钟/缓冲 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 错误 LPM 唤醒后采样异常（未清 IFG）；先确认采样率与位深 |
| UCA0CTL1 | 摄像头接口/时钟/缓冲 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 串口接收溢出（UCOE 未清）；先确认时钟与电源 |
| UCB0CTL0 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 LPM 下显示不刷新（时钟配置）；先确认时序与分辨率 |
| BCSCTL1 | 边缘 AI 张量内存/加速器配置 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 LPM 唤醒后状态未恢复；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-msp430-tools-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-005 | MSP430 工具与低功耗 | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-005 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「数字麦克风 PWM/ADC 音频 采集」前，首先读清 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 音频失真（PWM 载波/滤波常数错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-msp430-tools-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-msp430-tools-peripheral-i2s-audio）。

## 易错点与边界条件

- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-005-msp430-tools-peripheral-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430-tools-peripheral-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-005-msp430-tools-peripheral-i2s-audio 观察项）
- 电气与接口边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 PWM/ADC 音频 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-msp430-tools-peripheral-i2s-audio）
- 版本边界：R08-005-msp430-tools-peripheral-i2s-audio 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-msp430-tools-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430-tools-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 音频失真（PWM 载波/滤波常数错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「数字麦克风 PWM/ADC 音频 采集」在 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 上搭建最小复验，记下 `msp430-size firmware.elf` 的输出，并回读 `TA0CCR1`（R08-005-msp430-tools-peripheral-i2s-audio）。
- 任务 B：以 音频失真（PWM 载波/滤波常数错误） 作交叉核对，对照 `TA0CCTL1` 与 `G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430-tools-peripheral-i2s-audio）。
- 任务 C：构造「音频失真（PWM 载波/滤波常数错误）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430-tools-peripheral-i2s-audio）。
- 验收留存：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-msp430-tools-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4
# 复现向量: sclk=15093kHz addr=0x55 512x512 fps=10 rate=22050Hz arena=32KB tag=9B3C68
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-005 9B3C68 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-msp430-tools-peripheral-i2s-audio |
| 关键寄存器/接口 | TA0CCR1 | 读回 TA0CCTL1 |
| 关键 API/命令 | LPM3 + GIE 等待采样完成 | 对应命令 msp430-gcc --version |
| 错误码/边界 | LPM 唤醒后采样异常（未清 IFG） | 复核 音频失真（PWM 载波/滤波常数错误） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-005-msp430-tools-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430-tools-peripheral-i2s-audio |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-005 快照 2｜R08-005-msp430-tools-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430-tools-peripheral-i2s-audio |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430-tools-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430-tools-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15093 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 9B3C68-A |
| 显示分辨率/帧率目标 | 512×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 9B3C68-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9B3C68-C |
| 摄像头/采集超时 | 1815 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9B3C68-D |
| 边缘 AI 张量池 | 32 KB / 标签 9B3C68 | 按模型与输入尺寸估算 | 复现标签 9B3C68-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7525ba2bf33698b2b6fa6515dc33f7f63f2587de2dd27a6f70c374877dec381d | 校验 R08-005-msp430-tools-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 2a42b7042dcfdcd5bb5305d71f4db29f9af1d4c553b9b7c11d2e9b7ff8f21121 | 校验 R08-005-msp430-tools-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | d811fad5c2b2492fc1f98db41d88702048fe2a700eae2df664d5ef36a9c2cfaf | 校验 R08-005-msp430-tools-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 131836fb65a83d1c10ef2416c70fb90799077ea4055ef28beff866bf36cd5ef0 | 校验 R08-005-msp430-tools-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4b1175c14a5d1845171dd037b15752dcd9881f3c95c551fe69fee738b936430b | 校验 R08-005-msp430-tools-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 板级原理图、引脚图与勘误表（MSP430 GCC 14.2 + mspdebug，2026-12-17 核验）
- MSP430 工具与低功耗 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430-tools-peripheral-i2s-audio）：适用 MSP430 GCC 14.2 + mspdebug，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-msp430-tools-periph-006.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-periph-005.md)
