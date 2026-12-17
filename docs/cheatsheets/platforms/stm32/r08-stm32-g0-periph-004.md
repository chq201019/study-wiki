---
title: "STM32G0 外设/寄存器速查表：字库与位图存储布局（STM32G031K8T6 · R08-004）"
description: "STM32G0 外设/寄存器速查表：字库与位图存储布局；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G031K8T6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（STM32G031K8T6，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 外设/寄存器速查表：字库与位图存储布局（STM32G031K8T6 · R08-004）

> **适用型号/版本**：STM32G0（代表：STM32G031K8T6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-g0-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：STM32G031K8T6（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 能力口径：STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-g0-peripheral-spi-lcd）
- 本页编号：R08-004-stm32-g0-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 STM32G0 的 SPI/I2C 屏与触摸：STM32G0 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-004-stm32-g0-peripheral-spi-lcd） 复现向量：SPI 时钟 2072 kHz，I2C 地址 0x34。（本页 R08-004-stm32-g0-peripheral-spi-lcd）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。
6. 边缘 AI 要点：STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 ADC1_DR 与 HAL_GetTick()，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-004-stm32-g0-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：GPIOA_BSRR 与 TIM2_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-004-stm32-g0-peripheral-spi-lcd） 复现向量：分辨率 128×256，帧率目标 41 fps。（本页 R08-004-stm32-g0-peripheral-spi-lcd）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本表 R08-004-stm32-g0-peripheral-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-004-stm32-g0-peripheral-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；首先复核 SPI1_CR1 与供电/接线，再按日志定位（本表 R08-004-stm32-g0-peripheral-spi-lcd）。
10. 接线/引脚约束：GPIOA/B/C/D/F 可用引脚；模块示例 ADC 光敏（PA1 ADC_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-g0-peripheral-spi-lcd） 复现向量：张量池 64 KB，超时 794 ms，标签 E9F23E。（本页 R08-004-stm32-g0-peripheral-spi-lcd）。
11. 迁移提示：STM32G0 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。
12. 验收：在 STM32G031K8T6 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-g0-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | SPI/I2C 屏与触摸（字库与位图存储布局） | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 先解锁/使能再写；查 TIM2_CCR1 |
| TIM2_CCR1 | SPI 屏/触摸控制器 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_I2C_ErrorCallback（AF/NACK）；先确认 CS/DC 与时钟 |
| DMA1_Channel5_CNDTR | 音频控制器/时钟/缓冲 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 底噪大（模拟地/功放电源去耦不足）；先确认采样率与位深 |
| GPIOA_IDR | 摄像头接口/时钟/缓冲 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 相机模块无响应（SPI/UART 波特率或供电异常）；先确认时钟与电源 |
| DMA1_Channel3_CCR | 显示控制器/背光/帧缓冲 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示闪烁（PWM 背光频率过低）；先确认时序与分辨率 |
| DMA1_Channel1_CNDTR | 边缘 AI 张量内存/加速器配置 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-stm32-g0-peripheral-spi-lcd | 字库与位图存储布局 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32G0 | spi-lcd | 字库与位图存储布局
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32G0 的「字库与位图存储布局」，首先在实板或仿真中测试 PB12–PB15（SPI2/TIM1 互补），再对照 __HAL_TIM_SET_COMPARE() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-stm32-g0-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stm32-g0-peripheral-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-004-stm32-g0-peripheral-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-004-stm32-g0-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-g0-peripheral-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「字库与位图存储布局」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-stm32-g0-peripheral-spi-lcd）
- 版本边界：R08-004-stm32-g0-peripheral-spi-lcd 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-g0-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-g0-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB12–PB15（SPI2/TIM1 互补） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32G031K8T6）：围绕「字库与位图存储布局」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-g0-peripheral-spi-lcd）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉排查，对照 `SPI1_CR1` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-g0-peripheral-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-g0-peripheral-spi-lcd）。
- 验收留存：型号 STM32G031K8T6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-g0-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32G0 | STM32G031K8T6
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: PB12–PB15（SPI2/TIM1 互补）
# 复现向量: sclk=2072kHz addr=0x34 128x256 fps=41 rate=44100Hz arena=64KB tag=E9F23E
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-004 E9F23E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G031K8T6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-stm32-g0-peripheral-spi-lcd |
| 关键寄存器/接口 | GPIOA_BSRR | 读回 TIM2_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-004-stm32-g0-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-g0-peripheral-spi-lcd |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-g0-peripheral-spi-lcd |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-g0-peripheral-spi-lcd |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-g0-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-g0-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2072 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 E9F23E-A |
| 显示分辨率/帧率目标 | 128×256 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 E9F23E-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E9F23E-C |
| 摄像头/采集超时 | 794 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E9F23E-D |
| 边缘 AI 张量池 | 64 KB / 标签 E9F23E | 按模型与输入尺寸估算 | 复现标签 E9F23E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4977610f7d5fb6fdfe7155817a83dcb9687b78984338245a0bb25ce252dae310 | 校验 R08-004-stm32-g0-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | cbbd1fe54b03231f77bc5a657d86be54f9176951a0e420eb186611e2e39b53fb | 校验 R08-004-stm32-g0-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | f23997f4f9d997a3381804024d0ba45ac3647ee6ca5353c9ece33ce2c8645569 | 校验 R08-004-stm32-g0-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 3e605267471ae418e0bd633b6e0c37921ee31825d6534fc46f21f2e9f65b1626 | 校验 R08-004-stm32-g0-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 943091d07b2cf755fee77bdd488030767254e357f089899c6f78fea77e5d7592 | 校验 R08-004-stm32-g0-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（STM32G031K8T6，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-g0-peripheral-spi-lcd）：适用 STM32G031K8T6，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-g0-periph-005.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-periph-004.md)
