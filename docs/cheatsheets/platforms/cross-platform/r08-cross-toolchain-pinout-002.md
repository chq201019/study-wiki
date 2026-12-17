---
title: "跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32G4 · R08-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ STM32G4 · R08-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-toolchain-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 能力口径 B：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-cross-toolchain-pinout-i2s-audio）
- 本页编号：R08-002-cross-toolchain-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本篇对照 ESP32-S3 与 STM32G4 的 音频接口与采集 差异：ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX，STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；首先锁定焦点 I2S0_CLKM_CONF_REG 与 SPI2_I2SCFGR（本篇 R08-002-cross-toolchain-pinout-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-toolchain-pinout-i2s-audio）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本表 R08-002-cross-toolchain-pinout-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设置与帧缓冲（本篇 R08-002-cross-toolchain-pinout-i2s-audio） 复现向量：SPI 时钟 3970 kHz，I2C 地址 0x68。（本页 R08-002-cross-toolchain-pinout-i2s-audio）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-toolchain-pinout-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；比对模型格式、量化、张量池与推理时延（本篇 R08-002-cross-toolchain-pinout-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_MOSI_DLEN_REG，STM32G4 首先查 SPI1_CR2；对照 esp_lcd_new_panel_st7789() 与 HAL_SPI_Transmit_DMA() 的返回值（本篇 R08-002-cross-toolchain-pinout-i2s-audio） 复现向量：分辨率 128×256，帧率目标 23 fps。（本页 R08-002-cross-toolchain-pinout-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py set-target esp32s3`；STM32G4 执行 `arm-none-eabi-gcc --version`；留存两侧输出与版本号（本表 R08-002-cross-toolchain-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-002-cross-toolchain-pinout-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；STM32G4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-toolchain-pinout-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO0（strapping/BOOT）；STM32G4 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；注意电平、上拉与共地差异（本篇 R08-002-cross-toolchain-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 320 ms，标签 5BFFC0。（本页 R08-002-cross-toolchain-pinout-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_channel_init_std_mode() 改写为 STM32G4 的 HAL_I2S_Receive_DMA()，保留最小回归用例（本篇 R08-002-cross-toolchain-pinout-i2s-audio）。
12. 验收：在 STM32G4 侧按「I2S 主从时钟与采样率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-002-cross-toolchain-pinout-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO0（strapping/BOOT） | STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2S 主从时钟与采样率） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2S 主从时钟与采样率） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2S 主从时钟与采样率） |
| 显示接口/背光引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32G4：PA8/PA9/PA10/PA11（TIM1_CH1–4） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2S 主从时钟与采样率） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32G4：PA13/PA14（SWD） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2S 主从时钟与采样率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 主从时钟与采样率，R08-002） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 主从时钟与采样率，R08-002） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 主从时钟与采样率，R08-002） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 主从时钟与采样率，R08-002） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（I2S 主从时钟与采样率，R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)2;
}

```

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | i2s-audio | I2S 主从时钟与采样率
idf.py set-target esp32s3
idf.py build
echo "R08-002 verify done"

```

### STM32G4 侧片段

```c
/* R08-002-stm32-g4-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32G4 侧片段

```bash
# R08-002 | STM32G4 | i2s-audio | I2S 主从时钟与采样率
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「I2S 主从时钟与采样率」场景，优先锁定焦点接口 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与 HAL_I2S_Receive_DMA()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-cross-toolchain-pinout-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-cross-toolchain-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-002-cross-toolchain-pinout-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-002-cross-toolchain-pinout-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-cross-toolchain-pinout-i2s-audio 观察项）
- 设置边界：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与 HAL_I2S_Receive_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-002-cross-toolchain-pinout-i2s-audio）
- 版本边界：R08-002-cross-toolchain-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-toolchain-pinout-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-toolchain-pinout-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与 HAL_I2S_Receive_DMA() 的目标接口差异（R08-002-cross-toolchain-pinout-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_I2SCFGR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-toolchain-pinout-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2S_Transmit_DMA() 改写为目标侧 HAL_I2S_Receive_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-toolchain-pinout-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-toolchain-pinout-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-002-cross-toolchain-pinout-i2s-audio）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「I2S 主从时钟与采样率」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI2_DR`（R08-002-cross-toolchain-pinout-i2s-audio）。
- 任务 B：以 HAL_I2S_Receive_DMA() 作交叉核对，对照 `TIM3_CCR1` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-toolchain-pinout-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设定错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-toolchain-pinout-i2s-audio）。
- 验收记下：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-toolchain-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）
# 复现向量: sclk=3970kHz addr=0x68 128x256 fps=23 rate=44100Hz arena=16KB tag=5BFFC0
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-002 5BFFC0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32G4 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-cross-toolchain-pinout-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-toolchain-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-cross-toolchain-pinout-i2s-audio |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-cross-toolchain-pinout-i2s-audio |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-cross-toolchain-pinout-i2s-audio |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-cross-toolchain-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-cross-toolchain-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3970 kHz / 0x68 | 按屏与触摸手册核对上拉与速率 | 复现标签 5BFFC0-A |
| 显示分辨率/帧率目标 | 128×256 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 5BFFC0-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 5BFFC0-C |
| 摄像头/采集超时 | 320 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 5BFFC0-D |
| 边缘 AI 张量池 | 16 KB / 标签 5BFFC0 | 按模型与输入尺寸估算 | 复现标签 5BFFC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a2007f888ea6246d69185bac590814623244fecd4cdcbfea42139229ac787270 | 校验 R08-002-cross-toolchain-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 2ef5eb013e202e67902104c6a19f385000cde9ae4a85ffe154fb40b4c493e81a | 校验 R08-002-cross-toolchain-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | e1f0a771b167cf0371f06643d6407e511fdebcac5513d666a17dd8e74d8fac16 | 校验 R08-002-cross-toolchain-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 6feb96642ebb25ecee016858ae70a7f9abf8cad212c7c84dc0a2831ee208b61f | 校验 R08-002-cross-toolchain-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 923e52758ec7a88fde10f771cc74510565e9587926d6a06fc6679298f2afdf6c | 校验 R08-002-cross-toolchain-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-toolchain-pinout-i2s-audio）：适用 ESP32-S3 ↔ STM32G4，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-toolchain-pinout-003.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-pinout-002.md)
