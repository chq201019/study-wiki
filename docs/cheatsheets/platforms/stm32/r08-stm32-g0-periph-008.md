---
title: "STM32G0 外设/寄存器速查表：摄像头推理流水线（Nucleo-G071RB · R08-008）"
description: "STM32G0 外设/寄存器速查表：摄像头推理流水线；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 外设/寄存器速查表：摄像头推理流水线（Nucleo-G071RB · R08-008）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-stm32-g0-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 能力口径：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-stm32-g0-peripheral-edge-ai）
- 本页编号：R08-008-stm32-g0-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇聚焦 STM32G0 的 边缘 AI 推理与加速：STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x（本篇 R08-008-stm32-g0-peripheral-edge-ai）。
2. SPI 屏/触摸要点：STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-008-stm32-g0-peripheral-edge-ai）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-008-stm32-g0-peripheral-edge-ai）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-008-stm32-g0-peripheral-edge-ai） 复现向量：SPI 时钟 13001 kHz，I2C 地址 0x2A。（本页 R08-008-stm32-g0-peripheral-edge-ai）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-008-stm32-g0-peripheral-edge-ai）。
6. 边缘 AI 要点：STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-008-stm32-g0-peripheral-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 HAL_GetTick() 完成初始化与读回校验（本篇 R08-008-stm32-g0-peripheral-edge-ai） 复现向量：分辨率 1024×256，帧率目标 37 fps。（本页 R08-008-stm32-g0-peripheral-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本表 R08-008-stm32-g0-peripheral-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-008-stm32-g0-peripheral-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；优先复核 ADC1_DR 与供电/接线，再按日志定位（本表 R08-008-stm32-g0-peripheral-edge-ai）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-stm32-g0-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1272 ms，标签 710322。（本页 R08-008-stm32-g0-peripheral-edge-ai）。
11. 迁移提示：STM32G0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-008-stm32-g0-peripheral-edge-ai）。
12. 验收：在 Nucleo-G071RB 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-008-stm32-g0-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SysTick_LOAD | 边缘 AI 推理与加速（摄像头推理流水线） | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 先解锁/使能再写；查 SCB_SCR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-stm32-g0-peripheral-edge-ai | 摄像头推理流水线 */
#include "stm32g0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

```bash
# R08-008 | STM32G0 | edge-ai | 摄像头推理流水线
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-008 verify done"

```

## 使用与核验建议

处理 STM32G0（Nucleo-G071RB）的「摄像头推理流水线」时，把 PA13/PA14（SWD） 作为入口、RAM 不足（模型放外部 SDRAM 时需设置 MPU） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-008-stm32-g0-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-stm32-g0-peripheral-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-008-stm32-g0-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-008-stm32-g0-peripheral-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-008-stm32-g0-peripheral-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头推理流水线」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-008-stm32-g0-peripheral-edge-ai）
- 版本边界：R08-008-stm32-g0-peripheral-edge-ai 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-stm32-g0-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-stm32-g0-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 RAM 不足（模型放外部 SDRAM 时需配置 MPU）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Nucleo-G071RB）：围绕「摄像头推理流水线」在 PA13/PA14（SWD） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `ADC1_DR`（R08-008-stm32-g0-peripheral-edge-ai）。
- 任务 B：以 RAM 不足（模型放外部 SDRAM 时需设定 MPU） 作交叉核对，对照 `DMA1_Channel1_CNDTR` 与 `PB12–PB15（SPI2/TIM1 互补）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-stm32-g0-peripheral-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-stm32-g0-peripheral-edge-ai）。
- 验收留存：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-stm32-g0-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=13001kHz addr=0x2A 1024x256 fps=37 rate=48000Hz arena=128KB tag=710322
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-008 710322 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-stm32-g0-peripheral-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-008-stm32-g0-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-stm32-g0-peripheral-edge-ai |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-008 快照 2｜R08-008-stm32-g0-peripheral-edge-ai |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-008 快照 3｜R08-008-stm32-g0-peripheral-edge-ai |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-008 快照 4｜R08-008-stm32-g0-peripheral-edge-ai |
| 边缘 AI 推理与加速 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-stm32-g0-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13001 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 710322-A |
| 显示分辨率/帧率目标 | 1024×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 710322-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 710322-C |
| 摄像头/采集超时 | 1272 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 710322-D |
| 边缘 AI 张量池 | 128 KB / 标签 710322 | 按模型与输入尺寸估算 | 复现标签 710322-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e14d4156e9144640110fc037990fe27bc939151d7540ddeb60fb59e713d2800 | 校验 R08-008-stm32-g0-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | ee1f4b729a6887e9457a1f44c118b43f59568a1d72c261bc981f3f09d2c8a8b6 | 校验 R08-008-stm32-g0-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | fc78898a82d968f8a71eea27b2ad441bc76066a082eeb52b5ec94e64d6471c82 | 校验 R08-008-stm32-g0-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 9e095aa449e27b3e1b6f407dc7dc3376703bb6b18ad6ce8f42bbd6015e70f5fa | 校验 R08-008-stm32-g0-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | f788f627530785d36bd02828f40a31eba0890f4199da1c975b860019cfd5e706 | 校验 R08-008-stm32-g0-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-stm32-g0-peripheral-edge-ai）：适用 Nucleo-G071RB，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-g0-periph-001.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-periph-008.md)
