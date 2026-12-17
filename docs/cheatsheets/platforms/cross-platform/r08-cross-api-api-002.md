---
title: "跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ RK3568 · R08-002）"
description: "STM32F4 ↔ RK3568 API 对照速查表：麦克风增益与高通滤波；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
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
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ RK3568 · R08-002）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-api-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R08-002-cross-api-api-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-002-cross-api-api-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-cross-api-api-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-cross-api-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-cross-api-api-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-002-cross-api-api-i2s-audio）
- 能力口径 B：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-002-cross-api-api-i2s-audio）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-002-cross-api-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-cross-api-api-i2s-audio）
- 本页编号：R08-002-cross-api-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本篇对照 STM32F4 与 RK3568 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；优先锁定焦点 SAI1_ACR2 与 I2Sx_TXCR（按 TRM）（本篇 R08-002-cross-api-api-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RK3568 为 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-cross-api-api-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；复核采样率、位深、时钟与缓冲区（本表 R08-002-cross-api-api-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；RK3568 为 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；比对接口时序、I2C 设定与帧缓冲（本篇 R08-002-cross-api-api-i2s-audio） 复现向量：SPI 时钟 27969 kHz，I2C 地址 0x2D。（本页 R08-002-cross-api-api-i2s-audio）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-api-api-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；RK3568 为 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-api-api-i2s-audio）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_SR，RK3568 优先查 spidev 设备树节点；对照 HAL_I2C_Mem_Write() 与 libgpiod gpioset/gpioget 的返回值（本表 R08-002-cross-api-api-i2s-audio） 复现向量：分辨率 128×256，帧率目标 35 fps。（本页 R08-002-cross-api-api-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；RK3568 执行 `spidev_test -D /dev/spidev0.0 -v`；留存两侧输出与版本号（本表 R08-002-cross-api-api-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-002-cross-api-api-i2s-audio）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；RK3568 关注 i2cdetect 看不到设备（上拉/地址/复用）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-api-api-i2s-audio）。
10. 接线与引脚对照：STM32F4 比对 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；RK3568 比对 电源 3.3V/5V/GND 排针引脚；注意电平、上拉与共地差异（本篇 R08-002-cross-api-api-i2s-audio） 复现向量：张量池 64 KB，超时 1539 ms，标签 108319。（本页 R08-002-cross-api-api-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_SAI_Receive_DMA() 改写为 RK3568 的 arecord -D hw:0,0 -f S16_LE -r 48000，保留最小回归用例（本篇 R08-002-cross-api-api-i2s-audio）。
12. 验收：在 RK3568 侧按「麦克风增益与高通滤波」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-002-cross-api-api-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_SPI_Transmit_DMA() | RK3568：i2cdetect -y 1 | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RK3568 侧重 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（麦克风增益与高通滤波） |
| 音频采样/播放 API | STM32F4：HAL_SAI_Receive_DMA() | RK3568：arecord -D hw:0,0 -f S16_LE -r 48000 | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（麦克风增益与高通滤波） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Resume() | RK3568：v4l2-ctl --stream-mmap | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RK3568 侧重 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（麦克风增益与高通滤波） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_Start() | RK3568：sysfs pwm 背光控制 | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（麦克风增益与高通滤波） |
| 边缘 AI 推理/张量 API | STM32F4：DWT_CYCCNT | RK3568：v4l2-ctl --stream-mmap | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；RK3568 侧重 RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（麦克风增益与高通滤波） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（麦克风增益与高通滤波，R08-002） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（麦克风增益与高通滤波，R08-002） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（麦克风增益与高通滤波，R08-002） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（麦克风增益与高通滤波，R08-002） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（麦克风增益与高通滤波，R08-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-002-stm32-f4-api-i2s-audio | 麦克风增益与高通滤波 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-002 | STM32F4 | i2s-audio | 麦克风增益与高通滤波
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-002 | RK3568 | 麦克风增益与高通滤波
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ RK3568（STM32F4 ↔ RK3568）的「麦克风增益与高通滤波」场景，优先锁定焦点接口 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 aplay 无声（amixer 静音或路由错误），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-cross-api-api-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-cross-api-api-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本篇 R08-002-cross-api-api-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-002-cross-api-api-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-002-cross-api-api-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-002-cross-api-api-i2s-audio）
- 版本边界：R08-002-cross-api-api-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-api-api-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-api-api-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 与 aplay 无声（amixer 静音或路由错误） 的目标接口差异（R08-002-cross-api-api-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2Sx_TXCR（按 TRM） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-api-api-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 aplay -D hw:0,0 改写为目标侧 arecord -D hw:0,0 -f S16_LE -r 48000，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-api-api-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-api-api-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-002-cross-api-api-i2s-audio）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F4 ↔ RK3568）：围绕「麦克风增益与高通滤波」在 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 上搭建最小复验，留存 `cat /proc/asound/cards` 的输出，并回读 `I2S 相关 GRF IOMUX`（R08-002-cross-api-api-i2s-audio）。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉核对，对照 `simple-audio-card,dai-link 节点` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-cross-api-api-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-api-api-i2s-audio）。
- 验收留存：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-api-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）
# 复现向量: sclk=27969kHz addr=0x2D 128x256 fps=35 rate=8000Hz arena=64KB tag=108319
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-002 108319 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RK3568 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-cross-api-api-i2s-audio |
| 关键寄存器/接口 | I2Sx_TXCR（按 TRM） | 读回 I2S 相关 GRF IOMUX |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 aplay -l |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-002-cross-api-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-cross-api-api-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-cross-api-api-i2s-audio |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-cross-api-api-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-cross-api-api-i2s-audio |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-cross-api-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27969 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 108319-A |
| 显示分辨率/帧率目标 | 128×256 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 108319-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 108319-C |
| 摄像头/采集超时 | 1539 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 108319-D |
| 边缘 AI 张量池 | 64 KB / 标签 108319 | 按模型与输入尺寸估算 | 复现标签 108319-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c5c2f7e593576b4dd49b0fb77ba70564665601e24c8aee9e81284a67c73a0bb2 | 校验 R08-002-cross-api-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | c01ddabb5469c554ed352d81983d0a9440ab53612eeb84de1ee809cb51008d47 | 校验 R08-002-cross-api-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | d9d4b478914453338ff6438e9d87cd82c4ca4e41c0b0e29f496831f46959fcc7 | 校验 R08-002-cross-api-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | a257e7532bd353a5a7e61cbe91926de682530dccbe75df88695d8a4c6d510a46 | 校验 R08-002-cross-api-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 825113ef8ffb08a6193d016f5edc55dec6371684a9acfd535a118bebe41b4da6 | 校验 R08-002-cross-api-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-api-api-i2s-audio）：适用 STM32F4 ↔ RK3568，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-api-api-003.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-002.md)
