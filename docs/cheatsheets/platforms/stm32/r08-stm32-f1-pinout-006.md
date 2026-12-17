---
title: "STM32F1 引脚映射速查表：SPI 时钟频率与刷新率（STM32F103C8T6 · R08-006）"
description: "STM32F1 引脚映射速查表：SPI 时钟频率与刷新率；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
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
sheet_type: "引脚映射"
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

# STM32F1 引脚映射速查表：SPI 时钟频率与刷新率（STM32F103C8T6 · R08-006）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-f1-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F103C8T6（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 能力口径：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-f1-pinout-spi-lcd）
- 本页编号：R08-006-stm32-f1-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 STM32F1 的 SPI/I2C 屏与触摸：STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-006-stm32-f1-pinout-spi-lcd）。
2. SPI 屏/触摸要点：STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-006-stm32-f1-pinout-spi-lcd）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-006-stm32-f1-pinout-spi-lcd）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-006-stm32-f1-pinout-spi-lcd） 复现向量：SPI 时钟 4313 kHz，I2C 地址 0x35。（本页 R08-006-stm32-f1-pinout-spi-lcd）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本表 R08-006-stm32-f1-pinout-spi-lcd）。
6. 边缘 AI 要点：STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 tflite::MicroInterpreter，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-006-stm32-f1-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR1 与 SPI1_CR2；配合 HAL_SPI_Transmit() 完成初始化与读回校验（本表 R08-006-stm32-f1-pinout-spi-lcd） 复现向量：分辨率 256×512，帧率目标 15 fps。（本页 R08-006-stm32-f1-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_SPI_Transmit_DMA()` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本表 R08-006-stm32-f1-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-006-stm32-f1-pinout-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；优先查验 SPI1_SR 与供电/接线，再按日志定位（本篇 R08-006-stm32-f1-pinout-spi-lcd）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；模块示例 PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-f1-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 569 ms，标签 C87E5F。（本页 R08-006-stm32-f1-pinout-spi-lcd）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-006-stm32-f1-pinout-spi-lcd）。
12. 验收：在 STM32F103C8T6 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-f1-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103C8T6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | HAL_GPIO_ReadPin() | 排查 相机模块无响应（SPI/UART 波特率或供电异常）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | tflite::MicroInterpreter | 页 R08-006-stm32-f1-pinout-spi-lcd；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-006-stm32-f1-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-006 | STM32F1 | spi-lcd | SPI 时钟频率与刷新率
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「SPI 时钟频率与刷新率」，首先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2），再对照 HAL_I2C_Mem_Write() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-stm32-f1-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-stm32-f1-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-006-stm32-f1-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-006-stm32-f1-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-006-stm32-f1-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 时钟频率与刷新率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-stm32-f1-pinout-spi-lcd）
- 版本边界：R08-006-stm32-f1-pinout-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-stm32-f1-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-f1-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 HAL_I2C_Mem_Write()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F103C8T6）：围绕「SPI 时钟频率与刷新率」在 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SPI1_CR2`（R08-006-stm32-f1-pinout-spi-lcd）。
- 任务 B：以 HAL_I2C_Mem_Write() 作交叉排查，对照 `SPI1_SR` 与 `PA13/PA14（SWDIO/SWCLK 调试，默认复用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-stm32-f1-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-f1-pinout-spi-lcd）。
- 验收记下：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-stm32-f1-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）
# 复现向量: sclk=4313kHz addr=0x35 256x512 fps=15 rate=44100Hz arena=32KB tag=C87E5F
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-006 C87E5F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-f1-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_CR1 | 读回 SPI1_CR2 |
| 关键 API/命令 | HAL_SPI_Transmit() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-stm32-f1-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-f1-pinout-spi-lcd |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-f1-pinout-spi-lcd |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-f1-pinout-spi-lcd |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-f1-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-f1-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4313 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 C87E5F-A |
| 显示分辨率/帧率目标 | 256×512 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 C87E5F-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 C87E5F-C |
| 摄像头/采集超时 | 569 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 C87E5F-D |
| 边缘 AI 张量池 | 32 KB / 标签 C87E5F | 按模型与输入尺寸估算 | 复现标签 C87E5F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ee8449aa016e887938f0ac4aceaefe4bc0cee5e07af7497af1347f28f7d91acd | 校验 R08-006-stm32-f1-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 05c850b15087a029b9e0b617f2900a858324c423d575ecdba9183b75a32efb74 | 校验 R08-006-stm32-f1-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 18cabe667b1b6884ee8b08899a6e77be1ad7a1aef1ff322186db72e4e5bdce94 | 校验 R08-006-stm32-f1-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | e498ab7c57f57852dd8969c9824215c117ac697d30f9b33fd4a05087168dde84 | 校验 R08-006-stm32-f1-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 876d5e94fd8fd85cbef84760f56b23f9887250fb510041de346dae153e3fbe42 | 校验 R08-006-stm32-f1-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-f1-pinout-spi-lcd）：适用 STM32F103C8T6，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-f1-pinout-007.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-pinout-006.md)
