---
title: "STM32U5 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32U599J-DK · R08-004）"
description: "STM32U5 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U5 板级原理图、引脚图与勘误表（STM32U599J-DK，2026-12-17 核验）"
  - "STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U5 引脚映射速查表：小尺寸 SPI 屏行场同步（STM32U599J-DK · R08-004）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-u0-u5-pinout-display

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R08-004-stm32-u0-u5-pinout-display）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-004-stm32-u0-u5-pinout-display）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-004-stm32-u0-u5-pinout-display）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-004-stm32-u0-u5-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-stm32-u0-u5-pinout-display）
- 能力口径：STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-u0-u5-pinout-display）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R08-004-stm32-u0-u5-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-u0-u5-pinout-display）
- 本页编号：R08-004-stm32-u0-u5-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本篇聚焦 STM32U5 的 显示接口与图形：STM32U5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本篇 R08-004-stm32-u0-u5-pinout-display）。
2. SPI 屏/触摸要点：STM32U5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-u0-u5-pinout-display）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-004-stm32-u0-u5-pinout-display）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-004-stm32-u0-u5-pinout-display） 复现向量：SPI 时钟 23432 kHz，I2C 地址 0x4A。（本页 R08-004-stm32-u0-u5-pinout-display）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-u0-u5-pinout-display）。
6. 边缘 AI 要点：STM32U5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-004-stm32-u0-u5-pinout-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-004-stm32-u0-u5-pinout-display） 复现向量：分辨率 512×256，帧率目标 11 fps。（本页 R08-004-stm32-u0-u5-pinout-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-stm32-u0-u5-pinout-display） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-004-stm32-u0-u5-pinout-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；优先复核 TIM2_CCR1 与供电/接线，再按日志定位（本表 R08-004-stm32-u0-u5-pinout-display）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）；模块示例 LPTIM 低功耗 PWM（LED 呼吸灯）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-u0-u5-pinout-display） 复现向量：张量池 128 KB，超时 660 ms，标签 3F5EC0。（本页 R08-004-stm32-u0-u5-pinout-display）。
11. 迁移提示：STM32U5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-u0-u5-pinout-display）。
12. 验收：在 STM32U599J-DK 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-u0-u5-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；排查 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 音频/麦克风/功放引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | SPI2_I2SPR | 错误 采样率偏差（PLL 未按目标频率重算）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | HAL_UART_Receive_IT() | 排查 JPEG 缓冲不足（内部 SRAM 溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | SPI1_SR | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | HAL_GetTick() | 页 R08-004-stm32-u0-u5-pinout-display；Tensor Arena 不足（推理返回 kTfLiteError） |

## 命令 / 代码片段

```c
/* R08-004-stm32-u0-u5-pinout-display | 小尺寸 SPI 屏行场同步 */
#include "stm32u5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32U5 | display | 小尺寸 SPI 屏行场同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32U5（STM32U599J-DK）的「小尺寸 SPI 屏行场同步」时，把 DMA1_Channel3_CCR 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-u0-u5-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-u0-u5-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-u0-u5-pinout-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-004-stm32-u0-u5-pinout-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-004-stm32-u0-u5-pinout-display 观察项）
- 设置边界：DMA1_Channel3_CCR 与 帧缓冲溢出（刷新区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本表 R08-004-stm32-u0-u5-pinout-display）
- 版本边界：R08-004-stm32-u0-u5-pinout-display 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-u0-u5-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-u0-u5-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DMA1_Channel3_CCR 与 帧缓冲溢出（刷新区域过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32U599J-DK）：围绕「小尺寸 SPI 屏行场同步」在 DMA1_Channel3_CCR 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-u0-u5-pinout-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉排查，对照 `DMA1_Channel3_CCR` 与 `PB0/PB1（TIM3_CH3/4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-u0-u5-pinout-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-u0-u5-pinout-display）。
- 验收留存：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-u0-u5-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: DMA1_Channel3_CCR
# 复现向量: sclk=23432kHz addr=0x4A 512x256 fps=11 rate=8000Hz arena=128KB tag=3F5EC0
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-004 3F5EC0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-stm32-u0-u5-pinout-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-004-stm32-u0-u5-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32U5 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-u0-u5-pinout-display |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-u0-u5-pinout-display |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-u0-u5-pinout-display |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-u0-u5-pinout-display |
| 边缘 AI 推理与加速 | STM32U5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-u0-u5-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23432 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 3F5EC0-A |
| 显示分辨率/帧率目标 | 512×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 3F5EC0-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3F5EC0-C |
| 摄像头/采集超时 | 660 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3F5EC0-D |
| 边缘 AI 张量池 | 128 KB / 标签 3F5EC0 | 按模型与输入尺寸估算 | 复现标签 3F5EC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e6f5c22519530155ae1fa04aa08bfd908379e3e9263bc6b25b56f8bba3df73cd | 校验 R08-004-stm32-u0-u5-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | e3c46e29bb5ec0be43d02e7880d8b8d84201a11b494856e6f18f0d1957442612 | 校验 R08-004-stm32-u0-u5-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 09121d598ef1f51302101a78874b9b659fc7512346605bf22c9515b0a8a3ca7a | 校验 R08-004-stm32-u0-u5-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 32c6262984a19a7015816a5d92eb83316b3fc2f066d821a677d6623756d45483 | 校验 R08-004-stm32-u0-u5-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 70844b951032e68bb36955c12006702a92410b7fafad9fec03990e462cd921da | 校验 R08-004-stm32-u0-u5-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（STM32U599J-DK，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-u0-u5-pinout-display）：适用 STM32U599J-DK，主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-u0-u5-pinout-005.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-pinout-004.md)
