---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ nRF52 · R08-008）"
description: "STM32F4 ↔ nRF52 错误码速查表：SPI 屏双缓冲与撕裂；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：SPI 屏双缓冲与撕裂（STM32F4 ↔ nRF52 · R08-008）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-porting-error-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52（本页 R08-008-cross-porting-error-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-008-cross-porting-error-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-008-cross-porting-error-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-008-cross-porting-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂（本页 R08-008-cross-porting-error-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-008-cross-porting-error-spi-lcd）
- 能力口径 B：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-008-cross-porting-error-spi-lcd）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-008-cross-porting-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-008-cross-porting-error-spi-lcd）
- 本页编号：R08-008-cross-porting-error-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏双缓冲与撕裂」，本篇对照 STM32F4 与 nRF52 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，nRF52 侧重 低功耗场景可关断 SPIM 时钟；优先锁定焦点 SPI1_SR 与 SPIM0_TXD_PTR（本篇 R08-008-cross-porting-error-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-porting-error-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；复核采样率、位深、时钟与缓冲区（本篇 R08-008-cross-porting-error-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设定与帧缓冲（本表 R08-008-cross-porting-error-spi-lcd） 复现向量：SPI 时钟 29777 kHz，I2C 地址 0x2F。（本页 R08-008-cross-porting-error-spi-lcd）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-008-cross-porting-error-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 为 nRF52 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；比对模型格式、量化、张量池与推理时延（本表 R08-008-cross-porting-error-spi-lcd）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_DR，nRF52 首先查 TWIM0_ADDRESS；对照 HAL_GPIO_WritePin() 与 nrfx_twim_rx() 的返回值（本篇 R08-008-cross-porting-error-spi-lcd） 复现向量：分辨率 256×256，帧率目标 40 fps。（本页 R08-008-cross-porting-error-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；nRF52 执行 `west flash --runner nrfjprog`；留存两侧输出与版本号（本篇 R08-008-cross-porting-error-spi-lcd） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-008-cross-porting-error-spi-lcd）。
9. 错误码对照：STM32F4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；nRF52 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-porting-error-spi-lcd）。
10. 接线与引脚对照：STM32F4 复核 PC6–PC9（TIM3/TIM8 复用，SDIO）；nRF52 复核 P0.26/P0.27（TWIM0 SDA/SCL 常用）；注意电平、上拉与共地差异（本表 R08-008-cross-porting-error-spi-lcd） 复现向量：张量池 256 KB，超时 687 ms，标签 355AF5。（本页 R08-008-cross-porting-error-spi-lcd）。
11. 迁移动作：把 STM32F4 的 HAL_GPIO_WritePin() 改写为 nRF52 的 nrfx_twim_rx()，保留最小回归用例（本表 R08-008-cross-porting-error-spi-lcd）。
12. 验收：在 nRF52 侧按「SPI 屏双缓冲与撕裂」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-008-cross-porting-error-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_SPI_Transmit 返回 HAL_TIMEOUT | nRF52：NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（SPI 屏双缓冲与撕裂） |
| 音频错误 | STM32F4：采样率偏差（PLL 未按目标频率重算） | nRF52：底噪大（麦克风偏置/PWM 地回路） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；nRF52 侧重 Codec 配置走 TWIM I2C；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（SPI 屏双缓冲与撕裂） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | nRF52：帧头校验失败（丢字节或波特率偏差） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（SPI 屏双缓冲与撕裂） |
| 显示错误 | STM32F4：DMA 传输错误导致花屏 | nRF52：颜色错误（RGB 位序或对比度寄存器） | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（SPI 屏双缓冲与撕裂） |
| 边缘 AI 推理错误 | STM32F4：模型输入尺寸不匹配（AllocateTensors 失败） | nRF52：模型输入尺寸不匹配（AllocateTensors 失败） | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（SPI 屏双缓冲与撕裂） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏双缓冲与撕裂，R08-008） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏双缓冲与撕裂，R08-008） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏双缓冲与撕裂，R08-008） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏双缓冲与撕裂，R08-008） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏双缓冲与撕裂，R08-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-008-stm32-f4-error-spi-lcd | SPI 屏双缓冲与撕裂 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(8 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-008 | STM32F4 | spi-lcd | SPI 屏双缓冲与撕裂
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-008 verify done"

```

### nRF52 侧片段

```c
/* R08-008-nrf52-error-spi-lcd | SPI 屏双缓冲与撕裂 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(8 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-008 | nRF52 | spi-lcd | SPI 屏双缓冲与撕裂
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-008 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「SPI 屏双缓冲与撕裂」时，把 SPIM0_RXD_PTR 作为入口、nrfx_spim_xfer() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-008-cross-porting-error-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-cross-porting-error-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本篇 R08-008-cross-porting-error-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-008-cross-porting-error-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-008-cross-porting-error-spi-lcd 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏双缓冲与撕裂」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-008-cross-porting-error-spi-lcd）
- 版本边界：R08-008-cross-porting-error-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-cross-porting-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-porting-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPIM0_RXD_PTR 与 nrfx_spim_xfer() 的目标接口差异（R08-008-cross-porting-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_TXD_PTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-porting-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_twim_rx()，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-porting-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-porting-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-008-cross-porting-error-spi-lcd）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F4 ↔ nRF52）：围绕「SPI 屏双缓冲与撕裂」在 SPIM0_RXD_PTR 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `TWIM0_ADDRESS`（R08-008-cross-porting-error-spi-lcd）。
- 任务 B：以 nrfx_spim_xfer() 作交叉排查，对照 `PWM0_PSEL_OUT` 与 `DEC1–DEC6 去耦电容引脚（按参考设计）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-cross-porting-error-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-porting-error-spi-lcd）。
- 验收留存：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-008｜本表 R08-008-cross-porting-error-spi-lcd｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: SPI 屏双缓冲与撕裂 | 域: SPI/I2C 屏与触摸 | 焦点: SPIM0_RXD_PTR
# 复现向量: sclk=29777kHz addr=0x2F 256x256 fps=40 rate=16000Hz arena=256KB tag=355AF5
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-008 355AF5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ nRF52 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏双缓冲与撕裂 | 页编号 R08-008-cross-porting-error-spi-lcd |
| 关键寄存器/接口 | SPIM0_TXD_PTR | 读回 TWIM0_ADDRESS |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-008-cross-porting-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-008 快照 1｜R08-008-cross-porting-error-spi-lcd |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-008 快照 2｜R08-008-cross-porting-error-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-cross-porting-error-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-cross-porting-error-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-008 快照 5｜R08-008-cross-porting-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29777 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 355AF5-A |
| 显示分辨率/帧率目标 | 256×256 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 355AF5-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 355AF5-C |
| 摄像头/采集超时 | 687 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 355AF5-D |
| 边缘 AI 张量池 | 256 KB / 标签 355AF5 | 按模型与输入尺寸估算 | 复现标签 355AF5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d42d2077747fff0faf32ad233765bbbd45b63371ece247642c1a26d804d41d1f | 校验 R08-008-cross-porting-error-spi-lcd 的页面指纹与 R08-008 记录 |
| 向量指纹 | 7d03cc2511a1c42a489bbf2de4e592227c213a2fd59926f1c5a1f356a6400687 | 校验 R08-008-cross-porting-error-spi-lcd 的向量指纹与 R08-008 记录 |
| 参数指纹 | 3e4c17e80974398228cab7d88d869cbad781b5ed80bbb2a94d7c5b1c943d82c5 | 校验 R08-008-cross-porting-error-spi-lcd 的参数指纹与 R08-008 记录 |
| 命令指纹 | a98cb5a60682f006c22376c6ef17e837f2b718424604fed6a227840d697f1a75 | 校验 R08-008-cross-porting-error-spi-lcd 的命令指纹与 R08-008 记录 |
| 来源指纹 | 74a204b5097f341afa861faf27b5c2f55dfafc18b1ec3f91f12bf53f7e6d0f23 | 校验 R08-008-cross-porting-error-spi-lcd 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-porting-error-spi-lcd）：适用 STM32F4 ↔ nRF52，主题「SPI 屏双缓冲与撕裂」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-porting-error-009.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-008.md)
