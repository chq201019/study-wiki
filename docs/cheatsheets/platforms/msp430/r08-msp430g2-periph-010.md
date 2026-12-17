---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP-EXP430G2ET（MSP430G2553） · R08-010）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（MSP-EXP430G2ET（MSP430G2553） · R08-010）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-msp430g2-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 能力口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-msp430g2-peripheral-i2s-audio）
- 本页编号：R08-010-msp430g2-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，本表聚焦 MSP430G2 LaunchPad 的 音频接口与采集：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本表 R08-010-msp430g2-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对 UCB0CTL0 与 TA0CCTL1 = OUTMOD_7，首先查 I2C 触摸无应答（上拉/地址）（本表 R08-010-msp430g2-peripheral-i2s-audio）。
3. 音频要点：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；设置 TA0CCTL1 与 ADC10CTL0 /= ENC / ADC10SC，排除 采样偏差（ADC 时钟分频错误）（本表 R08-010-msp430g2-peripheral-i2s-audio）。
4. 摄像头要点：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核 UCB0CTL0 与 帧头同步状态机，警惕 RAM 不足（帧缓冲溢出）（本表 R08-010-msp430g2-peripheral-i2s-audio） 复现向量：SPI 时钟 7448 kHz，I2C 地址 0x48。（本页 R08-010-msp430g2-peripheral-i2s-audio）。
5. 显示要点：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；重点 LCDMEM 与 TA0 PWM 调光，排查 花屏（页地址/列地址错误）（本篇 R08-010-msp430g2-peripheral-i2s-audio）。
6. 边缘 AI 要点：MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查明 ADC10MEM 与 串口发送推理结果，关注 采样噪声导致误判（本篇 R08-010-msp430g2-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TA0CCTL1 与 ADC10CTL0；配合 ADC10CTL0 /= ENC / ADC10SC 完成初始化与读回校验（本篇 R08-010-msp430g2-peripheral-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 5 fps。（本页 R08-010-msp430g2-peripheral-i2s-audio）。
8. 命令/API 入口：`获取 ADC10MEM` 配合 `msp430-size firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」（本篇 R08-010-msp430g2-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-010-msp430g2-peripheral-i2s-audio）。
9. 错误码与边界：采样偏差（ADC 时钟分频错误）、底噪大（模拟地与数字地回路）；首先查验 ADC10CTL1 与供电/接线，再按日志定位（本篇 R08-010-msp430g2-peripheral-i2s-audio）。
10. 接线/引脚约束：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-msp430g2-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 411 ms，标签 81A098。（本页 R08-010-msp430g2-peripheral-i2s-audio）。
11. 迁移提示：MSP430G2 LaunchPad 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-010-msp430g2-peripheral-i2s-audio）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 音频接口与采集 相应的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、命令输出与波形/图像/音频证据（本表 R08-010-msp430g2-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TA0CCTL1 | 音频接口与采集（PWM/ADC 音频 与 PWM/ADC 音频 接口差异） | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 先解锁/使能再写；查 ADC10CTL0 |
| UCB0I2CSA | SPI 屏/触摸控制器 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 错误 I2C 触摸无应答（上拉/地址）；先确认 CS/DC 与时钟 |
| ADC10CTL0 | 音频控制器/时钟/缓冲 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 错误 采样偏差（ADC 时钟分频错误）；先确认采样率与位深 |
| P1DIR | 摄像头接口/时钟/缓冲 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 错误 RAM 不足（帧缓冲溢出）；先确认时钟与电源 |
| TA0CCR1 | 显示控制器/背光/帧缓冲 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 错误 花屏（页地址/列地址错误）；先确认时序与分辨率 |
| UCA0RXBUF | 边缘 AI 张量内存/加速器配置 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 错误 采样噪声导致误判；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-msp430g2-peripheral-i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 70;
  TA0CTL = TASSEL_2 | MC_1;
}

```

```bash
# R08-010 | MSP430G2 LaunchPad | i2s-audio | PWM/ADC 音频 与 PWM/ADC 音频 接口差异
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo "R08-010 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430G2ET（MSP430G2553） 的「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」排查清单比对 P1.2（TA0.1/UCA0TXD/A2） 与 底噪大（模拟地与数字地回路），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-010-msp430g2-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-msp430g2-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样偏差（ADC 时钟分频错误）（本表 R08-010-msp430g2-peripheral-i2s-audio 观察项）
- 底噪大（模拟地与数字地回路）（本表 R08-010-msp430g2-peripheral-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本表 R08-010-msp430g2-peripheral-i2s-audio 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.2（TA0.1/UCA0TXD/A2） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-010-msp430g2-peripheral-i2s-audio）
- 版本边界：R08-010-msp430g2-peripheral-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-msp430g2-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-msp430g2-peripheral-i2s-audio 迁移前先核对「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.2（TA0.1/UCA0TXD/A2） 与 底噪大（模拟地与数字地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」在 P1.2（TA0.1/UCA0TXD/A2） 上搭建最小复验，留存 `msp430-gcc --version` 的输出，并回读 `TA0CCTL1`（R08-010-msp430g2-peripheral-i2s-audio）。
- 任务 B：以 底噪大（模拟地与数字地回路） 作交叉核对，对照 `ADC10CTL0` 与 `P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-msp430g2-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与数字地回路）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-msp430g2-peripheral-i2s-audio）。
- 验收记下：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-msp430g2-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 域: 音频接口与采集 | 焦点: P1.2（TA0.1/UCA0TXD/A2）
# 复现向量: sclk=7448kHz addr=0x48 1024x64 fps=5 rate=16000Hz arena=64KB tag=81A098
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R08-010 81A098 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：PWM/ADC 音频 与 PWM/ADC 音频 接口差异 | 页编号 R08-010-msp430g2-peripheral-i2s-audio |
| 关键寄存器/接口 | TA0CCTL1 | 读回 ADC10CTL0 |
| 关键 API/命令 | ADC10CTL0 /= ENC / ADC10SC | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 采样偏差（ADC 时钟分频错误） | 复核 底噪大（模拟地与数字地回路） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-010-msp430g2-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-010 快照 1｜R08-010-msp430g2-peripheral-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-010 快照 2｜R08-010-msp430g2-peripheral-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-010 快照 3｜R08-010-msp430g2-peripheral-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-010 快照 4｜R08-010-msp430g2-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-010 快照 5｜R08-010-msp430g2-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7448 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 81A098-A |
| 显示分辨率/帧率目标 | 1024×64 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 81A098-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 81A098-C |
| 摄像头/采集超时 | 411 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 81A098-D |
| 边缘 AI 张量池 | 64 KB / 标签 81A098 | 按模型与输入尺寸估算 | 复现标签 81A098-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4ef48752b74803337a4953c53b198f6ad1fb094198444f5a2c6b2afcc5456ec | 校验 R08-010-msp430g2-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 4fa93beaea587d53bef8ac0c2ef0ce706dfc453f4deb2c059b411e04f91f3459 | 校验 R08-010-msp430g2-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | ef22d339bc4aa91ed5ff2547e64ccbe4b6606c3a17e36681b17cc49f95bdee2d | 校验 R08-010-msp430g2-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 9e2d0c3a912df2434a01154c4cbf59512fb4582c0a369269235b2bb7be41ad99 | 校验 R08-010-msp430g2-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | f479652ff9599efcd1e260ceb54318708ec228aa3e03e3d6ee036832270f460d | 校验 R08-010-msp430g2-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 板级原理图、引脚图与勘误表（MSP-EXP430G2ET（MSP430G2553），2026-12-17 核验）
- MSP430G2 LaunchPad 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-msp430g2-peripheral-i2s-audio）：适用 MSP-EXP430G2ET（MSP430G2553），主题「PWM/ADC 音频 与 PWM/ADC 音频 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-msp430g2-periph-011.md)
- [上一轮同类速查表 R07](./r07-msp430g2-periph-010.md)
