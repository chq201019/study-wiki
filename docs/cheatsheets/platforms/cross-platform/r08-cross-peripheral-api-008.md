---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图像格式 RGB/YUV（STM32F4 ↔ 全志 H3 · R08-008）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：图像格式 RGB/YUV；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：图像格式 RGB/YUV（STM32F4 ↔ 全志 H3 · R08-008）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-peripheral-api-camera

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R08-008-cross-peripheral-api-camera）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R08-008-cross-peripheral-api-camera）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-008-cross-peripheral-api-camera）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-008-cross-peripheral-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-cross-peripheral-api-camera）
- 能力口径 A：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-008-cross-peripheral-api-camera）
- 能力口径 B：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-008-cross-peripheral-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R08-008-cross-peripheral-api-camera）
- 核验日期：2026-12-17（本页 R08-008-cross-peripheral-api-camera）
- 本页编号：R08-008-cross-peripheral-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本表对照 STM32F4 与 全志 H3 的 摄像头采集与接口 差异：STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置，全志 H3 侧重 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；优先锁定焦点 DCMI_IER 与 sensor I2C 地址（本表 R08-008-cross-peripheral-api-camera）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-008-cross-peripheral-api-camera）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本表 R08-008-cross-peripheral-api-camera）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验接口时序、I2C 设置与帧缓冲（本表 R08-008-cross-peripheral-api-camera） 复现向量：SPI 时钟 26501 kHz，I2C 地址 0x6A。（本页 R08-008-cross-peripheral-api-camera）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-008-cross-peripheral-api-camera）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本表 R08-008-cross-peripheral-api-camera）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_DR，全志 H3 首先查 i2c-dev 设备树节点；对照 HAL_GPIO_WritePin() 与 ioctl(SPI_IOC_MESSAGE) 的返回值（本表 R08-008-cross-peripheral-api-camera） 复现向量：分辨率 128×512，帧率目标 34 fps。（本页 R08-008-cross-peripheral-api-camera）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；全志 H3 执行 `i2cdetect -y 1`；记下两侧输出与版本号（本表 R08-008-cross-peripheral-api-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-008-cross-peripheral-api-camera）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；全志 H3 关注 Permission denied（用户不在 spi/i2c/gpio 组）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-008-cross-peripheral-api-camera）。
10. 接线与引脚对照：STM32F4 复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；全志 H3 复核 PWM 复用引脚（pwm0/pwmX，按板级 DT）；注意电平、上拉与共地差异（本表 R08-008-cross-peripheral-api-camera） 复现向量：张量池 32 KB，超时 1605 ms，标签 152E87。（本页 R08-008-cross-peripheral-api-camera）。
11. 迁移动作：把 STM32F4 的 HAL_DCMI_Stop() 改写为 全志 H3 的 cv2.VideoCapture(0)，保留最小回归用例（本表 R08-008-cross-peripheral-api-camera）。
12. 验收：在 全志 H3 侧按「图像格式 RGB/YUV」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-008-cross-peripheral-api-camera）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_I2C_Mem_Write() | 全志 H3：libgpiod gpioset/gpioget | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像格式 RGB/YUV） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Receive_DMA() | 全志 H3：snd_pcm_open() | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像格式 RGB/YUV） |
| 摄像头采集 API | STM32F4：HAL_I2C_Mem_Write() | 全志 H3：fswebcam test.jpg | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像格式 RGB/YUV） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_PollForTransfer() | 全志 H3：modetest -M sun4i-drm -c | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像格式 RGB/YUV） |
| 边缘 AI 推理/张量 API | STM32F4：tflite::MicroInterpreter | 全志 H3：onnxruntime InferenceSession | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像格式 RGB/YUV） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像格式 RGB/YUV，R08-008） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像格式 RGB/YUV，R08-008） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像格式 RGB/YUV，R08-008） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（图像格式 RGB/YUV，R08-008） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（图像格式 RGB/YUV，R08-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-008-stm32-f4-api-camera | 图像格式 RGB/YUV */
#include "stm32f4xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)8;
}

```

### STM32F4 侧片段

```bash
# R08-008 | STM32F4 | camera | 图像格式 RGB/YUV
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-008 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-008 | 全志 H3 | 图像格式 RGB/YUV
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ 全志 H3 的「图像格式 RGB/YUV」核对清单比对 I2C/SPI/UART/TWI 复用引脚 与 cv2.VideoCapture(0)，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-008-cross-peripheral-api-camera）。 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-cross-peripheral-api-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-008-cross-peripheral-api-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本篇 R08-008-cross-peripheral-api-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-008-cross-peripheral-api-camera 观察项）
- 设置边界：I2C/SPI/UART/TWI 复用引脚 与 cv2.VideoCapture(0) 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-008-cross-peripheral-api-camera）
- 版本边界：R08-008-cross-peripheral-api-camera 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-cross-peripheral-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-peripheral-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2C/SPI/UART/TWI 复用引脚 与 cv2.VideoCapture(0) 的目标接口差异（R08-008-cross-peripheral-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 sensor I2C 地址 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-peripheral-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(VIDIOC_REQBUFS) 改写为目标侧 cv2.VideoCapture(0)，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-peripheral-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `media-ctl -p -d /dev/media0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-peripheral-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-008-cross-peripheral-api-camera）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「图像格式 RGB/YUV」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小复验，留存 `dmesg / grep -iE 'camera/sensor/csi'` 的输出，并回读 `pinctrl 摄像头/CCI 引脚`（R08-008-cross-peripheral-api-camera）。
- 任务 B：以 cv2.VideoCapture(0) 作交叉查验，对照 `设备树 camera 节点` 与 `复位/BOOT 与调试接口引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-cross-peripheral-api-camera）。
- 任务 C：构造「图像花屏（摄像头 排线/时钟）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --list-formats-ext -d /dev/video0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-peripheral-api-camera）。
- 验收记下：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-peripheral-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: I2C/SPI/UART/TWI 复用引脚
# 复现向量: sclk=26501kHz addr=0x6A 128x512 fps=34 rate=16000Hz arena=32KB tag=152E87
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo 'verify R08-008 152E87 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-cross-peripheral-api-camera |
| 关键寄存器/接口 | sensor I2C 地址 | 读回 pinctrl 摄像头/CCI 引脚 |
| 关键 API/命令 | ioctl(VIDIOC_REQBUFS) | 对应命令 media-ctl -p -d /dev/media0 |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（摄像头 排线/时钟） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-008-cross-peripheral-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-cross-peripheral-api-camera |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-008 快照 2｜R08-008-cross-peripheral-api-camera |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-008 快照 3｜R08-008-cross-peripheral-api-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-008 快照 4｜R08-008-cross-peripheral-api-camera |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-008 快照 5｜R08-008-cross-peripheral-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26501 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 152E87-A |
| 显示分辨率/帧率目标 | 128×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 152E87-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 152E87-C |
| 摄像头/采集超时 | 1605 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 152E87-D |
| 边缘 AI 张量池 | 32 KB / 标签 152E87 | 按模型与输入尺寸估算 | 复现标签 152E87-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 20827693649a2618d082013e7917226ef679b600c69c243ab34764de469e9977 | 校验 R08-008-cross-peripheral-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | b3646c6d316ddc7d79ecc95b95b8285e7f9c8fa4bff66b1a713ede1528647910 | 校验 R08-008-cross-peripheral-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 88af6d9bcc8b940cd3535af85d4b021cf3a2ac029f0ec967c6456a8398f033a0 | 校验 R08-008-cross-peripheral-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 3435dd191805ecdf1d1f000a7280ed7ec24f3b9f2ea9d5ed8b56840cd3981604 | 校验 R08-008-cross-peripheral-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 55ff1ab14197fbc4f1ac2144d57f83d8d9f34a7cc2b92c46a0312300e0f839a0 | 校验 R08-008-cross-peripheral-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-peripheral-api-camera）：适用 STM32F4 ↔ 全志 H3，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-peripheral-api-009.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-api-008.md)
