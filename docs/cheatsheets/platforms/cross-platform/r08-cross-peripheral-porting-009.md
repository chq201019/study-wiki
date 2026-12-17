---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——显示内容 CRC 校验（R08-009）"
description: "STM32F1 ↔ 树莓派 5 移植/验证速查表：显示内容 CRC 校验；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 树莓派 5 移植/验证速查表：从 STM32F1 迁到 树莓派 5——显示内容 CRC 校验（R08-009）

> **适用型号/版本**：STM32F1 ↔ 树莓派 5（代表：STM32F1 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-peripheral-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 5（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 4/8/16 GB LPDDR4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 能力口径 B：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-peripheral-porting-spi-lcd）
- 本页编号：R08-009-cross-peripheral-porting-spi-lcd

## 12 个核心要点

1. 围绕「显示内容 CRC 校验」，本篇对照 STM32F1 与 树莓派 5 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，树莓派 5 侧重 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先锁定焦点 TIM2_CCR1 与 pinctrl 复用节点（本篇 R08-009-cross-peripheral-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；树莓派 5 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-peripheral-porting-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；树莓派 5 为 录音用 USB 麦克风或 I2S MEMS 麦；比对采样率、位深、时钟与缓冲区（本表 R08-009-cross-peripheral-porting-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；树莓派 5 为 Pi Zero 等板型以 USB/CSI 支持为准；复核接口时序、I2C 设定与帧缓冲（本篇 R08-009-cross-peripheral-porting-spi-lcd） 复现向量：SPI 时钟 4360 kHz，I2C 地址 0x22。（本页 R08-009-cross-peripheral-porting-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；树莓派 5 为 背光由 GPIO/PWM 或屏模组控制；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-peripheral-porting-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；复核模型格式、量化、张量池与推理时延（本篇 R08-009-cross-peripheral-porting-spi-lcd）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR1，树莓派 5 优先查 /dev/spidev0.0；对照 HAL_SPI_Transmit() 与 spidev_test -D /dev/spidev0.0 的返回值（本篇 R08-009-cross-peripheral-porting-spi-lcd） 复现向量：分辨率 512×128，帧率目标 59 fps。（本页 R08-009-cross-peripheral-porting-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；树莓派 5 执行 `cat /proc/device-tree/model`；记下两侧输出与版本号（本篇 R08-009-cross-peripheral-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-009-cross-peripheral-porting-spi-lcd）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；树莓派 5 关注 白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-009-cross-peripheral-porting-spi-lcd）。
10. 接线与引脚对照：STM32F1 复核 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；树莓派 5 复核 物理 11/13：GPIO17/GPIO27；注意电平、上拉与共地差异（本表 R08-009-cross-peripheral-porting-spi-lcd） 复现向量：张量池 128 KB，超时 135 ms，标签 3645B2。（本页 R08-009-cross-peripheral-porting-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit() 改写为 树莓派 5 的 spidev_test -D /dev/spidev0.0，保留最小回归用例（本表 R08-009-cross-peripheral-porting-spi-lcd）。
12. 验收：在 树莓派 5 侧按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-009-cross-peripheral-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 树莓派 5：物理 11/13：GPIO17/GPIO27 | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；树莓派 5 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（显示内容 CRC 校验） |
| 控制器/寄存器 | STM32F1：SPI2_DR | 树莓派 5：/proc/asound/cards | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；树莓派 5 侧重 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（显示内容 CRC 校验） |
| API/命令 | STM32F1：HAL_GPIO_ReadPin() | 树莓派 5：ioctl(VIDIOC_STREAMON) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；树莓派 5 侧重 Pi Zero 等板型以 USB/CSI 支持为准；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（显示内容 CRC 校验） |
| 错误/日志 | STM32F1：DMA 传输错误导致花屏 | 树莓派 5：dmesg 报 drm bridge/panel probe failed | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（显示内容 CRC 校验） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 树莓派 5：python3 -c 'import onnxruntime; print(onnxruntime.__version__)' | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（显示内容 CRC 校验） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示内容 CRC 校验，R08-009） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示内容 CRC 校验，R08-009） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示内容 CRC 校验，R08-009） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示内容 CRC 校验，R08-009） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（显示内容 CRC 校验，R08-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-009-stm32-f1-porting-spi-lcd | 显示内容 CRC 校验 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-009 | STM32F1 | spi-lcd | 显示内容 CRC 校验
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-009 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-009 | 树莓派 5 | 显示内容 CRC 校验
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-009 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ 树莓派 5（STM32F1 ↔ 树莓派 5）的「显示内容 CRC 校验」时，把 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作为入口、i2cdetect -y 1 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-009-cross-peripheral-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 树莓派 5 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-peripheral-porting-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-009-cross-peripheral-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-009-cross-peripheral-porting-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-009-cross-peripheral-porting-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-009-cross-peripheral-porting-spi-lcd）
- 版本边界：R08-009-cross-peripheral-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-cross-peripheral-porting-spi-lcd）

## 从 STM32F1 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 i2cdetect -y 1 的目标接口差异（R08-009-cross-peripheral-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 复用节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-peripheral-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LVGL linux fbdev/evdev 驱动 改写为目标侧 spidev_test -D /dev/spidev0.0，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-peripheral-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-peripheral-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-009-cross-peripheral-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F1 ↔ 树莓派 5）：围绕「显示内容 CRC 校验」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小测试，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-009-cross-peripheral-porting-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉核对，对照 `/dev/i2c-1` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-cross-peripheral-porting-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-peripheral-porting-spi-lcd）。
- 验收留存：型号 STM32F1 ↔ 树莓派 5｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-cross-peripheral-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F1 ↔ 树莓派 5 | STM32F1 ↔ 树莓派 5
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
# 复现向量: sclk=4360kHz addr=0x22 512x128 fps=59 rate=22050Hz arena=128KB tag=3645B2
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-009 3645B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 树莓派 5 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-cross-peripheral-porting-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-009-cross-peripheral-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-cross-peripheral-porting-spi-lcd |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-009 快照 2｜R08-009-cross-peripheral-porting-spi-lcd |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-009 快照 3｜R08-009-cross-peripheral-porting-spi-lcd |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-009 快照 4｜R08-009-cross-peripheral-porting-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-009 快照 5｜R08-009-cross-peripheral-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4360 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 3645B2-A |
| 显示分辨率/帧率目标 | 512×128 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 3645B2-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3645B2-C |
| 摄像头/采集超时 | 135 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3645B2-D |
| 边缘 AI 张量池 | 128 KB / 标签 3645B2 | 按模型与输入尺寸估算 | 复现标签 3645B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1250942f7a7a0bca7a69c159d350d198a46951f26d7b883e9d5053cf19841a82 | 校验 R08-009-cross-peripheral-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 633428d23a4dfac6ba1c80d949b31d1bff3ff191be77caca0b6cd1d64598df5a | 校验 R08-009-cross-peripheral-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | a15650d4fa832de94025e7ec7f70f1633fb47f55f8717f04110271434d2a7ac9 | 校验 R08-009-cross-peripheral-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 17ca0daa24e19a4c3a262b64e22f8d205463b14e66d31f9df20db021a58064de | 校验 R08-009-cross-peripheral-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 1f8b17916592d686e897011bfa761cf1d955b56683537d06f7f74cca11641ba2 | 校验 R08-009-cross-peripheral-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-peripheral-porting-spi-lcd）：适用 STM32F1 ↔ 树莓派 5，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-peripheral-porting-001.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-porting-009.md)
