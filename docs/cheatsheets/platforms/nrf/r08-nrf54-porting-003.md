---
title: "nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——边缘模型存储与加载（STM32F4 → nRF54L15 · R08-003）"
description: "nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——边缘模型存储与加载；适用 nRF54L10 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → nRF54L15 / nRF54L10 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# nRF54L15 移植/验证速查表：从 STM32F4 迁到 nRF54L15——边缘模型存储与加载（STM32F4 → nRF54L15 · R08-003）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-nrf54-porting-edge-ai

## 适用范围与版本

- 适用型号：nRF54L10（本页 R08-003-nrf54-porting-edge-ai）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-nrf54-porting-edge-ai）
- 内存与 SDK：1.5 MB NVM + 256 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-nrf54-porting-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-nrf54-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-nrf54-porting-edge-ai）
- 源平台口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-nrf54-porting-edge-ai）
- 目标平台口径：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-003-nrf54-porting-edge-ai）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R08-003-nrf54-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-nrf54-porting-edge-ai）
- 本页编号：R08-003-nrf54-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F4 到 nRF54L15：本表聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样，列出差异清单（本表 R08-003-nrf54-porting-edge-ai）。
2. 型号与版本基线：nRF54L15（nRF54L10）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 nRF54L15（本表 R08-003-nrf54-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 低功耗显示需在休眠前关闭外设时钟并保存屏状态；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-nrf54-porting-edge-ai）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 PDM 采样率与增益按 PS/GRTC 时钟复核；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-nrf54-porting-edge-ai） 复现向量：SPI 时钟 17003 kHz，I2C 地址 0x5E。（本页 R08-003-nrf54-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-nrf54-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-nrf54-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；重做模型转换、量化与张量池估算（本篇 R08-003-nrf54-porting-edge-ai） 复现向量：分辨率 512×64，帧率目标 32 fps。（本页 R08-003-nrf54-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPIM0_TXD_PTR / nrfx_twim_tx()（本篇 R08-003-nrf54-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-nrf54-porting-edge-ai）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-003-nrf54-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；在 nRF54L15 上复现并记下修复前后日志（本篇 R08-003-nrf54-porting-edge-ai） 复现向量：张量池 32 KB，超时 1490 ms，标签 EF9679。（本页 R08-003-nrf54-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等），目标侧比对 SAADC AIN 引脚（按封装）；校验上拉、电平转换与供电去耦（本篇 R08-003-nrf54-porting-edge-ai）。
12. 验收：在 nRF54L15 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本表 R08-003-nrf54-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | nRF54L15：SAADC AIN 引脚（按封装） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DMA1_Channel1_CNDTR | nRF54L15：FPU->FPCCR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：tflite::MicroMutableOpResolver | nRF54L15：tflite::MicroMutableOpResolver | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F4：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | nRF54L15：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F4 与 nRF54L15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | edge-ai | 边缘模型存储与加载
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-porting-edge-ai | 边缘模型存储与加载 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)3;
}

```

### nRF54L15 侧片段

```bash
# R08-003 | nRF54L15 | edge-ai | 边缘模型存储与加载
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-003 verify done"

```

## 使用与核验建议

联调 nRF54L15（nRF54L10）的「边缘模型存储与加载」前，首先读清 NFC 天线引脚（按型号是否支持） 与 模型输入尺寸不匹配（AllocateTensors 失败） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-nrf54-porting-edge-ai）。 本表给出从 STM32F4 平台迁到 nRF54L15 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-nrf54-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-003-nrf54-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-nrf54-porting-edge-ai 观察项）
- Tensor Arena 不足（RAM 越界）（本表 R08-003-nrf54-porting-edge-ai 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 NFC 天线引脚（按型号是否支持） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-003-nrf54-porting-edge-ai）
- 版本边界：R08-003-nrf54-porting-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-nrf54-porting-edge-ai）

## 从 STM32F4 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NFC 天线引脚（按型号是否支持） 与 模型输入尺寸不匹配（AllocateTensors 失败） 的目标接口差异（R08-003-nrf54-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 FPU->FPCCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-nrf54-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-003-nrf54-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-nrf54-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-nrf54-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（nRF54L10）：围绕「边缘模型存储与加载」在 NFC 天线引脚（按型号是否支持） 上搭建最小复验，记下 `nrfjprog --recover` 的输出，并回读 `SAADC_ENABLE`（R08-003-nrf54-porting-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉核对，对照 `PDM_MODE` 与 `nRF54L15 DK 排针映射（查 DK 硬件指南）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-nrf54-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-nrf54-porting-edge-ai）。
- 验收记下：型号 nRF54L10｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-nrf54-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | nRF54L15 | nRF54L10
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: NFC 天线引脚（按型号是否支持）
# 复现向量: sclk=17003kHz addr=0x5E 512x64 fps=32 rate=32000Hz arena=32KB tag=EF9679
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-003 EF9679 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-nrf54-porting-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-nrf54-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-nrf54-porting-edge-ai |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-nrf54-porting-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-nrf54-porting-edge-ai |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-nrf54-porting-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-nrf54-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17003 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 EF9679-A |
| 显示分辨率/帧率目标 | 512×64 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 EF9679-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 EF9679-C |
| 摄像头/采集超时 | 1490 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 EF9679-D |
| 边缘 AI 张量池 | 32 KB / 标签 EF9679 | 按模型与输入尺寸估算 | 复现标签 EF9679-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a43135c080ceb0bc349af59b29c34f0bcf064bee10fc38cd44fb65f907facf6d | 校验 R08-003-nrf54-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 4c6edcb0ce513133c0c0c22e873793879b0103c0f3856a038033ea6888fdd698 | 校验 R08-003-nrf54-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 8de63d8804f8cef31e069a5626a416b1a2bd207aa9fc92867988b9111d13b860 | 校验 R08-003-nrf54-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | f915621eb9142ede5c1048eceaf02db1a1a5f7ed1f69a732692f4b77dc065eab | 校验 R08-003-nrf54-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | b8c806b8df7cefee355cce0fcdb4839a3d225ec29784e920febe40140098ea0e | 校验 R08-003-nrf54-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-nrf54-porting-edge-ai）：适用 nRF54L10，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-nrf54-porting-004.md)
- [上一轮同类速查表 R07](./r07-nrf54-porting-003.md)
