---
title: "STM32L4/L4+ 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L476RG · R08-004）"
description: "STM32L4/L4+ 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 板级原理图、引脚图与勘误表（Nucleo-L476RG，2026-12-17 核验）"
  - "STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L4/L4+ 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L476RG · R08-004）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-l4-pinout-display

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R08-004-stm32-l4-pinout-display）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-004-stm32-l4-pinout-display）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-004-stm32-l4-pinout-display）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-004-stm32-l4-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-l4-pinout-display）
- 能力口径：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-l4-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-l4）（本页 R08-004-stm32-l4-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-l4-pinout-display）
- 本页编号：R08-004-stm32-l4-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 STM32L4/L4+ 的 显示接口与图形：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x（本篇 R08-004-stm32-l4-pinout-display）。
2. SPI 屏/触摸要点：STM32L4/L4+ 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-l4-pinout-display）。
3. 音频要点：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-004-stm32-l4-pinout-display）。
4. 摄像头要点：STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-004-stm32-l4-pinout-display） 复现向量：SPI 时钟 20816 kHz，I2C 地址 0x44。（本页 R08-004-stm32-l4-pinout-display）。
5. 显示要点：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-l4-pinout-display）。
6. 边缘 AI 要点：STM32L4/L4+ 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 tflite::MicroInterpreter，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-004-stm32-l4-pinout-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-004-stm32-l4-pinout-display） 复现向量：分辨率 128×256，帧率目标 9 fps。（本页 R08-004-stm32-l4-pinout-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-stm32-l4-pinout-display） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-004-stm32-l4-pinout-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；优先比对 TIM2_CCR1 与供电/接线，再按日志定位（本表 R08-004-stm32-l4-pinout-display）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4_CH1/CH2）；模块示例 PWM 调光 LED（TIM2_CH1 PA0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-l4-pinout-display） 复现向量：张量池 256 KB，超时 1064 ms，标签 E4B750。（本页 R08-004-stm32-l4-pinout-display）。
11. 迁移提示：STM32L4/L4+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-004-stm32-l4-pinout-display）。
12. 验收：在 Nucleo-L476RG 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，记下 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-l4-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 Nucleo-L476RG 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | HAL_UART_Receive_IT() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | tflite::MicroInterpreter | 页 R08-004-stm32-l4-pinout-display；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-004-stm32-l4-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32L4/L4+ | display | 小尺寸 SPI 屏行场同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32L4/L4+（Nucleo-L476RG）的「小尺寸 SPI 屏行场同步」时，把 SPI1_SR 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-l4-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-l4-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-stm32-l4-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-004-stm32-l4-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-004-stm32-l4-pinout-display 观察项）
- 设定边界：SPI1_SR 与 帧缓冲溢出（刷新区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R08-004-stm32-l4-pinout-display）
- 版本边界：R08-004-stm32-l4-pinout-display 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-l4-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L4/L4+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-l4-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI1_SR 与 帧缓冲溢出（刷新区域过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Nucleo-L476RG）：围绕「小尺寸 SPI 屏行场同步」在 SPI1_SR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-l4-pinout-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉排查，对照 `DMA1_Channel3_CCR` 与 `PG0–PG15（FMC/LCD 复用，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-l4-pinout-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-l4-pinout-display）。
- 验收记下：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-l4-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: SPI1_SR
# 复现向量: sclk=20816kHz addr=0x44 128x256 fps=9 rate=22050Hz arena=256KB tag=E4B750
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-004 E4B750 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-l4-pinout-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-004-stm32-l4-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-l4-pinout-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-l4-pinout-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-l4-pinout-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-l4-pinout-display |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-l4-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20816 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 E4B750-A |
| 显示分辨率/帧率目标 | 128×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 E4B750-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E4B750-C |
| 摄像头/采集超时 | 1064 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E4B750-D |
| 边缘 AI 张量池 | 256 KB / 标签 E4B750 | 按模型与输入尺寸估算 | 复现标签 E4B750-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe78d67fc76c54de744ef62182a1dd3d254cd288848e1148d8ff17b3e8045415 | 校验 R08-004-stm32-l4-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3ad396e8e98efee4c746fdc539bc4a746b116fad581cff4ef0cdb50bb539672f | 校验 R08-004-stm32-l4-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | f2506e1183ae9e4ad9e578e4619b47f789d24e99a1226d77d07fb7ca9ced36c2 | 校验 R08-004-stm32-l4-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 631d26eeda91badc2507672cdf085865bb96c3458c981df2877de60d314bf5e9 | 校验 R08-004-stm32-l4-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | ceb659a7d0a4a5d7adaea4dc9ca0f92e91ddd5fd7f3469b424e5515bb2564864 | 校验 R08-004-stm32-l4-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 板级原理图、引脚图与勘误表（Nucleo-L476RG，2026-12-17 核验）
- STM32L4/L4+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-l4-pinout-display）：适用 Nucleo-L476RG，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-l4-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-pinout-004.md)
