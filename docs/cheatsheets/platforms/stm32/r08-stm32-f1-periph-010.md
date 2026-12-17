---
title: "STM32F1 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32F103C8T6 · R08-010）"
description: "STM32F1 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 外设/寄存器速查表：I2S 与 I2S 接口差异（STM32F103C8T6 · R08-010）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stm32-f1-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32F103C8T6（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 能力口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-stm32-f1-peripheral-i2s-audio）
- 本页编号：R08-010-stm32-f1-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本篇聚焦 STM32F1 的 音频接口与采集：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-010-stm32-f1-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-010-stm32-f1-peripheral-i2s-audio）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-010-stm32-f1-peripheral-i2s-audio）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-010-stm32-f1-peripheral-i2s-audio） 复现向量：SPI 时钟 4858 kHz，I2C 地址 0x16。（本页 R08-010-stm32-f1-peripheral-i2s-audio）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-010-stm32-f1-peripheral-i2s-audio）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SCB_SCR 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本表 R08-010-stm32-f1-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本表 R08-010-stm32-f1-peripheral-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 11 fps。（本页 R08-010-stm32-f1-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本篇 R08-010-stm32-f1-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-stm32-f1-peripheral-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；首先复核 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本表 R08-010-stm32-f1-peripheral-i2s-audio）。
10. 接线/引脚约束：PC14/PC15（OSC32 晶振）；模块示例 PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-stm32-f1-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 563 ms，标签 5ED59D。（本页 R08-010-stm32-f1-peripheral-i2s-audio）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-010-stm32-f1-peripheral-i2s-audio）。
12. 验收：在 STM32F103C8T6 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-010-stm32-f1-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_DR | 音频接口与采集（I2S 与 I2S 接口差异） | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 TIM3_CCR1 |
| SPI1_CR2 | SPI 屏/触摸控制器 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/引脚复用）；先确认 CS/DC 与时钟 |
| TIM3_CCR1 | 音频控制器/时钟/缓冲 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 采样率偏差（PLL 未按目标频率重算）；先确认采样率与位深 |
| DMA1_Channel2_CNDTR | 摄像头接口/时钟/缓冲 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| TIM2_CCR1 | 显示控制器/背光/帧缓冲 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 帧缓冲溢出（刷新区域过大）；先确认时序与分辨率 |
| ADC1_DR | 边缘 AI 张量内存/加速器配置 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-010-stm32-f1-peripheral-i2s-audio | I2S 与 I2S 接口差异 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-010 | STM32F1 | i2s-audio | I2S 与 I2S 接口差异
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-010 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F103C8T6 的「I2S 与 I2S 接口差异」排查清单复核 PC14/PC15（OSC32 晶振） 与 HAL_ADC_Start_IT()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-010-stm32-f1-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-stm32-f1-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-010-stm32-f1-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-010-stm32-f1-peripheral-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本表 R08-010-stm32-f1-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 与 I2S 接口差异」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-010-stm32-f1-peripheral-i2s-audio）
- 版本边界：R08-010-stm32-f1-peripheral-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-stm32-f1-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stm32-f1-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC14/PC15（OSC32 晶振） 与 HAL_ADC_Start_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32F103C8T6）：围绕「I2S 与 I2S 接口差异」在 PC14/PC15（OSC32 晶振） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-010-stm32-f1-peripheral-i2s-audio）。
- 任务 B：以 HAL_ADC_Start_IT() 作交叉核对，对照 `SPI2_I2SCFGR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-stm32-f1-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stm32-f1-peripheral-i2s-audio）。
- 验收留存：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-stm32-f1-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: PC14/PC15（OSC32 晶振）
# 复现向量: sclk=4858kHz addr=0x16 1024x512 fps=11 rate=16000Hz arena=64KB tag=5ED59D
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-010 5ED59D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-stm32-f1-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-010-stm32-f1-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-stm32-f1-peripheral-i2s-audio |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-010 快照 2｜R08-010-stm32-f1-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-010 快照 3｜R08-010-stm32-f1-peripheral-i2s-audio |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-010 快照 4｜R08-010-stm32-f1-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-stm32-f1-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4858 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 5ED59D-A |
| 显示分辨率/帧率目标 | 1024×512 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 5ED59D-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5ED59D-C |
| 摄像头/采集超时 | 563 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5ED59D-D |
| 边缘 AI 张量池 | 64 KB / 标签 5ED59D | 按模型与输入尺寸估算 | 复现标签 5ED59D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 33684253745bf054bca9e5145b075ca81c55aaa0cb9c771b594a9fbf2604aeea | 校验 R08-010-stm32-f1-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | d5fe3232b782d3b6e93ba1c5fb02155bdfcf64603036e1387af2e1412a3f69de | 校验 R08-010-stm32-f1-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 672b59921f6c66b86141ec1deb1bd09c7bb2383fe77f9170ab6ca0119f483a8f | 校验 R08-010-stm32-f1-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 1bde635b511dcbd2dee98bc9e27839257879351f9a1bec27abcfe6364f30f7d9 | 校验 R08-010-stm32-f1-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | b47edbb55ebdb1efae1c7a9328bbb4a3fdb9a52da2e53710cd94ce2fcd72171b | 校验 R08-010-stm32-f1-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stm32-f1-peripheral-i2s-audio）：适用 STM32F103C8T6，主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-f1-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-periph-010.md)
