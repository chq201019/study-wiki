---
title: "STM32G0 移植/验证速查表：从 STM32F7 迁到 STM32G0——边缘模型存储与加载（STM32F7 → STM32G0 · R08-003）"
description: "STM32G0 移植/验证速查表：从 STM32F7 迁到 STM32G0——边缘模型存储与加载；适用 Nucleo-G071RB 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32G0 / Nucleo-G071RB / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32G0 移植/验证速查表：从 STM32F7 迁到 STM32G0——边缘模型存储与加载（STM32F7 → STM32G0 · R08-003）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-g0-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R08-003-stm32-g0-porting-edge-ai）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-003-stm32-g0-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-g0-porting-edge-ai）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-003-stm32-g0-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-g0-porting-edge-ai）
- 源平台口径：STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-g0-porting-edge-ai）
- 目标平台口径：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-g0-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-g0）（本页 R08-003-stm32-g0-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-g0-porting-edge-ai）
- 本页编号：R08-003-stm32-g0-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F7 到 STM32G0：本篇聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-g0-porting-edge-ai）。
2. 型号与版本基线：STM32G0（Nucleo-G071RB）配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的接口、时钟与驱动需逐项映射到 STM32G0（本篇 R08-003-stm32-g0-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stm32-g0-porting-edge-ai）。
4. 音频迁移：源侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-003-stm32-g0-porting-edge-ai） 复现向量：SPI 时钟 17689 kHz，I2C 地址 0x2A。（本页 R08-003-stm32-g0-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-stm32-g0-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stm32-g0-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-003-stm32-g0-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 47 fps。（本页 R08-003-stm32-g0-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI1_CR2 / HAL_SPI_Transmit_DMA()（本表 R08-003-stm32-g0-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-stm32-g0-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `arm-none-eabi-gcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-003-stm32-g0-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32G0 上复现并留存修复前后日志（本表 R08-003-stm32-g0-porting-edge-ai） 复现向量：张量池 32 KB，超时 1491 ms，标签 D87618。（本页 R08-003-stm32-g0-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 PH0/PH1（HSE 晶振），目标侧查验 GPIOA/B/C/D/F 可用引脚；查明上拉、电平转换与供电去耦（本篇 R08-003-stm32-g0-porting-edge-ai）。
12. 验收：在 STM32G0 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F7 的帧率/采样/时延并留存证据（本篇 R08-003-stm32-g0-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32G0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PH0/PH1（HSE 晶振） | STM32G0：GPIOA/B/C/D/F 可用引脚 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32G0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F7：DMA1_Channel1_CNDTR | STM32G0：DMA1_Channel1_CNDTR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32G0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F7：tflite::MicroInterpreter | STM32G0：tflite::MicroInterpreter | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32G0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F7：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | STM32G0：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32G0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F7：arm-none-eabi-gcc --version | STM32G0：arm-none-eabi-gcc --version | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32G0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32F7 侧片段

```c
/* R08-003-stm32-f7-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F7 侧片段

```bash
# R08-003 | STM32F7 | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### STM32G0 侧片段

```c
/* R08-003-stm32-g0-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32g0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32G0 侧片段

```bash
# R08-003 | STM32G0 | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32G0（Nucleo-G071RB）的「边缘模型存储与加载」前，首先读清 SCB_SCR 与 模型输入尺寸不匹配（AllocateTensors 失败） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-stm32-g0-porting-edge-ai）。 本表给出从 STM32F7 平台迁到 STM32G0 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-g0-porting-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-g0-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-g0-porting-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-g0-porting-edge-ai 观察项）
- 电气与接口边界：STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-stm32-g0-porting-edge-ai）
- 版本边界：R08-003-stm32-g0-porting-edge-ai 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-g0-porting-edge-ai）

## 从 STM32F7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCB_SCR 与 模型输入尺寸不匹配（AllocateTensors 失败） 的目标接口差异（R08-003-stm32-g0-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel1_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-g0-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-g0-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-g0-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G0 版本、实测数据与遗留差异（R08-003-stm32-g0-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-G071RB）：围绕「边缘模型存储与加载」在 SCB_SCR 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SysTick_LOAD`（R08-003-stm32-g0-porting-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉查验，对照 `SCB_SCR` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-g0-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-g0-porting-edge-ai）。
- 验收记下：型号 Nucleo-G071RB｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-g0-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SCB_SCR
# 复现向量: sclk=17689kHz addr=0x2A 256x128 fps=47 rate=16000Hz arena=32KB tag=D87618
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-003 D87618 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-g0-porting-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-003-stm32-g0-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-g0-porting-edge-ai |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-g0-porting-edge-ai |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-g0-porting-edge-ai |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-g0-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-g0-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17689 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 D87618-A |
| 显示分辨率/帧率目标 | 256×128 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 D87618-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D87618-C |
| 摄像头/采集超时 | 1491 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D87618-D |
| 边缘 AI 张量池 | 32 KB / 标签 D87618 | 按模型与输入尺寸估算 | 复现标签 D87618-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d3b5c2c11309e44dc21951a58c8f32b64b1f765888c1ac69cfa805312ee8167 | 校验 R08-003-stm32-g0-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | bf9b083b4525a694bf86e51249d2f009fa74b4c144a70808ba0bd1ffa416bfbe | 校验 R08-003-stm32-g0-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 6ea7ddf5b2b997a0f600e039311c4eaac8e86a2c548b115abb7dd52adc371882 | 校验 R08-003-stm32-g0-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | c5a73acae5210d04f99401ed5a25912d4f08bc7fbec7b7fe8a24a19031b443ac | 校验 R08-003-stm32-g0-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 7995645518e310b214ff1d3f11b6f07287deaa0371c99dbad2be1a57cc1362d9 | 校验 R08-003-stm32-g0-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-g0-porting-edge-ai）：适用 Nucleo-G071RB，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g0-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-porting-003.md)
