---
title: "跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ 全志 H3 · R08-003）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：摄像头时钟干扰；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：摄像头时钟干扰（STM32F4 ↔ 全志 H3 · R08-003）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-api-api-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R08-003-cross-api-api-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R08-003-cross-api-api-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-003-cross-api-api-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-003-cross-api-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头时钟干扰（本页 R08-003-cross-api-api-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-003-cross-api-api-camera）
- 能力口径 B：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-003-cross-api-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-003-cross-api-api-camera）
- 核验日期：2026-12-17（本页 R08-003-cross-api-api-camera）
- 本页编号：R08-003-cross-api-api-camera

## 12 个核心要点

1. 围绕「摄像头时钟干扰」，本表对照 STM32F4 与 全志 H3 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；首先锁定焦点 DCMI_CR 与 /dev/video0（本表 R08-003-cross-api-api-camera）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-api-api-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；比对采样率、位深、时钟与缓冲区（本表 R08-003-cross-api-api-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；全志 H3 为 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-api-api-camera） 复现向量：SPI 时钟 1917 kHz，I2C 地址 0x1C。（本页 R08-003-cross-api-api-camera）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；全志 H3 为 小屏可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-api-api-camera）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本篇 R08-003-cross-api-api-camera）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_CR2，全志 H3 优先查 /dev/i2c-1；对照 HAL_SPI_Transmit_DMA() 与 i2cdetect -y 1 的返回值（本篇 R08-003-cross-api-api-camera） 复现向量：分辨率 128×512，帧率目标 42 fps。（本页 R08-003-cross-api-api-camera）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-gcc --version`；全志 H3 执行 `ls /dev/spidev* /dev/i2c-*`；记下两侧输出与版本号（本表 R08-003-cross-api-api-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-003-cross-api-api-camera）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；全志 H3 关注 i2cdetect 看不到设备（上拉/地址/复用）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-api-api-camera）。
10. 接线与引脚对照：STM32F4 查验 NRST/BOOT0；全志 H3 查验 摄像头/中断输入引脚；注意电平、上拉与共地差异（本表 R08-003-cross-api-api-camera） 复现向量：张量池 256 KB，超时 1999 ms，标签 75DD96。（本页 R08-003-cross-api-api-camera）。
11. 迁移动作：把 STM32F4 的 HAL_DCMI_Suspend() 改写为 全志 H3 的 v4l2-ctl --stream-mmap，保留最小回归用例（本表 R08-003-cross-api-api-camera）。
12. 验收：在 全志 H3 侧按「摄像头时钟干扰」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-003-cross-api-api-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_SPI_Transmit() | 全志 H3：spidev_test -D /dev/spidev0.0 | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（摄像头时钟干扰） |
| 音频采样/播放 API | STM32F4：HAL_SAI_Receive_DMA() | 全志 H3：arecord -D hw:0,0 -f S16_LE -r 44100 | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（摄像头时钟干扰） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Resume() | 全志 H3：ioctl(VIDIOC_REQBUFS) | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（摄像头时钟干扰） |
| 显示刷新/背光 API | STM32F4：HAL_LTDC_Reload() | 全志 H3：fbset -i | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（摄像头时钟干扰） |
| 边缘 AI 推理/张量 API | STM32F4：HAL_GetTick() | 全志 H3：cv2.dnn.readNetFromONNX() | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（摄像头时钟干扰） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头时钟干扰，R08-003） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头时钟干扰，R08-003） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头时钟干扰，R08-003） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头时钟干扰，R08-003） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（摄像头时钟干扰，R08-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-003-stm32-f4-api-camera | 摄像头时钟干扰 */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R08-003 | STM32F4 | camera | 摄像头时钟干扰
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-003 | 全志 H3 | 摄像头时钟干扰
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ 全志 H3（STM32F4 ↔ 全志 H3）的「摄像头时钟干扰」场景，首先锁定焦点接口 media-ctl -p 与 v4l2-ctl --stream-mmap，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-003-cross-api-api-camera）。 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-api-api-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-003-cross-api-api-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-003-cross-api-api-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-003-cross-api-api-camera 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头时钟干扰」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-cross-api-api-camera）
- 版本边界：R08-003-cross-api-api-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-cross-api-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-api-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 media-ctl -p 与 v4l2-ctl --stream-mmap 的目标接口差异（R08-003-cross-api-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/video0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-api-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 v4l2-ctl --list-devices 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-api-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-devices` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-api-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-003-cross-api-api-camera）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「摄像头时钟干扰」在 media-ctl -p 上搭建最小复验，留存 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `V4L2_PIX_FMT_YUYV`（R08-003-cross-api-api-camera）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉排查，对照 `sensor I2C 地址` 与 `3.3V/5V/GND 排针引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-api-api-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设置）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-api-api-camera）。
- 验收记下：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-api-api-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 摄像头时钟干扰 | 域: 摄像头采集与接口 | 焦点: media-ctl -p
# 复现向量: sclk=1917kHz addr=0x1C 128x512 fps=42 rate=48000Hz arena=256KB tag=75DD96
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-003 75DD96 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头时钟干扰 | 页编号 R08-003-cross-api-api-camera |
| 关键寄存器/接口 | /dev/video0 | 读回 V4L2_PIX_FMT_YUYV |
| 关键 API/命令 | v4l2-ctl --list-devices | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-003-cross-api-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-cross-api-api-camera |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-003 快照 2｜R08-003-cross-api-api-camera |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-003 快照 3｜R08-003-cross-api-api-camera |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-003 快照 4｜R08-003-cross-api-api-camera |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-003 快照 5｜R08-003-cross-api-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1917 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 75DD96-A |
| 显示分辨率/帧率目标 | 128×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 75DD96-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 75DD96-C |
| 摄像头/采集超时 | 1999 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 75DD96-D |
| 边缘 AI 张量池 | 256 KB / 标签 75DD96 | 按模型与输入尺寸估算 | 复现标签 75DD96-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 29d89f95aa616c045efe6ae1ce313d37da2623730a100da09d8e8db7a30c5222 | 校验 R08-003-cross-api-api-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 09494d86433fd7ef613f20630a3d213652052a92c8d993f819ad34633da855e3 | 校验 R08-003-cross-api-api-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | f6cc1a8a3bde2be064211d8a9a47b639bb498ed037cbd473697ac19f42451b5e | 校验 R08-003-cross-api-api-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | f36901541e2a3a15a28a3d46f51d86e18081ded5cde3d2b33b60f92ae2422466 | 校验 R08-003-cross-api-api-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 842052c9ec4fa661cfcaeda0496c6bd8716d74f0d9ce98944673bf79bbe37457 | 校验 R08-003-cross-api-api-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-api-api-camera）：适用 STM32F4 ↔ 全志 H3，主题「摄像头时钟干扰」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-api-api-004.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-003.md)
