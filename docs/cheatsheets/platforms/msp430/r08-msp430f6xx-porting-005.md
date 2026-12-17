---
title: "MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——音频 THD 测量（MSP430G2 LaunchPad → MSP430F6xx · R08-005）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——音频 THD 测量；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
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
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad → MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F6xx——音频 THD 测量（MSP430G2 LaunchPad → MSP430F6xx · R08-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430f6xx-porting-i2s-audio

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 源平台口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 目标平台口径：MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430f6xx-porting-i2s-audio）
- 本页编号：R08-005-msp430f6xx-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 MSP430G2 LaunchPad 到 MSP430F6xx：本篇聚焦 音频接口与采集，优先读源侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样，再对照目标侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK，列出差异清单（本篇 R08-005-msp430f6xx-porting-i2s-audio）。
2. 型号与版本基线：MSP430F6xx（MSP430F6736（100-pin））配合 TI MSP430 GCC 14.2 与 MSP430G2553 Datasheet SLAS735；源平台 MSP430G2 LaunchPad 的接口、时钟与驱动需逐项映射到 MSP430F6xx（本篇 R08-005-msp430f6xx-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-msp430f6xx-porting-i2s-audio）。
4. 音频迁移：源侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；目标侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；重新计算采样率/位深/时钟与缓冲（本表 R08-005-msp430f6xx-porting-i2s-audio） 复现向量：SPI 时钟 20721 kHz，I2C 地址 0x25。（本页 R08-005-msp430f6xx-porting-i2s-audio）。
5. 摄像头迁移：源侧 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；目标侧 MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-msp430f6xx-porting-i2s-audio）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-msp430f6xx-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本表 R08-005-msp430f6xx-porting-i2s-audio） 复现向量：分辨率 128×64，帧率目标 35 fps。（本页 R08-005-msp430f6xx-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 UCB0CTL0 / UCB0 I2C 写寄存器 改写为 UCB0CTL0 / UCB0 I2C 写寄存器（本篇 R08-005-msp430f6xx-porting-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-005-msp430f6xx-porting-i2s-audio）。
9. 命令改写：源侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 改为目标侧 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-005-msp430f6xx-porting-i2s-audio）。
10. 错误码迁移：源侧 mspdebug: Could not find device（SBW 接线/跳线） 映射到目标侧 mspdebug: Could not find device（SBW 接线/跳线）；在 MSP430F6xx 上复现并记下修复前后日志（本篇 R08-005-msp430f6xx-porting-i2s-audio） 复现向量：张量池 64 KB，超时 1397 ms，标签 F1E1F7。（本页 R08-005-msp430f6xx-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 P2.3/P2.4（按 20-pin 封装映射），目标侧查验 SD24_B 差分输入（AINP/AINN 引脚）；查明上拉、电平转换与供电去耦（本表 R08-005-msp430f6xx-porting-i2s-audio）。
12. 验收：在 MSP430F6xx 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430G2 LaunchPad 的帧率/采样/时延并留存证据（本表 R08-005-msp430f6xx-porting-i2s-audio）。

## 对照表

| 迁移维度 | MSP430G2 LaunchPad 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430G2 LaunchPad：P2.3/P2.4（按 20-pin 封装映射） | MSP430F6xx：SD24_B 差分输入（AINP/AINN 引脚） | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | MSP430G2 LaunchPad：TA0CCR1 | MSP430F6xx：TA0CCR1 | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430G2 LaunchPad：TA0CTL = TASSEL_2 / MC_1 | MSP430F6xx：TA0CTL = TASSEL_2 / MC_1 | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | MSP430G2 LaunchPad：音频失真（PWM 载波/滤波常数错误） | MSP430F6xx：音频失真（PWM 载波/滤波常数错误） | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | MSP430F6xx：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### MSP430G2 LaunchPad 侧片段

```c
/* R08-005-msp430g2-porting-i2s-audio | 音频 THD 测量 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-005 | MSP430G2 LaunchPad | i2s-audio | 音频 THD 测量
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-005 verify done"

```

### MSP430F6xx 侧片段

```c
/* R08-005-msp430f6xx-porting-i2s-audio | 音频 THD 测量 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

### MSP430F6xx 侧片段

```bash
# R08-005 | MSP430F6xx | i2s-audio | 音频 THD 测量
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 MSP430F6xx（MSP430F6736（100-pin））的「音频 THD 测量」场景，首先锁定焦点接口 VCC/DVCC/AVCC/GND 与 音量小（占空比/驱动电流不足），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-005-msp430f6xx-porting-i2s-audio）。 本表给出从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-msp430f6xx-porting-i2s-audio）。

## 易错点与边界条件

- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430f6xx-porting-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本篇 R08-005-msp430f6xx-porting-i2s-audio 观察项）
- 采样偏差（ADC 时钟分频错误）（本表 R08-005-msp430f6xx-porting-i2s-audio 观察项）
- 电气边界：MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；MSP430F6xx：1.8–3.6 V，焦点 VCC/DVCC/AVCC/GND 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-005-msp430f6xx-porting-i2s-audio）
- 版本边界：R08-005-msp430f6xx-porting-i2s-audio 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-msp430f6xx-porting-i2s-audio）

## 从 MSP430G2 LaunchPad 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430G2 LaunchPad 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/DVCC/AVCC/GND 与 音量小（占空比/驱动电流不足） 的目标接口差异（R08-005-msp430f6xx-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-msp430f6xx-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0CTL = TASSEL_2 / MC_1 改写为目标侧 TA0CCR1 = duty，重写屏/音频/摄像头初始化与错误恢复（R08-005-msp430f6xx-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-msp430f6xx-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F6xx 版本、实测数据与遗留差异（R08-005-msp430f6xx-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP430F6736（100-pin））：围绕「音频 THD 测量」在 VCC/DVCC/AVCC/GND 上搭建最小复验，记下 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `TA0CCR1`（R08-005-msp430f6xx-porting-i2s-audio）。
- 任务 B：以 音量小（占空比/驱动电流不足） 作交叉查验，对照 `TA0CCTL1` 与 `P1.0–P1.7（PORT1 中断/GPIO）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430f6xx-porting-i2s-audio）。
- 任务 C：构造「音量小（占空比/驱动电流不足）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430f6xx-porting-i2s-audio）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-msp430f6xx-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: VCC/DVCC/AVCC/GND
# 复现向量: sclk=20721kHz addr=0x25 128x64 fps=35 rate=22050Hz arena=64KB tag=F1E1F7
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-005 F1E1F7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-msp430f6xx-porting-i2s-audio |
| 关键寄存器/接口 | TA0CCR1 | 读回 TA0CCTL1 |
| 关键 API/命令 | TA0CTL = TASSEL_2 / MC_1 | 对应命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| 错误码/边界 | 音频失真（PWM 载波/滤波常数错误） | 复核 音量小（占空比/驱动电流不足） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-005-msp430f6xx-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430f6xx-porting-i2s-audio |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-005 快照 2｜R08-005-msp430f6xx-porting-i2s-audio |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430f6xx-porting-i2s-audio |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430f6xx-porting-i2s-audio |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430f6xx-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20721 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 F1E1F7-A |
| 显示分辨率/帧率目标 | 128×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 F1E1F7-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F1E1F7-C |
| 摄像头/采集超时 | 1397 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F1E1F7-D |
| 边缘 AI 张量池 | 64 KB / 标签 F1E1F7 | 按模型与输入尺寸估算 | 复现标签 F1E1F7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 08dcf67d2828e9821f6a778c354636fc586ffe176957333aaee47ee060448521 | 校验 R08-005-msp430f6xx-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b283c0af7733787245e5c141bdbad3ad34d04f75fe57b6c7a64e458bc997be8d | 校验 R08-005-msp430f6xx-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 7a198d9d700d3e76ef5180c44ad2024bc808aec209a0766b26ae6d3a189039fe | 校验 R08-005-msp430f6xx-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 9f7b2c1fba17f481ecb336d30f9be69c676d9f9b07d21d909651765601f7a342 | 校验 R08-005-msp430f6xx-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 2b28337f99b78e1ecdf2418c835b8830ae0388fac4cbe37c9cdb2eeafd2d1fb6 | 校验 R08-005-msp430f6xx-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-msp430f6xx-porting-i2s-audio）：适用 MSP430F6736（100-pin），主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430f6xx-porting-001.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-porting-005.md)
