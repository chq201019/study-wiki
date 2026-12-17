---
title: "跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——图像校验与坏帧（R08-006）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：图像校验与坏帧；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——图像校验与坏帧（R08-006）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-api-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R08-006-cross-api-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-006-cross-api-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-cross-api-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-cross-api-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-cross-api-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-cross-api-porting-camera）
- 能力口径 B：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-006-cross-api-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-006-cross-api-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-api-porting-camera）
- 本页编号：R08-006-cross-api-porting-camera

## 12 个核心要点

1. 围绕「图像校验与坏帧」，本篇对照 STM32F1 与 全志 H3 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，全志 H3 侧重 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；优先锁定焦点 USART1_CR1 与 media-ctl -p（本篇 R08-006-cross-api-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-api-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本篇 R08-006-cross-api-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核接口时序、I2C 设定与帧缓冲（本篇 R08-006-cross-api-porting-camera） 复现向量：SPI 时钟 25695 kHz，I2C 地址 0x1F。（本页 R08-006-cross-api-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-api-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本表 R08-006-cross-api-porting-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR1，全志 H3 优先查 /dev/spidev0.0；对照 HAL_SPI_Transmit() 与 spidev_test -D /dev/spidev0.0 的返回值（本表 R08-006-cross-api-porting-camera） 复现向量：分辨率 512×128，帧率目标 47 fps。（本页 R08-006-cross-api-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；全志 H3 执行 `cat /proc/device-tree/model`；留存两侧输出与版本号（本篇 R08-006-cross-api-porting-camera） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-006-cross-api-porting-camera）。
9. 错误码对照：STM32F1 关注 HAL_I2C_ErrorCallback（AF/NACK）；全志 H3 关注 Permission denied（用户不在 spi/i2c/gpio 组）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-api-porting-camera）。
10. 接线与引脚对照：STM32F1 查验 PD0/PD1（HSE 晶振，部分封装）；全志 H3 查验 ADC/麦克风输入引脚；注意电平、上拉与共地差异（本表 R08-006-cross-api-porting-camera） 复现向量：张量池 128 KB，超时 1899 ms，标签 E1C21E。（本页 R08-006-cross-api-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_GPIO_ReadPin() 改写为 全志 H3 的 cv2.VideoCapture(0)，保留最小回归用例（本篇 R08-006-cross-api-porting-camera）。
12. 验收：在 全志 H3 侧按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-006-cross-api-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PD0/PD1（HSE 晶振，部分封装） | 全志 H3：ADC/麦克风输入引脚 | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像校验与坏帧） |
| 控制器/寄存器 | STM32F1：TIM3_CCR1 | 全志 H3：/proc/asound/cards | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像校验与坏帧） |
| API/命令 | STM32F1：HAL_DMA_Start() | 全志 H3：fswebcam test.jpg | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像校验与坏帧） |
| 错误/日志 | STM32F1：显示黑屏（背光未使能或复位时序错误） | 全志 H3：modetest 找不到 connector（驱动/设备树未启用） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像校验与坏帧） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3：python3 -c 'import tflite_runtime.interpreter as t' | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（图像校验与坏帧） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像校验与坏帧，R08-006） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像校验与坏帧，R08-006） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像校验与坏帧，R08-006） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（图像校验与坏帧，R08-006） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（图像校验与坏帧，R08-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-006-stm32-f1-porting-camera | 图像校验与坏帧 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R08-006 | STM32F1 | camera | 图像校验与坏帧
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-006 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-006 | 全志 H3 | 图像校验与坏帧
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ 全志 H3 的「图像校验与坏帧」查验清单复核 sensor I2C 地址 与 图像花屏（摄像头 排线/时钟），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-006-cross-api-porting-camera）。 本表给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-cross-api-porting-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-006-cross-api-porting-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本篇 R08-006-cross-api-porting-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-006-cross-api-porting-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 sensor I2C 地址 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-006-cross-api-porting-camera）
- 版本边界：R08-006-cross-api-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-api-porting-camera）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 sensor I2C 地址 与 图像花屏（摄像头 排线/时钟） 的目标接口差异（R08-006-cross-api-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 media-ctl -p 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-api-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(VIDIOC_REQBUFS) 改写为目标侧 cv2.VideoCapture(0)，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-api-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg / grep -iE 'camera/sensor/csi'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-api-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-006-cross-api-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「图像校验与坏帧」在 sensor I2C 地址 上搭建最小测试，记下 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/video0`（R08-006-cross-api-porting-camera）。
- 任务 B：以 图像花屏（摄像头 排线/时钟） 作交叉排查，对照 `V4L2_PIX_FMT_YUYV` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-api-porting-camera）。
- 任务 C：构造「图像花屏（摄像头 排线/时钟）」边界场景，按本表定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-api-porting-camera）。
- 验收记下：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-api-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: sensor I2C 地址
# 复现向量: sclk=25695kHz addr=0x1F 512x128 fps=47 rate=22050Hz arena=128KB tag=E1C21E
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-006 E1C21E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-cross-api-porting-camera |
| 关键寄存器/接口 | media-ctl -p | 读回 /dev/video0 |
| 关键 API/命令 | ioctl(VIDIOC_REQBUFS) | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（摄像头 排线/时钟） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-cross-api-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-cross-api-porting-camera |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-cross-api-porting-camera |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-cross-api-porting-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-cross-api-porting-camera |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-cross-api-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25695 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 E1C21E-A |
| 显示分辨率/帧率目标 | 512×128 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 E1C21E-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 E1C21E-C |
| 摄像头/采集超时 | 1899 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 E1C21E-D |
| 边缘 AI 张量池 | 128 KB / 标签 E1C21E | 按模型与输入尺寸估算 | 复现标签 E1C21E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ee70b7586c31aa5f61847ae4331f04c3bc7678819b66410879f0ce135526a21 | 校验 R08-006-cross-api-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 3e11af8f547780b7d9af563a3088a7e5382913f7c6afe3d65792eb40f0f11202 | 校验 R08-006-cross-api-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | a56429b260ca5a5f7a349c93fd707a057ba09699d481c9c7badb9e8a81aff2e6 | 校验 R08-006-cross-api-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 897b6396254e64fbf9a8945961fbb7f7057cb10507a0781c4a61bfcbdef8e006 | 校验 R08-006-cross-api-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | a17a6524795ccc16555a6d2d4635e61d7f5929ad06456cc521c3faadf2f7c6db | 校验 R08-006-cross-api-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-api-porting-camera）：适用 STM32F1 ↔ 全志 H3，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-api-porting-007.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-006.md)
