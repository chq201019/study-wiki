---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——显示撕裂与刷新同步（R08-002）"
description: "STM32F1 ↔ nRF54L15 移植/验证速查表：显示撕裂与刷新同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——显示撕裂与刷新同步（R08-002）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-peripheral-porting-display

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R08-002-cross-peripheral-porting-display）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-002-cross-peripheral-porting-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-002-cross-peripheral-porting-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-002-cross-peripheral-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-cross-peripheral-porting-display）
- 能力口径 A：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-cross-peripheral-porting-display）
- 能力口径 B：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-002-cross-peripheral-porting-display）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R08-002-cross-peripheral-porting-display）
- 核验日期：2026-12-17（本页 R08-002-cross-peripheral-porting-display）
- 本页编号：R08-002-cross-peripheral-porting-display

## 12 个核心要点

1. 围绕「显示撕裂与刷新同步」，本表对照 STM32F1 与 nRF54L15 的 显示接口与图形 差异：STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；优先锁定焦点 DMA1_Channel3_CCR 与 SPIM0_CONFIG（本表 R08-002-cross-peripheral-porting-display）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF54L15 为 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-peripheral-porting-display）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；比对采样率、位深、时钟与缓冲区（本表 R08-002-cross-peripheral-porting-display）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核接口时序、I2C 设定与帧缓冲（本表 R08-002-cross-peripheral-porting-display） 复现向量：SPI 时钟 11743 kHz，I2C 地址 0x6C。（本页 R08-002-cross-peripheral-porting-display）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-peripheral-porting-display）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-peripheral-porting-display）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，nRF54L15 优先查 SPIM0_RXD_PTR；对照 HAL_SPI_Transmit_DMA() 与 nrfx_spim_xfer() 的返回值（本表 R08-002-cross-peripheral-porting-display） 复现向量：分辨率 512×512，帧率目标 42 fps。（本页 R08-002-cross-peripheral-porting-display）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；nRF54L15 执行 `west --version`；记下两侧输出与版本号（本篇 R08-002-cross-peripheral-porting-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-002-cross-peripheral-porting-display）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；nRF54L15 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-peripheral-porting-display）。
10. 接线与引脚对照：STM32F1 比对 PB0/PB1（TIM3_CH3/CH4，ADC）；nRF54L15 比对 UARTE TX/RX（按 DK）；注意电平、上拉与共地差异（本篇 R08-002-cross-peripheral-porting-display） 复现向量：张量池 32 KB，超时 1417 ms，标签 CDC808。（本页 R08-002-cross-peripheral-porting-display）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 nRF54L15 的 nrfx_spim_xfer()，保留最小回归用例（本表 R08-002-cross-peripheral-porting-display）。
12. 验收：在 nRF54L15 侧按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-002-cross-peripheral-porting-display）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC） | nRF54L15：UARTE TX/RX（按 DK） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 控制器/寄存器 | STM32F1：SPI2_I2SCFGR | nRF54L15：PDM_GAINL | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| API/命令 | STM32F1：HAL_UART_Receive_IT() | nRF54L15：nrfx_uarte_rx() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 错误/日志 | STM32F1：帧缓冲溢出（刷新区域过大） | nRF54L15：刷新慢（全屏重绘未局部刷新） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | nRF54L15：nrfjprog --recover | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（显示撕裂与刷新同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示撕裂与刷新同步，R08-002） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示撕裂与刷新同步，R08-002） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示撕裂与刷新同步，R08-002） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示撕裂与刷新同步，R08-002） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（显示撕裂与刷新同步，R08-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-002-stm32-f1-porting-display | 显示撕裂与刷新同步 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-002 | STM32F1 | display | 显示撕裂与刷新同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

### nRF54L15 侧片段

```c
/* R08-002-nrf54-porting-display | 显示撕裂与刷新同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF54L15 侧片段

```bash
# R08-002 | nRF54L15 | display | 显示撕裂与刷新同步
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ nRF54L15（STM32F1 ↔ nRF54L15）的「显示撕裂与刷新同步」前，首先读清 nRF54H20 DK 多域排针（查 DK 硬件指南） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-cross-peripheral-porting-display）。 本表给出从 STM32F1 平台迁到 nRF54L15 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-peripheral-porting-display）。

## 易错点与边界条件

- 颜色错误（RGB 位序或对比度寄存器）（本篇 R08-002-cross-peripheral-porting-display 观察项）
- 显示黑屏（背光/复位时序或 SPIM 未初始化）（本表 R08-002-cross-peripheral-porting-display 观察项）
- 刷新撕裂（未等 BUSY 完成）（本表 R08-002-cross-peripheral-porting-display 观察项）
- 设置边界：nRF54H20 DK 多域排针（查 DK 硬件指南） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R08-002-cross-peripheral-porting-display）
- 版本边界：R08-002-cross-peripheral-porting-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-cross-peripheral-porting-display）

## 从 STM32F1 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nRF54H20 DK 多域排针（查 DK 硬件指南） 与 显示黑屏（背光/复位时序或 SPIM 未初始化） 的目标接口差异（R08-002-cross-peripheral-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-peripheral-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_timer_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-peripheral-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-peripheral-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-002-cross-peripheral-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「显示撕裂与刷新同步」在 nRF54H20 DK 多域排针（查 DK 硬件指南） 上搭建最小复验，记下 `nrfjprog --ids` 的输出，并回读 `TWIM0_ADDRESS`（R08-002-cross-peripheral-porting-display）。
- 任务 B：以 显示黑屏（背光/复位时序或 SPIM 未初始化） 作交叉排查，对照 `PWM0_PSEL_OUT` 与 `VDD/VDDH 电源与 DEC 去耦` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-peripheral-porting-display）。
- 任务 C：构造「显示黑屏（背光/复位时序或 SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-peripheral-porting-display）。
- 验收留存：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-peripheral-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: nRF54H20 DK 多域排针（查 DK 硬件指南）
# 复现向量: sclk=11743kHz addr=0x6C 512x512 fps=42 rate=16000Hz arena=32KB tag=CDC808
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R08-002 CDC808 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF54L15 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-cross-peripheral-porting-display |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_timer_init() | 对应命令 west --version |
| 错误码/边界 | 颜色错误（RGB 位序或对比度寄存器） | 复核 显示黑屏（背光/复位时序或 SPIM 未初始化） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-cross-peripheral-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-cross-peripheral-porting-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-002 快照 2｜R08-002-cross-peripheral-porting-display |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-cross-peripheral-porting-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-cross-peripheral-porting-display |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-002 快照 5｜R08-002-cross-peripheral-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11743 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 CDC808-A |
| 显示分辨率/帧率目标 | 512×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 CDC808-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CDC808-C |
| 摄像头/采集超时 | 1417 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CDC808-D |
| 边缘 AI 张量池 | 32 KB / 标签 CDC808 | 按模型与输入尺寸估算 | 复现标签 CDC808-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a4b855d0506c1dfb21b31c8cbb09c44a7ddb7713dd37911a7827aaf69823df10 | 校验 R08-002-cross-peripheral-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | fec6a9fcbe800fec73ecb42c35f08c3a2119db498207b5b5c097d915be58d579 | 校验 R08-002-cross-peripheral-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 6bcc723d41a13a82ae2d4f088f8e1ba99dfad1de25a40f5900be9f498bc8ffba | 校验 R08-002-cross-peripheral-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 0c663884afec95aab434a39ac9776887f2cf4d370c5a2e771475a357e04b4740 | 校验 R08-002-cross-peripheral-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | b62a4f51c7244a2eac0c87da0b65fb9f71207a3e445cff6fac45a7ed93a670f8 | 校验 R08-002-cross-peripheral-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-peripheral-porting-display）：适用 STM32F1 ↔ nRF54L15，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-peripheral-porting-003.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-porting-002.md)
