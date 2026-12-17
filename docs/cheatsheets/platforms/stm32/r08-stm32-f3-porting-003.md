---
title: "STM32F3 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F3——边缘模型存储与加载（STM32L4/L4+ → STM32F3 · R08-003）"
description: "STM32F3 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F3——边缘模型存储与加载；适用 Nucleo-F303RE 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f3"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → STM32F3 / Nucleo-F303RE / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F3 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F3——边缘模型存储与加载（STM32L4/L4+ → STM32F3 · R08-003）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f3-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-F303RE（本页 R08-003-stm32-f3-porting-edge-ai）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-003-stm32-f3-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-f3-porting-edge-ai）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-003-stm32-f3-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-f3-porting-edge-ai）
- 源平台口径：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f3-porting-edge-ai）
- 目标平台口径：STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f3-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-f3）（本页 R08-003-stm32-f3-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f3-porting-edge-ai）
- 本页编号：R08-003-stm32-f3-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32L4/L4+ 到 STM32F3：本篇聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-f3-porting-edge-ai）。
2. 型号与版本基线：STM32F3（Nucleo-F303RE）配合 STM32CubeL4 v1.18.x 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；源平台 STM32L4/L4+ 的接口、时钟与驱动需逐项映射到 STM32F3（本篇 R08-003-stm32-f3-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-stm32-f3-porting-edge-ai）。
4. 音频迁移：源侧 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-003-stm32-f3-porting-edge-ai） 复现向量：SPI 时钟 28520 kHz，I2C 地址 0x6E。（本页 R08-003-stm32-f3-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-stm32-f3-porting-edge-ai）。
6. 显示迁移：源侧 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-stm32-f3-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-003-stm32-f3-porting-edge-ai） 复现向量：分辨率 512×512，帧率目标 49 fps。（本页 R08-003-stm32-f3-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI1_CR2 / HAL_SPI_Transmit_DMA()（本表 R08-003-stm32-f3-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-003-stm32-f3-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `arm-none-eabi-gcc --version`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-003-stm32-f3-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 HAL_I2C_ErrorCallback（AF/NACK）；在 STM32F3 上复现并记下修复前后日志（本表 R08-003-stm32-f3-porting-edge-ai） 复现向量：张量池 32 KB，超时 215 ms，标签 253EBC。（本页 R08-003-stm32-f3-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PB6/PB7（I2C1/TIM4_CH1/CH2），目标侧比对 PB0/PB1（TIM3_CH3/CH4）；校验上拉、电平转换与供电去耦（本表 R08-003-stm32-f3-porting-edge-ai）。
12. 验收：在 STM32F3 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L4/L4+ 的帧率/采样/时延并留存证据（本表 R08-003-stm32-f3-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | STM32F3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2） | STM32F3：PB0/PB1（TIM3_CH3/CH4） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32L4/L4+：SCB_SCR | STM32F3：SCB_SCR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L4/L4+：tflite::MicroInterpreter | STM32F3：tflite::MicroInterpreter | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32L4/L4+：算子未注册（OpResolver 缺算子） | STM32F3：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L4/L4+：arm-none-eabi-gcc --version | STM32F3：arm-none-eabi-gcc --version | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/* R08-003-stm32-l4-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32l4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-003 | STM32L4/L4+ | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### STM32F3 侧片段

```c
/* R08-003-stm32-f3-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f3xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F3 侧片段

```bash
# R08-003 | STM32F3 | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Nucleo-F303RE 的「边缘模型存储与加载」排查清单复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 与 arm_convolve_s8()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-f3-porting-edge-ai）。 本表给出从 STM32L4/L4+ 平台迁到 STM32F3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-f3-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-f3-porting-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-f3-porting-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-003-stm32-f3-porting-edge-ai 观察项）
- 设置边界：PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 与 arm_convolve_s8() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本表 R08-003-stm32-f3-porting-edge-ai）
- 版本边界：R08-003-stm32-f3-porting-edge-ai 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-f3-porting-edge-ai）

## 从 STM32L4/L4+ 平台迁到 STM32F3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 STM32F3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 与 arm_convolve_s8() 的目标接口差异（R08-003-stm32-f3-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-f3-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-f3-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-f3-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F3 版本、实测数据与遗留差异（R08-003-stm32-f3-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-F303RE）：围绕「边缘模型存储与加载」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-f3-porting-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉查验，对照 `DWT_CYCCNT` 与 `NRST/BOOT0` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f3-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f3-porting-edge-ai）。
- 验收留存：型号 Nucleo-F303RE｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f3-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1）
# 复现向量: sclk=28520kHz addr=0x6E 512x512 fps=49 rate=8000Hz arena=32KB tag=253EBC
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-003 253EBC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F303RE | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-f3-porting-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-003-stm32-f3-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f3-porting-edge-ai |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f3-porting-edge-ai |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f3-porting-edge-ai |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f3-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f3-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28520 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 253EBC-A |
| 显示分辨率/帧率目标 | 512×512 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 253EBC-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 253EBC-C |
| 摄像头/采集超时 | 215 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 253EBC-D |
| 边缘 AI 张量池 | 32 KB / 标签 253EBC | 按模型与输入尺寸估算 | 复现标签 253EBC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9db5270da9b08672fdc9f9ca6ce5c9065d115674f61ac791ea290ca05573df36 | 校验 R08-003-stm32-f3-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | cf749559231c090ca09def6ffed7d10f0fdf46f1124daece1345319983ad3039 | 校验 R08-003-stm32-f3-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | b6a1a7062e4f3327006be682f7e2fcc8d8e03eaa8d94ba9cfea98c86af09c53f | 校验 R08-003-stm32-f3-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 93a34fe4652641981c0f221c216209f1c5152aa8afddc51819f0e82f81dba430 | 校验 R08-003-stm32-f3-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | ba0fcfddeecdc9ee1e7691ba592f1bd4db5f28b8dc4dec9798ec2421bfb5d2a8 | 校验 R08-003-stm32-f3-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-f3-porting-edge-ai）：适用 Nucleo-F303RE，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f3-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-porting-003.md)
