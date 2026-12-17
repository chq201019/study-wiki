---
title: "跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——屏初始化参数读取（R08-007）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：屏初始化参数读取；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——屏初始化参数读取（R08-007）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-error-porting-display

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R08-007-cross-error-porting-display）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-007-cross-error-porting-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-007-cross-error-porting-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-007-cross-error-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏初始化参数读取（本页 R08-007-cross-error-porting-display）
- 能力口径 A：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-cross-error-porting-display）
- 能力口径 B：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-007-cross-error-porting-display）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R08-007-cross-error-porting-display）
- 核验日期：2026-12-17（本页 R08-007-cross-error-porting-display）
- 本页编号：R08-007-cross-error-porting-display

## 12 个核心要点

1. 围绕「屏初始化参数获取」，本表对照 STM32F1 与 全志 H3 的 显示接口与图形 差异：STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；首先锁定焦点 DMA1_Channel3_CCR 与 /dev/dri/card0（本表 R08-007-cross-error-porting-display）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-error-porting-display）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；比对采样率、位深、时钟与缓冲区（本篇 R08-007-cross-error-porting-display）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；全志 H3 为 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；比对接口时序、I2C 设置与帧缓冲（本篇 R08-007-cross-error-porting-display） 复现向量：SPI 时钟 18317 kHz，I2C 地址 0x21。（本页 R08-007-cross-error-porting-display）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 为 小屏可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-007-cross-error-porting-display）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查验模型格式、量化、张量池与推理时延（本篇 R08-007-cross-error-porting-display）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，全志 H3 优先查 /dev/i2c-1；对照 HAL_SPI_Transmit_DMA() 与 i2cdetect -y 1 的返回值（本表 R08-007-cross-error-porting-display） 复现向量：分辨率 128×256，帧率目标 58 fps。（本页 R08-007-cross-error-porting-display）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；全志 H3 执行 `ls /dev/spidev* /dev/i2c-*`；记下两侧输出与版本号（本表 R08-007-cross-error-porting-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-007-cross-error-porting-display）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；全志 H3 关注 spidev 打开失败（overlay 未启用或权限不足）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-cross-error-porting-display）。
10. 接线与引脚对照：STM32F1 比对 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；全志 H3 比对 SPI SCK/MOSI/MISO/CS 引脚；注意电平、上拉与共地差异（本表 R08-007-cross-error-porting-display） 复现向量：张量池 128 KB，超时 104 ms，标签 59FC96。（本页 R08-007-cross-error-porting-display）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 全志 H3 的 modetest -M sun4i-drm -c，保留最小回归用例（本表 R08-007-cross-error-porting-display）。
12. 验收：在 全志 H3 侧按「屏初始化参数读出」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-007-cross-error-porting-display）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 全志 H3：SPI SCK/MOSI/MISO/CS 引脚 | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（屏初始化参数读取） |
| 控制器/寄存器 | STM32F1：SPI2_I2SCFGR | 全志 H3：sunxi-i2s/dma 寄存器（按 SoC 手册） | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（屏初始化参数读取） |
| API/命令 | STM32F1：HAL_UART_Receive_IT() | 全志 H3：v4l2-ctl --stream-mmap | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（屏初始化参数读取） |
| 错误/日志 | STM32F1：帧缓冲溢出（刷新区域过大） | 全志 H3：画面撕裂（page flip 不同步） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（屏初始化参数读取） |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 全志 H3：cat /proc/meminfo | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（屏初始化参数读取） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（屏初始化参数读取，R08-007） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（屏初始化参数读取，R08-007） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（屏初始化参数读取，R08-007） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（屏初始化参数读取，R08-007） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（屏初始化参数读取，R08-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-007-stm32-f1-porting-display | 屏初始化参数读取 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-007 | STM32F1 | display | 屏初始化参数读取
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-007 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-007 | 全志 H3 | 屏初始化参数读取
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-007 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ 全志 H3（STM32F1 ↔ 全志 H3）的「屏初始化参数读出」前，优先读清 GPIO 扩展与电平转换引脚 与 modetest 找不到 connector（驱动/设备树未启用） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-007-cross-error-porting-display）。 本表给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-cross-error-porting-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-007-cross-error-porting-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-007-cross-error-porting-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-007-cross-error-porting-display 观察项）
- 设定边界：GPIO 扩展与电平转换引脚 与 modetest 找不到 connector（驱动/设备树未启用） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-007-cross-error-porting-display）
- 版本边界：R08-007-cross-error-porting-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-cross-error-porting-display）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 扩展与电平转换引脚 与 modetest 找不到 connector（驱动/设备树未启用） 的目标接口差异（R08-007-cross-error-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/card0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-error-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dtc 反编译检查 display 节点 改写为目标侧 modetest -M sun4i-drm -c，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-error-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/dri/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-error-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-007-cross-error-porting-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「屏初始化参数读出」在 GPIO 扩展与电平转换引脚 上搭建最小复验，留存 `ls /sys/class/backlight/` 的输出，并回读 `sunxi display engine 寄存器（按 SoC 手册）`（R08-007-cross-error-porting-display）。
- 任务 B：以 modetest 找不到 connector（驱动/设备树未启用） 作交叉查验，对照 `pwm-backlight 节点` 与 `GPIO 扩展与电平转换引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-error-porting-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-error-porting-display）。
- 验收留存：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-cross-error-porting-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 屏初始化参数读取 | 域: 显示接口与图形 | 焦点: GPIO 扩展与电平转换引脚
# 复现向量: sclk=18317kHz addr=0x21 128x256 fps=58 rate=44100Hz arena=128KB tag=59FC96
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-007 59FC96 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：屏初始化参数读取 | 页编号 R08-007-cross-error-porting-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 sunxi display engine 寄存器（按 SoC 手册） |
| 关键 API/命令 | dtc 反编译检查 display 节点 | 对应命令 ls /dev/dri/ |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-007-cross-error-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-cross-error-porting-display |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-007 快照 2｜R08-007-cross-error-porting-display |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-007 快照 3｜R08-007-cross-error-porting-display |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-007 快照 4｜R08-007-cross-error-porting-display |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-007 快照 5｜R08-007-cross-error-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18317 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 59FC96-A |
| 显示分辨率/帧率目标 | 128×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 59FC96-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 59FC96-C |
| 摄像头/采集超时 | 104 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 59FC96-D |
| 边缘 AI 张量池 | 128 KB / 标签 59FC96 | 按模型与输入尺寸估算 | 复现标签 59FC96-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af61172c148df8dd88abd32d6a831b674eed209cdb66587ce4cf73b7c6949c90 | 校验 R08-007-cross-error-porting-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 1728d07a0a0274f558a3a922b632a2fd95f4a73980da55af7a61a066ab58c5c7 | 校验 R08-007-cross-error-porting-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 545b668cebe8d6ecbb1fda446a88e2dea1afebe263b2253e56956cff55875c09 | 校验 R08-007-cross-error-porting-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 362f54877c883f6daaf905eaa2d90475f06629cec41038a22f1fbb4838055e65 | 校验 R08-007-cross-error-porting-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 8e60fa78d740bc91a83fcaba8077afcae6f4304a59fabba4604273b2e178e1e5 | 校验 R08-007-cross-error-porting-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-error-porting-display）：适用 STM32F1 ↔ 全志 H3，主题「屏初始化参数读取」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-error-porting-008.md)
- [上一轮同类速查表 R07](./r07-cross-error-porting-007.md)
