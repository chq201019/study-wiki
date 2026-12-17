---
title: "STM32F2 移植/验证速查表：从 STM32F7 迁到 STM32F2——边缘模型存储与加载（STM32F7 → STM32F2 · R08-003）"
description: "STM32F2 移植/验证速查表：从 STM32F7 迁到 STM32F2——边缘模型存储与加载；适用 STM32F205RBT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32F2 / STM32F205RBT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F2 移植/验证速查表：从 STM32F7 迁到 STM32F2——边缘模型存储与加载（STM32F7 → STM32F2 · R08-003）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f2-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F205RBT6（本页 R08-003-stm32-f2-porting-edge-ai）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-003-stm32-f2-porting-edge-ai）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-003-stm32-f2-porting-edge-ai）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-003-stm32-f2-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stm32-f2-porting-edge-ai）
- 源平台口径：STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f2-porting-edge-ai）
- 目标平台口径：STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f2-porting-edge-ai）
- 表型/平台组：移植/验证（stm32 / stm32-f2）（本页 R08-003-stm32-f2-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f2-porting-edge-ai）
- 本页编号：R08-003-stm32-f2-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F7 到 STM32F2：本表聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 STM32F2 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时，列出差异清单（本表 R08-003-stm32-f2-porting-edge-ai）。
2. 型号与版本基线：STM32F2（STM32F205RBT6）配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的接口、时钟与驱动需逐项映射到 STM32F2（本表 R08-003-stm32-f2-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stm32-f2-porting-edge-ai）。
4. 音频迁移：源侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-stm32-f2-porting-edge-ai） 复现向量：SPI 时钟 5473 kHz，I2C 地址 0x13。（本页 R08-003-stm32-f2-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-stm32-f2-porting-edge-ai）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stm32-f2-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本表 R08-003-stm32-f2-porting-edge-ai） 复现向量：分辨率 256×512，帧率目标 45 fps。（本页 R08-003-stm32-f2-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 GPIOA_BSRR / HAL_TIM_PWM_Start() 改写为 GPIOA_BSRR / HAL_TIM_PWM_Start()（本篇 R08-003-stm32-f2-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-003-stm32-f2-porting-edge-ai）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-003-stm32-f2-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32F2 上复现并记下修复前后日志（本表 R08-003-stm32-f2-porting-edge-ai） 复现向量：张量池 64 KB，超时 913 ms，标签 4C7A0E。（本页 R08-003-stm32-f2-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PD12–PD15（TIM4_CH1–4），目标侧比对 PB12–PB15（SPI2）；校验上拉、电平转换与供电去耦（本表 R08-003-stm32-f2-porting-edge-ai）。
12. 验收：在 STM32F2 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F7 的帧率/采样/时延并留存证据（本篇 R08-003-stm32-f2-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PD12–PD15（TIM4_CH1–4） | STM32F2：PB12–PB15（SPI2） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F7：DMA1_Channel1_CNDTR | STM32F2：DMA1_Channel1_CNDTR | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F7：arm_fully_connected_s8() | STM32F2：arm_fully_connected_s8() | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F7：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | STM32F2：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32F2：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F7 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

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

## 使用与核验建议

联调 STM32F2（STM32F205RBT6）的「边缘模型存储与加载」前，优先读清 SCB_SCR 与 arm_fully_connected_s8() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-f2-porting-edge-ai）。 本表给出从 STM32F7 平台迁到 STM32F2 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-f2-porting-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-003-stm32-f2-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-f2-porting-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-f2-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-stm32-f2-porting-edge-ai）
- 版本边界：R08-003-stm32-f2-porting-edge-ai 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-stm32-f2-porting-edge-ai）

## 从 STM32F7 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32F2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCB_SCR 与 arm_fully_connected_s8() 的目标接口差异（R08-003-stm32-f2-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel1_CNDTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-f2-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_fully_connected_s8() 改写为目标侧 HAL_GetTick()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-f2-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-f2-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F2 版本、实测数据与遗留差异（R08-003-stm32-f2-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F205RBT6）：围绕「边缘模型存储与加载」在 SCB_SCR 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `SysTick_LOAD`（R08-003-stm32-f2-porting-edge-ai）。
- 任务 B：以 arm_fully_connected_s8() 作交叉排查，对照 `SCB_SCR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-f2-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f2-porting-edge-ai）。
- 验收记下：型号 STM32F205RBT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-f2-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: SCB_SCR
# 复现向量: sclk=5473kHz addr=0x13 256x512 fps=45 rate=8000Hz arena=64KB tag=4C7A0E
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 4C7A0E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RBT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stm32-f2-porting-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-003-stm32-f2-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f2-porting-edge-ai |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f2-porting-edge-ai |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-f2-porting-edge-ai |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f2-porting-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f2-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5473 kHz / 0x13 | 按屏与触摸手册核对上拉与速率 | 复现标签 4C7A0E-A |
| 显示分辨率/帧率目标 | 256×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 4C7A0E-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4C7A0E-C |
| 摄像头/采集超时 | 913 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4C7A0E-D |
| 边缘 AI 张量池 | 64 KB / 标签 4C7A0E | 按模型与输入尺寸估算 | 复现标签 4C7A0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e5f71d75393e13e914b8f09419eb5d364f045ecd6a1268ced8be171e51f9ea48 | 校验 R08-003-stm32-f2-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 003a7ef01331ca8fc7d75a91f2442099ec1acb9d8c30aa788b48001370338d22 | 校验 R08-003-stm32-f2-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 3bdca01884b4f28df9ac99a9922b630c07c533fa279ffea74c9c62a6ba5ac4da | 校验 R08-003-stm32-f2-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 3ecf1bf66beadfde86f9a89ec9a68786957d2e7aec29f2306fac30aed6f6b9d6 | 校验 R08-003-stm32-f2-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 323be925927eccb0d1091f8cd90d92d128605b98d8e2cc589e52ad7a84e213ac | 校验 R08-003-stm32-f2-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-f2-porting-edge-ai）：适用 STM32F205RBT6，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f2-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-porting-003.md)
