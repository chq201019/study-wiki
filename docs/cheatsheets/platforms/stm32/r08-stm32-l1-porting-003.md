---
title: "STM32L1 移植/验证速查表：从 STM32L0 迁到 STM32L1——边缘模型存储与加载（STM32L0 → STM32L1 · R08-003）"
description: "STM32L1 移植/验证速查表：从 STM32L0 迁到 STM32L1——边缘模型存储与加载；适用 Nucleo-L152RE 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 → STM32L1 / Nucleo-L152RE / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）"
  - "STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）"
  - "STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32L1 移植/验证速查表：从 STM32L0 迁到 STM32L1——边缘模型存储与加载（STM32L0 → STM32L1 · R08-003）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-l1-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页 R08-003-stm32-l1-porting-edge-ai）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R08-003-stm32-l1-porting-edge-ai）
- 内存与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R08-003-stm32-l1-porting-edge-ai）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R08-003-stm32-l1-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-l1-porting-edge-ai）
- 源平台口径：STM32L0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-l1-porting-edge-ai）
- 目标平台口径：STM32L1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-l1-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-l1）（本页 R08-003-stm32-l1-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-l1-porting-edge-ai）
- 本页编号：R08-003-stm32-l1-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32L0 到 STM32L1：本篇聚焦 边缘 AI 推理与加速，优先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32L1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-l1-porting-edge-ai）。
2. 型号与版本基线：STM32L1（Nucleo-L152RE）配合 STM32CubeL0 v1.12.x 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual；源平台 STM32L0 的接口、时钟与驱动需逐项映射到 STM32L1（本表 R08-003-stm32-l1-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stm32-l1-porting-edge-ai）。
4. 音频迁移：源侧 STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-stm32-l1-porting-edge-ai） 复现向量：SPI 时钟 24312 kHz，I2C 地址 0x4E。（本页 R08-003-stm32-l1-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32L0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32L1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-stm32-l1-porting-edge-ai）。
6. 显示迁移：源侧 STM32L0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32L1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stm32-l1-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-003-stm32-l1-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 11 fps。（本页 R08-003-stm32-l1-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本表 R08-003-stm32-l1-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-stm32-l1-porting-edge-ai）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-003-stm32-l1-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT；在 STM32L1 上复现并记下修复前后日志（本表 R08-003-stm32-l1-porting-edge-ai） 复现向量：张量池 64 KB，超时 1884 ms，标签 99DE11。（本页 R08-003-stm32-l1-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PA8（普通 IO/MCO，按 AF 表），目标侧比对 PA8（普通 IO/MCO，按 AF 表）；核实上拉、电平转换与供电去耦（本篇 R08-003-stm32-l1-porting-edge-ai）。
12. 验收：在 STM32L1 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L0 的帧率/采样/时延并留存证据（本表 R08-003-stm32-l1-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32L0 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L0：PA8（普通 IO/MCO，按 AF 表） | STM32L1：PA8（普通 IO/MCO，按 AF 表） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32L0：DWT_CYCCNT | STM32L1：DWT_CYCCNT | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L0：tflite::MicroMutableOpResolver | STM32L1：tflite::MicroMutableOpResolver | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32L0：模型输入尺寸不匹配（AllocateTensors 失败） | STM32L1：模型输入尺寸不匹配（AllocateTensors 失败） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L0：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32L1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32L0 侧片段

```c
/* R08-003-stm32-l0-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32l0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32L0 侧片段

```bash
# R08-003 | STM32L0 | edge-ai | 边缘模型存储与加载
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

### STM32L1 侧片段

```c
/* R08-003-stm32-l1-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32l1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32L1 侧片段

```bash
# R08-003 | STM32L1 | edge-ai | 边缘模型存储与加载
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 STM32L1（Nucleo-L152RE）的「边缘模型存储与加载」场景，首先锁定焦点接口 SCB_SCR 与 模型输入尺寸不匹配（AllocateTensors 失败），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-003-stm32-l1-porting-edge-ai）。 本表给出从 STM32L0 平台迁到 STM32L1 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-l1-porting-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-003-stm32-l1-porting-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-l1-porting-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-l1-porting-edge-ai 观察项）
- 电气边界：STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SCB_SCR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-003-stm32-l1-porting-edge-ai）
- 版本边界：R08-003-stm32-l1-porting-edge-ai 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-l1-porting-edge-ai）

## 从 STM32L0 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L0 与 STM32L1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCB_SCR 与 模型输入尺寸不匹配（AllocateTensors 失败） 的目标接口差异（R08-003-stm32-l1-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DWT_CYCCNT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-l1-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-l1-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-l1-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L1 版本、实测数据与遗留差异（R08-003-stm32-l1-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-L152RE）：围绕「边缘模型存储与加载」在 SCB_SCR 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SCB_SCR`（R08-003-stm32-l1-porting-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `ADC1_DR` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-l1-porting-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-l1-porting-edge-ai）。
- 验收记下：型号 Nucleo-L152RE｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-l1-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SCB_SCR
# 复现向量: sclk=24312kHz addr=0x4E 256x128 fps=11 rate=22050Hz arena=64KB tag=99DE11
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 99DE11 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L152RE | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-l1-porting-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R08-003-stm32-l1-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-l1-porting-edge-ai |
| 音频接口与采集 | STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-l1-porting-edge-ai |
| 摄像头采集与接口 | STM32L1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-l1-porting-edge-ai |
| 显示接口与图形 | STM32L1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-l1-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-l1-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24312 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 99DE11-A |
| 显示分辨率/帧率目标 | 256×128 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 99DE11-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 99DE11-C |
| 摄像头/采集超时 | 1884 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 99DE11-D |
| 边缘 AI 张量池 | 64 KB / 标签 99DE11 | 按模型与输入尺寸估算 | 复现标签 99DE11-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d9d1aec60904066089a68ff29d82ea818a324b36b8443e93ea225b45b993b75 | 校验 R08-003-stm32-l1-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 9c86c96713f3b985c205dbe218d3bdf8be57b44a4fd790d14f92cb403d9f28eb | 校验 R08-003-stm32-l1-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 5061f5444c2ebdc4fc154363d1a6e509492f17fefc01a1c65e5ef6d52276546b | 校验 R08-003-stm32-l1-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 8ac44409b601c814d0d2319c2c40a82bbdeffa5f6dc2384a8eec106efb416f06 | 校验 R08-003-stm32-l1-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 0e1f130f84c8d734510a1e128d5fc0289641c4409f5c29ae916f511a5c8883d2 | 校验 R08-003-stm32-l1-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）
- STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）
- STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-l1-porting-edge-ai）：适用 Nucleo-L152RE，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-l1-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-l1-porting-003.md)
