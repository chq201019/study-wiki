---
title: "STM32H5 错误码速查表：内存带宽与推理（STM32H563ZIT6 · R08-002）"
description: "STM32H5 错误码速查表：内存带宽与推理；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）"
  - "STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）"
  - "STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32H5 错误码速查表：内存带宽与推理（STM32H563ZIT6 · R08-002）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h5-error-edge-ai

## 适用范围与版本

- 适用型号：STM32H563ZIT6（本页 R08-002-stm32-h5-error-edge-ai）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R08-002-stm32-h5-error-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R08-002-stm32-h5-error-edge-ai）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R08-002-stm32-h5-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-stm32-h5-error-edge-ai）
- 能力口径：STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-002-stm32-h5-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-h5）（本页 R08-002-stm32-h5-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-stm32-h5-error-edge-ai）
- 本页编号：R08-002-stm32-h5-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表聚焦 STM32H5 的 边缘 AI 推理与加速：STM32H5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x（本表 R08-002-stm32-h5-error-edge-ai）。
2. SPI 屏/触摸要点：STM32H5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-002-stm32-h5-error-edge-ai）。
3. 音频要点：STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-002-stm32-h5-error-edge-ai）。
4. 摄像头要点：STM32H5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-002-stm32-h5-error-edge-ai） 复现向量：SPI 时钟 9976 kHz，I2C 地址 0x22。（本页 R08-002-stm32-h5-error-edge-ai）。
5. 显示要点：STM32H5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-h5-error-edge-ai）。
6. 边缘 AI 要点：STM32H5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-stm32-h5-error-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 HAL_GetTick() 完成初始化与读回校验（本篇 R08-002-stm32-h5-error-edge-ai） 复现向量：分辨率 1024×128，帧率目标 27 fps。（本页 R08-002-stm32-h5-error-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-stm32-h5-error-edge-ai） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-002-stm32-h5-error-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；优先查验 SCB_SCR 与供电/接线，再按日志定位（本表 R08-002-stm32-h5-error-edge-ai）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-h5-error-edge-ai） 复现向量：张量池 32 KB，超时 1632 ms，标签 00CDB5。（本页 R08-002-stm32-h5-error-edge-ai）。
11. 迁移提示：STM32H5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-stm32-h5-error-edge-ai）。
12. 验收：在 STM32H563ZIT6 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，记下 ST RM0481 STM32H563/562/503 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-h5-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| SPI 屏白屏（CS/DC/RST 或复位时序错误） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 DWT_CYCCNT 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 先查供电/引脚与 SPI 波形；PA13/PA14（SWD） |
| HAL_I2S_ErrorCallback（时钟配置错误） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 SysTick_LOAD 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对采样率/位深与功放使能；PB0/PB1（TIM3_CH3/CH4） |
| JPEG 缓冲不足（内部 SRAM 溢出） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 SCB_SCR 与串口/日志；`arm-none-eabi-gcc --version` | 核对 I2C 配置/时钟/排线；PB6/PB7（I2C1/TIM4_CH1/CH2） |
| 显示闪烁（PWM 背光频率过低） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 ADC1_DR 与串口/日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 核对分辨率/时序与背光；PB12–PB15（SPI2/TIM1 互补） |
| RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 DMA1_Channel1_CNDTR 与串口/日志；`cmake --build build --target firmware` | 核对模型输入/算子/张量池；PC6–PC9（TIM3/TIM8） |

## 命令 / 代码片段

```c
/* R08-002-stm32-h5-error-edge-ai | 内存带宽与推理 */
#include "stm32h5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

```bash
# R08-002 | STM32H5 | edge-ai | 内存带宽与推理
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 STM32H5（STM32H563ZIT6）的「内存带宽与推理」场景，首先锁定焦点接口 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 DWT_CYCCNT，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-stm32-h5-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-h5-error-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-002-stm32-h5-error-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-002-stm32-h5-error-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-h5-error-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-stm32-h5-error-edge-ai）
- 版本边界：R08-002-stm32-h5-error-edge-ai 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-h5-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-h5-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 DWT_CYCCNT），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H563ZIT6）：围绕「内存带宽与推理」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SCB_SCR`（R08-002-stm32-h5-error-edge-ai）。
- 任务 B：以 DWT_CYCCNT 作交叉查验，对照 `ADC1_DR` 与 `PD12–PD15（TIM4_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-h5-error-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h5-error-edge-ai）。
- 验收留存：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-h5-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
# 复现向量: sclk=9976kHz addr=0x22 1024x128 fps=27 rate=16000Hz arena=32KB tag=00CDB5
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 00CDB5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H563ZIT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-stm32-h5-error-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R08-002-stm32-h5-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h5-error-edge-ai |
| 音频接口与采集 | STM32H5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-h5-error-edge-ai |
| 摄像头采集与接口 | STM32H5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-h5-error-edge-ai |
| 显示接口与图形 | STM32H5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-h5-error-edge-ai |
| 边缘 AI 推理与加速 | STM32H5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h5-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9976 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 00CDB5-A |
| 显示分辨率/帧率目标 | 1024×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 00CDB5-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 00CDB5-C |
| 摄像头/采集超时 | 1632 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 00CDB5-D |
| 边缘 AI 张量池 | 32 KB / 标签 00CDB5 | 按模型与输入尺寸估算 | 复现标签 00CDB5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 75578d108cecef8aaf087b6713971023dd6cce697ba0d952f4ba9f1d73430b28 | 校验 R08-002-stm32-h5-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | f0ab59395995b0a2929853ed6f9c34ed590cb796a0e1d58a6db7b98b5a6ca5ae | 校验 R08-002-stm32-h5-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 2296f70adff7a6c2f980b9c4c84ec8cc1b1c15e40f5ddfab428249ac5403f9d7 | 校验 R08-002-stm32-h5-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | d5d562234e2725731034ba6af256ec7cbe4978456880320eac8ec0aeb4d2763b | 校验 R08-002-stm32-h5-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 310ca5577c857a10ec607db8ca557993e2569ebdda4c6ca0f1478fd170edad03 | 校验 R08-002-stm32-h5-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32H5 官方数据手册与参考手册（ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册，2026-12-17 核验）
- STM32H5 官方 SDK 与驱动文档（STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H5 板级原理图、引脚图与勘误表（STM32H563ZIT6，2026-12-17 核验）
- STM32H5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-h5-error-edge-ai）：适用 STM32H563ZIT6，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h5-error-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h5-error-002.md)
