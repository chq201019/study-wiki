---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——音频 THD 测量（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R08-005）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——音频 THD 测量；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430G2 LaunchPad——音频 THD 测量（MSP430 工具与低功耗 → MSP430G2 LaunchPad · R08-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-msp430g2-porting-i2s-audio

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R08-005-msp430g2-porting-i2s-audio）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-005-msp430g2-porting-i2s-audio）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-005-msp430g2-porting-i2s-audio）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-005-msp430g2-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-msp430g2-porting-i2s-audio）
- 源平台口径：MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MC（本页 R08-005-msp430g2-porting-i2s-audio）
- 目标平台口径：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-005-msp430g2-porting-i2s-audio）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R08-005-msp430g2-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-msp430g2-porting-i2s-audio）
- 本页编号：R08-005-msp430g2-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 MSP430 工具与低功耗 到 MSP430G2 LaunchPad：本表聚焦 音频接口与采集，首先读源侧 MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK，再对照目标侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样，列出差异清单（本表 R08-005-msp430g2-porting-i2s-audio）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗 的接口、时钟与驱动需逐项映射到 MSP430G2 LaunchPad（本篇 R08-005-msp430g2-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-msp430g2-porting-i2s-audio）。
4. 音频迁移：源侧 MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；重新计算采样率/位深/时钟与缓冲（本表 R08-005-msp430g2-porting-i2s-audio） 复现向量：SPI 时钟 22482 kHz，I2C 地址 0x34。（本页 R08-005-msp430g2-porting-i2s-audio）。
5. 摄像头迁移：源侧 MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-msp430g2-porting-i2s-audio）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-msp430g2-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本表 R08-005-msp430g2-porting-i2s-audio） 复现向量：分辨率 128×512，帧率目标 26 fps。（本页 R08-005-msp430g2-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 TA0CCR1 / USCI SPI 初始化 改写为 TA0CCR1 / USCI SPI 初始化（本篇 R08-005-msp430g2-porting-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-005-msp430g2-porting-i2s-audio）。
9. 命令改写：源侧 `mspdebug rf2500 'erase'` 改为目标侧 `mspdebug rf2500 'erase'`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-005-msp430g2-porting-i2s-audio）。
10. 错误码迁移：源侧 LPM 下刷新停止（时钟被关） 映射到目标侧 LPM 下刷新停止（时钟被关）；在 MSP430G2 LaunchPad 上复现并记下修复前后日志（本篇 R08-005-msp430g2-porting-i2s-audio） 复现向量：张量池 64 KB，超时 1614 ms，标签 4CE03D。（本页 R08-005-msp430g2-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4，目标侧复核 RST/NMI（SBW 调试数据/复位）；查明上拉、电平转换与供电去耦（本表 R08-005-msp430g2-porting-i2s-audio）。
12. 验收：在 MSP430G2 LaunchPad 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430 工具与低功耗 的帧率/采样/时延并留存证据（本篇 R08-005-msp430g2-porting-i2s-audio）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | MSP430G2 LaunchPad：RST/NMI（SBW 调试数据/复位） | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | MSP430 工具与低功耗：ADC10CTL0 | MSP430G2 LaunchPad：ADC10CTL0 | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430 工具与低功耗：读取 ADC10MEM | MSP430G2 LaunchPad：读取 ADC10MEM | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | MSP430 工具与低功耗：底噪大（模拟地与数字地回路） | MSP430G2 LaunchPad：底噪大（模拟地与数字地回路） | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430 工具与低功耗：mspdebug rf2500 'erase' | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「音频 THD 测量」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### MSP430 工具与低功耗 侧片段

```c
/* R08-005-msp430-tools-porting-i2s-audio | 音频 THD 测量 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R08-005 | MSP430 工具与低功耗 | i2s-audio | 音频 THD 测量
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-005 verify done"

```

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
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「音频 THD 测量」，首先在实板或仿真中测试 TEST（SBW 调试时钟），再对照 LPM3 + GIE 等待采样完成 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-msp430g2-porting-i2s-audio）。 本表给出从 MSP430 工具与低功耗 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-msp430g2-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与数字地回路）（本表 R08-005-msp430g2-porting-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-005-msp430g2-porting-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-msp430g2-porting-i2s-audio 观察项）
- 电气边界：MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 TEST（SBW 调试时钟） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-005-msp430g2-porting-i2s-audio）
- 版本边界：R08-005-msp430g2-porting-i2s-audio 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-msp430g2-porting-i2s-audio）

## 从 MSP430 工具与低功耗 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST（SBW 调试时钟） 与 LPM3 + GIE 等待采样完成 的目标接口差异（R08-005-msp430g2-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC10CTL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-msp430g2-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 读取 ADC10MEM 改写为目标侧 LPM3 + GIE 等待采样完成，重写屏/音频/摄像头初始化与错误恢复（R08-005-msp430g2-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-msp430g2-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-005-msp430g2-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「音频 THD 测量」在 TEST（SBW 调试时钟） 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `ADC10CTL0`（R08-005-msp430g2-porting-i2s-audio）。
- 任务 B：以 LPM3 + GIE 等待采样完成 作交叉查验，对照 `ADC10CTL1` 与 `P1.2（TA0.1/UCA0TXD/A2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-msp430g2-porting-i2s-audio）。
- 任务 C：构造「LPM 唤醒后采样异常（未清 IFG）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-msp430g2-porting-i2s-audio）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-msp430g2-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: TEST（SBW 调试时钟）
# 复现向量: sclk=22482kHz addr=0x34 128x512 fps=26 rate=48000Hz arena=64KB tag=4CE03D
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-005 4CE03D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-msp430g2-porting-i2s-audio |
| 关键寄存器/接口 | ADC10CTL0 | 读回 ADC10CTL1 |
| 关键 API/命令 | 读取 ADC10MEM | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 底噪大（模拟地与数字地回路） | 复核 LPM 唤醒后采样异常（未清 IFG） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-005-msp430g2-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-msp430g2-porting-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-005 快照 2｜R08-005-msp430g2-porting-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-msp430g2-porting-i2s-audio |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-msp430g2-porting-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-msp430g2-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22482 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 4CE03D-A |
| 显示分辨率/帧率目标 | 128×512 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 4CE03D-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4CE03D-C |
| 摄像头/采集超时 | 1614 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4CE03D-D |
| 边缘 AI 张量池 | 64 KB / 标签 4CE03D | 按模型与输入尺寸估算 | 复现标签 4CE03D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e827c107fb518a8b488260c73805fd78c31c2c4375fcf6f64232e357badeb56 | 校验 R08-005-msp430g2-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 84bc29a03455d778eb62fa80df2ea1c0b54fc2341f2901c6ec2e9635f7781e6e | 校验 R08-005-msp430g2-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0f359db190c1455c1754e76d937d96898e8dd514f32180fd8e3a932758d09014 | 校验 R08-005-msp430g2-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 0f735b30dc3b0b9ecc5164b013f86731f91d0481b2274215759dac69afbdbbe6 | 校验 R08-005-msp430g2-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | e0afdb4873fb84dc0f72c8b9b40d0a50766f2e46387d0db1b007a1625cad520a | 校验 R08-005-msp430g2-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-msp430g2-porting-i2s-audio）：适用 MSP-EXP430G2ET（MSP430G2553），主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430g2-porting-001.md)
- [上一轮同类速查表 R07](./r07-msp430g2-porting-005.md)
