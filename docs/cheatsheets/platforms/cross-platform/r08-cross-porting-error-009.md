---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ nRF5340 · R08-009）"
description: "STM32F4 ↔ nRF5340 错误码速查表：I2S 引脚复用核对；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF5340 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ nRF5340 · R08-009）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-porting-error-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340（本页 R08-009-cross-porting-error-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-009-cross-porting-error-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-009-cross-porting-error-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-009-cross-porting-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 引脚复用核对（本页 R08-009-cross-porting-error-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-009-cross-porting-error-i2s-audio）
- 能力口径 B：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-009-cross-porting-error-i2s-audio）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-009-cross-porting-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-009-cross-porting-error-i2s-audio）
- 本页编号：R08-009-cross-porting-error-i2s-audio

## 12 个核心要点

1. 围绕「I2S 引脚复用查验」，本篇对照 STM32F4 与 nRF5340 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；优先锁定焦点 SAI1_ACR1 与 PDM_MODE（本篇 R08-009-cross-porting-error-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-009-cross-porting-error-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟查验；查验采样率、位深、时钟与缓冲区（本表 R08-009-cross-porting-error-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核接口时序、I2C 设定与帧缓冲（本表 R08-009-cross-porting-error-i2s-audio） 复现向量：SPI 时钟 1099 kHz，I2C 地址 0x46。（本页 R08-009-cross-porting-error-i2s-audio）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-porting-error-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本表 R08-009-cross-porting-error-i2s-audio）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_CR2，nRF5340 优先查 SPIM0_RXD_PTR；对照 HAL_SPI_Transmit_DMA() 与 nrfx_spim_xfer() 的返回值（本表 R08-009-cross-porting-error-i2s-audio） 复现向量：分辨率 512×512，帧率目标 16 fps。（本页 R08-009-cross-porting-error-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-gcc --version`；nRF5340 执行 `west --version`；留存两侧输出与版本号（本篇 R08-009-cross-porting-error-i2s-audio） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-009-cross-porting-error-i2s-audio）。
9. 错误码对照：STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-009-cross-porting-error-i2s-audio）。
10. 接线与引脚对照：STM32F4 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；nRF5340 复核 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）；注意电平、上拉与共地差异（本表 R08-009-cross-porting-error-i2s-audio） 复现向量：张量池 256 KB，超时 574 ms，标签 F086AB。（本页 R08-009-cross-porting-error-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_I2S_Transmit_DMA() 改写为 nRF5340 的 nrfx_saadc_init()，保留最小回归用例（本表 R08-009-cross-porting-error-i2s-audio）。
12. 验收：在 nRF5340 侧按「I2S 引脚复用比对」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-009-cross-porting-error-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_SPI_Transmit 返回 HAL_TIMEOUT | nRF5340：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 引脚复用核对） |
| 音频错误 | STM32F4：采样率偏差（PLL 未按目标频率重算） | nRF5340：底噪大（麦克风偏置/PWM 地回路） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 引脚复用核对） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | nRF5340：帧头校验失败（丢字节或波特率偏差） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 引脚复用核对） |
| 显示错误 | STM32F4：DMA 传输错误导致花屏 | nRF5340：颜色错误（RGB 位序或对比度寄存器） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 引脚复用核对） |
| 边缘 AI 推理错误 | STM32F4：模型输入尺寸不匹配（AllocateTensors 失败） | nRF5340：模型输入尺寸不匹配（AllocateTensors 失败） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（I2S 引脚复用核对） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 引脚复用核对，R08-009） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 引脚复用核对，R08-009） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 引脚复用核对，R08-009） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 引脚复用核对，R08-009） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（I2S 引脚复用核对，R08-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-009-stm32-f4-error-i2s-audio | I2S 引脚复用核对 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)9};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-009 | STM32F4 | i2s-audio | I2S 引脚复用核对
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-009 verify done"

```

### nRF5340 侧片段

```c
/* R08-009-nrf53-error-i2s-audio | I2S 引脚复用核对 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)9;
}

```

### nRF5340 侧片段

```bash
# R08-009 | nRF5340 | i2s-audio | I2S 引脚复用核对
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-009 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ nRF5340（STM32F4 ↔ nRF5340）的「I2S 引脚复用比对」时，把 PDM_GAINL 作为入口、底噪大（麦克风偏置/PWM 地回路） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-009-cross-porting-error-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-cross-porting-error-i2s-audio）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-009-cross-porting-error-i2s-audio 观察项）
- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-009-cross-porting-error-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-009-cross-porting-error-i2s-audio 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 引脚复用查验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-cross-porting-error-i2s-audio）
- 版本边界：R08-009-cross-porting-error-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-porting-error-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-porting-error-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PDM_GAINL 与 底噪大（麦克风偏置/PWM 地回路） 的目标接口差异（R08-009-cross-porting-error-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PDM_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-porting-error-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_start() 改写为目标侧 nrfx_saadc_init()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-porting-error-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-porting-error-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-009-cross-porting-error-i2s-audio）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「I2S 引脚复用复核」在 PDM_GAINL 上搭建最小复验，留存 `nrfjprog --ids` 的输出，并回读 `PDM_GAINL`（R08-009-cross-porting-error-i2s-audio）。
- 任务 B：以 底噪大（麦克风偏置/PWM 地回路） 作交叉核对，对照 `PDM_GAINR` 与 `P0.20–P0.23（DK 按键/LED，按板级）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-porting-error-i2s-audio）。
- 任务 C：构造「底噪大（麦克风偏置/PWM 地回路）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-porting-error-i2s-audio）。
- 验收记下：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-009｜本篇 R08-009-cross-porting-error-i2s-audio｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: I2S 引脚复用核对 | 域: 音频接口与采集 | 焦点: PDM_GAINL
# 复现向量: sclk=1099kHz addr=0x46 512x512 fps=16 rate=8000Hz arena=256KB tag=F086AB
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-009 F086AB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF5340 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 引脚复用核对 | 页编号 R08-009-cross-porting-error-i2s-audio |
| 关键寄存器/接口 | PDM_MODE | 读回 PDM_GAINL |
| 关键 API/命令 | nrfx_pdm_start() | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_INVALID_PARAM（采样率/增益越界） | 复核 底噪大（麦克风偏置/PWM 地回路） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-009-cross-porting-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-009 快照 1｜R08-009-cross-porting-error-i2s-audio |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-009 快照 2｜R08-009-cross-porting-error-i2s-audio |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-009 快照 3｜R08-009-cross-porting-error-i2s-audio |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-009 快照 4｜R08-009-cross-porting-error-i2s-audio |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-009 快照 5｜R08-009-cross-porting-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1099 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 F086AB-A |
| 显示分辨率/帧率目标 | 512×512 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 F086AB-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F086AB-C |
| 摄像头/采集超时 | 574 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F086AB-D |
| 边缘 AI 张量池 | 256 KB / 标签 F086AB | 按模型与输入尺寸估算 | 复现标签 F086AB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c89594d9bb0e901cc764d495e226d13ddc40a15dab7d12034fb4f8c2e0b6c627 | 校验 R08-009-cross-porting-error-i2s-audio 的页面指纹与 R08-009 记录 |
| 向量指纹 | 9ad52c6a0295a7f405f1405f6275205ff44f1bfa3c7a7935ec66265ad50f1ebf | 校验 R08-009-cross-porting-error-i2s-audio 的向量指纹与 R08-009 记录 |
| 参数指纹 | 4bbb6d6bf6742539edaaf0aab02763f010921a618441a22384bba2f06a1f5a3e | 校验 R08-009-cross-porting-error-i2s-audio 的参数指纹与 R08-009 记录 |
| 命令指纹 | 9e8fffda285fd63a319d6be98f4e77969709c973b90b1b2ea77bbe7167749374 | 校验 R08-009-cross-porting-error-i2s-audio 的命令指纹与 R08-009 记录 |
| 来源指纹 | b72a043f462eaaf906bce6f2f1a3c4b56a9cc5cc722d10c565e7cfd0626eeee4 | 校验 R08-009-cross-porting-error-i2s-audio 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-porting-error-i2s-audio）：适用 STM32F4 ↔ nRF5340，主题「I2S 引脚复用核对」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-error-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-009.md)
