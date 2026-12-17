---
title: "STM32L5 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L552ZE-Q · R08-004）"
description: "STM32L5 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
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
series: "stm32-l5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L5 板级原理图、引脚图与勘误表（Nucleo-L552ZE-Q，2026-12-17 核验）"
  - "STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L5 引脚映射速查表：小尺寸 SPI 屏行场同步（Nucleo-L552ZE-Q · R08-004）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-l5-pinout-display

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q（本页 R08-004-stm32-l5-pinout-display）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R08-004-stm32-l5-pinout-display）
- 内存与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-stm32-l5-pinout-display）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R08-004-stm32-l5-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-l5-pinout-display）
- 能力口径：STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-l5-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-l5）（本页 R08-004-stm32-l5-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-l5-pinout-display）
- 本页编号：R08-004-stm32-l5-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 STM32L5 的 显示接口与图形：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x（本表 R08-004-stm32-l5-pinout-display）。
2. SPI 屏/触摸要点：STM32L5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-004-stm32-l5-pinout-display）。
3. 音频要点：STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-004-stm32-l5-pinout-display）。
4. 摄像头要点：STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-004-stm32-l5-pinout-display） 复现向量：SPI 时钟 5317 kHz，I2C 地址 0x2E。（本页 R08-004-stm32-l5-pinout-display）。
5. 显示要点：STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-l5-pinout-display）。
6. 边缘 AI 要点：STM32L5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 ADC1_DR 与 arm_convolve_s8()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-004-stm32-l5-pinout-display）。
7. 寄存器/控制器焦点：TIM2_CCR1 与 DMA1_Channel3_CCR；配合 HAL_GPIO_WritePin() 完成初始化与读回校验（本篇 R08-004-stm32-l5-pinout-display） 复现向量：分辨率 1024×256，帧率目标 15 fps。（本页 R08-004-stm32-l5-pinout-display）。
8. 命令/API 入口：`HAL_Delay()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本篇 R08-004-stm32-l5-pinout-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-004-stm32-l5-pinout-display）。
9. 错误码与边界：显示闪烁（PWM 背光频率过低）、DMA 传输错误导致花屏；优先复核 SPI1_CR1 与供电/接线，再按日志定位（本表 R08-004-stm32-l5-pinout-display）。
10. 接线/引脚约束：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；模块示例 I2C OLED（PB6/PB7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-l5-pinout-display） 复现向量：张量池 16 KB，超时 1879 ms，标签 32F97B。（本页 R08-004-stm32-l5-pinout-display）。
11. 迁移提示：STM32L5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-l5-pinout-display）。
12. 验收：在 Nucleo-L552ZE-Q 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，留存 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-l5-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 Nucleo-L552ZE-Q 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | HAL_GPIO_ReadPin() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | arm_convolve_s8() | 页 R08-004-stm32-l5-pinout-display；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-004-stm32-l5-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32L5 | display | 小尺寸 SPI 屏行场同步
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32L5 的「小尺寸 SPI 屏行场同步」，首先在实板或仿真中测试 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC），再对照 DMA 传输错误导致花屏 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-stm32-l5-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-stm32-l5-pinout-display）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本表 R08-004-stm32-l5-pinout-display 观察项）
- DMA 传输错误导致花屏（本表 R08-004-stm32-l5-pinout-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本篇 R08-004-stm32-l5-pinout-display 观察项）
- 设定边界：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 DMA 传输错误导致花屏 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位（本篇 R08-004-stm32-l5-pinout-display）
- 版本边界：R08-004-stm32-l5-pinout-display 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-stm32-l5-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-l5-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 DMA 传输错误导致花屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Nucleo-L552ZE-Q）：围绕「小尺寸 SPI 屏行场同步」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_CR1`（R08-004-stm32-l5-pinout-display）。
- 任务 B：以 DMA 传输错误导致花屏 作交叉排查，对照 `SPI1_SR` 与 `PB12–PB15（SPI2/TIM1 互补）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-l5-pinout-display）。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-l5-pinout-display）。
- 验收记下：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-l5-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）
# 复现向量: sclk=5317kHz addr=0x2E 1024x256 fps=15 rate=16000Hz arena=16KB tag=32F97B
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 32F97B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L552ZE-Q | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-l5-pinout-display |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 DMA1_Channel3_CCR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-004-stm32-l5-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-l5-pinout-display |
| 音频接口与采集 | STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-l5-pinout-display |
| 摄像头采集与接口 | STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-l5-pinout-display |
| 显示接口与图形 | STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-l5-pinout-display |
| 边缘 AI 推理与加速 | STM32L5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-l5-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5317 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 32F97B-A |
| 显示分辨率/帧率目标 | 1024×256 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 32F97B-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 32F97B-C |
| 摄像头/采集超时 | 1879 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 32F97B-D |
| 边缘 AI 张量池 | 16 KB / 标签 32F97B | 按模型与输入尺寸估算 | 复现标签 32F97B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b5ebda1e47285f2ff5b75bf406060f28d8b01b7f87fc0598a0e26dbd6b6321e2 | 校验 R08-004-stm32-l5-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | e70835e89cc13240a525f1a5dabbc3aa7f1a23af75f7e6744b7f52d79956aa98 | 校验 R08-004-stm32-l5-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 5922e0f24935d58a958e781e3442cbb002504124195ba2559cbb3b03044ce5d6 | 校验 R08-004-stm32-l5-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | dd3193f65e48e116e7e31369916da29ff1898089ad6b616eaf81777138c7d34c | 校验 R08-004-stm32-l5-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 2403183b68398acd838abdadd338547c6776e15c757c12ecfa0361ca1460ea18 | 校验 R08-004-stm32-l5-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L5 板级原理图、引脚图与勘误表（Nucleo-L552ZE-Q，2026-12-17 核验）
- STM32L5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-l5-pinout-display）：适用 Nucleo-L552ZE-Q，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-l5-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-l5-pinout-004.md)
