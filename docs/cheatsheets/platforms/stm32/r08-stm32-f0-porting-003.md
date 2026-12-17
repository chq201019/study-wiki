---
title: "STM32F0 移植/验证速查表：从 STM32MP1 迁到 STM32F0——边缘模型存储与加载（STM32MP1 → STM32F0 · R08-003）"
description: "STM32F0 移植/验证速查表：从 STM32MP1 迁到 STM32F0——边缘模型存储与加载；适用 Nucleo-F030R8 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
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
series: "stm32-f0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32F0 / Nucleo-F030R8 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32F0 官方数据手册与参考手册（ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F0 官方 SDK 与驱动文档（STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F0 移植/验证速查表：从 STM32MP1 迁到 STM32F0——边缘模型存储与加载（STM32MP1 → STM32F0 · R08-003）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f0-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-F030R8（本页 R08-003-stm32-f0-porting-edge-ai）
- 芯片/内核：Cortex-M0 48 MHz（本页 R08-003-stm32-f0-porting-edge-ai）
- 内存与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-f0-porting-edge-ai）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R08-003-stm32-f0-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-f0-porting-edge-ai）
- 源平台口径：STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN（本页 R08-003-stm32-f0-porting-edge-ai）
- 目标平台口径：STM32F0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f0-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-f0）（本页 R08-003-stm32-f0-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f0-porting-edge-ai）
- 本页编号：R08-003-stm32-f0-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32MP1 到 STM32F0：本篇聚焦 边缘 AI 推理与加速，优先读源侧 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验，再对照目标侧 STM32F0 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-f0-porting-edge-ai）。
2. 型号与版本基线：STM32F0（Nucleo-F030R8）配合 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST STM32MP157 Reference Manual RM0436；源平台 STM32MP1 的接口、时钟与驱动需逐项映射到 STM32F0（本表 R08-003-stm32-f0-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-stm32-f0-porting-edge-ai）。
4. 音频迁移：源侧 STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-003-stm32-f0-porting-edge-ai） 复现向量：SPI 时钟 10991 kHz，I2C 地址 0x6D。（本页 R08-003-stm32-f0-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本表 R08-003-stm32-f0-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 STM32F0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stm32-f0-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档查验；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-003-stm32-f0-porting-edge-ai） 复现向量：分辨率 512×64，帧率目标 15 fps。（本页 R08-003-stm32-f0-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_DR / HAL_GPIO_WritePin() 改写为 SPI1_DR / HAL_GPIO_WritePin()（本表 R08-003-stm32-f0-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-stm32-f0-porting-edge-ai）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v` 改为目标侧 `cmake --build build --target firmware`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-stm32-f0-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 HAL_I2C_ErrorCallback（AF/NACK）；在 STM32F0 上复现并留存修复前后日志（本篇 R08-003-stm32-f0-porting-edge-ai） 复现向量：张量池 256 KB，超时 1768 ms，标签 90E2D4。（本页 R08-003-stm32-f0-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PB12–PB15（SPI2），目标侧比对 PB6/PB7（I2C1 SCL/SDA）；查明上拉、电平转换与供电去耦（本篇 R08-003-stm32-f0-porting-edge-ai）。
12. 验收：在 STM32F0 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32MP1 的帧率/采样/时延并留存证据（本篇 R08-003-stm32-f0-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：PB12–PB15（SPI2） | STM32F0：PB6/PB7（I2C1 SCL/SDA） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32MP1 与 STM32F0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32MP1：SCB_SCR | STM32F0：SCB_SCR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32MP1 与 STM32F0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32MP1：arm_convolve_s8() | STM32F0：arm_convolve_s8() | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32MP1 与 STM32F0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32MP1：算子未注册（OpResolver 缺算子） | STM32F0：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32MP1 与 STM32F0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32MP1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v | STM32F0：cmake --build build --target firmware | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32MP1 与 STM32F0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
/* R08-003-stm32-mp1-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32mp1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32MP1 侧片段

```bash
# R08-003 | STM32MP1 | edge-ai | 边缘模型存储与加载
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
echo "R08-003 verify done"

```

### STM32F0 侧片段

```c
/* R08-003-stm32-f0-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F0 侧片段

```bash
# R08-003 | STM32F0 | edge-ai | 边缘模型存储与加载
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Nucleo-F030R8 的「边缘模型存储与加载」查验清单查验 PA0（WKUP/EXTI0/ADC_IN0，用户键） 与 arm_fully_connected_s8()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-003-stm32-f0-porting-edge-ai）。 本表给出从 STM32MP1 平台迁到 STM32F0 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-f0-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-003-stm32-f0-porting-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-f0-porting-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-003-stm32-f0-porting-edge-ai 观察项）
- 设置边界：PA0（WKUP/EXTI0/ADC_IN0，用户键） 与 arm_fully_connected_s8() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R08-003-stm32-f0-porting-edge-ai）
- 版本边界：R08-003-stm32-f0-porting-edge-ai 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-f0-porting-edge-ai）

## 从 STM32MP1 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32F0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA0（WKUP/EXTI0/ADC_IN0，用户键） 与 arm_fully_connected_s8() 的目标接口差异（R08-003-stm32-f0-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-f0-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 arm_fully_connected_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-f0-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-f0-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F0 版本、实测数据与遗留差异（R08-003-stm32-f0-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-F030R8）：围绕「边缘模型存储与加载」在 PA0（WKUP/EXTI0/ADC_IN0，用户键） 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-f0-porting-edge-ai）。
- 任务 B：以 arm_fully_connected_s8() 作交叉排查，对照 `DWT_CYCCNT` 与 `BOOT0（启动选择）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f0-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f0-porting-edge-ai）。
- 验收记下：型号 Nucleo-F030R8｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f0-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: PA0（WKUP/EXTI0/ADC_IN0，用户键）
# 复现向量: sclk=10991kHz addr=0x6D 512x64 fps=15 rate=22050Hz arena=256KB tag=90E2D4
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 90E2D4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F030R8 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-f0-porting-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R08-003-stm32-f0-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f0-porting-edge-ai |
| 音频接口与采集 | STM32F0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f0-porting-edge-ai |
| 摄像头采集与接口 | STM32F0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f0-porting-edge-ai |
| 显示接口与图形 | STM32F0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f0-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f0-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10991 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 90E2D4-A |
| 显示分辨率/帧率目标 | 512×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 90E2D4-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 90E2D4-C |
| 摄像头/采集超时 | 1768 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 90E2D4-D |
| 边缘 AI 张量池 | 256 KB / 标签 90E2D4 | 按模型与输入尺寸估算 | 复现标签 90E2D4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7fd039b5c22fcabc6284acc45574a0be97599df546e83c31c4a5e4c42a152fa2 | 校验 R08-003-stm32-f0-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 6202c63b84dc551d93553c1a7963b0fee9a5f61953801073c0f3a34e3eef16b8 | 校验 R08-003-stm32-f0-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | cabb56301ef7ac087ad16acc5989a072a00d359afc00db07b50f0803a2a2a324 | 校验 R08-003-stm32-f0-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 01c3f515ee7798ddc2c16c6f8700d91762da868b0f5498e0fc6db5ea0748ab76 | 校验 R08-003-stm32-f0-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | eadc6c6e450cdc3f08c9d8490fc9fc132db4058aa97916ee68fc145e036847af | 校验 R08-003-stm32-f0-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32F0 官方数据手册与参考手册（ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册，2026-12-17 核验）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）
- STM32F0 官方 SDK 与驱动文档（STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-f0-porting-edge-ai）：适用 Nucleo-F030R8，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f0-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f0-porting-003.md)
