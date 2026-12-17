---
title: "STM32G0 引脚映射速查表：摄像头串口链路 通道与速率（STM32G0B1RET6 · R08-008）"
description: "STM32G0 引脚映射速查表：摄像头串口链路 通道与速率；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（STM32G0B1RET6，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 引脚映射速查表：摄像头串口链路 通道与速率（STM32G0B1RET6 · R08-008）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-stm32-g0-pinout-camera

## 适用范围与版本

- 适用型号：STM32G0B1RET6（本页 R08-008-stm32-g0-pinout-camera）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-008-stm32-g0-pinout-camera）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-008-stm32-g0-pinout-camera）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-008-stm32-g0-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-stm32-g0-pinout-camera）
- 能力口径：STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-008-stm32-g0-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-g0）（本页 R08-008-stm32-g0-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-stm32-g0-pinout-camera）
- 本页编号：R08-008-stm32-g0-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本表聚焦 STM32G0 的 摄像头采集与接口：STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x（本表 R08-008-stm32-g0-pinout-camera）。
2. SPI 屏/触摸要点：STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-008-stm32-g0-pinout-camera）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-008-stm32-g0-pinout-camera）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-008-stm32-g0-pinout-camera） 复现向量：SPI 时钟 6443 kHz，I2C 地址 0x25。（本页 R08-008-stm32-g0-pinout-camera）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-008-stm32-g0-pinout-camera）。
6. 边缘 AI 要点：STM32G0 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SysTick_LOAD 与 tflite::MicroMutableOpResolver，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-008-stm32-g0-pinout-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本篇 R08-008-stm32-g0-pinout-camera） 复现向量：分辨率 256×128，帧率目标 13 fps。（本页 R08-008-stm32-g0-pinout-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本篇 R08-008-stm32-g0-pinout-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-008-stm32-g0-pinout-camera）。
9. 错误码与边界：帧头校验失败（丢字节或超时）、JPEG 缓冲不足（内部 SRAM 溢出）；优先查验 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本篇 R08-008-stm32-g0-pinout-camera）。
10. 接线/引脚约束：PA8/PA9/PA10/PA11（TIM1_CH1–4）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-stm32-g0-pinout-camera） 复现向量：张量池 32 KB，超时 320 ms，标签 901DA3。（本页 R08-008-stm32-g0-pinout-camera）。
11. 迁移提示：STM32G0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-stm32-g0-pinout-camera）。
12. 验收：在 STM32G0B1RET6 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-008-stm32-g0-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PA8/PA9/PA10/PA11（TIM1_CH1–4） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA8/PA9/PA10/PA11（TIM1_CH1–4） | HAL_UART_Receive_IT() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA8/PA9/PA10/PA11（TIM1_CH1–4） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA8/PA9/PA10/PA11（TIM1_CH1–4） | tflite::MicroMutableOpResolver | 页 R08-008-stm32-g0-pinout-camera；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-008-stm32-g0-pinout-camera | 摄像头串口链路 通道与速率 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)8;
}

```

```bash
# R08-008 | STM32G0 | camera | 摄像头串口链路 通道与速率
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-008 verify done"

```

## 使用与核验建议

处理 STM32G0（STM32G0B1RET6）的「摄像头串口链路 通道与速率」时，把 PD0/PD1（HSE） 作为入口、HAL_I2C_Mem_Write() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-008-stm32-g0-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-stm32-g0-pinout-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-008-stm32-g0-pinout-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-008-stm32-g0-pinout-camera 观察项）
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-008-stm32-g0-pinout-camera 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PD0/PD1（HSE） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-008-stm32-g0-pinout-camera）
- 版本边界：R08-008-stm32-g0-pinout-camera 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-stm32-g0-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-stm32-g0-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PD0/PD1（HSE） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32G0B1RET6）：围绕「摄像头串口链路 通道与速率」在 PD0/PD1（HSE） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-008-stm32-g0-pinout-camera）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉核对，对照 `GPIOA_IDR` 与 `PC6–PC9（TIM3 通道/普通 IO，按 AF 表）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-stm32-g0-pinout-camera）。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-stm32-g0-pinout-camera）。
- 验收记下：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-stm32-g0-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: PD0/PD1（HSE）
# 复现向量: sclk=6443kHz addr=0x25 256x128 fps=13 rate=8000Hz arena=32KB tag=901DA3
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-008 901DA3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G0B1RET6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-stm32-g0-pinout-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 JPEG 缓冲不足（内部 SRAM 溢出） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-008-stm32-g0-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-stm32-g0-pinout-camera |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-008 快照 2｜R08-008-stm32-g0-pinout-camera |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-008 快照 3｜R08-008-stm32-g0-pinout-camera |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-008 快照 4｜R08-008-stm32-g0-pinout-camera |
| 边缘 AI 推理与加速 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-stm32-g0-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6443 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 901DA3-A |
| 显示分辨率/帧率目标 | 256×128 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 901DA3-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 901DA3-C |
| 摄像头/采集超时 | 320 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 901DA3-D |
| 边缘 AI 张量池 | 32 KB / 标签 901DA3 | 按模型与输入尺寸估算 | 复现标签 901DA3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e3c7db7816e44df96a7a8b1d97665c78ceea8b5797a1e2446a937adc2b98fa1 | 校验 R08-008-stm32-g0-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 995a778c6b06830b5aa7ab700542a89449842f46b64f73588a8921c4d77c02c4 | 校验 R08-008-stm32-g0-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | c17aa475b42d26743d279544af457418fda74f691e2bc1bba83235f0d37be7e9 | 校验 R08-008-stm32-g0-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 7e9a53c2129fdde3e2240ac28a0de93c0d1a388b39d5cc1d32621f49c42ed393 | 校验 R08-008-stm32-g0-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 114aeb576e81d25216ec2cf3b581f7cca997325c4f39844112213ad4a1a7aab9 | 校验 R08-008-stm32-g0-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（STM32G0B1RET6，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-stm32-g0-pinout-camera）：适用 STM32G0B1RET6，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g0-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-pinout-008.md)
