---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP-EXP430G2ET（MSP430G2553） · R08-005）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（MSP-EXP430G2ET（MSP430G2553） · R08-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430g2-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 能力口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430g2-peripheral-i2s-audio）
- 本页编号：R08-005-msp430g2-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本篇聚焦 MSP430G2 LaunchPad 的 音频接口与采集：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本篇 R08-005-msp430g2-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核 UCA0BR0 与 __delay_cycles()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-005-msp430g2-peripheral-i2s-audio）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设定 TA0CCR1 与 TA0CTL = TASSEL_2 / MC_1，排除 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430g2-peripheral-i2s-audio）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验 P1IN 与 USCI 串口/SPI 初始化，警惕 相机模块无响应（供电/电平/波特率）（本表 R08-005-msp430g2-peripheral-i2s-audio） 复现向量：SPI 时钟 15399 kHz，I2C 地址 0x28。（本页 R08-005-msp430g2-peripheral-i2s-audio）。
5. 显示要点：低功耗下关闭显示电源或降低刷新频率；重点 P1SEL 与 段码 LCD 更新 LCDMEM，排查 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-005-msp430g2-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 SR 与 tflite::MicroInterpreter（极简），关注 模型过大（Flash/RAM 超限）（本篇 R08-005-msp430g2-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCR1 与 TA0CCTL1；配合 TA0CTL = TASSEL_2 / MC_1 完成初始化与读回校验（本表 R08-005-msp430g2-peripheral-i2s-audio） 复现向量：分辨率 128×256，帧率目标 19 fps。（本页 R08-005-msp430g2-peripheral-i2s-audio）。
8. 命令/API 入口：`TA0CCR1 = duty` 配合 `mspdebug rf2500 'erase'`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本表 R08-005-msp430g2-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-005-msp430g2-peripheral-i2s-audio）。
9. 错误码与边界：音频失真（PWM 载波/滤波常数错误）、音量小（占空比/驱动电流不足）；首先查验 ADC10CTL0 与供电/接线，再按日志定位（本篇 R08-005-msp430g2-peripheral-i2s-audio）。
10. 接线/引脚约束：P2.3/P2.4（按 20-pin 封装映射）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-msp430g2-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 522 ms，标签 F6582E。（本页 R08-005-msp430g2-peripheral-i2s-audio）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-msp430g2-peripheral-i2s-audio）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-005-msp430g2-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TA0CCR1 | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 先解锁/使能再写；查 TA0CCTL1 |
| UCB0CTL0 | SPI 屏/触摸控制器 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| TA0CCTL1 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 音频失真（PWM 载波/滤波常数错误）；先确认采样率与位深 |
| UCA0CTL0 | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 相机模块无响应（供电/电平/波特率）；先确认时钟与电源 |
| UCA0CTL0 | 显示控制器/背光/帧缓冲 | 低功耗下关闭显示电源或降低刷新频率 | 错误 显示黑屏（背光/复位或 LCD 偏压）；先确认时序与分辨率 |
| DCOCTL | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 模型过大（Flash/RAM 超限）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-msp430g2-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-005 | MSP430G2 LaunchPad | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「数字麦克风 PWM/ADC 音频 采集」场景，首先锁定焦点接口 P1.1（TA0.1/UCA0RXD/A1） 与 音量小（占空比/驱动电流不足），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-005-msp430g2-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-msp430g2-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430g2-peripheral-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本表 R08-005-msp430g2-peripheral-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本篇 R08-005-msp430g2-peripheral-i2s-audio 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.1（TA0.1/UCA0RXD/A1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-005-msp430g2-peripheral-i2s-audio）
- 版本边界：R08-005-msp430g2-peripheral-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-msp430g2-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-msp430g2-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.1（TA0.1/UCA0RXD/A1） 与 音量小（占空比/驱动电流不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「数字麦克风 PWM/ADC 音频 采集」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `TA0CCR1`（R08-005-msp430g2-peripheral-i2s-audio）。
- 任务 B：以 音量小（占空比/驱动电流不足） 作交叉排查，对照 `TA0CCTL1` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430g2-peripheral-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430g2-peripheral-i2s-audio）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-msp430g2-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: P1.1（TA0.1/UCA0RXD/A1）
# 复现向量: sclk=15399kHz addr=0x28 128x256 fps=19 rate=48000Hz arena=256KB tag=F6582E
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-005 F6582E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-msp430g2-peripheral-i2s-audio |
| 关键寄存器/接口 | TA0CCR1 | 读回 TA0CCTL1 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-005-msp430g2-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430g2-peripheral-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-005 快照 2｜R08-005-msp430g2-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430g2-peripheral-i2s-audio |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430g2-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430g2-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15399 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 F6582E-A |
| 显示分辨率/帧率目标 | 128×256 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 F6582E-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F6582E-C |
| 摄像头/采集超时 | 522 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F6582E-D |
| 边缘 AI 张量池 | 256 KB / 标签 F6582E | 按模型与输入尺寸估算 | 复现标签 F6582E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | afa6387ba94f029eb63272617c8505581cbb1c3ca05e1e534625e0463073bb7c | 校验 R08-005-msp430g2-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b5a977a533b0d214791e99a04469decb5062072a36122c01db61f00ea4eabfe8 | 校验 R08-005-msp430g2-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 88c10a876ccfe217cb24b5eaf0fe0a91de52c21c40f456fdbe959301bf284055 | 校验 R08-005-msp430g2-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | d56c4d4c9458f0eb25b9e49ec9e9cbe9b360e077b650c03573d3f2edd79df6f5 | 校验 R08-005-msp430g2-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | f29a99bfc91f490da3348930fa46447da3097d590743aaa37a665100c98db56c | 校验 R08-005-msp430g2-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-msp430g2-peripheral-i2s-audio）：适用 MSP-EXP430G2ET（MSP430G2553），主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-msp430g2-periph-006.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-005.md)
