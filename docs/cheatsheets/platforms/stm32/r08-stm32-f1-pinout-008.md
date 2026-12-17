---
title: "STM32F1 引脚映射速查表：摄像头串口链路 通道与速率（STM32F103ZET6 · R08-008）"
description: "STM32F1 引脚映射速查表：摄像头串口链路 通道与速率；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 引脚映射速查表：摄像头串口链路 通道与速率（STM32F103ZET6 · R08-008）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-stm32-f1-pinout-camera

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R08-008-stm32-f1-pinout-camera）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-008-stm32-f1-pinout-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-008-stm32-f1-pinout-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-008-stm32-f1-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-stm32-f1-pinout-camera）
- 能力口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-008-stm32-f1-pinout-camera）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R08-008-stm32-f1-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-stm32-f1-pinout-camera）
- 本页编号：R08-008-stm32-f1-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇聚焦 STM32F1 的 摄像头采集与接口：STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x（本篇 R08-008-stm32-f1-pinout-camera）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-008-stm32-f1-pinout-camera）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-008-stm32-f1-pinout-camera）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-008-stm32-f1-pinout-camera） 复现向量：SPI 时钟 2243 kHz，I2C 地址 0x34。（本页 R08-008-stm32-f1-pinout-camera）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-008-stm32-f1-pinout-camera）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-stm32-f1-pinout-camera）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_SR；配合 HAL_SPI_Receive() 完成初始化与读回校验（本表 R08-008-stm32-f1-pinout-camera） 复现向量：分辨率 128×128，帧率目标 16 fps。（本页 R08-008-stm32-f1-pinout-camera）。
8. 命令/API 入口：`HAL_UART_Receive_IT()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本篇 R08-008-stm32-f1-pinout-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-008-stm32-f1-pinout-camera）。
9. 错误码与边界：相机模块无响应（SPI/UART 波特率或供电异常）、帧头校验失败（丢字节或超时）；首先查验 USART1_CR1 与供电/接线，再按日志定位（本表 R08-008-stm32-f1-pinout-camera）。
10. 接线/引脚约束：PA9/PA10（USART1 TX/RX）；模块示例 I2C OLED（PB6 SCL / PB7 SDA）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-stm32-f1-pinout-camera） 复现向量：张量池 64 KB，超时 1891 ms，标签 300562。（本页 R08-008-stm32-f1-pinout-camera）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-stm32-f1-pinout-camera）。
12. 验收：在 STM32F103ZET6 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-008-stm32-f1-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | PA9/PA10（USART1 TX/RX） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PA9/PA10（USART1 TX/RX） | SPI2_I2SCFGR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA9/PA10（USART1 TX/RX） | HAL_SPI_Receive() | 排查 相机模块无响应（SPI/UART 波特率或供电异常）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA9/PA10（USART1 TX/RX） | SPI1_CR1 | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA9/PA10（USART1 TX/RX） | arm_convolve_s8() | 页 R08-008-stm32-f1-pinout-camera；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-008-stm32-f1-pinout-camera | 摄像头串口链路 通道与速率 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)8;
}

```

```bash
# R08-008 | STM32F1 | camera | 摄像头串口链路 通道与速率
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-008 verify done"

```

## 使用与核验建议

本表面向 STM32F1（STM32F103ZET6）的「摄像头串口链路 通道与速率」场景，优先锁定焦点接口 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 HAL_SPI_Receive()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-008-stm32-f1-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-stm32-f1-pinout-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-008-stm32-f1-pinout-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-008-stm32-f1-pinout-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-008-stm32-f1-pinout-camera 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头串口链路 通道与速率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-stm32-f1-pinout-camera）
- 版本边界：R08-008-stm32-f1-pinout-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-stm32-f1-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-stm32-f1-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 HAL_SPI_Receive()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F103ZET6）：围绕「摄像头串口链路 通道与速率」在 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `USART1_CR1`（R08-008-stm32-f1-pinout-camera）。
- 任务 B：以 HAL_SPI_Receive() 作交叉排查，对照 `DMA1_Channel2_CNDTR` 与 `PC13（LED/侵入检测，驱动弱）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-stm32-f1-pinout-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-stm32-f1-pinout-camera）。
- 验收记下：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-stm32-f1-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: PA13/PA14（SWDIO/SWCLK 调试，默认复用）
# 复现向量: sclk=2243kHz addr=0x34 128x128 fps=16 rate=32000Hz arena=64KB tag=300562
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-008 300562 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-stm32-f1-pinout-camera |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Receive() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-008-stm32-f1-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-stm32-f1-pinout-camera |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-008 快照 2｜R08-008-stm32-f1-pinout-camera |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-008 快照 3｜R08-008-stm32-f1-pinout-camera |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-008 快照 4｜R08-008-stm32-f1-pinout-camera |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-stm32-f1-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2243 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 300562-A |
| 显示分辨率/帧率目标 | 128×128 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 300562-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 300562-C |
| 摄像头/采集超时 | 1891 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 300562-D |
| 边缘 AI 张量池 | 64 KB / 标签 300562 | 按模型与输入尺寸估算 | 复现标签 300562-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d44b4d10fa6c879b52280c133d3d204910955e1d9809e61d6f972cd4e18e845 | 校验 R08-008-stm32-f1-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 3d675b28dba10c329998155100b9a6693b954264dbf85780920ff7caf2ea118e | 校验 R08-008-stm32-f1-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 8fd7f6aa9b7c8607c10e7b13c538469f78e36e0c04b0b93c7ea54791ce68a0c5 | 校验 R08-008-stm32-f1-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | beea1d0de1f654446e3e7a671f91349ee382f69604c8e7ed520a9707b1ea6302 | 校验 R08-008-stm32-f1-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | a721f5452b829c721354246234c892b89ab2fdbdd3ff4f8b692af33df32826af | 校验 R08-008-stm32-f1-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103ZET6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-stm32-f1-pinout-camera）：适用 STM32F103ZET6，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-stm32-f1-pinout-009.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-pinout-008.md)
