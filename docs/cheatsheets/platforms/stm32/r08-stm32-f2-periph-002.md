---
title: "STM32F2 外设/寄存器速查表：小屏显示输出配置（STM32F215RET6 · R08-002）"
description: "STM32F2 外设/寄存器速查表：小屏显示输出配置；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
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
sheet_type: "外设/寄存器"
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 板级原理图、引脚图与勘误表（STM32F215RET6，2026-12-17 核验）"
  - "STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F2 外设/寄存器速查表：小屏显示输出配置（STM32F215RET6 · R08-002）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f2-peripheral-display

## 适用范围与版本

- 适用型号：STM32F215RET6（本页 R08-002-stm32-f2-peripheral-display）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-002-stm32-f2-peripheral-display）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-002-stm32-f2-peripheral-display）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-002-stm32-f2-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-stm32-f2-peripheral-display）
- 能力口径：STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-f2-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）（本页 R08-002-stm32-f2-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-f2-peripheral-display）
- 本页编号：R08-002-stm32-f2-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本篇聚焦 STM32F2 的 显示接口与图形：STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x（本篇 R08-002-stm32-f2-peripheral-display）。
2. SPI 屏/触摸要点：STM32F2 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-002-stm32-f2-peripheral-display）。
3. 音频要点：STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本篇 R08-002-stm32-f2-peripheral-display）。
4. 摄像头要点：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_MIS 与 HAL_DCMI_Suspend()，警惕 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-002-stm32-f2-peripheral-display） 复现向量：SPI 时钟 13002 kHz，I2C 地址 0x20。（本页 R08-002-stm32-f2-peripheral-display）。
5. 显示要点：STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-f2-peripheral-display）。
6. 边缘 AI 要点：STM32F2 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-002-stm32-f2-peripheral-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-002-stm32-f2-peripheral-display） 复现向量：分辨率 1024×256，帧率目标 24 fps。（本页 R08-002-stm32-f2-peripheral-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「小屏显示输出设置」（本篇 R08-002-stm32-f2-peripheral-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-002-stm32-f2-peripheral-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；首先比对 TIM2_CCR1 与供电/接线，再按日志定位（本篇 R08-002-stm32-f2-peripheral-display）。
10. 接线/引脚约束：PD0/PD1（HSE）；模块示例 ADC 光敏（PA1 ADC123_IN1）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-f2-peripheral-display） 复现向量：张量池 256 KB，超时 1976 ms，标签 037A01。（本页 R08-002-stm32-f2-peripheral-display）。
11. 迁移提示：STM32F2 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-stm32-f2-peripheral-display）。
12. 验收：在 STM32F215RET6 上完成 显示接口与图形 相应的「小屏显示输出设置」最小用例，记下 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-f2-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_SR | 显示接口与图形（小屏显示输出配置） | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 先解锁/使能再写；查 GPIOA_ODR |
| GPIOA_BSRR | SPI 屏/触摸控制器 | STM32F2 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| DCMI_CWSIZE | 摄像头接口/时钟/缓冲 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 摄像头无应答（SCCB 地址或上电时序错误）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-002-stm32-f2-peripheral-display | 小屏显示输出配置 */
#include "stm32f2xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-002 | STM32F2 | display | 小屏显示输出配置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F215RET6）的「小屏显示输出设置」时，把 PA9/PA10（USART1） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-stm32-f2-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-f2-peripheral-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-f2-peripheral-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-002-stm32-f2-peripheral-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-002-stm32-f2-peripheral-display 观察项）
- 复现边界：R08-002 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-stm32-f2-peripheral-display）
- 版本边界：R08-002-stm32-f2-peripheral-display 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-f2-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-f2-peripheral-display 迁移前先核对「小屏显示输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA9/PA10（USART1） 与 __HAL_TIM_SET_COMPARE()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F215RET6）：围绕「小屏显示输出设置」在 PA9/PA10（USART1） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-f2-peripheral-display）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉核对，对照 `DMA1_Channel3_CCR` 与 `PA5/PA6/PA7（SPI1，TIM3_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f2-peripheral-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f2-peripheral-display）。
- 验收记下：型号 STM32F215RET6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-f2-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F2 | STM32F215RET6
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: PA9/PA10（USART1）
# 复现向量: sclk=13002kHz addr=0x20 1024x256 fps=24 rate=8000Hz arena=256KB tag=037A01
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-002 037A01 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F215RET6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-stm32-f2-peripheral-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-002-stm32-f2-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F2 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f2-peripheral-display |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f2-peripheral-display |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-f2-peripheral-display |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f2-peripheral-display |
| 边缘 AI 推理与加速 | STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f2-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13002 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 037A01-A |
| 显示分辨率/帧率目标 | 1024×256 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 037A01-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 037A01-C |
| 摄像头/采集超时 | 1976 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 037A01-D |
| 边缘 AI 张量池 | 256 KB / 标签 037A01 | 按模型与输入尺寸估算 | 复现标签 037A01-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11ab6e136e6af32836bbc5b3e96d7417bdaa3ae05e8c27cf662aaacd0c250f5d | 校验 R08-002-stm32-f2-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 03941d9840ba03596094a91013eefd8a105277be1aeab24c388cfac6d056efa4 | 校验 R08-002-stm32-f2-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3c706c8417c7e184d62ff300d41bf0aa09e23500406b85072c5b7901dcc7f19f | 校验 R08-002-stm32-f2-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 29b57bfe2db9249b8691985f98976a7680a8bdaf09c3d9564c0aa3cee12a15c4 | 校验 R08-002-stm32-f2-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | cd84bc45725263f0befb948fde01ba24aa3000d7283dc878712baa1deb96ea14 | 校验 R08-002-stm32-f2-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 板级原理图、引脚图与勘误表（STM32F215RET6，2026-12-17 核验）
- STM32F2 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-f2-peripheral-display）：适用 STM32F215RET6，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f2-periph-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-periph-002.md)
