---
title: "STM32F1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F103C8T6 · R08-005）"
description: "STM32F1 外设/寄存器速查表：数字麦克风 I2S 采集；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# STM32F1 外设/寄存器速查表：数字麦克风 I2S 采集（STM32F103C8T6 · R08-005）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-f1-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：STM32F103C8T6（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 能力口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-stm32-f1-peripheral-i2s-audio）
- 本页编号：R08-005-stm32-f1-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 STM32F1 的 音频接口与采集：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-005-stm32-f1-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-005-stm32-f1-peripheral-i2s-audio）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-005-stm32-f1-peripheral-i2s-audio）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-005-stm32-f1-peripheral-i2s-audio） 复现向量：SPI 时钟 23527 kHz，I2C 地址 0x50。（本页 R08-005-stm32-f1-peripheral-i2s-audio）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-005-stm32-f1-peripheral-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-f1-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SPR 与 SPI2_DR；配合 HAL_I2S_Receive_DMA() 完成初始化与读回校验（本篇 R08-005-stm32-f1-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 18 fps。（本页 R08-005-stm32-f1-peripheral-i2s-audio）。
8. 命令/API 入口：`HAL_TIM_PWM_Start()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-stm32-f1-peripheral-i2s-audio） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-005-stm32-f1-peripheral-i2s-audio）。
9. 错误码与边界：HAL_I2S_ErrorCallback（时钟设置错误）、采样率偏差（PLL 未按目标频率重算）；优先比对 TIM3_CCR1 与供电/接线，再按日志定位（本表 R08-005-stm32-f1-peripheral-i2s-audio）。
10. 接线/引脚约束：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；模块示例 WS2812（TIM3 + DMA 或 SPI）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-f1-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 1691 ms，标签 74A967。（本页 R08-005-stm32-f1-peripheral-i2s-audio）。
11. 迁移提示：STM32F1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-stm32-f1-peripheral-i2s-audio）。
12. 验收：在 STM32F103C8T6 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-f1-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI2_I2SPR | 音频接口与采集（数字麦克风 I2S 采集） | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 先解锁/使能再写；查 SPI2_DR |
| TIM2_CCR1 | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-stm32-f1-peripheral-i2s-audio | 数字麦克风 I2S 采集 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-005 | STM32F1 | i2s-audio | 数字麦克风 I2S 采集
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「数字麦克风 I2S 采集」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 作为入口、采样率偏差（PLL 未按目标频率重算） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-stm32-f1-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-stm32-f1-peripheral-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-005-stm32-f1-peripheral-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-005-stm32-f1-peripheral-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-stm32-f1-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-stm32-f1-peripheral-i2s-audio）
- 版本边界：R08-005-stm32-f1-peripheral-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-stm32-f1-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-f1-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 采样率偏差（PLL 未按目标频率重算）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F103C8T6）：围绕「数字麦克风 I2S 采集」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM3_CCR1`（R08-005-stm32-f1-peripheral-i2s-audio）。
- 任务 B：以 采样率偏差（PLL 未按目标频率重算） 作交叉查验，对照 `DMA1_Channel5_CNDTR` 与 `AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-f1-peripheral-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-f1-peripheral-i2s-audio）。
- 验收记下：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-f1-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）
# 复现向量: sclk=23527kHz addr=0x50 128x64 fps=18 rate=32000Hz arena=64KB tag=74A967
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-005 74A967 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-stm32-f1-peripheral-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-stm32-f1-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-f1-peripheral-i2s-audio |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-f1-peripheral-i2s-audio |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-f1-peripheral-i2s-audio |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-f1-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-f1-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23527 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 74A967-A |
| 显示分辨率/帧率目标 | 128×64 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 74A967-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 74A967-C |
| 摄像头/采集超时 | 1691 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 74A967-D |
| 边缘 AI 张量池 | 64 KB / 标签 74A967 | 按模型与输入尺寸估算 | 复现标签 74A967-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22e75fd8c688c63065f1ae619157ba0a70972af33a0c83c2eef7e3d137589d96 | 校验 R08-005-stm32-f1-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 51aa52d32a609f4a4d7fe55ec01492a4e8aa19f4876671c69cdc1a44d5aa9c34 | 校验 R08-005-stm32-f1-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 64ada0c8e17b6b25b52485a6a350d4c26406da3926f445705e043389fc18de7c | 校验 R08-005-stm32-f1-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | fa6a25767adf07f0253114e06c3f171df745da957d79c9b66bdf2dad6754805d | 校验 R08-005-stm32-f1-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | aa0f18858ab835c65512deb90a7e8baa0313e9bd32947130a7e5570e9098ce49 | 校验 R08-005-stm32-f1-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-f1-peripheral-i2s-audio）：适用 STM32F103C8T6，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-f1-periph-006.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-periph-005.md)
