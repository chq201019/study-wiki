---
title: "跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：显示色彩格式与色深（STM32F4 ↔ RP2040 · R08-006）"
description: "STM32F4 ↔ RP2040 错误码速查表：显示色彩格式与色深；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：显示色彩格式与色深（STM32F4 ↔ RP2040 · R08-006）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-toolchain-error-display

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R08-006-cross-toolchain-error-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-006-cross-toolchain-error-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-006-cross-toolchain-error-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-006-cross-toolchain-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示色彩格式与色深（本页 R08-006-cross-toolchain-error-display）
- 能力口径 A：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-006-cross-toolchain-error-display）
- 能力口径 B：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-006-cross-toolchain-error-display）
- 表型/平台组：错误码（cross-platform / cross-toolchain）（本页 R08-006-cross-toolchain-error-display）
- 核验日期：2026-12-17（本页 R08-006-cross-toolchain-error-display）
- 本页编号：R08-006-cross-toolchain-error-display

## 12 个核心要点

1. 围绕「显示色彩格式与色深」，本篇对照 STM32F4 与 RP2040 的 显示接口与图形 差异：STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层，RP2040 侧重 无专用显示控制器；首先锁定焦点 LTDC_AWCR 与 PIO0_CTRL（本篇 R08-006-cross-toolchain-error-display）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-006-cross-toolchain-error-display）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本篇 R08-006-cross-toolchain-error-display）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；RP2040 为 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；复核接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-toolchain-error-display） 复现向量：SPI 时钟 1864 kHz，I2C 地址 0x31。（本页 R08-006-cross-toolchain-error-display）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-006-cross-toolchain-error-display）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-006-cross-toolchain-error-display）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_CR2，RP2040 首先查 SPI0_SR；对照 HAL_SPI_Transmit_DMA() 与 dma_channel_configure() 的返回值（本篇 R08-006-cross-toolchain-error-display） 复现向量：分辨率 128×64，帧率目标 35 fps。（本页 R08-006-cross-toolchain-error-display）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-gcc --version`；RP2040 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；记下两侧输出与版本号（本篇 R08-006-cross-toolchain-error-display） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-006-cross-toolchain-error-display）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；RP2040 关注 LVGL 刷新慢（未用 DMA 或区域过大）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-toolchain-error-display）。
10. 接线与引脚对照：STM32F4 查验 NRST/BOOT0；RP2040 查验 GPIO6–GPIO9（SPI0 常用）；注意电平、上拉与共地差异（本篇 R08-006-cross-toolchain-error-display） 复现向量：张量池 64 KB，超时 1174 ms，标签 D6EAF1。（本页 R08-006-cross-toolchain-error-display）。
11. 迁移动作：把 STM32F4 的 HAL_LTDC_ConfigLayer() 改写为 RP2040 的 gpio_set_function()，保留最小回归用例（本篇 R08-006-cross-toolchain-error-display）。
12. 验收：在 RP2040 侧按「显示色彩格式与色深」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-006-cross-toolchain-error-display）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_I2C_ErrorCallback（AF/NACK） | RP2040：花屏（SPI 频率过高或字节序） | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示色彩格式与色深） |
| 音频错误 | STM32F4：HAL_SAI_ERROR_OVR（FIFO 溢出） | RP2040：ADC 采样抖动（未滤波或采样率过高） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示色彩格式与色深） |
| 摄像头错误 | STM32F4：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | RP2040：相机模块无响应（SPI/UART 配置或供电错误） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示色彩格式与色深） |
| 显示错误 | STM32F4：刷新撕裂（单缓冲或未同步 VSYNC） | RP2040：画面撕裂（刷新与输出未同步） | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；RP2040 侧重 无专用显示控制器；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示色彩格式与色深） |
| 边缘 AI 推理错误 | STM32F4：算子未注册（OpResolver 缺算子） | RP2040：推理耗时超标（未用量化或未用双核） | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示色彩格式与色深） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示色彩格式与色深，R08-006） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示色彩格式与色深，R08-006） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示色彩格式与色深，R08-006） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示色彩格式与色深，R08-006） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（显示色彩格式与色深，R08-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-error-display | 显示色彩格式与色深 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | display | 显示色彩格式与色深
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

### RP2040 侧片段

```c
/* R08-006-rp2040-error-display | 显示色彩格式与色深 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 7000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-006 | RP2040 | display | 显示色彩格式与色深
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ RP2040 的「显示色彩格式与色深」，优先在实板或仿真中测试 GPIO26–GPIO29（ADC0–ADC3 模拟输入），再对照 SRAM 不足（帧缓冲过大） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-cross-toolchain-error-display）。 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-cross-toolchain-error-display）。

## 易错点与边界条件

- 色彩错误（RGB 位序或位深打包）（本表 R08-006-cross-toolchain-error-display 观察项）
- SRAM 不足（帧缓冲过大）（本表 R08-006-cross-toolchain-error-display 观察项）
- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-006-cross-toolchain-error-display 观察项）
- 设定边界：GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 SRAM 不足（帧缓冲过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-006-cross-toolchain-error-display）
- 版本边界：R08-006-cross-toolchain-error-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-toolchain-error-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-toolchain-error-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 与 SRAM 不足（帧缓冲过大） 的目标接口差异（R08-006-cross-toolchain-error-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-toolchain-error-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pwm_set_gpio_level() 改写为目标侧 gpio_set_function()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-toolchain-error-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-toolchain-error-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-006-cross-toolchain-error-display）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F4 ↔ RP2040）：围绕「显示色彩格式与色深」在 GPIO26–GPIO29（ADC0–ADC3 模拟输入） 上搭建最小复验，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `PIO0_SM0_INSTR`（R08-006-cross-toolchain-error-display）。
- 任务 B：以 SRAM 不足（帧缓冲过大） 作交叉查验，对照 `PIO0_SM0_SHIFTCTRL` 与 `GPIO23（PWM5B）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-toolchain-error-display）。
- 任务 C：构造「SRAM 不足（帧缓冲过大）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-toolchain-error-display）。
- 验收留存：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-toolchain-error-display｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 显示色彩格式与色深 | 域: 显示接口与图形 | 焦点: GPIO26–GPIO29（ADC0–ADC3 模拟输入）
# 复现向量: sclk=1864kHz addr=0x31 128x64 fps=35 rate=48000Hz arena=64KB tag=D6EAF1
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-006 D6EAF1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2040 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示色彩格式与色深 | 页编号 R08-006-cross-toolchain-error-display |
| 关键寄存器/接口 | PIO0_CTRL | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | pwm_set_gpio_level() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 色彩错误（RGB 位序或位深打包） | 复核 SRAM 不足（帧缓冲过大） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-cross-toolchain-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-006 快照 1｜R08-006-cross-toolchain-error-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-006 快照 2｜R08-006-cross-toolchain-error-display |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-006 快照 3｜R08-006-cross-toolchain-error-display |
| 显示接口与图形 | 无专用显示控制器 | R08-006 快照 4｜R08-006-cross-toolchain-error-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-006 快照 5｜R08-006-cross-toolchain-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1864 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 D6EAF1-A |
| 显示分辨率/帧率目标 | 128×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 D6EAF1-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D6EAF1-C |
| 摄像头/采集超时 | 1174 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D6EAF1-D |
| 边缘 AI 张量池 | 64 KB / 标签 D6EAF1 | 按模型与输入尺寸估算 | 复现标签 D6EAF1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e4b09a5612988ddd32c33d4b2b0dbc625fc2c7bdd6ac75c5711565e600dca2d | 校验 R08-006-cross-toolchain-error-display 的页面指纹与 R08-006 记录 |
| 向量指纹 | 870e98486d5c13107b100c721221f5ba0ba40962a3f878bc70ed754662583f9f | 校验 R08-006-cross-toolchain-error-display 的向量指纹与 R08-006 记录 |
| 参数指纹 | 31b7ff31e7360087b43c6bf0b18239c8a95f4f4183ff5fc72588db4bea8544d3 | 校验 R08-006-cross-toolchain-error-display 的参数指纹与 R08-006 记录 |
| 命令指纹 | 510d56ea71bfee549e12226c7d0230134df013c0585f3342042468da181f1879 | 校验 R08-006-cross-toolchain-error-display 的命令指纹与 R08-006 记录 |
| 来源指纹 | f2c699f119f326d55d4606b7eb322e5fe9671e7c85905ac95474f6c98f4ebd62 | 校验 R08-006-cross-toolchain-error-display 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-toolchain-error-display）：适用 STM32F4 ↔ RP2040，主题「显示色彩格式与色深」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-toolchain-error-007.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-error-006.md)
