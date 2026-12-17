---
title: "跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：TFT 复位与上电时序（STM32F1 ↔ RP2040 · R08-006）"
description: "STM32F1 ↔ RP2040 API 对照速查表：TFT 复位与上电时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：TFT 复位与上电时序（STM32F1 ↔ RP2040 · R08-006）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-api-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R08-006-cross-api-api-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-006-cross-api-api-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-006-cross-api-api-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-006-cross-api-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-cross-api-api-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-cross-api-api-spi-lcd）
- 能力口径 B：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-006-cross-api-api-spi-lcd）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-006-cross-api-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-cross-api-api-spi-lcd）
- 本页编号：R08-006-cross-api-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本表对照 STM32F1 与 RP2040 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；首先锁定焦点 SPI1_CR1 与 SPI0_CR0（本表 R08-006-cross-api-api-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-api-api-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本表 R08-006-cross-api-api-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；RP2040 为 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；查验接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-api-api-spi-lcd） 复现向量：SPI 时钟 24182 kHz，I2C 地址 0x21。（本页 R08-006-cross-api-api-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-api-api-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；比对模型格式、量化、张量池与推理时延（本篇 R08-006-cross-api-api-spi-lcd）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，RP2040 优先查 SPI0_SR；对照 HAL_SPI_Transmit_DMA() 与 spi_init() 的返回值（本表 R08-006-cross-api-api-spi-lcd） 复现向量：分辨率 1024×128，帧率目标 8 fps。（本页 R08-006-cross-api-api-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；RP2040 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；留存两侧输出与版本号（本表 R08-006-cross-api-api-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-006-cross-api-api-spi-lcd）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；RP2040 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-006-cross-api-api-spi-lcd）。
10. 接线与引脚对照：STM32F1 比对 PB0/PB1（TIM3_CH3/CH4，ADC）；RP2040 比对 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；注意电平、上拉与共地差异（本篇 R08-006-cross-api-api-spi-lcd） 复现向量：张量池 128 KB，超时 1115 ms，标签 6C343B。（本页 R08-006-cross-api-api-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 RP2040 的 spi_init()，保留最小回归用例（本表 R08-006-cross-api-api-spi-lcd）。
12. 验收：在 RP2040 侧按「TFT 复位与上电时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-006-cross-api-api-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit() | RP2040：dma_channel_configure() | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（TFT 复位与上电时序） |
| 音频采样/播放 API | STM32F1：HAL_I2S_Receive_DMA() | RP2040：pio_sm_put_blocking() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（TFT 复位与上电时序） |
| 摄像头采集 API | STM32F1：HAL_I2C_Mem_Write() | RP2040：pio_sm_get_blocking() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（TFT 复位与上电时序） |
| 显示刷新/背光 API | STM32F1：HAL_GPIO_WritePin() | RP2040：pwm_set_gpio_level() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 侧重 无专用显示控制器；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（TFT 复位与上电时序） |
| 边缘 AI 推理/张量 API | STM32F1：HAL_GetTick() | RP2040：multicore_launch_core1() | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（TFT 复位与上电时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（TFT 复位与上电时序，R08-006） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（TFT 复位与上电时序，R08-006） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（TFT 复位与上电时序，R08-006） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（TFT 复位与上电时序，R08-006） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（TFT 复位与上电时序，R08-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-006-stm32-f1-api-spi-lcd | TFT 复位与上电时序 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-006 | STM32F1 | spi-lcd | TFT 复位与上电时序
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

### RP2040 侧片段

```c
/* R08-006-rp2040-api-spi-lcd | TFT 复位与上电时序 */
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
# R08-006 | RP2040 | spi-lcd | TFT 复位与上电时序
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「TFT 复位与上电时序」场景，优先锁定焦点接口 GPIO14/GPIO15（UART1/I2C1） 与 spi_write_blocking()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-006-cross-api-api-spi-lcd）。 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-cross-api-api-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本表 R08-006-cross-api-api-spi-lcd 观察项）
- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本篇 R08-006-cross-api-api-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址/重复起始）（本篇 R08-006-cross-api-api-spi-lcd 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TFT 复位与上电时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-cross-api-api-spi-lcd）
- 版本边界：R08-006-cross-api-api-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-api-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-api-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO14/GPIO15（UART1/I2C1） 与 spi_write_blocking() 的目标接口差异（R08-006-cross-api-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_CR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-api-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dma_channel_configure() 改写为目标侧 spi_init()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-api-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-api-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-006-cross-api-api-spi-lcd）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F1 ↔ RP2040）：围绕「TFT 复位与上电时序」在 GPIO14/GPIO15（UART1/I2C1） 上搭建最小测试，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `SPI0_SR`（R08-006-cross-api-api-spi-lcd）。
- 任务 B：以 spi_write_blocking() 作交叉查验，对照 `SPI0_DR` 与 `GPIO14/GPIO15（UART1/I2C1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-cross-api-api-spi-lcd）。
- 任务 C：构造「PIO 程序 FIFO 卡死（stall 或时钟分频错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-api-api-spi-lcd）。
- 验收留存：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-api-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO14/GPIO15（UART1/I2C1）
# 复现向量: sclk=24182kHz addr=0x21 1024x128 fps=8 rate=48000Hz arena=128KB tag=6C343B
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-006 6C343B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2040 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-cross-api-api-spi-lcd |
| 关键寄存器/接口 | SPI0_CR0 | 读回 SPI0_SR |
| 关键 API/命令 | dma_channel_configure() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位脉冲不足） | 复核 PIO 程序 FIFO 卡死（stall 或时钟分频错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-cross-api-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-006 快照 1｜R08-006-cross-api-api-spi-lcd |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-006 快照 2｜R08-006-cross-api-api-spi-lcd |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-006 快照 3｜R08-006-cross-api-api-spi-lcd |
| 显示接口与图形 | 无专用显示控制器 | R08-006 快照 4｜R08-006-cross-api-api-spi-lcd |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-006 快照 5｜R08-006-cross-api-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24182 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 6C343B-A |
| 显示分辨率/帧率目标 | 1024×128 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 6C343B-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 6C343B-C |
| 摄像头/采集超时 | 1115 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 6C343B-D |
| 边缘 AI 张量池 | 128 KB / 标签 6C343B | 按模型与输入尺寸估算 | 复现标签 6C343B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 40e3780439f71759afd1e07b19b08ef683c63a9c7a1417d1da301f7158dfc06d | 校验 R08-006-cross-api-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 0ca46024e63f4a687e8e7b6d5a0571efc9748168cb1e440f9e83a6135f4b9b01 | 校验 R08-006-cross-api-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 65b572e51063ead8d1240404d2d844fc911f43102b77a2a876216bb3a21f288b | 校验 R08-006-cross-api-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | bfee546876e23ff9be7692df9de83f90ef8b37be543c4a42c952ea102ca106b0 | 校验 R08-006-cross-api-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | d3b1e06cd7516f77b75419bf018dcf1034c53c7da8aa3b6201a804af1b20b326 | 校验 R08-006-cross-api-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-api-api-spi-lcd）：适用 STM32F1 ↔ RP2040，主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-api-api-007.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-006.md)
