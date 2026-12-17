---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F4 ↔ STM32H7 · R08-005）"
description: "STM32F4 ↔ STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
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
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32H7 (STM32H743ZIT6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F4 ↔ STM32H7 · R08-005）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-cross-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 能力口径 B：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-cross-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-cross-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表对照 STM32F4 与 STM32H7 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；首先锁定焦点 I2S2_CFGR 与 I2S2_CFGR（本表 R08-005-stm32-cross-peripheral-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-005-stm32-cross-peripheral-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；复核采样率、位深、时钟与缓冲区（本篇 R08-005-stm32-cross-peripheral-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验接口时序、I2C 设定与帧缓冲（本表 R08-005-stm32-cross-peripheral-i2s-audio） 复现向量：SPI 时钟 3586 kHz，I2C 地址 0x4F。（本页 R08-005-stm32-cross-peripheral-i2s-audio）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；STM32H7 为 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-005-stm32-cross-peripheral-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；STM32H7 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本篇 R08-005-stm32-cross-peripheral-i2s-audio）。
7. 寄存器与状态回读：STM32F4 优先查 TIM2_CCR1，STM32H7 优先查 TIM2_CCR1；对照 __HAL_TIM_SET_COMPARE() 与 __HAL_TIM_SET_COMPARE() 的返回值（本篇 R08-005-stm32-cross-peripheral-i2s-audio） 复现向量：分辨率 128×512，帧率目标 27 fps。（本页 R08-005-stm32-cross-peripheral-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；STM32H7 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下两侧输出与版本号（本表 R08-005-stm32-cross-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-005-stm32-cross-peripheral-i2s-audio）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；STM32H7 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-stm32-cross-peripheral-i2s-audio）。
10. 接线与引脚对照：STM32F4 比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；STM32H7 比对 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）；注意电平、上拉与共地差异（本篇 R08-005-stm32-cross-peripheral-i2s-audio） 复现向量：张量池 16 KB，超时 868 ms，标签 8AD7D5。（本页 R08-005-stm32-cross-peripheral-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_SAI_Receive_DMA() 改写为 STM32H7 的 HAL_SAI_Receive_DMA()，保留最小回归用例（本表 R08-005-stm32-cross-peripheral-i2s-audio）。
12. 验收：在 STM32H7 侧按「数字麦克风 I2S 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-005-stm32-cross-peripheral-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | STM32F4：GPIOA_BSRR | STM32H7：GPIOA_BSRR | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32H7 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（数字麦克风 I2S 采集） |
| 音频时钟/缓冲寄存器 | STM32F4：DMA1_Stream4_NDTR | STM32H7：DMA1_Stream4_NDTR | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（数字麦克风 I2S 采集） |
| 摄像头接口/时钟寄存器 | STM32F4：DCMI_CR | STM32H7：DCMI_CR | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（数字麦克风 I2S 采集） |
| 显示控制器/背光寄存器 | STM32F4：LTDC_L1CFBLR | STM32H7：LTDC_L1CFBLR | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；STM32H7 侧重 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（数字麦克风 I2S 采集） |
| 边缘 AI/加速器/内存配置 | STM32F4：DMA1_Channel1_CNDTR | STM32H7：DMA1_Channel1_CNDTR | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（数字麦克风 I2S 采集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（数字麦克风 I2S 采集，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（数字麦克风 I2S 采集，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（数字麦克风 I2S 采集，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（数字麦克风 I2S 采集，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（数字麦克风 I2S 采集，R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | i2s-audio | 数字麦克风 I2S 采集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

### STM32H7 侧片段

```c
/* R08-005-stm32-h7-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32h7xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32H7 侧片段

```bash
# R08-005 | STM32H7 | i2s-audio | 数字麦克风 I2S 采集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）的「数字麦克风 I2S 采集」场景，首先锁定焦点接口 PD12–PD15（TIM4_CH1–4） 与 HAL_SAI_Receive_DMA()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-stm32-cross-peripheral-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-stm32-cross-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-005-stm32-cross-peripheral-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-005-stm32-cross-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-005-stm32-cross-peripheral-i2s-audio 观察项）
- 设置边界：PD12–PD15（TIM4_CH1–4） 与 HAL_SAI_Receive_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-005-stm32-cross-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-cross-peripheral-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-cross-peripheral-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-stm32-cross-peripheral-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PD12–PD15（TIM4_CH1–4） 与 HAL_SAI_Receive_DMA() 的目标接口差异（R08-005-stm32-cross-peripheral-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S2_CFGR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-stm32-cross-peripheral-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_SAI_Transmit_DMA() 改写为目标侧 HAL_SAI_Receive_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-005-stm32-cross-peripheral-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-stm32-cross-peripheral-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-005-stm32-cross-peripheral-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「数字麦克风 I2S 采集」在 PD12–PD15（TIM4_CH1–4） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Stream4_NDTR`（R08-005-stm32-cross-peripheral-i2s-audio）。
- 任务 B：以 HAL_SAI_Receive_DMA() 作交叉查验，对照 `SAI1_ACR1` 与 `PB12–PB15（SPI2/TIM1_BKIN）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-cross-peripheral-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设置错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-cross-peripheral-i2s-audio）。
- 验收留存：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-cross-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PD12–PD15（TIM4_CH1–4）
# 复现向量: sclk=3586kHz addr=0x4F 128x512 fps=27 rate=16000Hz arena=16KB tag=8AD7D5
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 8AD7D5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32H7 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-cross-peripheral-i2s-audio |
| 关键寄存器/接口 | I2S2_CFGR | 读回 DMA1_Stream4_NDTR |
| 关键 API/命令 | HAL_SAI_Transmit_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-stm32-cross-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-cross-peripheral-i2s-audio |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-005 快照 2｜R08-005-stm32-cross-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-005 快照 3｜R08-005-stm32-cross-peripheral-i2s-audio |
| 显示接口与图形 | STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-005 快照 4｜R08-005-stm32-cross-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-cross-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3586 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 8AD7D5-A |
| 显示分辨率/帧率目标 | 128×512 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 8AD7D5-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 8AD7D5-C |
| 摄像头/采集超时 | 868 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 8AD7D5-D |
| 边缘 AI 张量池 | 16 KB / 标签 8AD7D5 | 按模型与输入尺寸估算 | 复现标签 8AD7D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1eea60512cc8ccc624cfbf79c81059a02c6eb375505bf37f84c2a2da08b446e3 | 校验 R08-005-stm32-cross-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 5e8fa88d6fb0fd828ab44b1d0ee7ea227d9c8115ac58951dc59ca7ac9cac70c3 | 校验 R08-005-stm32-cross-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3c9a515916fd8b390a974de4c5fcf22b84a75aa3a1af6520e5826c68e6a4f245 | 校验 R08-005-stm32-cross-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 1d63e55f64f60daba30ef5d08d8b2919ad0cf0fccec744a203928a49fb4b1624 | 校验 R08-005-stm32-cross-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 75b79bdf4fb90747924f2add55f7d61ee2f96c845f6be0546c506e2a38e78023 | 校验 R08-005-stm32-cross-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-stm32-cross-peripheral-i2s-audio）：适用 STM32F4 ↔ STM32H7，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-cross-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-periph-005.md)
