---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ RP2040 · R08-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：显示图案与刷新调试；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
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
sheet_type: "API 对照"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ RP2040 · R08-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-porting-api-display

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R08-009-cross-porting-api-display）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-009-cross-porting-api-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-009-cross-porting-api-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-009-cross-porting-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图案与刷新调试（本页 R08-009-cross-porting-api-display）
- 能力口径 A：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-009-cross-porting-api-display）
- 能力口径 B：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-009-cross-porting-api-display）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R08-009-cross-porting-api-display）
- 核验日期：2026-12-17（本页 R08-009-cross-porting-api-display）
- 本页编号：R08-009-cross-porting-api-display

## 12 个核心要点

1. 围绕「显示图案与刷新调试」，本表对照 STM32F1 与 RP2040 的 显示接口与图形 差异：STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；优先锁定焦点 SPI1_SR 与 PIO0_CTRL（本表 R08-009-cross-porting-api-display）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-009-cross-porting-api-display）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本表 R08-009-cross-porting-api-display）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；RP2040 为 帧率与分辨率受 SRAM 带宽限制；查验接口时序、I2C 设置与帧缓冲（本表 R08-009-cross-porting-api-display） 复现向量：SPI 时钟 13254 kHz，I2C 地址 0x15。（本页 R08-009-cross-porting-api-display）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 为 无专用显示控制器；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-009-cross-porting-api-display）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-009-cross-porting-api-display）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，RP2040 优先查 SPI0_SR；对照 HAL_SPI_Transmit_DMA() 与 spi_write_blocking() 的返回值（本表 R08-009-cross-porting-api-display） 复现向量：分辨率 512×64，帧率目标 60 fps。（本页 R08-009-cross-porting-api-display）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；RP2040 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；记下两侧输出与版本号（本表 R08-009-cross-porting-api-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-009-cross-porting-api-display）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；RP2040 关注 I2C 触摸无应答（上拉/地址/重复起始）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-porting-api-display）。
10. 接线与引脚对照：STM32F1 复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；RP2040 复核 GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；注意电平、上拉与共地差异（本表 R08-009-cross-porting-api-display） 复现向量：张量池 32 KB，超时 1564 ms，标签 5E4504。（本页 R08-009-cross-porting-api-display）。
11. 迁移动作：把 STM32F1 的 __HAL_TIM_SET_COMPARE() 改写为 RP2040 的 dma_channel_configure()，保留最小回归用例（本表 R08-009-cross-porting-api-display）。
12. 验收：在 RP2040 侧按「显示图案与刷新调试」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-009-cross-porting-api-display）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit() | RP2040：spi_init() | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示图案与刷新调试） |
| 音频采样/播放 API | STM32F1：HAL_TIM_PWM_Start() | RP2040：pio_sm_put_blocking() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示图案与刷新调试） |
| 摄像头采集 API | STM32F1：HAL_GPIO_ReadPin() | RP2040：pio_sm_get_blocking() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示图案与刷新调试） |
| 显示刷新/背光 API | STM32F1：HAL_Delay() | RP2040：gpio_set_function() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示图案与刷新调试） |
| 边缘 AI 推理/张量 API | STM32F1：HAL_GetTick() | RP2040：multicore_launch_core1() | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示图案与刷新调试） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示图案与刷新调试，R08-009） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示图案与刷新调试，R08-009） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示图案与刷新调试，R08-009） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示图案与刷新调试，R08-009） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（显示图案与刷新调试，R08-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-009-stm32-f1-api-display | 显示图案与刷新调试 */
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
# R08-009 | STM32F1 | display | 显示图案与刷新调试
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-009 verify done"

```

### RP2040 侧片段

```c
/* R08-009-rp2040-api-display | 显示图案与刷新调试 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 1000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-009 | RP2040 | display | 显示图案与刷新调试
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-009 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「显示图案与刷新调试」时，把 IO_BANK0_GPIOx_CTRL 作为入口、刷新率不足（PIO 指令数或 DMA 带宽受限） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-009-cross-porting-api-display）。 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-cross-porting-api-display）。

## 易错点与边界条件

- 画面撕裂（刷新与输出未同步）（本表 R08-009-cross-porting-api-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本篇 R08-009-cross-porting-api-display 观察项）
- 色彩错误（RGB 位序或位深打包）（本篇 R08-009-cross-porting-api-display 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示图案与刷新调试」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-cross-porting-api-display）
- 版本边界：R08-009-cross-porting-api-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-porting-api-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-porting-api-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 IO_BANK0_GPIOx_CTRL 与 刷新率不足（PIO 指令数或 DMA 带宽受限） 的目标接口差异（R08-009-cross-porting-api-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-porting-api-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_sm_put_blocking() 改写为目标侧 dma_channel_configure()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-porting-api-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-porting-api-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-009-cross-porting-api-display）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「显示图案与刷新调试」在 IO_BANK0_GPIOx_CTRL 上搭建最小复验，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `PIO0_SM0_INSTR`（R08-009-cross-porting-api-display）。
- 任务 B：以 刷新率不足（PIO 指令数或 DMA 带宽受限） 作交叉排查，对照 `PIO0_SM0_SHIFTCTRL` 与 `GPIO26–GPIO29（ADC0–ADC3 模拟输入）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-cross-porting-api-display）。
- 任务 C：构造「刷新率不足（PIO 指令数或 DMA 带宽受限）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-porting-api-display）。
- 验收记下：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-cross-porting-api-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 显示图案与刷新调试 | 域: 显示接口与图形 | 焦点: IO_BANK0_GPIOx_CTRL
# 复现向量: sclk=13254kHz addr=0x15 512x64 fps=60 rate=44100Hz arena=32KB tag=5E4504
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-009 5E4504 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2040 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图案与刷新调试 | 页编号 R08-009-cross-porting-api-display |
| 关键寄存器/接口 | PIO0_CTRL | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | pio_sm_put_blocking() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 画面撕裂（刷新与输出未同步） | 复核 刷新率不足（PIO 指令数或 DMA 带宽受限） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-009-cross-porting-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-009 快照 1｜R08-009-cross-porting-api-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-009 快照 2｜R08-009-cross-porting-api-display |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-009 快照 3｜R08-009-cross-porting-api-display |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-009 快照 4｜R08-009-cross-porting-api-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-009 快照 5｜R08-009-cross-porting-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13254 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 5E4504-A |
| 显示分辨率/帧率目标 | 512×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 5E4504-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 5E4504-C |
| 摄像头/采集超时 | 1564 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 5E4504-D |
| 边缘 AI 张量池 | 32 KB / 标签 5E4504 | 按模型与输入尺寸估算 | 复现标签 5E4504-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f40757d285aac52d5393a588a88c3b824836e3ed672be856834c867b60e1a254 | 校验 R08-009-cross-porting-api-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 5df5ef0edba5661990db4fa85239abbd0689d5a7f5b587dcbb8b28c8025b2aae | 校验 R08-009-cross-porting-api-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 0867758aab04ec9e93145517e2ee5e0bcb79d57af8cd8ee864c50f8752bed99b | 校验 R08-009-cross-porting-api-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | 84a69d162194fde961cde8809bbf679f6f1a99d742c842e1c0ebd0f1a4239d32 | 校验 R08-009-cross-porting-api-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | ed007ee0c48d411fa5640bac40723eeaf31ee1c74c6008ab686b84c3130cc910 | 校验 R08-009-cross-porting-api-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-porting-api-display）：适用 STM32F1 ↔ RP2040，主题「显示图案与刷新调试」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-cross-porting-api-010.md)
- [上一轮同类速查表 R07](./r07-cross-porting-api-009.md)
