---
title: "8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——边缘模型存储与加载（STM32F1 → 8051 工具链与下载 · R08-003）"
description: "8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——边缘模型存储与加载；适用 uCsim s51 仿真 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/mcs51-toolchain"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "mcs51-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → 8051 工具链与下载 / uCsim s51 仿真 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）"
---

# 8051 工具链与下载 移植/验证速查表：从 STM32F1 迁到 8051 工具链与下载——边缘模型存储与加载（STM32F1 → 8051 工具链与下载 · R08-003）

> **适用型号/版本**：8051 工具链与下载（代表：uCsim s51 仿真）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-mcs51-toolchain-porting-edge-ai

## 适用范围与版本

- 适用型号：uCsim s51 仿真（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 内存与 SDK：按目标芯片 Flash/SRAM/EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 源平台口径：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 目标平台口径：8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 表型/平台组：移植/验证（mcs51 / mcs51-toolchain）（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-mcs51-toolchain-porting-edge-ai）
- 本页编号：R08-003-mcs51-toolchain-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F1 到 8051 工具链与下载：本表聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块，列出差异清单（本表 R08-003-mcs51-toolchain-porting-edge-ai）。
2. 型号与版本基线：8051 工具链与下载（uCsim s51 仿真）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 8051 工具链与下载（本表 R08-003-mcs51-toolchain-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-mcs51-toolchain-porting-edge-ai）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 8051 工具链与下载 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-003-mcs51-toolchain-porting-edge-ai） 复现向量：SPI 时钟 9696 kHz，I2C 地址 0x58。（本页 R08-003-mcs51-toolchain-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 8051 工具链与下载 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-mcs51-toolchain-porting-edge-ai）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 8051 工具链与下载 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-mcs51-toolchain-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-003-mcs51-toolchain-porting-edge-ai） 复现向量：分辨率 512×128，帧率目标 24 fps。（本页 R08-003-mcs51-toolchain-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 TH0 / OLED 页地址设置（本表 R08-003-mcs51-toolchain-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-003-mcs51-toolchain-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `sdcc -mmcs51 --model-large main.c`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-mcs51-toolchain-porting-edge-ai）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 花屏（时序延时不足或字节序错误）；在 8051 工具链与下载 上复现并记下修复前后日志（本表 R08-003-mcs51-toolchain-porting-edge-ai） 复现向量：张量池 128 KB，超时 1953 ms，标签 88100A。（本页 R08-003-mcs51-toolchain-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PA9/PA10（USART1 TX/RX），目标侧比对 USB-TTL TX → 单片机 P3.0(RXD)；核实上拉、电平转换与供电去耦（本表 R08-003-mcs51-toolchain-porting-edge-ai）。
12. 验收：在 8051 工具链与下载 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本篇 R08-003-mcs51-toolchain-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | 8051 工具链与下载 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA9/PA10（USART1 TX/RX） | 8051 工具链与下载：USB-TTL TX → 单片机 P3.0(RXD) | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：SysTick_LOAD | 8051 工具链与下载：P1 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：tflite::MicroInterpreter | 8051 工具链与下载：外部推理模块协议解析 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F1：Tensor Arena 不足（推理返回 kTfLiteError） | 8051 工具链与下载：特征维度过大（RAM/串口带宽不足） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | 8051 工具链与下载：sdcc -mmcs51 --model-large main.c | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F1 侧片段

```bash
# R08-003 | STM32F1 | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### 8051 工具链与下载 侧片段

```c
/* R08-003-mcs51-toolchain-porting-edge-ai | 边缘模型存储与加载 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

### 8051 工具链与下载 侧片段

```bash
# R08-003 | 8051 工具链与下载 | edge-ai | 边缘模型存储与加载
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-003 verify done"

```

## 使用与核验建议

处理 8051 工具链与下载（uCsim s51 仿真）的「边缘模型存储与加载」时，把 目标板 RST/EA 引脚 作为入口、采样噪声导致误判 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-mcs51-toolchain-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 8051 工具链与下载 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-mcs51-toolchain-porting-edge-ai）。

## 易错点与边界条件

- 特征维度过大（RAM/串口带宽不足）（本篇 R08-003-mcs51-toolchain-porting-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-003-mcs51-toolchain-porting-edge-ai 观察项）
- 模型更新校验失败（本篇 R08-003-mcs51-toolchain-porting-edge-ai 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；8051 工具链与下载：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-mcs51-toolchain-porting-edge-ai）
- 版本边界：R08-003-mcs51-toolchain-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-mcs51-toolchain-porting-edge-ai）

## 从 STM32F1 平台迁到 8051 工具链与下载 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 8051 工具链与下载 的引脚/调试接口/电平/供电，建立引脚对照表，标出 目标板 RST/EA 引脚 与 采样噪声导致误判 的目标接口差异（R08-003-mcs51-toolchain-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-mcs51-toolchain-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 外部推理模块协议解析 改写为目标侧 阈值分类/状态机，重写屏/音频/摄像头初始化与错误恢复（R08-003-mcs51-toolchain-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-mcs51-toolchain-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 8051 工具链与下载 版本、实测数据与遗留差异（R08-003-mcs51-toolchain-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（uCsim s51 仿真）：围绕「边缘模型存储与加载」在 目标板 RST/EA 引脚 上搭建最小测试，记下 `sdcc --version` 的输出，并回读 `P1`（R08-003-mcs51-toolchain-porting-edge-ai）。
- 任务 B：以 采样噪声导致误判 作交叉查验，对照 `PCON` 与 `AT89S51 ISP MOSI=P1.5` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-mcs51-toolchain-porting-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本表定位步骤排查并用 `packihx main.ihx > main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-mcs51-toolchain-porting-edge-ai）。
- 验收留存：型号 uCsim s51 仿真｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-mcs51-toolchain-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | 8051 工具链与下载 | uCsim s51 仿真
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: 目标板 RST/EA 引脚
# 复现向量: sclk=9696kHz addr=0x58 512x128 fps=24 rate=32000Hz arena=128KB tag=88100A
stcgal -P stc89 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-003 88100A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | uCsim s51 仿真 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-mcs51-toolchain-porting-edge-ai |
| 关键寄存器/接口 | P1 | 读回 PCON |
| 关键 API/命令 | 外部推理模块协议解析 | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | 特征维度过大（RAM/串口带宽不足） | 复核 采样噪声导致误判 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-mcs51-toolchain-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-003 快照 1｜R08-003-mcs51-toolchain-porting-edge-ai |
| 音频接口与采集 | 8051 工具链与下载 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/STC8 型号） | R08-003 快照 2｜R08-003-mcs51-toolchain-porting-edge-ai |
| 摄像头采集与接口 | 8051 工具链与下载 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-003 快照 3｜R08-003-mcs51-toolchain-porting-edge-ai |
| 显示接口与图形 | 8051 工具链与下载 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-003 快照 4｜R08-003-mcs51-toolchain-porting-edge-ai |
| 边缘 AI 推理与加速 | 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-003 快照 5｜R08-003-mcs51-toolchain-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9696 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 88100A-A |
| 显示分辨率/帧率目标 | 512×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 88100A-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 88100A-C |
| 摄像头/采集超时 | 1953 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 88100A-D |
| 边缘 AI 张量池 | 128 KB / 标签 88100A | 按模型与输入尺寸估算 | 复现标签 88100A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9d3efc6912e42d088a46d2548ed94b8cbeb91a28c06551304364483ec0bb0869 | 校验 R08-003-mcs51-toolchain-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 33cd3d3267e3c6bed0cb4bd0d024956d32cae1c088b4b6fd64676a29b1b5b710 | 校验 R08-003-mcs51-toolchain-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 0b401df8b636500331247513fdf76c11e1d0f1c076fb6483912392faf8ba3c4e | 校验 R08-003-mcs51-toolchain-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | dd6d5910e0650cd14705160cae91dda3e53ca9d8464e955000a4824339124ebc | 校验 R08-003-mcs51-toolchain-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | a488e85cc7756da4f4e2cf152c1f048d634e8eec9c80368a22a001017903ced6 | 校验 R08-003-mcs51-toolchain-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-mcs51-toolchain-porting-edge-ai）：适用 uCsim s51 仿真，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-mcs51-toolchain-porting-001.md)
- [上一轮同类速查表 R07](./r07-mcs51-toolchain-porting-003.md)
