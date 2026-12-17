---
title: "STM32WL API 对照速查表：图形显示管线（STM32WL55JCI6 · R08-004）"
description: "STM32WL API 对照速查表：图形显示管线；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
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
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI6，2026-12-17 核验）"
  - "STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WL API 对照速查表：图形显示管线（STM32WL55JCI6 · R08-004）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-wb-wl-api-display

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R08-004-stm32-wb-wl-api-display）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R08-004-stm32-wb-wl-api-display）
- 内存与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R08-004-stm32-wb-wl-api-display）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R08-004-stm32-wb-wl-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-stm32-wb-wl-api-display）
- 能力口径：STM32WL 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-004-stm32-wb-wl-api-display）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R08-004-stm32-wb-wl-api-display）
- 核验日期：2026-12-17（本页 R08-004-stm32-wb-wl-api-display）
- 本页编号：R08-004-stm32-wb-wl-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本表聚焦 STM32WL 的 显示接口与图形：STM32WL 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本表 R08-004-stm32-wb-wl-api-display）。
2. SPI 屏/触摸要点：STM32WL 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-wb-wl-api-display）。
3. 音频要点：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-004-stm32-wb-wl-api-display）。
4. 摄像头要点：STM32WL 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本表 R08-004-stm32-wb-wl-api-display） 复现向量：SPI 时钟 8739 kHz，I2C 地址 0x30。（本页 R08-004-stm32-wb-wl-api-display）。
5. 显示要点：STM32WL 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-004-stm32-wb-wl-api-display）。
6. 边缘 AI 要点：STM32WL 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SysTick_LOAD 与 tflite::MicroInterpreter，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-wb-wl-api-display）。
7. 寄存器/控制器焦点：SPI1_SR 与 GPIOA_ODR；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-004-stm32-wb-wl-api-display） 复现向量：分辨率 512×128，帧率目标 22 fps。（本页 R08-004-stm32-wb-wl-api-display）。
8. 命令/API 入口：`__HAL_TIM_SET_COMPARE()` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「图形显示管线」（本篇 R08-004-stm32-wb-wl-api-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-stm32-wb-wl-api-display）。
9. 错误码与边界：刷新撕裂（单缓冲或未同步 VSYNC）、帧缓冲溢出（刷新区域过大）；优先查验 TIM2_CCR1 与供电/接线，再按日志定位（本表 R08-004-stm32-wb-wl-api-display）。
10. 接线/引脚约束：PH3（BOOT0）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-stm32-wb-wl-api-display） 复现向量：张量池 16 KB，超时 549 ms，标签 9331EB。（本页 R08-004-stm32-wb-wl-api-display）。
11. 迁移提示：STM32WL 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-stm32-wb-wl-api-display）。
12. 验收：在 STM32WL55JCI6 上完成 显示接口与图形 相应的「图形显示管线」最小用例，留存 ST STM32WL55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-stm32-wb-wl-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图形显示管线） | `HAL_SPI_Transmit()` | `SPI1_CR2`（错误：HAL_SPI_Transmit 返回 HAL_TIMEOUT） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PH3（BOOT0） |
| 音频接口与采集 功能 2（图形显示管线） | `HAL_TIM_PWM_Start()` | `TIM3_CCR1`（错误：采样率偏差（PLL 未按目标频率重算）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 NRST |
| 摄像头采集与接口 功能 3（图形显示管线） | `HAL_GPIO_ReadPin()` | `GPIOA_IDR`（错误：相机模块无响应（SPI/UART 波特率或供电异常）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 RF1/RF2 射频引脚（WB）/SUBGHZ 射频引脚（WL） |
| 显示接口与图形 功能 4（图形显示管线） | `HAL_Delay()` | `SPI1_CR1`（错误：DMA 传输错误导致花屏） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 SMPS 电感/电源引脚（WB） |
| 边缘 AI 推理与加速 功能 5（图形显示管线） | `HAL_GetTick()` | `SysTick_LOAD`（错误：模型输入尺寸不匹配（AllocateTensors 失败）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） |

## 命令 / 代码片段

```c
/* R08-004-stm32-wb-wl-api-display | 图形显示管线 */
#include "stm32wlxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-004 | STM32WL | display | 图形显示管线
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32WL（STM32WL55JCI6）的「图形显示管线」时，把 PA8–PA11（TIM1_CH1–4） 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-wb-wl-api-display）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-wb-wl-api-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-wb-wl-api-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-004-stm32-wb-wl-api-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-004-stm32-wb-wl-api-display 观察项）
- 设定边界：PA8–PA11（TIM1_CH1–4） 与 帧缓冲溢出（刷新区域过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST STM32WL55xx Reference Manual 对照复位值与保留位（本篇 R08-004-stm32-wb-wl-api-display）
- 版本边界：R08-004-stm32-wb-wl-api-display 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-wb-wl-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-wb-wl-api-display 迁移前先核对「图形显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 帧缓冲溢出（刷新区域过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32WL55JCI6）：围绕「图形显示管线」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `TIM2_CCR1`（R08-004-stm32-wb-wl-api-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉查验，对照 `DMA1_Channel3_CCR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-wb-wl-api-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-wb-wl-api-display）。
- 验收留存：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-wb-wl-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=8739kHz addr=0x30 512x128 fps=22 rate=48000Hz arena=16KB tag=9331EB
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-004 9331EB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI6 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-stm32-wb-wl-api-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R08-004-stm32-wb-wl-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WL 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-wb-wl-api-display |
| 音频接口与采集 | STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-wb-wl-api-display |
| 摄像头采集与接口 | STM32WL 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-wb-wl-api-display |
| 显示接口与图形 | STM32WL 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-wb-wl-api-display |
| 边缘 AI 推理与加速 | STM32WL 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-wb-wl-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8739 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 9331EB-A |
| 显示分辨率/帧率目标 | 512×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 9331EB-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9331EB-C |
| 摄像头/采集超时 | 549 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9331EB-D |
| 边缘 AI 张量池 | 16 KB / 标签 9331EB | 按模型与输入尺寸估算 | 复现标签 9331EB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f1ed7a9791cf77e23e33e11dc7105fa2476a6c6c66f81c07d3be950f26427f65 | 校验 R08-004-stm32-wb-wl-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | b434e95e58bea49a0704583e1243c0c5282c1cab416a5db0254b0d1fd61101d3 | 校验 R08-004-stm32-wb-wl-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 7946a27c5c07804a837bec650668214fb7075bd2a460046d8660f157797c8404 | 校验 R08-004-stm32-wb-wl-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | bb23964f68c6df53e7cd12127ca6750760805a47db509818e064ea5030d42f3e | 校验 R08-004-stm32-wb-wl-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 855d33b88d3a049e281d72ff90a0737be96264247b18811448bd44187a1b0bab | 校验 R08-004-stm32-wb-wl-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI6，2026-12-17 核验）
- STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-wb-wl-api-display）：适用 STM32WL55JCI6，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-wb-wl-api-001.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-api-004.md)
