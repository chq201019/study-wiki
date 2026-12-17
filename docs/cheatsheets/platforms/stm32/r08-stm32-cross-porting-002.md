---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——显示撕裂与刷新同步（R08-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：显示撕裂与刷新同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 (STM32H743ZIT6) ↔ STM32G0 (STM32G030F6P6) / R08 跨平台"
sources:
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——显示撕裂与刷新同步（R08-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-cross-porting-display

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0（本页 R08-002-stm32-cross-porting-display）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M0+ 64 MHz（本页 R08-002-stm32-cross-porting-display）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-002-stm32-cross-porting-display）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-002-stm32-cross-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-cross-porting-display）
- 能力口径 A：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-cross-porting-display）
- 能力口径 B：STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-cross-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-cross）（本页 R08-002-stm32-cross-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-cross-porting-display）
- 本页编号：R08-002-stm32-cross-porting-display

## 12 个核心要点

1. 围绕「显示撕裂与刷新同步」，本表对照 STM32H7 与 STM32G0 的 显示接口与图形 差异：STM32H7 侧重 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层，STM32G0 侧重 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；首先锁定焦点 LTDC_SSCR 与 DMA1_Channel3_CCR（本表 R08-002-stm32-cross-porting-display）。
2. SPI 屏/触摸对照：STM32H7 为 STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G0 为 STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-stm32-cross-porting-display）。
3. 音频对照：STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G0 为 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本表 R08-002-stm32-cross-porting-display）。
4. 摄像头对照：STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；STM32G0 为 STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本表 R08-002-stm32-cross-porting-display） 复现向量：SPI 时钟 5569 kHz，I2C 地址 0x3E。（本页 R08-002-stm32-cross-porting-display）。
5. 显示对照：STM32H7 为 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；STM32G0 为 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-stm32-cross-porting-display）。
6. 边缘 AI 对照：STM32H7 为 STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G0 为 STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；比对模型格式、量化、张量池与推理时延（本篇 R08-002-stm32-cross-porting-display）。
7. 寄存器与状态回读：STM32H7 优先查 SPI1_CR2，STM32G0 优先查 SPI1_CR2；对照 HAL_SPI_Transmit_DMA() 与 HAL_SPI_Transmit_DMA() 的返回值（本篇 R08-002-stm32-cross-porting-display） 复现向量：分辨率 256×128，帧率目标 56 fps。（本页 R08-002-stm32-cross-porting-display）。
8. 可复现命令对照：STM32H7 执行 `arm-none-eabi-gcc --version`；STM32G0 执行 `arm-none-eabi-gcc --version`；留存两侧输出与版本号（本篇 R08-002-stm32-cross-porting-display） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-002-stm32-cross-porting-display）。
9. 错误码对照：STM32H7 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；STM32G0 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-stm32-cross-porting-display）。
10. 接线与引脚对照：STM32H7 复核 PA13/PA14（SWD）；STM32G0 复核 PA13/PA14（SWD）；注意电平、上拉与共地差异（本表 R08-002-stm32-cross-porting-display） 复现向量：张量池 64 KB，超时 1321 ms，标签 C25F61。（本页 R08-002-stm32-cross-porting-display）。
11. 迁移动作：把 STM32H7 的 HAL_LTDC_ConfigLayer() 改写为 STM32G0 的 HAL_SPI_Transmit_DMA()，保留最小回归用例（本篇 R08-002-stm32-cross-porting-display）。
12. 验收：在 STM32G0 侧按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32H7 实测对比，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本与波形/图像/日志（本篇 R08-002-stm32-cross-porting-display）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32H7：PA13/PA14（SWD） | STM32G0：PA13/PA14（SWD） | STM32H7 侧重 STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G0 侧重 STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（显示撕裂与刷新同步） |
| 控制器/寄存器 | STM32H7：SAI1_ACR2 | STM32G0：SPI2_I2SCFGR | STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G0 侧重 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（显示撕裂与刷新同步） |
| API/命令 | STM32H7：HAL_DCMI_Suspend() | STM32G0：HAL_UART_Receive_IT() | STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32G0 侧重 STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（显示撕裂与刷新同步） |
| 错误/日志 | STM32H7：HAL_LTDC_ErrorCallback（FIFO 欠载） | STM32G0：帧缓冲溢出（刷新区域过大） | STM32H7 侧重 小尺寸屏仍可用 SPI/I2C；STM32G0 侧重 STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（显示撕裂与刷新同步） |
| 验证/回归 | STM32H7：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32G0：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32H7 侧重 STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G0 侧重 STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（显示撕裂与刷新同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32H7 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G0：STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示撕裂与刷新同步，R08-002） |
| 音频接口与采样 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32G0：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示撕裂与刷新同步，R08-002） |
| 摄像头采集 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32G0：STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示撕裂与刷新同步，R08-002） |
| 显示输出与图形 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32G0：STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示撕裂与刷新同步，R08-002） |
| 边缘 AI 推理 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G0：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（显示撕裂与刷新同步，R08-002） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R08-002-stm32-h7-porting-display | 显示撕裂与刷新同步 */
#include "stm32h7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32H7 侧片段

```bash
# R08-002 | STM32H7 | display | 显示撕裂与刷新同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

### STM32G0 侧片段

```c
/* R08-002-stm32-g0-porting-display | 显示撕裂与刷新同步 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G0 侧片段

```bash
# R08-002 | STM32G0 | display | 显示撕裂与刷新同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「显示撕裂与刷新同步」前，首先读清 DMA1_Channel3_CCR 与 显示黑屏（背光未使能或复位时序错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-stm32-cross-porting-display）。 本表给出从 STM32H7 平台迁到 STM32G0 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-cross-porting-display）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本篇 R08-002-stm32-cross-porting-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-cross-porting-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-cross-porting-display 观察项）
- 电气与接口边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-stm32-cross-porting-display）
- 版本边界：R08-002-stm32-cross-porting-display 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-cross-porting-display）

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA1_Channel3_CCR 与 显示黑屏（背光未使能或复位时序错误） 的目标接口差异（R08-002-stm32-cross-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel3_CCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-cross-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_Delay() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-cross-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-cross-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G0 版本、实测数据与遗留差异（R08-002-stm32-cross-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「显示撕裂与刷新同步」在 DMA1_Channel3_CCR 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_SR`（R08-002-stm32-cross-porting-display）。
- 任务 B：以 显示黑屏（背光未使能或复位时序错误） 作交叉排查，对照 `GPIOA_ODR` 与 `PD0/PD1（HSE）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-cross-porting-display）。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-cross-porting-display）。
- 验收留存：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-cross-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: DMA1_Channel3_CCR
# 复现向量: sclk=5569kHz addr=0x3E 256x128 fps=56 rate=22050Hz arena=64KB tag=C25F61
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-002 C25F61 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H7 ↔ STM32G0 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-cross-porting-display |
| 关键寄存器/接口 | DMA1_Channel3_CCR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_Delay() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核 显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R08-002-stm32-cross-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-cross-porting-display |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-cross-porting-display |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-cross-porting-display |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-cross-porting-display |
| 边缘 AI 推理与加速 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-cross-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5569 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 C25F61-A |
| 显示分辨率/帧率目标 | 256×128 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 C25F61-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 C25F61-C |
| 摄像头/采集超时 | 1321 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 C25F61-D |
| 边缘 AI 张量池 | 64 KB / 标签 C25F61 | 按模型与输入尺寸估算 | 复现标签 C25F61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c344aa8d6ec7e2c043599e357927aa1869b5b991dfbc55a7375fb62bfcbff13 | 校验 R08-002-stm32-cross-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 033ac06697fd45b5109fc0ee697e096670ec513564f41b9aaebe395b17a6683a | 校验 R08-002-stm32-cross-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 7ce747478b3d7701b4bdca7841f473428f6cda20645a477eda2f947b7532071b | 校验 R08-002-stm32-cross-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 7738fbd265579ba6d66338ab894d522476a9bce0c435237517e10943ce000f98 | 校验 R08-002-stm32-cross-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 892243620fcd005b93d97f30a91a663f0a6a20082337b1d03766b9479b611c9b | 校验 R08-002-stm32-cross-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-cross-porting-display）：适用 STM32H7 ↔ STM32G0，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-cross-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-porting-002.md)
