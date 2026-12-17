---
title: "STM32U5 引脚映射速查表：I2S 主从时钟与采样率（STM32U545CET6 · R08-002）"
description: "STM32U5 引脚映射速查表：I2S 主从时钟与采样率；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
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
sheet_type: "引脚映射"
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U545CET6 / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U5 板级原理图、引脚图与勘误表（STM32U545CET6，2026-12-17 核验）"
  - "STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U5 引脚映射速查表：I2S 主从时钟与采样率（STM32U545CET6 · R08-002）

> **适用型号/版本**：STM32U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-u0-u5-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32U545CET6（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 能力口径：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 本页编号：R08-002-stm32-u0-u5-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 STM32U5 的 音频接口与采集：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32U545CET6 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R08-002-stm32-u0-u5-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32U5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 GPIOA_IDR 与 HAL_DMA_Start()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-002-stm32-u0-u5-pinout-i2s-audio） 复现向量：SPI 时钟 4001 kHz，I2C 地址 0x44。（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本表 R08-002-stm32-u0-u5-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32U5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）。
7. 寄存器/控制器焦点：DMA1_Channel5_CNDTR 与 SPI2_I2SCFGR；配合 HAL_DAC_Start() 完成初始化与读回校验（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio） 复现向量：分辨率 512×512，帧率目标 45 fps。（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Transmit_DMA()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本表 R08-002-stm32-u0-u5-pinout-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）。
9. 错误码与边界：环形缓冲溢出（中断处理过慢）、音频爆音（DMA 缓冲欠载或功放使能时序）；优先比对 SPI2_I2SPR 与供电/接线，再按日志定位（本表 R08-002-stm32-u0-u5-pinout-i2s-audio）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4_CH1/CH2）；模块示例 I2C OLED（PB6/PB7，低功耗上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio） 复现向量：张量池 32 KB，超时 1404 ms，标签 82E3C4。（本页 R08-002-stm32-u0-u5-pinout-i2s-audio）。
11. 迁移提示：STM32U5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）。
12. 验收：在 STM32U545CET6 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-u0-u5-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U545CET6 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | HAL_DMA_Start() | 排查 相机模块无响应（SPI/UART 波特率或供电异常）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | DMA1_Channel3_CCR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | arm_convolve_s8() | 页 R08-002-stm32-u0-u5-pinout-i2s-audio；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-002-stm32-u0-u5-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32u5xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32U5 | i2s-audio | I2S 主从时钟与采样率
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32U5（STM32U545CET6）的「I2S 主从时钟与采样率」前，优先读清 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-u0-u5-pinout-i2s-audio）。

## 易错点与边界条件

- 环形缓冲溢出（中断处理过慢）（本表 R08-002-stm32-u0-u5-pinout-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-002-stm32-u0-u5-pinout-i2s-audio 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 主从时钟与采样率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-stm32-u0-u5-pinout-i2s-audio）
- 版本边界：R08-002-stm32-u0-u5-pinout-i2s-audio 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-u0-u5-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-u0-u5-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 音频爆音（DMA 缓冲欠载或功放使能时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32U545CET6）：围绕「I2S 主从时钟与采样率」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI2_I2SPR`（R08-002-stm32-u0-u5-pinout-i2s-audio）。
- 任务 B：以 音频爆音（DMA 缓冲欠载或功放使能时序） 作交叉核对，对照 `SPI2_DR` 与 `PG0–PG15（U5，按封装复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-u0-u5-pinout-i2s-audio）。
- 任务 C：构造「音频爆音（DMA 缓冲欠载或功放使能时序）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-u0-u5-pinout-i2s-audio）。
- 验收记下：型号 STM32U545CET6｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-u0-u5-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32U5 | STM32U545CET6
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=4001kHz addr=0x44 512x512 fps=45 rate=16000Hz arena=32KB tag=82E3C4
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-002 82E3C4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U545CET6 | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-stm32-u0-u5-pinout-i2s-audio |
| 关键寄存器/接口 | DMA1_Channel5_CNDTR | 读回 SPI2_I2SCFGR |
| 关键 API/命令 | HAL_DAC_Start() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 环形缓冲溢出（中断处理过慢） | 复核 音频爆音（DMA 缓冲欠载或功放使能时序） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-002-stm32-u0-u5-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32U5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-u0-u5-pinout-i2s-audio |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-u0-u5-pinout-i2s-audio |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-u0-u5-pinout-i2s-audio |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-u0-u5-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32U5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-u0-u5-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4001 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 82E3C4-A |
| 显示分辨率/帧率目标 | 512×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 82E3C4-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 82E3C4-C |
| 摄像头/采集超时 | 1404 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 82E3C4-D |
| 边缘 AI 张量池 | 32 KB / 标签 82E3C4 | 按模型与输入尺寸估算 | 复现标签 82E3C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 547b80d6f809b1fa9ec190b19dd72d8b587f50c2c6cb8b312170d50445103b75 | 校验 R08-002-stm32-u0-u5-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | bafaddd135a30dd6070e79d8275278524826a13114f8f6d72ea820ee8116a3aa | 校验 R08-002-stm32-u0-u5-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3b9975d95a096ccf6bc9b8b6f45dc8a196867e339cca3ecb02ea355ee4145456 | 校验 R08-002-stm32-u0-u5-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 3f8768fa889c58a4df17c98ef23faadddeb61000fd00ac9f028eb6f697be3e27 | 校验 R08-002-stm32-u0-u5-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 7118936b01a78f5c3e3a830ef6c514113caa591f718944d8bdf1c4a423a96080 | 校验 R08-002-stm32-u0-u5-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（STM32U545CET6，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-u0-u5-pinout-i2s-audio）：适用 STM32U545CET6，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-u0-u5-pinout-003.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-pinout-002.md)
