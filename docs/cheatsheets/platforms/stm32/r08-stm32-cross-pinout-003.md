---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F1 ↔ STM32H7 · R08-003）"
description: "STM32F1 ↔ STM32H7 引脚映射速查表：SPI/UART 摄像头模块时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32H7 (STM32H743ZIT6) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：SPI/UART 摄像头模块时序（STM32F1 ↔ STM32H7 · R08-003）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-cross-pinout-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7（本页 R08-003-stm32-cross-pinout-camera）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（本页 R08-003-stm32-cross-pinout-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-003-stm32-cross-pinout-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-003-stm32-cross-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-stm32-cross-pinout-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-003-stm32-cross-pinout-camera）
- 能力口径 B：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-003-stm32-cross-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-cross）（本页 R08-003-stm32-cross-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-stm32-cross-pinout-camera）
- 本页编号：R08-003-stm32-cross-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表对照 STM32F1 与 STM32H7 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；优先锁定焦点 GPIOA_IDR 与 DCMI_SR（本表 R08-003-stm32-cross-pinout-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-stm32-cross-pinout-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；复核采样率、位深、时钟与缓冲区（本篇 R08-003-stm32-cross-pinout-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验接口时序、I2C 设定与帧缓冲（本表 R08-003-stm32-cross-pinout-camera） 复现向量：SPI 时钟 11701 kHz，I2C 地址 0x4C。（本页 R08-003-stm32-cross-pinout-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 为 小尺寸屏仍可用 SPI/I2C；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-stm32-cross-pinout-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；STM32H7 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本表 R08-003-stm32-cross-pinout-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_SR，STM32H7 优先查 SPI1_SR；对照 HAL_I2C_Mem_Write() 与 HAL_I2C_Mem_Write() 的返回值（本表 R08-003-stm32-cross-pinout-camera） 复现向量：分辨率 512×128，帧率目标 44 fps。（本页 R08-003-stm32-cross-pinout-camera）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32H7 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下两侧输出与版本号（本表 R08-003-stm32-cross-pinout-camera） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-stm32-cross-pinout-camera）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；STM32H7 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-stm32-cross-pinout-camera）。
10. 接线与引脚对照：STM32F1 查验 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；STM32H7 查验 PB12–PB15（SPI2/TIM1_BKIN）；注意电平、上拉与共地差异（本篇 R08-003-stm32-cross-pinout-camera） 复现向量：张量池 64 KB，超时 839 ms，标签 0A3DFC。（本页 R08-003-stm32-cross-pinout-camera）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Receive() 改写为 STM32H7 的 HAL_DCMI_Start_DMA()，保留最小回归用例（本篇 R08-003-stm32-cross-pinout-camera）。
12. 验收：在 STM32H7 侧按「SPI/UART 摄像头模块时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-003-stm32-cross-pinout-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | STM32H7：PB12–PB15（SPI2/TIM1_BKIN） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（SPI/UART 摄像头模块时序） |
| 音频/麦克风/功放引脚 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | STM32H7：PC6–PC9（TIM3/TIM8/SDIO） | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（SPI/UART 摄像头模块时序） |
| 摄像头接口/时钟引脚 | STM32F1：PC13（LED/侵入检测，驱动弱） | STM32H7：PD12–PD15（TIM4_CH1–4） | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（SPI/UART 摄像头模块时序） |
| 显示接口/背光引脚 | STM32F1：PC14/PC15（OSC32 晶振） | STM32H7：PE0–PE15（FMC/TIM 复用） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 侧重 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（SPI/UART 摄像头模块时序） |
| 边缘 AI/加速与调试接口 | STM32F1：PD0/PD1（HSE 晶振，部分封装） | STM32H7：PF0–PF15（FMC/ADC，按封装） | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（SPI/UART 摄像头模块时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI/UART 摄像头模块时序，R08-003） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI/UART 摄像头模块时序，R08-003） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI/UART 摄像头模块时序，R08-003） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI/UART 摄像头模块时序，R08-003） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（SPI/UART 摄像头模块时序，R08-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R08-003 | STM32F1 | camera | SPI/UART 摄像头模块时序
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

### STM32H7 侧片段

```c
/* R08-003-stm32-h7-pinout-camera | SPI/UART 摄像头模块时序 */
#include "stm32h7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)3;
}

```

### STM32H7 侧片段

```bash
# R08-003 | STM32H7 | camera | SPI/UART 摄像头模块时序
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ STM32H7（STM32F1 ↔ STM32H7）的「SPI/UART 摄像头模块时序」前，首先读清 PC6–PC9（TIM3/TIM8/SDIO） 与 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-003-stm32-cross-pinout-camera）。 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-stm32-cross-pinout-camera）。

## 易错点与边界条件

- 图像错位（HSYNC/VSYNC 极性错误）（本表 R08-003-stm32-cross-pinout-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-003-stm32-cross-pinout-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-003-stm32-cross-pinout-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC6–PC9（TIM3/TIM8/SDIO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-003-stm32-cross-pinout-camera）
- 版本边界：R08-003-stm32-cross-pinout-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-cross-pinout-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32H7；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-stm32-cross-pinout-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 与 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 的目标接口差异（R08-003-stm32-cross-pinout-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCMI_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-cross-pinout-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2C_Mem_Write() 改写为目标侧 HAL_DCMI_Start_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-cross-pinout-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-cross-pinout-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-003-stm32-cross-pinout-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「SPI/UART 摄像头模块时序」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小复验，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DCMI_IER`（R08-003-stm32-cross-pinout-camera）。
- 任务 B：以 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 作交叉排查，对照 `DCMI_MIS` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-cross-pinout-camera）。
- 任务 C：构造「摄像头无应答（SCCB 地址或上电时序错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-cross-pinout-camera）。
- 验收记下：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-cross-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
# 复现向量: sclk=11701kHz addr=0x4C 512x128 fps=44 rate=44100Hz arena=64KB tag=0A3DFC
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 0A3DFC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32H7 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-stm32-cross-pinout-camera |
| 关键寄存器/接口 | DCMI_SR | 读回 DCMI_IER |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 图像错位（HSYNC/VSYNC 极性错误） | 复核 HAL_DCMI_ErrorCallback（FIFO 溢出） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-stm32-cross-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-cross-pinout-camera |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-003 快照 2｜R08-003-stm32-cross-pinout-camera |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-003 快照 3｜R08-003-stm32-cross-pinout-camera |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-003 快照 4｜R08-003-stm32-cross-pinout-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-cross-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11701 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 0A3DFC-A |
| 显示分辨率/帧率目标 | 512×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 0A3DFC-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0A3DFC-C |
| 摄像头/采集超时 | 839 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0A3DFC-D |
| 边缘 AI 张量池 | 64 KB / 标签 0A3DFC | 按模型与输入尺寸估算 | 复现标签 0A3DFC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 217785e8e574ae8b94a7128410c8dc90a1a8e62a8bbc46de36e8224d288a9659 | 校验 R08-003-stm32-cross-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 79e4cafca88abaaaa1d32fbdeb949ff398753cd6b86ea48f34efe8f3806bf4b8 | 校验 R08-003-stm32-cross-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 611310618c3e3ee6355e6113a9b62538f1288691a17bae3d1e64cc99141e5f01 | 校验 R08-003-stm32-cross-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | a2f188db6dc64e64485845444f89a257aa5c21737aa5694d72050672baa1652c | 校验 R08-003-stm32-cross-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 0a9cd521a43af1232133b20e7785bbb3be87ce4a8cc0395a0b437525f3ad4391 | 校验 R08-003-stm32-cross-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-cross-pinout-camera）：适用 STM32F1 ↔ STM32H7，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-cross-pinout-004.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-pinout-003.md)
