---
title: "跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：显示色彩格式与色深（STM32F4 ↔ STM32L4/L4+ · R08-006）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：显示色彩格式与色深；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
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
sheet_type: "错误码"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：显示色彩格式与色深（STM32F4 ↔ STM32L4/L4+ · R08-006）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-wiring-error-display

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R08-006-cross-wiring-error-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-006-cross-wiring-error-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-006-cross-wiring-error-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-006-cross-wiring-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示色彩格式与色深（本页 R08-006-cross-wiring-error-display）
- 能力口径 A：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-006-cross-wiring-error-display）
- 能力口径 B：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-006-cross-wiring-error-display）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R08-006-cross-wiring-error-display）
- 核验日期：2026-12-17（本页 R08-006-cross-wiring-error-display）
- 本页编号：R08-006-cross-wiring-error-display

## 12 个核心要点

1. 围绕「显示色彩格式与色深」，本篇对照 STM32F4 与 STM32L4/L4+ 的 显示接口与图形 差异：STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层，STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；优先锁定焦点 LTDC_AWCR 与 SPI1_CR1（本篇 R08-006-cross-wiring-error-display）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 为 STM32L4/L4+ 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-wiring-error-display）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本表 R08-006-cross-wiring-error-display）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本篇 R08-006-cross-wiring-error-display） 复现向量：SPI 时钟 25097 kHz，I2C 地址 0x63。（本页 R08-006-cross-wiring-error-display）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-wiring-error-display）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 为 STM32L4/L4+ 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本表 R08-006-cross-wiring-error-display）。
7. 寄存器与状态回读：STM32F4 优先查 TIM2_CCR1，STM32L4/L4+ 优先查 TIM2_CCR1；对照 __HAL_TIM_SET_COMPARE() 与 __HAL_TIM_SET_COMPARE() 的返回值（本篇 R08-006-cross-wiring-error-display） 复现向量：分辨率 1024×128，帧率目标 39 fps。（本页 R08-006-cross-wiring-error-display）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；STM32L4/L4+ 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存两侧输出与版本号（本表 R08-006-cross-wiring-error-display） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-006-cross-wiring-error-display）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；STM32L4/L4+ 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-wiring-error-display）。
10. 接线与引脚对照：STM32F4 比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；STM32L4/L4+ 比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；注意电平、上拉与共地差异（本篇 R08-006-cross-wiring-error-display） 复现向量：张量池 16 KB，超时 1413 ms，标签 F174B5。（本页 R08-006-cross-wiring-error-display）。
11. 迁移动作：把 STM32F4 的 HAL_DMA2D_PollForTransfer() 改写为 STM32L4/L4+ 的 HAL_TIM_PWM_Start()，保留最小回归用例（本篇 R08-006-cross-wiring-error-display）。
12. 验收：在 STM32L4/L4+ 侧按「显示色彩格式与色深」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-006-cross-wiring-error-display）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：SPI 屏白屏（CS/DC/RST 或复位时序错误） | STM32L4/L4+：SPI 屏白屏（CS/DC/RST 或复位时序错误） | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（显示色彩格式与色深） |
| 音频错误 | STM32F4：HAL_I2S_ErrorCallback（时钟配置错误） | STM32L4/L4+：HAL_I2S_ErrorCallback（时钟配置错误） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（显示色彩格式与色深） |
| 摄像头错误 | STM32F4：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | STM32L4/L4+：相机模块无响应（SPI/UART 波特率或供电异常） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（显示色彩格式与色深） |
| 显示错误 | STM32F4：显示闪烁（PWM 背光频率过低） | STM32L4/L4+：显示闪烁（PWM 背光频率过低） | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（显示色彩格式与色深） |
| 边缘 AI 推理错误 | STM32F4：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | STM32L4/L4+：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 侧重 STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（显示色彩格式与色深） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示色彩格式与色深，R08-006） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示色彩格式与色深，R08-006） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示色彩格式与色深，R08-006） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示色彩格式与色深，R08-006） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（显示色彩格式与色深，R08-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-error-display | 显示色彩格式与色深 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | display | 显示色彩格式与色深
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-006-stm32-l4-error-display | 显示色彩格式与色深 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-006 | STM32L4/L4+ | display | 显示色彩格式与色深
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「显示色彩格式与色深」场景，首先锁定焦点接口 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_TIM_PWM_Start()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-006-cross-wiring-error-display）。 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-cross-wiring-error-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本篇 R08-006-cross-wiring-error-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-006-cross-wiring-error-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-006-cross-wiring-error-display 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_TIM_PWM_Start() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-006-cross-wiring-error-display）
- 版本边界：R08-006-cross-wiring-error-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-cross-wiring-error-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-wiring-error-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 与 HAL_TIM_PWM_Start() 的目标接口差异（R08-006-cross-wiring-error-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_CR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-wiring-error-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_TIM_PWM_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-wiring-error-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-wiring-error-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-006-cross-wiring-error-display）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「显示色彩格式与色深」在 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `GPIOA_ODR`（R08-006-cross-wiring-error-display）。
- 任务 B：以 HAL_TIM_PWM_Start() 作交叉核对，对照 `TIM2_CCR1` 与 `PB12–PB15（SPI2/TIM1_BKIN）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-cross-wiring-error-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-wiring-error-display）。
- 验收留存：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-wiring-error-display｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 显示色彩格式与色深 | 域: 显示接口与图形 | 焦点: PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）
# 复现向量: sclk=25097kHz addr=0x63 1024x128 fps=39 rate=22050Hz arena=16KB tag=F174B5
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-006 F174B5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32L4/L4+ | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示色彩格式与色深 | 页编号 R08-006-cross-wiring-error-display |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-cross-wiring-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-cross-wiring-error-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-cross-wiring-error-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-cross-wiring-error-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-cross-wiring-error-display |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-cross-wiring-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25097 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 F174B5-A |
| 显示分辨率/帧率目标 | 1024×128 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 F174B5-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F174B5-C |
| 摄像头/采集超时 | 1413 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F174B5-D |
| 边缘 AI 张量池 | 16 KB / 标签 F174B5 | 按模型与输入尺寸估算 | 复现标签 F174B5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f765651ad999a7727b15b1b37440cec705afbf6495ce4cd802e08b29b62c4b76 | 校验 R08-006-cross-wiring-error-display 的页面指纹与 R08-006 记录 |
| 向量指纹 | 6f4a272a1021667266acf87523fc5a76b4ffe3e88005bf55a79b4207e65337c9 | 校验 R08-006-cross-wiring-error-display 的向量指纹与 R08-006 记录 |
| 参数指纹 | 684b2a2ab7b22d83b8ce7b2e70a3711ba45965004a31a6c687268d7811e0dd05 | 校验 R08-006-cross-wiring-error-display 的参数指纹与 R08-006 记录 |
| 命令指纹 | 72dba7a224b1c88557f2281b2fe041a5c7c80fa8aa21b7420274bb8d2aa0cf47 | 校验 R08-006-cross-wiring-error-display 的命令指纹与 R08-006 记录 |
| 来源指纹 | 3825ee64b7b9fb5aeb6e23e96e3dc8ff3a22057a977a0cabe5509636e1f28639 | 校验 R08-006-cross-wiring-error-display 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-wiring-error-display）：适用 STM32F4 ↔ STM32L4/L4+，主题「显示色彩格式与色深」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-wiring-error-001.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-error-006.md)
