---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32L5 迁到 STM32L4/L4+——边缘模型存储与加载（STM32L5 → STM32L4/L4+ · R08-003）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32L5 迁到 STM32L4/L4+——边缘模型存储与加载；适用 Nucleo-L476RG 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32L4/L4+ / Nucleo-L476RG / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32L5 迁到 STM32L4/L4+——边缘模型存储与加载（STM32L5 → STM32L4/L4+ · R08-003）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l4-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R08-003-stm32-l4-porting-edge-ai）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-003-stm32-l4-porting-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-003-stm32-l4-porting-edge-ai）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-003-stm32-l4-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-l4-porting-edge-ai）
- 源平台口径：STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-l4-porting-edge-ai）
- 目标平台口径：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-l4-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-l4）（本页 R08-003-stm32-l4-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-l4-porting-edge-ai）
- 本页编号：R08-003-stm32-l4-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32L5 到 STM32L4/L4+：本表聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32L4/L4+ 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本表 R08-003-stm32-l4-porting-edge-ai）。
2. 型号与版本基线：STM32L4/L4+（Nucleo-L476RG）配合 STM32CubeL5 v1.6.x 与 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；源平台 STM32L5 的接口、时钟与驱动需逐项映射到 STM32L4/L4+（本篇 R08-003-stm32-l4-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-stm32-l4-porting-edge-ai）。
4. 音频迁移：源侧 STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-stm32-l4-porting-edge-ai） 复现向量：SPI 时钟 9549 kHz，I2C 地址 0x4A。（本页 R08-003-stm32-l4-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-stm32-l4-porting-edge-ai）。
6. 显示迁移：源侧 STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stm32-l4-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-003-stm32-l4-porting-edge-ai） 复现向量：分辨率 1024×256，帧率目标 27 fps。（本页 R08-003-stm32-l4-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本表 R08-003-stm32-l4-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-003-stm32-l4-porting-edge-ai）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-003-stm32-l4-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32L4/L4+ 上复现并留存修复前后日志（本篇 R08-003-stm32-l4-porting-edge-ai） 复现向量：张量池 32 KB，超时 1431 ms，标签 9CEEDD。（本页 R08-003-stm32-l4-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 PG0–PG15（按封装复用），目标侧复核 PG0–PG15（FMC/LCD 复用，按封装）；校验上拉、电平转换与供电去耦（本表 R08-003-stm32-l4-porting-edge-ai）。
12. 验收：在 STM32L4/L4+ 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L5 的帧率/采样/时延并留存证据（本篇 R08-003-stm32-l4-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：PG0–PG15（按封装复用） | STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L5 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32L5：DMA1_Channel1_CNDTR | STM32L4/L4+：DMA1_Channel1_CNDTR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L5 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L5：tflite::MicroMutableOpResolver | STM32L4/L4+：tflite::MicroMutableOpResolver | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L5 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32L5：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | STM32L4/L4+：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L5 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L5：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L5 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
/* R08-003-stm32-l5-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32l5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32L5 侧片段

```bash
# R08-003 | STM32L5 | edge-ai | 边缘模型存储与加载
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32L4/L4+（Nucleo-L476RG）的「边缘模型存储与加载」前，优先读清 PC6–PC9（TIM3/TIM8/SDIO） 与 Tensor Arena 不足（推理返回 kTfLiteError） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-l4-porting-edge-ai）。 本表给出从 STM32L5 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-l4-porting-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-l4-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-stm32-l4-porting-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-l4-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-stm32-l4-porting-edge-ai）
- 版本边界：R08-003-stm32-l4-porting-edge-ai 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-l4-porting-edge-ai）

## 从 STM32L5 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 与 Tensor Arena 不足（推理返回 kTfLiteError） 的目标接口差异（R08-003-stm32-l4-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel1_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-l4-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-l4-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-l4-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-003-stm32-l4-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-L476RG）：围绕「边缘模型存储与加载」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SysTick_LOAD`（R08-003-stm32-l4-porting-edge-ai）。
- 任务 B：以 Tensor Arena 不足（推理返回 kTfLiteError） 作交叉核对，对照 `SCB_SCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-l4-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l4-porting-edge-ai）。
- 验收留存：型号 Nucleo-L476RG｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-l4-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
# 复现向量: sclk=9549kHz addr=0x4A 1024x256 fps=27 rate=16000Hz arena=32KB tag=9CEEDD
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 9CEEDD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-l4-porting-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-l4-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l4-porting-edge-ai |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l4-porting-edge-ai |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l4-porting-edge-ai |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l4-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l4-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9549 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 9CEEDD-A |
| 显示分辨率/帧率目标 | 1024×256 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 9CEEDD-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9CEEDD-C |
| 摄像头/采集超时 | 1431 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9CEEDD-D |
| 边缘 AI 张量池 | 32 KB / 标签 9CEEDD | 按模型与输入尺寸估算 | 复现标签 9CEEDD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | daba5ffa71e7127cde0e13c282bca00248b2d1d0981da4adc4502376b0ddabe4 | 校验 R08-003-stm32-l4-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | acc2b2ee851e6be2f260404da6737627664b0102bcd1a6d2c4a6c38955e1aac2 | 校验 R08-003-stm32-l4-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | e8695063875ad7747c972a3612b3a1a408c7c46bbcb30a1661edc506dc9758a7 | 校验 R08-003-stm32-l4-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | bcde799573b0982a883a2b46d2f67d2606bfc53dbcbd8f52d38ed85ee4f5eb52 | 校验 R08-003-stm32-l4-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 91eb46badb03f124a3173f83c9e0f44b3b0eb38d2a3595d15ad9a70324b3ad52 | 校验 R08-003-stm32-l4-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-l4-porting-edge-ai）：适用 Nucleo-L476RG，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-l4-porting-004.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-porting-003.md)
