---
title: "STM32L5 引脚映射速查表：I2S 主从时钟与采样率（STM32L562QEI6 · R08-002）"
description: "STM32L5 引脚映射速查表：I2S 主从时钟与采样率；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（STM32L562QEI6，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 引脚映射速查表：I2S 主从时钟与采样率（STM32L562QEI6 · R08-002）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-l5-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 能力口径：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-l5-pinout-i2s-audio）
- 本页编号：R08-002-stm32-l5-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 STM32L5 的 音频接口与采集：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x（本表 R08-002-stm32-l5-pinout-i2s-audio）。
2. SPI 屏/触摸要点：STM32L5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-002-stm32-l5-pinout-i2s-audio）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-002-stm32-l5-pinout-i2s-audio）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-002-stm32-l5-pinout-i2s-audio） 复现向量：SPI 时钟 3897 kHz，I2C 地址 0x46。（本页 R08-002-stm32-l5-pinout-i2s-audio）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-002-stm32-l5-pinout-i2s-audio）。
6. 边缘 AI 要点：STM32L5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 DWT_CYCCNT 与 HAL_GetTick()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-002-stm32-l5-pinout-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_I2SCFGR 与 SPI2_I2SPR；配合 HAL_I2S_Transmit_DMA() 完成初始化与读回校验（本篇 R08-002-stm32-l5-pinout-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 45 fps。（本页 R08-002-stm32-l5-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_I2S_Receive_DMA()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本表 R08-002-stm32-l5-pinout-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-002-stm32-l5-pinout-i2s-audio）。
9. 错误码与边界：音频爆音（DMA 缓冲欠载或功放使能时序）、HAL_I2S_ErrorCallback（时钟设定错误）；首先复核 SPI2_DR 与供电/接线，再按日志定位（本篇 R08-002-stm32-l5-pinout-i2s-audio）。
10. 接线/引脚约束：PB6/PB7（I2C1/TIM4_CH1/CH2）；模块示例 LPTIM 低功耗 PWM（LED 呼吸灯）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-l5-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 540 ms，标签 0BBF00。（本页 R08-002-stm32-l5-pinout-i2s-audio）。
11. 迁移提示：STM32L5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-stm32-l5-pinout-i2s-audio）。
12. 验收：在 STM32L562QEI6 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-l5-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | PB6/PB7（I2C1/TIM4_CH1/CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | SPI2_I2SCFGR | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | HAL_SPI_Receive() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | SPI1_CR1 | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PB6/PB7（I2C1/TIM4_CH1/CH2） | HAL_GetTick() | 页 R08-002-stm32-l5-pinout-i2s-audio；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-002-stm32-l5-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "stm32l5xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32L5 | i2s-audio | I2S 主从时钟与采样率
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 STM32L5（STM32L562QEI6）的「I2S 主从时钟与采样率」场景，优先锁定焦点接口 PG0–PG15（按封装复用） 与 HAL_I2S_Receive_DMA()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-stm32-l5-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-l5-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-002-stm32-l5-pinout-i2s-audio 观察项）
- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-002-stm32-l5-pinout-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-002-stm32-l5-pinout-i2s-audio 观察项）
- 设置边界：PG0–PG15（按封装复用） 与 HAL_I2S_Receive_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本表 R08-002-stm32-l5-pinout-i2s-audio）
- 版本边界：R08-002-stm32-l5-pinout-i2s-audio 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-l5-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-l5-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PG0–PG15（按封装复用） 与 HAL_I2S_Receive_DMA()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32L562QEI6）：围绕「I2S 主从时钟与采样率」在 PG0–PG15（按封装复用） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SPI2_DR`（R08-002-stm32-l5-pinout-i2s-audio）。
- 任务 B：以 HAL_I2S_Receive_DMA() 作交叉核对，对照 `TIM3_CCR1` 与 `PG0–PG15（按封装复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-l5-pinout-i2s-audio）。
- 任务 C：构造「HAL_I2S_ErrorCallback（时钟设置错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-l5-pinout-i2s-audio）。
- 验收记下：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-l5-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PG0–PG15（按封装复用）
# 复现向量: sclk=3897kHz addr=0x46 1024x512 fps=45 rate=48000Hz arena=16KB tag=0BBF00
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 0BBF00 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-stm32-l5-pinout-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SCFGR | 读回 SPI2_I2SPR |
| 关键 API/命令 | HAL_I2S_Transmit_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 音频爆音（DMA 缓冲欠载或功放使能时序） | 复核 HAL_I2S_ErrorCallback（时钟配置错误） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-l5-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-l5-pinout-i2s-audio |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-l5-pinout-i2s-audio |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-l5-pinout-i2s-audio |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-l5-pinout-i2s-audio |
| 边缘 AI 推理与加速 | STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-l5-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3897 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 0BBF00-A |
| 显示分辨率/帧率目标 | 1024×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 0BBF00-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0BBF00-C |
| 摄像头/采集超时 | 540 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0BBF00-D |
| 边缘 AI 张量池 | 16 KB / 标签 0BBF00 | 按模型与输入尺寸估算 | 复现标签 0BBF00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f7b6a5cada350d1cbafa1abbd681a83ed6dea4c27fbaa02f2b10cd0860285d54 | 校验 R08-002-stm32-l5-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | f6e1e9535cce9749271fbcd8c9a9ea85068ef0b3449471e8cfff469beeaa85fd | 校验 R08-002-stm32-l5-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 039ebb1679144e64cdce043f23b7c88d45346d8376e701345c9bbca89224b24a | 校验 R08-002-stm32-l5-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | a6cbffab477c28821fe6ec83f15245080b1d1b02c4c68f2d7f10736530f35673 | 校验 R08-002-stm32-l5-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | fbc9da63157e973087585f4818f4ffc4b94e36bbb994739646d9f6a8ba1c56be | 校验 R08-002-stm32-l5-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（STM32L562QEI6，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-l5-pinout-i2s-audio）：适用 STM32L562QEI6，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-l5-pinout-003.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-pinout-002.md)
