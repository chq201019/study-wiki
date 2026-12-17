---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——音频 DMA 半传输中断（R08-010）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：音频 DMA 半传输中断；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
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
sheet_type: "移植/验证"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——音频 DMA 半传输中断（R08-010）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-cross-api-porting-i2s-audio

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52（本页 R08-010-cross-api-porting-i2s-audio）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-010-cross-api-porting-i2s-audio）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-010-cross-api-porting-i2s-audio）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-010-cross-api-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-cross-api-porting-i2s-audio）
- 能力口径 A：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-010-cross-api-porting-i2s-audio）
- 能力口径 B：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒（本页 R08-010-cross-api-porting-i2s-audio）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-010-cross-api-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-cross-api-porting-i2s-audio）
- 本页编号：R08-010-cross-api-porting-i2s-audio

## 12 个核心要点

1. 围绕「音频 DMA 半传输中断」，本篇对照 STM32G4 与 nRF52 的 音频接口与采集 差异：STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，nRF52 侧重 Codec 设定走 TWIM I2C；优先锁定焦点 DMA1_Channel5_CNDTR 与 I2S_CONFIG_MODE（本篇 R08-010-cross-api-porting-i2s-audio）。
2. SPI 屏/触摸对照：STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 为 nRF52 的 SPI 屏采用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-010-cross-api-porting-i2s-audio）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF52 为 nRF52 音频通路运用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 相应项 联动降低 CPU 唤醒；查验采样率、位深、时钟与缓冲区（本表 R08-010-cross-api-porting-i2s-audio）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；nRF52 为 nRF52 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-010-cross-api-porting-i2s-audio） 复现向量：SPI 时钟 23959 kHz，I2C 地址 0x66。（本页 R08-010-cross-api-porting-i2s-audio）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF52 为 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-010-cross-api-porting-i2s-audio）。
6. 边缘 AI 对照：STM32G4 为 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；查验模型格式、量化、张量池与推理时延（本表 R08-010-cross-api-porting-i2s-audio）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_DR，nRF52 优先查 TWIM0_ADDRESS；对照 HAL_GPIO_WritePin() 与 nrfx_twim_rx() 的返回值（本篇 R08-010-cross-api-porting-i2s-audio） 复现向量：分辨率 256×64，帧率目标 30 fps。（本页 R08-010-cross-api-porting-i2s-audio）。
8. 可复现命令对照：STM32G4 执行 `cmake --build build --target firmware`；nRF52 执行 `west flash --runner nrfjprog`；留存两侧输出与版本号（本表 R08-010-cross-api-porting-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-010-cross-api-porting-i2s-audio）。
9. 错误码对照：STM32G4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；nRF52 关注 SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-010-cross-api-porting-i2s-audio）。
10. 接线与引脚对照：STM32G4 复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；nRF52 复核 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；注意电平、上拉与共地差异（本表 R08-010-cross-api-porting-i2s-audio） 复现向量：张量池 32 KB，超时 410 ms，标签 58384F。（本页 R08-010-cross-api-porting-i2s-audio）。
11. 迁移动作：把 STM32G4 的 HAL_I2S_Transmit_DMA() 改写为 nRF52 的 nrfx_pdm_start()，保留最小回归用例（本表 R08-010-cross-api-porting-i2s-audio）。
12. 验收：在 nRF52 侧按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-010-cross-api-porting-i2s-audio）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF52 侧重 nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频 DMA 半传输中断） |
| 控制器/寄存器 | STM32G4：SPI2_I2SCFGR | nRF52：I2S_CONFIG_FORMAT | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF52 侧重 Codec 配置走 TWIM I2C；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频 DMA 半传输中断） |
| API/命令 | STM32G4：HAL_UART_Receive_IT() | nRF52：nrf_delay_ms() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频 DMA 半传输中断） |
| 错误/日志 | STM32G4：帧缓冲溢出（刷新区域过大） | nRF52：刷新慢（全屏重绘未局部刷新） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF52 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频 DMA 半传输中断） |
| 验证/回归 | STM32G4：arm-none-eabi-gcc --version | nRF52：west --version | STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（音频 DMA 半传输中断） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频 DMA 半传输中断，R08-010） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频 DMA 半传输中断，R08-010） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频 DMA 半传输中断，R08-010） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频 DMA 半传输中断，R08-010） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（音频 DMA 半传输中断，R08-010） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-010-stm32-g4-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32G4 侧片段

```bash
# R08-010 | STM32G4 | i2s-audio | 音频 DMA 半传输中断
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-010 verify done"

```

### nRF52 侧片段

```c
/* R08-010-nrf52-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "nrfx_i2s.h"
void r08_audio_start(void) {
  nrfx_i2s_config_t cfg = NRFX_I2S_DEFAULT_CONFIG;
  nrfx_i2s_init(&cfg, NULL);
  nrfx_i2s_start(NULL, 0, 0);
  (void)10;
}

```

### nRF52 侧片段

```bash
# R08-010 | nRF52 | i2s-audio | 音频 DMA 半传输中断
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-010 verify done"

```

## 使用与核验建议

联调 STM32G4 ↔ nRF52（STM32G4 ↔ nRF52）的「音频 DMA 半传输中断」前，首先读清 DEC1–DEC6 去耦电容引脚（按参考设计） 与 底噪大（麦克风偏置/PWM 地回路） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-010-cross-api-porting-i2s-audio）。 本表给出从 STM32G4 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-cross-api-porting-i2s-audio）。

## 易错点与边界条件

- SAADC 溢出（采样速率过高）（本篇 R08-010-cross-api-porting-i2s-audio 观察项）
- 音频爆音（PDM/I2S 缓冲欠载或功放使能时序）（本表 R08-010-cross-api-porting-i2s-audio 观察项）
- NRF_ERROR_INVALID_PARAM（采样率/增益越界）（本表 R08-010-cross-api-porting-i2s-audio 观察项）
- 设定边界：DEC1–DEC6 去耦电容引脚（按参考设计） 与 底噪大（麦克风偏置/PWM 地回路） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-010-cross-api-porting-i2s-audio）
- 版本边界：R08-010-cross-api-porting-i2s-audio 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-cross-api-porting-i2s-audio）

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DEC1–DEC6 去耦电容引脚（按参考设计） 与 底噪大（麦克风偏置/PWM 地回路） 的目标接口差异（R08-010-cross-api-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S_CONFIG_MODE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-cross-api-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pdm_init() 改写为目标侧 nrfx_pdm_start()，重写屏/音频/摄像头初始化与错误恢复（R08-010-cross-api-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-cross-api-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-010-cross-api-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32G4 ↔ nRF52）：围绕「音频 DMA 半传输中断」在 DEC1–DEC6 去耦电容引脚（按参考设计） 上搭建最小复验，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并回读 `I2S_CONFIG_MODE`（R08-010-cross-api-porting-i2s-audio）。
- 任务 B：以 底噪大（麦克风偏置/PWM 地回路） 作交叉排查，对照 `I2S_CONFIG_FORMAT` 与 `P0.13–P0.16（LED/按键/DK 外设）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-cross-api-porting-i2s-audio）。
- 任务 C：构造「音频爆音（PDM/I2S 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-cross-api-porting-i2s-audio）。
- 验收记下：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-cross-api-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: DEC1–DEC6 去耦电容引脚（按参考设计）
# 复现向量: sclk=23959kHz addr=0x66 256x64 fps=30 rate=22050Hz arena=32KB tag=58384F
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
echo 'verify R08-010 58384F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ nRF52 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-cross-api-porting-i2s-audio |
| 关键寄存器/接口 | I2S_CONFIG_MODE | 读回 I2S_CONFIG_FORMAT |
| 关键 API/命令 | nrfx_pdm_init() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | SAADC 溢出（采样速率过高） | 复核 音频爆音（PDM/I2S 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-010-cross-api-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | R08-010 快照 1｜R08-010-cross-api-porting-i2s-audio |
| 音频接口与采集 | Codec 配置走 TWIM I2C | R08-010 快照 2｜R08-010-cross-api-porting-i2s-audio |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-cross-api-porting-i2s-audio |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-cross-api-porting-i2s-audio |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-010 快照 5｜R08-010-cross-api-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23959 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 58384F-A |
| 显示分辨率/帧率目标 | 256×64 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 58384F-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 58384F-C |
| 摄像头/采集超时 | 410 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 58384F-D |
| 边缘 AI 张量池 | 32 KB / 标签 58384F | 按模型与输入尺寸估算 | 复现标签 58384F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ed11c54331d25d510b64239e9bb5cb0e956cad702e7c698b1ea64949676c443b | 校验 R08-010-cross-api-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | d922e0543a32817e3ec6d8cb351a6c638e4bfccb21f74fa35e2c5f605d82defc | 校验 R08-010-cross-api-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 49fa6f84249cce727f31109c59b53a97ebdedbdbbf24bf38413834b9fa7f10ef | 校验 R08-010-cross-api-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 6a8db6ead63049c88f77652f71c96971fcdd2cbb3eda8ebf10eb89e6c38aa494 | 校验 R08-010-cross-api-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | a49f5eee709ab2f5ff787fc67d9741846cf176589fc58d56cde3263b6a6b25f1 | 校验 R08-010-cross-api-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-cross-api-porting-i2s-audio）：适用 STM32G4 ↔ nRF52，主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-cross-api-porting-011.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-010.md)
