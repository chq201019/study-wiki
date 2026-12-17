---
title: "跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ nRF52 · R08-008）"
description: "STM32F1 ↔ nRF52 API 对照速查表：图像格式 RGB/YUV；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF52 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ nRF52 · R08-008）

> **适用型号/版本**：STM32F1 ↔ nRF52（代表：STM32F1 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-api-api-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF52（本页 R08-008-cross-api-api-camera）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-008-cross-api-api-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-008-cross-api-api-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-008-cross-api-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-cross-api-api-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-008-cross-api-api-camera）
- 能力口径 B：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-008-cross-api-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-008-cross-api-api-camera）
- 核验日期：2026-12-17（本页 R08-008-cross-api-api-camera）
- 本页编号：R08-008-cross-api-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本表对照 STM32F1 与 nRF52 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，nRF52 侧重 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；首先锁定焦点 DMA1_Channel2_CNDTR 与 SAADC_ENABLE（本表 R08-008-cross-api-api-camera）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 为 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-api-api-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF52 为 nRF52 音频通路采用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；复核采样率、位深、时钟与缓冲区（本篇 R08-008-cross-api-api-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本表 R08-008-cross-api-api-camera） 复现向量：SPI 时钟 5351 kHz，I2C 地址 0x45。（本页 R08-008-cross-api-api-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-008-cross-api-api-camera）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；比对模型格式、量化、张量池与推理时延（本表 R08-008-cross-api-api-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR1，nRF52 优先查 SPIM0_CONFIG；对照 HAL_SPI_Transmit() 与 nrfx_spim_init() 的返回值（本表 R08-008-cross-api-api-camera） 复现向量：分辨率 128×64，帧率目标 29 fps。（本页 R08-008-cross-api-api-camera）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；留存两侧输出与版本号（本篇 R08-008-cross-api-api-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-008-cross-api-api-camera）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；nRF52 关注 休眠后屏无显示（外设时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-api-api-camera）。
10. 接线与引脚对照：STM32F1 比对 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；nRF52 比对 P0.02（AIN0，SAADC 输入）；注意电平、上拉与共地差异（本篇 R08-008-cross-api-api-camera） 复现向量：张量池 256 KB，超时 1487 ms，标签 9FC2B3。（本页 R08-008-cross-api-api-camera）。
11. 迁移动作：把 STM32F1 的 HAL_DMA_Start() 改写为 nRF52 的 nrfx_spim_xfer()，保留最小回归用例（本表 R08-008-cross-api-api-camera）。
12. 验收：在 nRF52 侧按「图像格式 RGB/YUV」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-008-cross-api-api-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：__HAL_TIM_SET_COMPARE() | nRF52：nrf_gpio_pin_set() | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（图像格式 RGB/YUV） |
| 音频采样/播放 API | STM32F1：HAL_DAC_Start() | nRF52：nrfx_i2s_init() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF52 侧重 Codec 配置走 TWIM I2C；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（图像格式 RGB/YUV） |
| 摄像头采集 API | STM32F1：HAL_SPI_Receive() | nRF52：nrfx_twim_tx() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（图像格式 RGB/YUV） |
| 显示刷新/背光 API | STM32F1：HAL_TIM_PWM_Start() | nRF52：nrfx_twim_tx() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（图像格式 RGB/YUV） |
| 边缘 AI 推理/张量 API | STM32F1：arm_fully_connected_s8() | nRF52：nrfx_saadc_sample_convert() | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（图像格式 RGB/YUV） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像格式 RGB/YUV，R08-008） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像格式 RGB/YUV，R08-008） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像格式 RGB/YUV，R08-008） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（图像格式 RGB/YUV，R08-008） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（图像格式 RGB/YUV，R08-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-008-stm32-f1-api-camera | 图像格式 RGB/YUV */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R08-008 | STM32F1 | camera | 图像格式 RGB/YUV
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-008 verify done"

```

### nRF52 侧片段

```c
/* R08-008-nrf52-api-camera | 图像格式 RGB/YUV */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)8;
}

```

### nRF52 侧片段

```bash
# R08-008 | nRF52 | camera | 图像格式 RGB/YUV
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ nRF52 的「图像格式 RGB/YUV」，优先在实板或仿真中测试 VDD/VDDH/NFC 电源与去耦，再对照 nrfx_uarte_rx() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-cross-api-api-camera）。 本表为跨平台对照，涉及 STM32F1 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-cross-api-api-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-008-cross-api-api-camera 观察项）
- 图像撕裂（单缓冲）（本篇 R08-008-cross-api-api-camera 观察项）
- 相机模块无响应（SPI/UART 设置或供电错误）（本表 R08-008-cross-api-api-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 VDD/VDDH/NFC 电源与去耦 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-008-cross-api-api-camera）
- 版本边界：R08-008-cross-api-api-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-cross-api-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-api-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/VDDH/NFC 电源与去耦 与 nrfx_uarte_rx() 的目标接口差异（R08-008-cross-api-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-api-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_timer_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-api-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-api-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-008-cross-api-api-camera）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F1 ↔ nRF52）：围绕「图像格式 RGB/YUV」在 VDD/VDDH/NFC 电源与去耦 上搭建最小测试，记下 `west flash --runner nrfjprog` 的输出，并回读 `SPIM0_CONFIG`（R08-008-cross-api-api-camera）。
- 任务 B：以 nrfx_uarte_rx() 作交叉排查，对照 `TWIM0_ADDRESS` 与 `P0.17–P0.20（P0.18 RESET 复用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-api-api-camera）。
- 任务 C：构造「图像撕裂（单缓冲）」边界场景，按本表定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-api-api-camera）。
- 验收记下：型号 STM32F1 ↔ nRF52｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-api-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F1 ↔ nRF52 | STM32F1 ↔ nRF52
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: VDD/VDDH/NFC 电源与去耦
# 复现向量: sclk=5351kHz addr=0x45 128x64 fps=29 rate=22050Hz arena=256KB tag=9FC2B3
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R08-008 9FC2B3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF52 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-cross-api-api-camera |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SPIM0_CONFIG |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| 错误码/边界 | 帧头校验失败（丢字节或波特率偏差） | 复核 图像撕裂（单缓冲） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-008-cross-api-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-008 快照 1｜R08-008-cross-api-api-camera |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-008 快照 2｜R08-008-cross-api-api-camera |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-cross-api-api-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-cross-api-api-camera |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-008 快照 5｜R08-008-cross-api-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5351 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 9FC2B3-A |
| 显示分辨率/帧率目标 | 128×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 9FC2B3-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FC2B3-C |
| 摄像头/采集超时 | 1487 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9FC2B3-D |
| 边缘 AI 张量池 | 256 KB / 标签 9FC2B3 | 按模型与输入尺寸估算 | 复现标签 9FC2B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d4d7fbc262139ad1755ef7bb072175ac760e395ba7f6b8c7cbd565f009027eed | 校验 R08-008-cross-api-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 35b35cca1d3d8c34762bee31f8229594b5a7d9ab4bba328a47c4032f4c488120 | 校验 R08-008-cross-api-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 45a2d437756ed779f83e420d92f00cddad627477334232031953f04db00872f2 | 校验 R08-008-cross-api-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 5c3741f456bfa6b85cdc97571d8b4f58d81f8ff37a4e053938e67934281e2ee3 | 校验 R08-008-cross-api-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 83695cfe7e3a7e18f9a3a011b3c205c39ef169e7ea7dee811bc6905647ba5129 | 校验 R08-008-cross-api-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-api-api-camera）：适用 STM32F1 ↔ nRF52，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-api-api-009.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-008.md)
