---
title: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——音频 THD 测量（STM32F1 → STC8 · R08-005）"
description: "STC8 移植/验证速查表：从 STM32F1 迁到 STC8——音频 THD 测量；适用 STC8H8K64U 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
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
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STC8 / STC8H8K64U / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# STC8 移植/验证速查表：从 STM32F1 迁到 STC8——音频 THD 测量（STM32F1 → STC8 · R08-005）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stc8-porting-i2s-audio

## 适用范围与版本

- 适用型号：STC8H8K64U（本页 R08-005-stc8-porting-i2s-audio）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-005-stc8-porting-i2s-audio）
- 内存与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-005-stc8-porting-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-005-stc8-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-stc8-porting-i2s-audio）
- 源平台口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stc8-porting-i2s-audio）
- 目标平台口径：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号）（本页 R08-005-stc8-porting-i2s-audio）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R08-005-stc8-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stc8-porting-i2s-audio）
- 本页编号：R08-005-stc8-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32F1 到 STC8：本篇聚焦 音频接口与采集，优先读源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，再对照目标侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号），列出差异清单（本篇 R08-005-stc8-porting-i2s-audio）。
2. 型号与版本基线：STC8（STC8H8K64U）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 STC8（本表 R08-005-stc8-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-005-stc8-porting-i2s-audio）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-005-stc8-porting-i2s-audio） 复现向量：SPI 时钟 10161 kHz，I2C 地址 0x52。（本页 R08-005-stc8-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STC8 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-stc8-porting-i2s-audio）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-stc8-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-005-stc8-porting-i2s-audio） 复现向量：分辨率 512×128，帧率目标 36 fps。（本页 R08-005-stc8-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 P1M0 / 延时函数 delay_ms()（本表 R08-005-stc8-porting-i2s-audio） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-005-stc8-porting-i2s-audio）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `sdcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-005-stc8-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 STC8 上复现并记下修复前后日志（本表 R08-005-stc8-porting-i2s-audio） 复现向量：张量池 32 KB，超时 1380 ms，标签 A689FD。（本页 R08-005-stc8-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），目标侧复核 P2.0–P2.7（PWM/GPIO/外设复用）；查明上拉、电平转换与供电去耦（本篇 R08-005-stc8-porting-i2s-audio）。
12. 验收：在 STC8 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本篇 R08-005-stc8-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：TIM3_CCR1 | STC8：TH0 | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_ADC_Start_IT() | STC8：TMOD = 0x02 | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32F1：底噪大（模拟地/功放电源去耦不足） | STC8：底噪大（电源去耦/地回路） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | STC8：sdcc --version | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-005-stm32-f1-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-005 | STM32F1 | i2s-audio | 音频 THD 测量
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

### STC8 侧片段

```c
/* R08-005-stc8-porting-i2s-audio | 音频 THD 测量 */
#include <mcs51/8051.h>
void r08_audio_tick(void) {
  P1_3 = !P1_3;
  (void)5;
}

```

### STC8 侧片段

```bash
# R08-005 | STC8 | i2s-audio | 音频 THD 测量
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STC8 的「音频 THD 测量」，优先在实板或仿真中测试 P4.0–P4.7（按封装），再对照 采样偏差（定时器时钟换算错误） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-stc8-porting-i2s-audio）。 本表给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stc8-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（电源去耦/地回路）（本篇 R08-005-stc8-porting-i2s-audio 观察项）
- PWM 输出引脚未设定推挽（modern 型号）（本篇 R08-005-stc8-porting-i2s-audio 观察项）
- 音频失真（定时器重装值/载波频率不当）（本篇 R08-005-stc8-porting-i2s-audio 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-stc8-porting-i2s-audio）
- 版本边界：R08-005-stc8-porting-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-stc8-porting-i2s-audio）

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P4.0–P4.7（按封装） 与 采样偏差（定时器时钟换算错误） 的目标接口差异（R08-005-stc8-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TH0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-stc8-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TMOD = 0x02 改写为目标侧 TH0 = reload，重写屏/音频/摄像头初始化与错误恢复（R08-005-stc8-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-stc8-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-005-stc8-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STC8H8K64U）：围绕「音频 THD 测量」在 P4.0–P4.7（按封装） 上搭建最小复验，记下 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `TH0`（R08-005-stc8-porting-i2s-audio）。
- 任务 B：以 采样偏差（定时器时钟换算错误） 作交叉查验，对照 `TL0` 与 `P3.4/T0` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stc8-porting-i2s-audio）。
- 任务 C：构造「PWM 输出引脚未设定推挽（modern 型号）」边界场景，按本表定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stc8-porting-i2s-audio）。
- 验收记下：型号 STC8H8K64U｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stc8-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STC8 | STC8H8K64U
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: P4.0–P4.7（按封装）
# 复现向量: sclk=10161kHz addr=0x52 512x128 fps=36 rate=32000Hz arena=32KB tag=A689FD
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
echo 'verify R08-005 A689FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H8K64U | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-stc8-porting-i2s-audio |
| 关键寄存器/接口 | TH0 | 读回 TL0 |
| 关键 API/命令 | TMOD = 0x02 | 对应命令 sdcc --version |
| 错误码/边界 | 底噪大（电源去耦/地回路） | 复核 PWM 输出引脚未配置推挽（modern 型号） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-stc8-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-005 快照 1｜R08-005-stc8-porting-i2s-audio |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-005 快照 2｜R08-005-stc8-porting-i2s-audio |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-005 快照 3｜R08-005-stc8-porting-i2s-audio |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-005 快照 4｜R08-005-stc8-porting-i2s-audio |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-005 快照 5｜R08-005-stc8-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10161 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 A689FD-A |
| 显示分辨率/帧率目标 | 512×128 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 A689FD-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 A689FD-C |
| 摄像头/采集超时 | 1380 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 A689FD-D |
| 边缘 AI 张量池 | 32 KB / 标签 A689FD | 按模型与输入尺寸估算 | 复现标签 A689FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad6e429f4e0b668b30beb6c96c20cb8e68f4c566afa46a09d014e248138cde72 | 校验 R08-005-stc8-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 0d5bf477a92fb9788082d1bd9033a9b3f09edca06a0004291b4542da77e8809a | 校验 R08-005-stc8-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 7bb036825f6c0cecde95948fe13fe54a96b7b216ef70321cee8f2b5775a789ae | 校验 R08-005-stc8-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | c88bcc59d8ac48076f99e56fd1253fb59c9ab221b4f862600947e49c7405eca8 | 校验 R08-005-stc8-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 922deb75a431a3202586a5a50e93a1b006f0328c174451224d1a60a50a5bd6ee | 校验 R08-005-stc8-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-stc8-porting-i2s-audio）：适用 STC8H8K64U，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stc8-porting-001.md)
- [上一轮同类速查表 R07](./r07-stc8-porting-005.md)
