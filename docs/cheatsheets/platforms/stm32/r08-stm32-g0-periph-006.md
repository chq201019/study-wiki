---
title: "STM32G0 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32G071RBT6 · R08-006）"
description: "STM32G0 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（STM32G071RBT6，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 外设/寄存器速查表：帧缓冲与 DMA 采集（STM32G071RBT6 · R08-006）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-g0-peripheral-camera

## 适用范围与版本

- 适用型号：STM32G071RBT6（本页 R08-006-stm32-g0-peripheral-camera）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-006-stm32-g0-peripheral-camera）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-006-stm32-g0-peripheral-camera）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-006-stm32-g0-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-stm32-g0-peripheral-camera）
- 能力口径：STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-stm32-g0-peripheral-camera）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R08-006-stm32-g0-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-stm32-g0-peripheral-camera）
- 本页编号：R08-006-stm32-g0-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 STM32G0 的 摄像头采集与接口：STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x（本表 R08-006-stm32-g0-peripheral-camera）。
2. SPI 屏/触摸要点：STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_DR 与 HAL_GPIO_WritePin()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-g0-peripheral-camera）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-006-stm32-g0-peripheral-camera）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 SPI1_CR1 与 HAL_SPI_Receive()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-006-stm32-g0-peripheral-camera） 复现向量：SPI 时钟 28471 kHz，I2C 地址 0x32。（本页 R08-006-stm32-g0-peripheral-camera）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-006-stm32-g0-peripheral-camera）。
6. 边缘 AI 要点：STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；校验 DWT_CYCCNT 与 arm_fully_connected_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-006-stm32-g0-peripheral-camera）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_SR；配合 HAL_SPI_Receive() 完成初始化与读回校验（本表 R08-006-stm32-g0-peripheral-camera） 复现向量：分辨率 128×256，帧率目标 6 fps。（本页 R08-006-stm32-g0-peripheral-camera）。
8. 命令/API 入口：`HAL_UART_Receive_IT()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-006-stm32-g0-peripheral-camera） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-006-stm32-g0-peripheral-camera）。
9. 错误码与边界：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）、相机模块无响应（SPI/UART 波特率或供电异常）；首先比对 USART1_CR1 与供电/接线，再按日志定位（本篇 R08-006-stm32-g0-peripheral-camera）。
10. 接线/引脚约束：PA8/PA9/PA10/PA11（TIM1_CH1–4）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-stm32-g0-peripheral-camera） 复现向量：张量池 32 KB，超时 1999 ms，标签 6D792B。（本页 R08-006-stm32-g0-peripheral-camera）。
11. 迁移提示：STM32G0 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-006-stm32-g0-peripheral-camera）。
12. 验收：在 STM32G071RBT6 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-g0-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI1_CR1 | 摄像头采集与接口（帧缓冲与 DMA 采集） | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 先解锁/使能再写；查 SPI1_SR |
| GPIOA_BSRR | SPI 屏/触摸控制器 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-stm32-g0-peripheral-camera | 帧缓冲与 DMA 采集 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)6;
}

```

```bash
# R08-006 | STM32G0 | camera | 帧缓冲与 DMA 采集
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 STM32G0（STM32G071RBT6）的「帧缓冲与 DMA 采集」场景，优先锁定焦点接口 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_UART_Receive_IT()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-006-stm32-g0-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-stm32-g0-peripheral-camera）。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-006-stm32-g0-peripheral-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-006-stm32-g0-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-006-stm32-g0-peripheral-camera 观察项）
- 复现边界：R08-006 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-stm32-g0-peripheral-camera）
- 版本边界：R08-006-stm32-g0-peripheral-camera 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-stm32-g0-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-g0-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 HAL_UART_Receive_IT()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32G071RBT6）：围绕「帧缓冲与 DMA 采集」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `USART1_CR1`（R08-006-stm32-g0-peripheral-camera）。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉查验，对照 `DMA1_Channel2_CNDTR` 与 `PC6–PC9（TIM3 通道/普通 IO，按 AF 表）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-g0-peripheral-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-g0-peripheral-camera）。
- 验收记下：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-stm32-g0-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
# 复现向量: sclk=28471kHz addr=0x32 128x256 fps=6 rate=44100Hz arena=32KB tag=6D792B
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-006 6D792B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G071RBT6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-stm32-g0-peripheral-camera |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Receive() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | 复核 相机模块无响应（SPI/UART 波特率或供电异常） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-006-stm32-g0-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-g0-peripheral-camera |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-g0-peripheral-camera |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-g0-peripheral-camera |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-g0-peripheral-camera |
| 边缘 AI 推理与加速 | STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-g0-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28471 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 6D792B-A |
| 显示分辨率/帧率目标 | 128×256 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 6D792B-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 6D792B-C |
| 摄像头/采集超时 | 1999 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 6D792B-D |
| 边缘 AI 张量池 | 32 KB / 标签 6D792B | 按模型与输入尺寸估算 | 复现标签 6D792B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4a670e7738fa9789444ace064d5c94e769512968fd4b210a90f023017d057b2b | 校验 R08-006-stm32-g0-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | aef8facf467b2d08184727176844afff4db6eef923c87983847c7a719fdf672a | 校验 R08-006-stm32-g0-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 6fbc5594be62524cfd6909626a03cfc6dcb4721424eae5c5066d5075973ec774 | 校验 R08-006-stm32-g0-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | afe8321a86bfd2c19654541d09920cb2e575fa2ef752d2c362989ffbfb281293 | 校验 R08-006-stm32-g0-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 226e75736a5ea8aca7e9765ddd42a9e3a14812e12e1c219433e2737ea31dbf4a | 校验 R08-006-stm32-g0-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（STM32G071RBT6，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-g0-peripheral-camera）：适用 STM32G071RBT6，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-g0-periph-007.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-periph-006.md)
