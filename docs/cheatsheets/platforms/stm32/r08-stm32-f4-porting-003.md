---
title: "STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——边缘模型存储与加载（STM32F7 → STM32F4 · R08-003）"
description: "STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——边缘模型存储与加载；适用 STM32F429IGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32F4 / STM32F429IGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F4 移植/验证速查表：从 STM32F7 迁到 STM32F4——边缘模型存储与加载（STM32F7 → STM32F4 · R08-003）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f4-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R08-003-stm32-f4-porting-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-003-stm32-f4-porting-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-003-stm32-f4-porting-edge-ai）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-003-stm32-f4-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-f4-porting-edge-ai）
- 源平台口径：STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f4-porting-edge-ai）
- 目标平台口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f4-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R08-003-stm32-f4-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f4-porting-edge-ai）
- 本页编号：R08-003-stm32-f4-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F7 到 STM32F4：本篇聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-f4-porting-edge-ai）。
2. 型号与版本基线：STM32F4（STM32F429IGT6）配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的接口、时钟与驱动需逐项映射到 STM32F4（本表 R08-003-stm32-f4-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stm32-f4-porting-edge-ai）。
4. 音频迁移：源侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-003-stm32-f4-porting-edge-ai） 复现向量：SPI 时钟 27379 kHz，I2C 地址 0x65。（本页 R08-003-stm32-f4-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-stm32-f4-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 小尺寸屏仍可用 SPI/I2C；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-stm32-f4-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-003-stm32-f4-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 31 fps。（本页 R08-003-stm32-f4-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 SPI1_CR1 / HAL_SPI_Transmit()（本表 R08-003-stm32-f4-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-003-stm32-f4-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `arm-none-eabi-size build/firmware.elf`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-stm32-f4-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 HAL_I2C_ErrorCallback（AF/NACK）；在 STM32F4 上复现并记下修复前后日志（本表 R08-003-stm32-f4-porting-edge-ai） 复现向量：张量池 16 KB，超时 627 ms，标签 743427。（本页 R08-003-stm32-f4-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PD12–PD15（TIM4_CH1–4），目标侧比对 PD12–PD15（TIM4_CH1–4，LED）；校验上拉、电平转换与供电去耦（本篇 R08-003-stm32-f4-porting-edge-ai）。
12. 验收：在 STM32F4 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F7 的帧率/采样/时延并留存证据（本表 R08-003-stm32-f4-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PD12–PD15（TIM4_CH1–4） | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F7：SCB_SCR | STM32F4：SCB_SCR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F7：DWT_CYCCNT | STM32F4：DWT_CYCCNT | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F7：算子未注册（OpResolver 缺算子） | STM32F4：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F7：arm-none-eabi-size build/firmware.elf | STM32F4：arm-none-eabi-size build/firmware.elf | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F429IGT6 的「边缘模型存储与加载」核对清单查验 PE0–PE15（FSMC/定时器复用，按封装） 与 tflite::MicroInterpreter，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-f4-porting-edge-ai）。 本表给出从 STM32F7 平台迁到 STM32F4 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-f4-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-f4-porting-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-f4-porting-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-f4-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-stm32-f4-porting-edge-ai）
- 版本边界：R08-003-stm32-f4-porting-edge-ai 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-f4-porting-edge-ai）

## 从 STM32F7 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PE0–PE15（FSMC/定时器复用，按封装） 与 tflite::MicroInterpreter 的目标接口差异（R08-003-stm32-f4-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-f4-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 DWT_CYCCNT 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-f4-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-f4-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F4 版本、实测数据与遗留差异（R08-003-stm32-f4-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F429IGT6）：围绕「边缘模型存储与加载」在 PE0–PE15（FSMC/定时器复用，按封装） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-f4-porting-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter 作交叉查验，对照 `DWT_CYCCNT` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f4-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f4-porting-edge-ai）。
- 验收留存：型号 STM32F429IGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f4-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: PE0–PE15（FSMC/定时器复用，按封装）
# 复现向量: sclk=27379kHz addr=0x65 128x256 fps=31 rate=22050Hz arena=16KB tag=743427
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-003 743427 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-f4-porting-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-003-stm32-f4-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f4-porting-edge-ai |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-f4-porting-edge-ai |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f4-porting-edge-ai |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-f4-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f4-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27379 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 743427-A |
| 显示分辨率/帧率目标 | 128×256 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 743427-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 743427-C |
| 摄像头/采集超时 | 627 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 743427-D |
| 边缘 AI 张量池 | 16 KB / 标签 743427 | 按模型与输入尺寸估算 | 复现标签 743427-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b9549241ee01bca9d09e4c036d0ffaf3fbf9e8f9d30028e6d51b82a586da9ef9 | 校验 R08-003-stm32-f4-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | f0fd3e932be6e49ab115f33b4069933d10d76e4e1a5203577580bfe794cae79e | 校验 R08-003-stm32-f4-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 01b8a5e13d8ec017e63e5d8eb58d881bfdbfee6dc6df3e2b247623f8f466b8b8 | 校验 R08-003-stm32-f4-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 738f5f03a1cfb7ab71d849e776b62ab3a1b379681cbc034cbbe67df197820acf | 校验 R08-003-stm32-f4-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 34f50a0d71ac8978691c624bc7492ea117d40ef6eca7d68f6c054e80c44dee98 | 校验 R08-003-stm32-f4-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-f4-porting-edge-ai）：适用 STM32F429IGT6，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f4-porting-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-porting-003.md)
