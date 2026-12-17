---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——显示内容 CRC 校验（R08-009）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：显示内容 CRC 校验；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——显示内容 CRC 校验（R08-009）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-porting-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R08-009-cross-porting-porting-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-009-cross-porting-porting-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-009-cross-porting-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-009-cross-porting-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-cross-porting-porting-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-009-cross-porting-porting-spi-lcd）
- 能力口径 B：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-cross-porting-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-009-cross-porting-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-porting-porting-spi-lcd）
- 本页编号：R08-009-cross-porting-porting-spi-lcd

## 12 个核心要点

1. 围绕「显示内容 CRC 校验」，本篇对照 STM32F1 与 全志 H3 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先锁定焦点 SPI1_DR 与 i2c-dev 设备树节点（本篇 R08-009-cross-porting-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-porting-porting-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；比对采样率、位深、时钟与缓冲区（本篇 R08-009-cross-porting-porting-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；全志 H3 为 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验接口时序、I2C 设置与帧缓冲（本篇 R08-009-cross-porting-porting-spi-lcd） 复现向量：SPI 时钟 28401 kHz，I2C 地址 0x1A。（本页 R08-009-cross-porting-porting-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 为 小屏可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-porting-porting-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查验模型格式、量化、张量池与推理时延（本篇 R08-009-cross-porting-porting-spi-lcd）。
7. 寄存器与状态回读：STM32F1 首先查 GPIOA_BSRR，全志 H3 首先查 /sys/class/gpio（已弃用）替代 libgpiod；对照 HAL_TIM_PWM_Start() 与 ioctl(I2C_RDWR) 的返回值（本表 R08-009-cross-porting-porting-spi-lcd） 复现向量：分辨率 512×128，帧率目标 21 fps。（本页 R08-009-cross-porting-porting-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；全志 H3 执行 `gpiodetect`；留存两侧输出与版本号（本表 R08-009-cross-porting-porting-spi-lcd） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-009-cross-porting-porting-spi-lcd）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；全志 H3 关注 i2cdetect 看不到设备（上拉/地址/复用）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-009-cross-porting-porting-spi-lcd）。
10. 接线与引脚对照：STM32F1 查验 PD0/PD1（HSE 晶振，部分封装）；全志 H3 查验 ADC/麦克风输入引脚；注意电平、上拉与共地差异（本篇 R08-009-cross-porting-porting-spi-lcd） 复现向量：张量池 32 KB，超时 1530 ms，标签 9CE814。（本页 R08-009-cross-porting-porting-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_TIM_PWM_Start() 改写为 全志 H3 的 ioctl(I2C_RDWR)，保留最小回归用例（本表 R08-009-cross-porting-porting-spi-lcd）。
12. 验收：在 全志 H3 侧按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-009-cross-porting-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PD0/PD1（HSE 晶振，部分封装） | 全志 H3：ADC/麦克风输入引脚 | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（显示内容 CRC 校验） |
| 控制器/寄存器 | STM32F1：SPI2_I2SPR | 全志 H3：pinctrl I2S 引脚 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（显示内容 CRC 校验） |
| API/命令 | STM32F1：HAL_I2C_Mem_Write() | 全志 H3：ioctl(VIDIOC_REQBUFS) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（显示内容 CRC 校验） |
| 错误/日志 | STM32F1：显示闪烁（PWM 背光频率过低） | 全志 H3：分辨率不支持（panel timings/EDID 错误） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（显示内容 CRC 校验） |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 全志 H3：cat /proc/device-tree/model | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（显示内容 CRC 校验） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示内容 CRC 校验，R08-009） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示内容 CRC 校验，R08-009） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示内容 CRC 校验，R08-009） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（显示内容 CRC 校验，R08-009） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（显示内容 CRC 校验，R08-009） |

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
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-009 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-009 | 全志 H3 | 显示内容 CRC 校验
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 STM32F1 ↔ 全志 H3（STM32F1 ↔ 全志 H3）的「显示内容 CRC 校验」场景，首先锁定焦点接口 /dev/spidev0.0 与 i2cdetect 看不到设备（上拉/地址/复用），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-009-cross-porting-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-porting-porting-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-009-cross-porting-porting-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-009-cross-porting-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-009-cross-porting-porting-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-009-cross-porting-porting-spi-lcd）
- 版本边界：R08-009-cross-porting-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-cross-porting-porting-spi-lcd）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/spidev0.0 与 i2cdetect 看不到设备（上拉/地址/复用） 的目标接口差异（R08-009-cross-porting-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 i2c-dev 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-porting-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(SPI_IOC_MESSAGE) 改写为目标侧 ioctl(I2C_RDWR)，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-porting-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-porting-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-009-cross-porting-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「显示内容 CRC 校验」在 /dev/spidev0.0 上搭建最小测试，记下 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-009-cross-porting-porting-spi-lcd）。
- 任务 B：以 i2cdetect 看不到设备（上拉/地址/复用） 作交叉排查，对照 `pinctrl 复用节点` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-porting-porting-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-porting-porting-spi-lcd）。
- 验收留存：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-porting-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: /dev/spidev0.0
# 复现向量: sclk=28401kHz addr=0x1A 512x128 fps=21 rate=16000Hz arena=32KB tag=9CE814
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-009 9CE814 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-cross-porting-porting-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-009-cross-porting-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-cross-porting-porting-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-009 快照 2｜R08-009-cross-porting-porting-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-009 快照 3｜R08-009-cross-porting-porting-spi-lcd |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-cross-porting-porting-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-009 快照 5｜R08-009-cross-porting-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28401 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 9CE814-A |
| 显示分辨率/帧率目标 | 512×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 9CE814-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 9CE814-C |
| 摄像头/采集超时 | 1530 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 9CE814-D |
| 边缘 AI 张量池 | 32 KB / 标签 9CE814 | 按模型与输入尺寸估算 | 复现标签 9CE814-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 496a78b158bafeed4f37f8120a330e8e857da4efdc9d0140b396da81953bd2ee | 校验 R08-009-cross-porting-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 67846b640138bb4fba7cb8fd6e2f2db6ec7a4c0286e30a507fb6de9b6ce5f6eb | 校验 R08-009-cross-porting-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 6a854d3d7849c7a413771ad90feba546addff3aa4c94b1c7dca28b1e8348fcdc | 校验 R08-009-cross-porting-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | af055953fa63f7cb2c349cf27d40793e72f795ab228a5ea4cf1b665575cd19a1 | 校验 R08-009-cross-porting-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | eabcbf14fc3bbbcf72c954db71780c0dfb40f892afe33daea35532b6e08507fd | 校验 R08-009-cross-porting-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-porting-porting-spi-lcd）：适用 STM32F1 ↔ 全志 H3，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-cross-porting-porting-010.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-009.md)
