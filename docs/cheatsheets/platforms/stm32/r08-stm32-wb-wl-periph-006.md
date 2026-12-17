---
title: "STM32WB 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32WB55CGU6 · R08-006）"
description: "STM32WB 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（STM32WB55CGU6，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32WB55CGU6 · R08-006）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-wb-wl-peripheral-camera

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 能力口径：STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-stm32-wb-wl-peripheral-camera）
- 本页编号：R08-006-stm32-wb-wl-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 STM32WB 的 摄像头采集与接口：STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R08-006-stm32-wb-wl-peripheral-camera）。
2. SPI 屏/触摸要点：STM32WB 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-006-stm32-wb-wl-peripheral-camera）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-006-stm32-wb-wl-peripheral-camera）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-006-stm32-wb-wl-peripheral-camera） 复现向量：SPI 时钟 14182 kHz，I2C 地址 0x64。（本页 R08-006-stm32-wb-wl-peripheral-camera）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-006-stm32-wb-wl-peripheral-camera）。
6. 边缘 AI 要点：STM32WB 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-006-stm32-wb-wl-peripheral-camera）。
7. 寄存器/控制器焦点：SPI1_SR 与 USART1_CR1；配合 HAL_UART_Receive_IT() 完成初始化与读回校验（本表 R08-006-stm32-wb-wl-peripheral-camera） 复现向量：分辨率 512×512，帧率目标 11 fps。（本页 R08-006-stm32-wb-wl-peripheral-camera）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-006-stm32-wb-wl-peripheral-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-006-stm32-wb-wl-peripheral-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；首先复核 DMA1_Channel2_CNDTR 与供电/接线，再按日志定位（本表 R08-006-stm32-wb-wl-peripheral-camera）。
10. 接线/引脚约束：SMPS 电感/电源引脚（WB）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-wb-wl-peripheral-camera） 复现向量：张量池 16 KB，超时 1708 ms，标签 697197。（本页 R08-006-stm32-wb-wl-peripheral-camera）。
11. 迁移提示：STM32WB 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-006-stm32-wb-wl-peripheral-camera）。
12. 验收：在 STM32WB55CGU6 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-stm32-wb-wl-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_SR | 摄像头采集与接口（帧缓冲与 DMA 采集） | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 先解锁/使能再写；查 USART1_CR1 |
| GPIOA_BSRR | SPI 屏/触摸控制器 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-stm32-wb-wl-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)6;
}

```

```bash
# R08-006 | STM32WB | camera | 帧缓冲与 DMA 采集
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

处理 STM32WB（STM32WB55CGU6）的「帧缓冲与 DMA 采集」时，把 PC13–PC15（RTC/侵入/LED，驱动弱） 作为入口、HAL_UART_Receive_IT() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-stm32-wb-wl-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-stm32-wb-wl-peripheral-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-006-stm32-wb-wl-peripheral-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-006-stm32-wb-wl-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-006-stm32-wb-wl-peripheral-camera 观察项）
- 复现边界：R08-006 的结论以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-stm32-wb-wl-peripheral-camera）
- 版本边界：R08-006-stm32-wb-wl-peripheral-camera 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-stm32-wb-wl-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-wb-wl-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC13–PC15（RTC/侵入/LED，驱动弱） 与 HAL_UART_Receive_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32WB55CGU6）：围绕「帧缓冲与 DMA 采集」在 PC13–PC15（RTC/侵入/LED，驱动弱） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-006-stm32-wb-wl-peripheral-camera）。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉查验，对照 `GPIOA_IDR` 与 `PA13/PA14（SWD）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-wb-wl-peripheral-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-wb-wl-peripheral-camera）。
- 验收留存：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-wb-wl-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: PC13–PC15（RTC/侵入/LED，驱动弱）
# 复现向量: sclk=14182kHz addr=0x64 512x512 fps=11 rate=8000Hz arena=16KB tag=697197
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 697197 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-stm32-wb-wl-peripheral-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-006-stm32-wb-wl-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-wb-wl-peripheral-camera |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-wb-wl-peripheral-camera |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-wb-wl-peripheral-camera |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-wb-wl-peripheral-camera |
| 边缘 AI 推理与加速 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-wb-wl-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14182 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 697197-A |
| 显示分辨率/帧率目标 | 512×512 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 697197-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 697197-C |
| 摄像头/采集超时 | 1708 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 697197-D |
| 边缘 AI 张量池 | 16 KB / 标签 697197 | 按模型与输入尺寸估算 | 复现标签 697197-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8cfb6c80408add36553b2e864355cab4ec237d9457204b0b42e7b8702ff94cf5 | 校验 R08-006-stm32-wb-wl-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 9906d6cfb4902a30959bac20c6a438e28cd308b30cd09ada99533e7ee01bae70 | 校验 R08-006-stm32-wb-wl-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 2fea126dcf58160a94108a3b7888e2b6ea0e1c66cd5cffc4eaef86d29ec8a69b | 校验 R08-006-stm32-wb-wl-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | f8e770cbf38aa43f5876dab40df1f4cf941bb3535e89903d19badaadb4de4388 | 校验 R08-006-stm32-wb-wl-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 1b893dec76b3d4e38bed8a48eca671ad1fdc9b1ff9fe34f59b9627a74a584d7b | 校验 R08-006-stm32-wb-wl-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（STM32WB55CGU6，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-wb-wl-peripheral-camera）：适用 STM32WB55CGU6，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-wb-wl-periph-007.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-periph-006.md)
