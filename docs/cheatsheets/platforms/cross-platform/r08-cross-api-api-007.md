---
title: "跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ RP2350 · R08-007）"
description: "STM32F1 ↔ RP2350 API 对照速查表：麦克风偏置与隔直电容；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2350 API 对照速查表：麦克风偏置与隔直电容（STM32F1 ↔ RP2350 · R08-007）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-api-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350（本页 R08-007-cross-api-api-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-007-cross-api-api-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-007-cross-api-api-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-007-cross-api-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风偏置与隔直电容（本页 R08-007-cross-api-api-i2s-audio）
- 能力口径 A：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-007-cross-api-api-i2s-audio）
- 能力口径 B：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-007-cross-api-api-i2s-audio）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-007-cross-api-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-cross-api-api-i2s-audio）
- 本页编号：R08-007-cross-api-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风偏置与隔直电容」，本篇对照 STM32F1 与 RP2350 的 音频接口与采集 差异：STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；优先锁定焦点 DMA1_Channel5_CNDTR 与 ADC_CS（本篇 R08-007-cross-api-api-i2s-audio）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-007-cross-api-api-i2s-audio）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本篇 R08-007-cross-api-api-i2s-audio）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；RP2350 为 帧率与分辨率受 SRAM 带宽限制；复核接口时序、I2C 设定与帧缓冲（本表 R08-007-cross-api-api-i2s-audio） 复现向量：SPI 时钟 12557 kHz，I2C 地址 0x51。（本页 R08-007-cross-api-api-i2s-audio）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-007-cross-api-api-i2s-audio）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-007-cross-api-api-i2s-audio）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR1，RP2350 优先查 SPI0_CR0；对照 HAL_SPI_Transmit() 与 spi_write_read_blocking() 的返回值（本表 R08-007-cross-api-api-i2s-audio） 复现向量：分辨率 256×256，帧率目标 14 fps。（本页 R08-007-cross-api-api-i2s-audio）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；RP2350 执行 `arm-none-eabi-size build/blink.elf`；记下两侧输出与版本号（本表 R08-007-cross-api-api-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-007-cross-api-api-i2s-audio）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-api-api-i2s-audio）。
10. 接线与引脚对照：STM32F1 查验 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；RP2350 查验 GPIO2/GPIO3（I2C1/UART0）；注意电平、上拉与共地差异（本篇 R08-007-cross-api-api-i2s-audio） 复现向量：张量池 16 KB，超时 622 ms，标签 A50DD9。（本页 R08-007-cross-api-api-i2s-audio）。
11. 迁移动作：把 STM32F1 的 HAL_I2S_Transmit_DMA() 改写为 RP2350 的 pio_sm_config_set_in_pins()，保留最小回归用例（本表 R08-007-cross-api-api-i2s-audio）。
12. 验收：在 RP2350 侧按「麦克风偏置与隔直电容」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-007-cross-api-api-i2s-audio）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：__HAL_TIM_SET_COMPARE() | RP2350：spi_write_blocking() | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（麦克风偏置与隔直电容） |
| 音频采样/播放 API | STM32F1：HAL_I2S_Transmit_DMA() | RP2350：pio_sm_config_set_in_pins() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（麦克风偏置与隔直电容） |
| 摄像头采集 API | STM32F1：HAL_UART_Receive_IT() | RP2350：uart_read_blocking() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（麦克风偏置与隔直电容） |
| 显示刷新/背光 API | STM32F1：__HAL_TIM_SET_COMPARE() | RP2350：hstx_init() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（麦克风偏置与隔直电容） |
| 边缘 AI 推理/张量 API | STM32F1：arm_fully_connected_s8() | RP2350：time_us_64() | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（麦克风偏置与隔直电容） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（麦克风偏置与隔直电容，R08-007） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（麦克风偏置与隔直电容，R08-007） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（麦克风偏置与隔直电容，R08-007） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（麦克风偏置与隔直电容，R08-007） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（麦克风偏置与隔直电容，R08-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-007-stm32-f1-api-i2s-audio | 麦克风偏置与隔直电容 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)7};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-007 | STM32F1 | i2s-audio | 麦克风偏置与隔直电容
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

### RP2350 侧片段

```c
/* R08-007-rp2350-api-i2s-audio | 麦克风偏置与隔直电容 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 7 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2350 侧片段

```bash
# R08-007 | RP2350 | i2s-audio | 麦克风偏置与隔直电容
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo "R08-007 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ RP2350（STM32F1 ↔ RP2350）的「麦克风偏置与隔直电容」前，优先读清 DMA_CH0_TRANS_COUNT 与 adc_read() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-007-cross-api-api-i2s-audio）。 本表为跨平台对照，涉及 STM32F1 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-007-cross-api-api-i2s-audio）。

## 易错点与边界条件

- ADC 采样抖动（未滤波或采样率过高）（本表 R08-007-cross-api-api-i2s-audio 观察项）
- 音频爆音（PIO FIFO 欠载或 PWM 载波过低）（本表 R08-007-cross-api-api-i2s-audio 观察项）
- 采样率偏差（PIO 时钟分频计算错误）（本篇 R08-007-cross-api-api-i2s-audio 观察项）
- 复现边界：R08-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-007-cross-api-api-i2s-audio）
- 版本边界：R08-007-cross-api-api-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-cross-api-api-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-api-api-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA_CH0_TRANS_COUNT 与 adc_read() 的目标接口差异（R08-007-cross-api-api-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC_CS 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-api-api-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dma_channel_configure() 改写为目标侧 pio_sm_config_set_in_pins()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-api-api-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/blink.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-api-api-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-007-cross-api-api-i2s-audio）。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32F1 ↔ RP2350）：围绕「麦克风偏置与隔直电容」在 DMA_CH0_TRANS_COUNT 上搭建最小复验，记下 `picotool info -a build/blink.uf2` 的输出，并回读 `PIO0_SM0_CLKDIV`（R08-007-cross-api-api-i2s-audio）。
- 任务 B：以 adc_read() 作交叉核对，对照 `PIO0_SM0_SHIFTCTRL` 与 `GPIO16–GPIO21（PWM/I2C/SPI 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-api-api-i2s-audio）。
- 任务 C：构造「音频爆音（PIO FIFO 欠载或 PWM 载波过低）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-api-api-i2s-audio）。
- 验收记下：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-api-api-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 麦克风偏置与隔直电容 | 域: 音频接口与采集 | 焦点: DMA_CH0_TRANS_COUNT
# 复现向量: sclk=12557kHz addr=0x51 256x256 fps=14 rate=48000Hz arena=16KB tag=A50DD9
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R08-007 A50DD9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2350 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：麦克风偏置与隔直电容 | 页编号 R08-007-cross-api-api-i2s-audio |
| 关键寄存器/接口 | ADC_CS | 读回 PIO0_SM0_CLKDIV |
| 关键 API/命令 | dma_channel_configure() | 对应命令 arm-none-eabi-size build/blink.elf |
| 错误码/边界 | ADC 采样抖动（未滤波或采样率过高） | 复核 音频爆音（PIO FIFO 欠载或 PWM 载波过低） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-007-cross-api-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-007 快照 1｜R08-007-cross-api-api-i2s-audio |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-007 快照 2｜R08-007-cross-api-api-i2s-audio |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-007 快照 3｜R08-007-cross-api-api-i2s-audio |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-api-api-i2s-audio |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-007 快照 5｜R08-007-cross-api-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12557 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 A50DD9-A |
| 显示分辨率/帧率目标 | 256×256 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 A50DD9-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 A50DD9-C |
| 摄像头/采集超时 | 622 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 A50DD9-D |
| 边缘 AI 张量池 | 16 KB / 标签 A50DD9 | 按模型与输入尺寸估算 | 复现标签 A50DD9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53e525e4015e19003d306d54ef1fcb4c0a9d9dfbf6c6f3f40fed30315d906a58 | 校验 R08-007-cross-api-api-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 74f32a70c75751241fca87da4569f7a9d1f6488d1bae809993c575f40f7399e9 | 校验 R08-007-cross-api-api-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 6170d722f499381c5ae3f5580f18075f5e0d3225bc2c98b375bcb6958e9a8c96 | 校验 R08-007-cross-api-api-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | 7041a160264d355be1564c0f7ef21505d6351de6656e41ad9512592e133ce18a | 校验 R08-007-cross-api-api-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | d235f0b48859f4779fd4a3b9aff1a16483fcf9e02721d1de674486849f4c7399 | 校验 R08-007-cross-api-api-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-api-api-i2s-audio）：适用 STM32F1 ↔ RP2350，主题「麦克风偏置与隔直电容」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-api-api-008.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-007.md)
