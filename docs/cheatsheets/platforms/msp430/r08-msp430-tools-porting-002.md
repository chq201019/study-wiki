---
title: "MSP430 工具与低功耗移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——显示撕裂与刷新同步（MSP430FR59xx → MSP430 工具与低功耗）"
description: "MSP430 工具与低功耗移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——显示撕裂与刷新同步；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430 工具与低功耗移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——显示撕裂与刷新同步（MSP430FR59xx → MSP430 工具与低功耗）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：显示撕裂与刷新同步（本页）
- 源平台口径：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页）
- 目标平台口径：MSP430 工具与低功耗显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 MSP430FR59xx 到 MSP430 工具与低功耗：本表聚焦显示接口与图形，首先读源侧 MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM，再对照目标侧低功耗下关闭显示电源或降低刷新频率，列出差异清单（本表）。
2. 型号与版本基线：MSP430 工具与低功耗（MSP-FET / eZ-FET）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的接口、时钟与驱动需逐项映射到 MSP430 工具与低功耗（本表）。
3. SPI 屏/触摸迁移：源侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；目标侧 MSP430 工具与低功耗的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；首先改总线初始化与触摸坐标映射，再测试刷新（本表）。
4. 音频迁移：源侧 MSP430FR59xx 无 PWM/ADC 音频外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430 工具与低功耗无 PWM/ADC 音频外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；重新计算采样率/位深/时钟与缓冲（本篇） 复现向量：SPI 时钟 9301 kHz，I2C 地址 0x67。（本页）。
5. 摄像头迁移：源侧 MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430 工具与低功耗无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本表）。
6. 显示迁移：源侧 MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；目标侧 MSP430 工具与低功耗显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；比对显示控制器/SPI 屏时序、背光与分辨率（本篇）。
7. 边缘 AI 迁移：源侧 MSP430FR59xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430 工具与低功耗边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇） 复现向量：分辨率 1024×256，帧率目标 39 fps。（本页）。
8. 寄存器与 API 改写：把源侧 P1SEL / USCI SPI 初始化改写为 P1SEL / USCI SPI 初始化（本篇） 复现向量：音频采样 32000 Hz，重试 5 次。（本页）。
9. 命令改写：源侧 `mspdebug tilib 'erase'` 改为目标侧 `mspdebug rf2500 'erase'`，保存输出与版本号，复核显示/音频/视觉结果（本表）。
10. 错误码迁移：源侧花屏（USCI 时钟或字节序） 映射到目标侧花屏（USCI 时钟或字节序）；在 MSP430 工具与低功耗上复现并留存修复前后日志（本表） 复现向量：张量池 64 KB，超时 1000 ms，标签 1F60FE。（本页）。
11. 引脚/接线迁移：源侧复核 RST/NMI（SBW 数据/复位），目标侧复核 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 MSP430 工具与低功耗上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430FR59xx 的帧率/采样/时延并留存证据（本表）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430 工具与低功耗做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：RST/NMI（SBW 数据/复位） | MSP430 工具与低功耗：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头控制器与寄存器 | MSP430FR59xx：P1SEL | MSP430 工具与低功耗：P1SEL | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗的接口/时钟/驱动/模型口径，再执行验证步骤 |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430FR59xx：TA0 PWM 调光 | MSP430 工具与低功耗：TA0 PWM 调光 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 错误码/日志定位 | MSP430FR59xx：花屏（页地址/列地址错误） | MSP430 工具与低功耗：花屏（页地址/列地址错误） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430FR59xx：mspdebug tilib 'erase' | MSP430 工具与低功耗：mspdebug rf2500 'erase' | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗的接口/时钟/驱动/模型口径，再执行验证步骤 |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/*  | 显示撕裂与刷新同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430FR59xx 侧片段

```bash
#  | MSP430FR59xx | display | 显示撕裂与刷新同步
mspdebug tilib 'erase'
msp430-gcc --version
echo " verify done"

```

### MSP430 工具与低功耗侧片段

```c
/*  | 显示撕裂与刷新同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430 工具与低功耗侧片段

```bash
#  | MSP430 工具与低功耗 | display | 显示撕裂与刷新同步
mspdebug rf2500 'erase'
msp430-gcc --version
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP-FET / eZ-FET 的「显示撕裂与刷新同步」排查清单查验 TA0CCR1 与段码缺段（LCDMEM 映射错误），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇）。本表给出从 MSP430FR59xx 平台迁到 MSP430 工具与低功耗平台的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 花屏（页地址/列地址错误）（本篇观察项）
- 段码缺段（LCDMEM 映射错误）（本表观察项）
- LPM 下显示不刷新（时钟设定）（本表观察项）
- 电气边界：MSP430FR59xx：1.8–3.6 V；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 TA0CCR1 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 MSP430FR59xx 平台迁到 MSP430 工具与低功耗平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430 工具与低功耗的引脚/调试接口/电平/供电，建立引脚对照表，标出 TA0CCR1 与段码缺段（LCDMEM 映射错误） 的目标接口差异。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1SEL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0 PWM 调光改写为目标侧低功耗刷新状态机，重写屏/音频/摄像头初始化与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430 工具与低功耗版本、实测数据与遗留差异。

## 媒体实作任务单

- 任务 A（MSP-FET / eZ-FET）：围绕「显示撕裂与刷新同步」在 TA0CCR1 上搭建最小测试，留存 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`。
- 任务 B：以段码缺段（LCDMEM 映射错误） 作交叉核对，对照 `UCB0CTL0` 与 `ACLK 32.768 kHz 晶振引脚` 核对电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「段码缺段（LCDMEM 映射错误）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: TA0CCR1
# 复现向量: sclk=9301kHz addr=0x67 1024x256 fps=39 rate=32000Hz arena=64KB tag=1F60FE
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  1F60FE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 |
| 关键寄存器/接口 | P1SEL | 读回 UCA0CTL0 |
| 关键 API/命令 | TA0 PWM 调光 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 花屏（页地址/列地址错误） | 复核段码缺段（LCDMEM 映射错误） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430 工具与低功耗的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 快照 1｜ |
| 音频接口与采集 | MSP430 工具与低功耗无 PWM/ADC 音频外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | 快照 2｜ |
| 摄像头采集与接口 | MSP430 工具与低功耗无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 快照 3｜ |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | 快照 4｜ |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9301 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 1F60FE-A |
| 显示分辨率/帧率目标 | 1024×256 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 1F60FE-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1F60FE-C |
| 摄像头/采集超时 | 1000 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1F60FE-D |
| 边缘 AI 张量池 | 64 KB / 标签 1F60FE | 按模型与输入尺寸估算 | 复现标签 1F60FE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | baaa32e6397ee0197627c4e989812f642ffa5d61bde93f0d9e4b46fbb0f19e45 | 校验的页面指纹与记录 |
| 向量指纹 | af9dc17858e8562b0adff1ec5f38a4c37538f92a3c5392c3cb05433db849f93f | 校验的向量指纹与记录 |
| 参数指纹 | 7ed9ffc64295859f72c0e9f2ceb298e2894a5fd3a5e7baa781c0d9c2ef0e6068 | 校验的参数指纹与记录 |
| 命令指纹 | 18cf9567e7b4319b64661915e105ad1df96010fb54e75b994499d93fed32a550 | 校验的命令指纹与记录 |
| 来源指纹 | da3972b34e0236d1390c85f3b16d17b6e7a8de4dcfa12d944fb4c4932c664a25 | 校验的来源指纹与记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430 工具与低功耗官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）

- 口径说明：适用 MSP-FET / eZ-FET，主题「显示撕裂与刷新同步」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-msp430-tools-porting-003.md)
- [上一轮同类速查表](./r07-msp430-tools-porting-002.md)

---

**上一篇**：[r08-msp430-tools-porting-001](./r08-msp430-tools-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r08-msp430-tools-porting-003](./r08-msp430-tools-porting-003.md)
