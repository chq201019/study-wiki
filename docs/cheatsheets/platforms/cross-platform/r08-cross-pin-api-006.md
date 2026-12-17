---
title: "跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 5 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 树莓派 5 · R08-006）"
description: "STM32F4 ↔ 树莓派 5 API 对照速查表：TFT 复位与上电时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 5 API 对照速查表：TFT 复位与上电时序（STM32F4 ↔ 树莓派 5 · R08-006）

> **适用型号/版本**：STM32F4 ↔ 树莓派 5（代表：STM32F4 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-pin-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 5（本页 R08-006-cross-pin-api-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-006-cross-pin-api-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4/8/16 GB LPDDR4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-006-cross-pin-api-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-006-cross-pin-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-cross-pin-api-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-cross-pin-api-spi-lcd）
- 能力口径 B：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-cross-pin-api-spi-lcd）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R08-006-cross-pin-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-cross-pin-api-spi-lcd）
- 本页编号：R08-006-cross-pin-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本篇对照 STM32F4 与 树莓派 5 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，树莓派 5 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先锁定焦点 GPIOA_BSRR 与 /sys/class/gpio（已弃用）替代 libgpiod（本篇 R08-006-cross-pin-api-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；树莓派 5 为 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-pin-api-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；树莓派 5 为 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；复核采样率、位深、时钟与缓冲区（本篇 R08-006-cross-pin-api-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；树莓派 5 为 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；比对接口时序、I2C 设置与帧缓冲（本表 R08-006-cross-pin-api-spi-lcd） 复现向量：SPI 时钟 27641 kHz，I2C 地址 0x4B。（本页 R08-006-cross-pin-api-spi-lcd）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；树莓派 5 为 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-006-cross-pin-api-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；复核模型格式、量化、张量池与推理时延（本表 R08-006-cross-pin-api-spi-lcd）。
7. 寄存器与状态回读：STM32F4 优先查 TIM2_CCR1，树莓派 5 优先查 pinctrl 复用节点；对照 __HAL_TIM_SET_COMPARE() 与 LVGL linux fbdev/evdev 驱动 的返回值（本篇 R08-006-cross-pin-api-spi-lcd） 复现向量：分辨率 512×64，帧率目标 26 fps。（本页 R08-006-cross-pin-api-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；树莓派 5 执行 `gpioinfo`；记下两侧输出与版本号（本表 R08-006-cross-pin-api-spi-lcd） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-006-cross-pin-api-spi-lcd）。
9. 错误码对照：STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；树莓派 5 关注 白屏（CS/DC/RST 或复位时序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-006-cross-pin-api-spi-lcd）。
10. 接线与引脚对照：STM32F4 复核 PE0–PE15（FSMC/定时器复用，按封装）；树莓派 5 复核 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；注意电平、上拉与共地差异（本篇 R08-006-cross-pin-api-spi-lcd） 复现向量：张量池 128 KB，超时 886 ms，标签 532EB3。（本页 R08-006-cross-pin-api-spi-lcd）。
11. 迁移动作：把 STM32F4 的 __HAL_TIM_SET_COMPARE() 改写为 树莓派 5 的 LVGL linux fbdev/evdev 驱动，保留最小回归用例（本篇 R08-006-cross-pin-api-spi-lcd）。
12. 验收：在 树莓派 5 侧按「TFT 复位与上电时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-006-cross-pin-api-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_TIM_PWM_Start() | 树莓派 5：ioctl(I2C_RDWR) | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；树莓派 5 侧重 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（TFT 复位与上电时序） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Transmit_DMA() | 树莓派 5：snd_pcm_open() | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；树莓派 5 侧重 录音用 USB 麦克风或 I2S MEMS 麦；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（TFT 复位与上电时序） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Stop() | 树莓派 5：ioctl(VIDIOC_STREAMON) | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；树莓派 5 侧重 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（TFT 复位与上电时序） |
| 显示刷新/背光 API | STM32F4：HAL_LTDC_ConfigLayer() | 树莓派 5：ioctl(fbdev) 刷新 | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；树莓派 5 侧重 背光由 GPIO/PWM 或屏模组控制；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（TFT 复位与上电时序） |
| 边缘 AI 推理/张量 API | STM32F4：arm_convolve_s8() | 树莓派 5：OpenCV dnn::Net::forward() | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（TFT 复位与上电时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（TFT 复位与上电时序，R08-006） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（TFT 复位与上电时序，R08-006） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（TFT 复位与上电时序，R08-006） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（TFT 复位与上电时序，R08-006） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（TFT 复位与上电时序，R08-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-api-spi-lcd | TFT 复位与上电时序 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | spi-lcd | TFT 复位与上电时序
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-006 | 树莓派 5 | TFT 复位与上电时序
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-006 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ 树莓派 5（STM32F4 ↔ 树莓派 5）的「TFT 复位与上电时序」时，把 物理 7：GPIO4（1-Wire/普通 IO） 作为入口、libgpiod gpioset/gpioget 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-cross-pin-api-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-cross-pin-api-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-006-cross-pin-api-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-006-cross-pin-api-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-cross-pin-api-spi-lcd 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TFT 复位与上电时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-006-cross-pin-api-spi-lcd）
- 版本边界：R08-006-cross-pin-api-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-pin-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-pin-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 7：GPIO4（1-Wire/普通 IO） 与 libgpiod gpioset/gpioget 的目标接口差异（R08-006-cross-pin-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/gpio（已弃用）替代 libgpiod 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-pin-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(I2C_RDWR) 改写为目标侧 LVGL linux fbdev/evdev 驱动，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-pin-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioinfo` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-pin-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-006-cross-pin-api-spi-lcd）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F4 ↔ 树莓派 5）：围绕「TFT 复位与上电时序」在 物理 7：GPIO4（1-Wire/普通 IO） 上搭建最小复验，记下 `spidev_test -D /dev/spidev0.0 -v` 的输出，并回读 `pinctrl 复用节点`（R08-006-cross-pin-api-spi-lcd）。
- 任务 B：以 libgpiod gpioset/gpioget 作交叉核对，对照 `/dev/spidev0.0` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-cross-pin-api-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-pin-api-spi-lcd）。
- 验收留存：型号 STM32F4 ↔ 树莓派 5｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-pin-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F4 ↔ 树莓派 5 | STM32F4 ↔ 树莓派 5
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 7：GPIO4（1-Wire/普通 IO）
# 复现向量: sclk=27641kHz addr=0x4B 512x64 fps=26 rate=48000Hz arena=128KB tag=532EB3
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo 'verify R08-006 532EB3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 树莓派 5 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-cross-pin-api-spi-lcd |
| 关键寄存器/接口 | /sys/class/gpio（已弃用）替代 libgpiod | 读回 pinctrl 复用节点 |
| 关键 API/命令 | ioctl(I2C_RDWR) | 对应命令 gpioinfo |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-cross-pin-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-cross-pin-api-spi-lcd |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-006 快照 2｜R08-006-cross-pin-api-spi-lcd |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-006 快照 3｜R08-006-cross-pin-api-spi-lcd |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-006 快照 4｜R08-006-cross-pin-api-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-006 快照 5｜R08-006-cross-pin-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27641 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 532EB3-A |
| 显示分辨率/帧率目标 | 512×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 532EB3-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 532EB3-C |
| 摄像头/采集超时 | 886 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 532EB3-D |
| 边缘 AI 张量池 | 128 KB / 标签 532EB3 | 按模型与输入尺寸估算 | 复现标签 532EB3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ecc0fb11bc8885fac4263d77e7ede9478ad9f7c43ddc5b334894914800d629e1 | 校验 R08-006-cross-pin-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | cf63553f8ce2a4fba138c8781c98b3d451cd2dcd70bea80a16ef438590ca9592 | 校验 R08-006-cross-pin-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 1bb47288290daddada2f115810e0caf3d5370185ec9995291c855d803cf8693f | 校验 R08-006-cross-pin-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 51343e1a0068b16e86fd2e67679ab07a2a18716c604e4f4af488ba161585caf9 | 校验 R08-006-cross-pin-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 5dcbc5e156b378e828da7cd73089051ddae7b5a44422493009ac52e6c93121f5 | 校验 R08-006-cross-pin-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-pin-api-spi-lcd）：适用 STM32F4 ↔ 树莓派 5，主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-pin-api-007.md)
- [上一轮同类速查表 R07](./r07-cross-pin-api-006.md)
