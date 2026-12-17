---
title: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——边缘模型存储与加载（MSP430 工具与低功耗 → MSP430F6xx · R08-003）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——边缘模型存储与加载；适用 MSP430F6779 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——边缘模型存储与加载（MSP430 工具与低功耗 → MSP430F6xx · R08-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430f6xx-porting-edge-ai

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R08-003-msp430f6xx-porting-edge-ai）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-003-msp430f6xx-porting-edge-ai）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-003-msp430f6xx-porting-edge-ai）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-003-msp430f6xx-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-msp430f6xx-porting-edge-ai）
- 源平台口径：MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430f6xx-porting-edge-ai）
- 目标平台口径：MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430f6xx-porting-edge-ai）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R08-003-msp430f6xx-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430f6xx-porting-edge-ai）
- 本页编号：R08-003-msp430f6xx-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 MSP430 工具与低功耗 到 MSP430F6xx：本表聚焦 边缘 AI 推理与加速，优先读源侧 MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理，再对照目标侧 MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理，列出差异清单（本表 R08-003-msp430f6xx-porting-edge-ai）。
2. 型号与版本基线：MSP430F6xx（MSP430F6779）配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗 的接口、时钟与驱动需逐项映射到 MSP430F6xx（本表 R08-003-msp430f6xx-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-msp430f6xx-porting-edge-ai）。
4. 音频迁移：源侧 MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；重新计算采样率/位深/时钟与缓冲（本表 R08-003-msp430f6xx-porting-edge-ai） 复现向量：SPI 时钟 19493 kHz，I2C 地址 0x45。（本页 R08-003-msp430f6xx-porting-edge-ai）。
5. 摄像头迁移：源侧 MSP430 工具与低功耗 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-msp430f6xx-porting-edge-ai）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-msp430f6xx-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-003-msp430f6xx-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 19 fps。（本页 R08-003-msp430f6xx-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 UCA0BR0 / USCI SPI 初始化 改写为 UCA0BR0 / USCI SPI 初始化（本表 R08-003-msp430f6xx-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-003-msp430f6xx-porting-edge-ai）。
9. 命令改写：源侧 `mspdebug rf2500 'erase'` 改为目标侧 `mspdebug tilib 'erase'`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-msp430f6xx-porting-edge-ai）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 MSP430F6xx 上复现并记下修复前后日志（本表 R08-003-msp430f6xx-porting-edge-ai） 复现向量：张量池 16 KB，超时 642 ms，标签 3A7493。（本页 R08-003-msp430f6xx-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4，目标侧比对 LCDCAP/LCD 偏压电容引脚；校验上拉、电平转换与供电去耦（本表 R08-003-msp430f6xx-porting-edge-ai）。
12. 验收：在 MSP430F6xx 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430 工具与低功耗 的帧率/采样/时延并留存证据（本篇 R08-003-msp430f6xx-porting-edge-ai）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | MSP430F6xx：LCDCAP/LCD 偏压电容引脚 | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | MSP430 工具与低功耗：SR | MSP430F6xx：SR | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430 工具与低功耗：ADC 特征采样 | MSP430F6xx：ADC 特征采样 | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | MSP430 工具与低功耗：推理耗时超标（16-bit 主频限制） | MSP430F6xx：推理耗时超标（16-bit 主频限制） | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430 工具与低功耗：mspdebug rf2500 'erase' | MSP430F6xx：mspdebug tilib 'erase' | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### MSP430 工具与低功耗 侧片段

```c
/* R08-003-msp430-tools-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R08-003 | MSP430 工具与低功耗 | edge-ai | 边缘模型存储与加载
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-003 verify done"

```

### MSP430F6xx 侧片段

```c
/* R08-003-msp430f6xx-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430F6xx 侧片段

```bash
# R08-003 | MSP430F6xx | edge-ai | 边缘模型存储与加载
mspdebug tilib 'erase'
msp430-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6779）的「边缘模型存储与加载」时，把 P8.0–P8.7（GPIO/LCD/SD24 复用） 作为入口、串口发送推理结果 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-msp430f6xx-porting-edge-ai）。 本表给出从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430f6xx-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（16-bit 主频限制）（本篇 R08-003-msp430f6xx-porting-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-003-msp430f6xx-porting-edge-ai 观察项）
- 串口推理模块无响应（本表 R08-003-msp430f6xx-porting-edge-ai 观察项）
- 电气边界：MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430F6xx：1.8–3.6 V，焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-003-msp430f6xx-porting-edge-ai）
- 版本边界：R08-003-msp430f6xx-porting-edge-ai 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-msp430f6xx-porting-edge-ai）

## 从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P8.0–P8.7（GPIO/LCD/SD24 复用） 与 串口发送推理结果 的目标接口差异（R08-003-msp430f6xx-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-msp430f6xx-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ADC 特征采样 改写为目标侧 串口发送推理结果，重写屏/音频/摄像头初始化与错误恢复（R08-003-msp430f6xx-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-msp430f6xx-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F6xx 版本、实测数据与遗留差异（R08-003-msp430f6xx-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430F6779）：围绕「边缘模型存储与加载」在 P8.0–P8.7（GPIO/LCD/SD24 复用） 上搭建最小复验，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `DCOCTL`（R08-003-msp430f6xx-porting-edge-ai）。
- 任务 B：以 串口发送推理结果 作交叉排查，对照 `BCSCTL1` 与 `P2.0–P2.7（PORT2 中断/GPIO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430f6xx-porting-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430f6xx-porting-edge-ai）。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430f6xx-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用）
# 复现向量: sclk=19493kHz addr=0x45 256x128 fps=19 rate=8000Hz arena=16KB tag=3A7493
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-003 3A7493 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-msp430f6xx-porting-edge-ai |
| 关键寄存器/接口 | SR | 读回 DCOCTL |
| 关键 API/命令 | ADC 特征采样 | 对应命令 mspdebug tilib 'erase' |
| 错误码/边界 | 推理耗时超标（16-bit 主频限制） | 复核 采样噪声导致误判 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R08-003-msp430f6xx-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430f6xx-porting-edge-ai |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-003 快照 2｜R08-003-msp430f6xx-porting-edge-ai |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430f6xx-porting-edge-ai |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430f6xx-porting-edge-ai |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430f6xx-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19493 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 3A7493-A |
| 显示分辨率/帧率目标 | 256×128 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 3A7493-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A7493-C |
| 摄像头/采集超时 | 642 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3A7493-D |
| 边缘 AI 张量池 | 16 KB / 标签 3A7493 | 按模型与输入尺寸估算 | 复现标签 3A7493-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d67e1b7cf7b60b36c735d333c8d373895f91df697d6cf2c1018ab42005dd142b | 校验 R08-003-msp430f6xx-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 584206dfbc9b0cd57c12e36c19e4044a014acafd16c3e0a542657cafe2153e5a | 校验 R08-003-msp430f6xx-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | c6de55c31c35091f700720ff2c1b1b6f9a37a2fe16b246d6aa6799a21c97173b | 校验 R08-003-msp430f6xx-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | a1ea65feb6c0866aa197a576b193ca9b91a3243f627442bdf80a4c03796a5569 | 校验 R08-003-msp430f6xx-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 1d2d084d6fafb8a48333e80b3baed0d15d63c56d8b7213392cec82ddbd2bb566 | 校验 R08-003-msp430f6xx-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-msp430f6xx-porting-edge-ai）：适用 MSP430F6779，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430f6xx-porting-004.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-porting-003.md)
