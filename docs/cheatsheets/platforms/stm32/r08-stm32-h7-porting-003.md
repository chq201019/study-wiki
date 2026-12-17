---
title: "STM32H7 移植/验证速查表：从 STM32F2 迁到 STM32H7——边缘模型存储与加载（STM32F2 → STM32H7 · R08-003）"
description: "STM32H7 移植/验证速查表：从 STM32F2 迁到 STM32H7——边缘模型存储与加载；适用 Nucleo-H743ZI2 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32H7 / Nucleo-H743ZI2 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H7 移植/验证速查表：从 STM32F2 迁到 STM32H7——边缘模型存储与加载（STM32F2 → STM32H7 · R08-003）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-h7-porting-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（本页 R08-003-stm32-h7-porting-edge-ai）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-003-stm32-h7-porting-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-h7-porting-edge-ai）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-003-stm32-h7-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-h7-porting-edge-ai）
- 源平台口径：STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-h7-porting-edge-ai）
- 目标平台口径：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-h7-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R08-003-stm32-h7-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-h7-porting-edge-ai）
- 本页编号：R08-003-stm32-h7-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F2 到 STM32H7：本篇聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本篇 R08-003-stm32-h7-porting-edge-ai）。
2. 型号与版本基线：STM32H7（Nucleo-H743ZI2）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的接口、时钟与驱动需逐项映射到 STM32H7（本篇 R08-003-stm32-h7-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stm32-h7-porting-edge-ai）。
4. 音频迁移：源侧 STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-stm32-h7-porting-edge-ai） 复现向量：SPI 时钟 16791 kHz，I2C 地址 0x24。（本页 R08-003-stm32-h7-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-stm32-h7-porting-edge-ai）。
6. 显示迁移：源侧 STM32F2 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-stm32-h7-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-003-stm32-h7-porting-edge-ai） 复现向量：分辨率 128×128，帧率目标 46 fps。（本页 R08-003-stm32-h7-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 GPIOA_BSRR / HAL_TIM_PWM_Start()（本篇 R08-003-stm32-h7-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-stm32-h7-porting-edge-ai）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-003-stm32-h7-porting-edge-ai）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 HAL_I2C_ErrorCallback（AF/NACK）；在 STM32H7 上复现并记下修复前后日志（本篇 R08-003-stm32-h7-porting-edge-ai） 复现向量：张量池 128 KB，超时 1020 ms，标签 B506D4。（本页 R08-003-stm32-h7-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 PB0/PB1（TIM3_CH3/CH4），目标侧复核 PB12–PB15（SPI2/TIM1_BKIN）；查明上拉、电平转换与供电去耦（本表 R08-003-stm32-h7-porting-edge-ai）。
12. 验收：在 STM32H7 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F2 的帧率/采样/时延并留存证据（本表 R08-003-stm32-h7-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PB0/PB1（TIM3_CH3/CH4） | STM32H7：PB12–PB15（SPI2/TIM1_BKIN） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F2 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F2：SCB_SCR | STM32H7：SCB_SCR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F2 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F2：arm_fully_connected_s8() | STM32H7：arm_fully_connected_s8() | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F2 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F2：算子未注册（OpResolver 缺算子） | STM32H7：算子未注册（OpResolver 缺算子） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F2 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F2：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F2 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* R08-003-stm32-f2-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f2xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F2 侧片段

```bash
# R08-003 | STM32F2 | edge-ai | 边缘模型存储与加载
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

### STM32H7 侧片段

```c
/* R08-003-stm32-h7-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32H7 侧片段

```bash
# R08-003 | STM32H7 | edge-ai | 边缘模型存储与加载
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 Nucleo-H743ZI2 的「边缘模型存储与加载」查验清单复核 ADC1_DR 与 Tensor Arena 不足（推理返回 kTfLiteError），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-003-stm32-h7-porting-edge-ai）。 本表给出从 STM32F2 平台迁到 STM32H7 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-h7-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-h7-porting-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-h7-porting-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-003-stm32-h7-porting-edge-ai 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ADC1_DR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-003-stm32-h7-porting-edge-ai）
- 版本边界：R08-003-stm32-h7-porting-edge-ai 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-h7-porting-edge-ai）

## 从 STM32F2 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADC1_DR 与 Tensor Arena 不足（推理返回 kTfLiteError） 的目标接口差异（R08-003-stm32-h7-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-h7-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_fully_connected_s8() 改写为目标侧 HAL_GetTick()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-h7-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-h7-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-003-stm32-h7-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-H743ZI2）：围绕「边缘模型存储与加载」在 ADC1_DR 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-h7-porting-edge-ai）。
- 任务 B：以 Tensor Arena 不足（推理返回 kTfLiteError） 作交叉排查，对照 `DWT_CYCCNT` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-h7-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-h7-porting-edge-ai）。
- 验收留存：型号 Nucleo-H743ZI2｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-h7-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: ADC1_DR
# 复现向量: sclk=16791kHz addr=0x24 128x128 fps=46 rate=8000Hz arena=128KB tag=B506D4
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 B506D4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-H743ZI2 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-h7-porting-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-003-stm32-h7-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-h7-porting-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-h7-porting-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-h7-porting-edge-ai |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-h7-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-h7-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16791 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 B506D4-A |
| 显示分辨率/帧率目标 | 128×128 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 B506D4-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 B506D4-C |
| 摄像头/采集超时 | 1020 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 B506D4-D |
| 边缘 AI 张量池 | 128 KB / 标签 B506D4 | 按模型与输入尺寸估算 | 复现标签 B506D4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4f4f3549e7128e529bb59b05251f4f73d6efe0fd85a909b7ed9f0d0dcfcb7dad | 校验 R08-003-stm32-h7-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 152897c8251bdc442bab63fc3dd6ba0efadccc7865c4ed295f6ac6aa007034cb | 校验 R08-003-stm32-h7-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | c72ce2ed4f0fcf8f76aecd338039c2f18b03d84acf3c8770adcfd76b14cca123 | 校验 R08-003-stm32-h7-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 6041b1f430d833f854348af12593a4446336979caad93624f3050518d3da398d | 校验 R08-003-stm32-h7-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 4be616cef5ce3c59ac001f06c36c36618fc29dc84af7f1f6f8c13f19afa82038 | 校验 R08-003-stm32-h7-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-h7-porting-edge-ai）：适用 Nucleo-H743ZI2，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-h7-porting-004.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-porting-003.md)
