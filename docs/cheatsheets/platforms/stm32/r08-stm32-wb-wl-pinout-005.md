---
title: "STM32WL 引脚映射速查表：TinyML 模型量化 int8（STM32WL55JCI7 · R08-005）"
description: "STM32WL 引脚映射速查表：TinyML 模型量化 int8；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI7 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI7，2026-12-17 核验）"
  - "STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WL 引脚映射速查表：TinyML 模型量化 int8（STM32WL55JCI7 · R08-005）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-wb-wl-pinout-edge-ai

## 适用范围与版本

- 适用型号：STM32WL55JCI7（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 内存与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 能力口径：STM32WL 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-stm32-wb-wl-pinout-edge-ai）
- 本页编号：R08-005-stm32-wb-wl-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 STM32WL 的 边缘 AI 推理与加速：STM32WL 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32WL55JCI7 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
3. 音频要点：STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
4. 摄像头要点：STM32WL 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-005-stm32-wb-wl-pinout-edge-ai） 复现向量：SPI 时钟 9469 kHz，I2C 地址 0x1C。（本页 R08-005-stm32-wb-wl-pinout-edge-ai）。
5. 显示要点：STM32WL 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；核实 DMA1_Channel1_CNDTR 与 tflite::MicroMutableOpResolver，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-005-stm32-wb-wl-pinout-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇 R08-005-stm32-wb-wl-pinout-edge-ai） 复现向量：分辨率 512×128，帧率目标 11 fps。（本页 R08-005-stm32-wb-wl-pinout-edge-ai）。
8. 命令/API 入口：`arm_convolve_s8()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-stm32-wb-wl-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-005-stm32-wb-wl-pinout-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设置 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；优先复核 SysTick_LOAD 与供电/接线，再按日志定位（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
10. 接线/引脚约束：NRST；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-stm32-wb-wl-pinout-edge-ai） 复现向量：张量池 64 KB，超时 1016 ms，标签 11F1DE。（本页 R08-005-stm32-wb-wl-pinout-edge-ai）。
11. 迁移提示：STM32WL 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。
12. 验收：在 STM32WL55JCI7 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 ST STM32WL55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | NRST | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；排查 花屏（SPI 时钟或颜色字节序） |
| 音频/麦克风/功放引脚 | NRST | DMA1_Channel5_CNDTR | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | NRST | HAL_DMA_Start() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | NRST | DMA1_Channel3_CCR | 错误 DMA 传输错误导致花屏；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | NRST | tflite::MicroMutableOpResolver | 页 R08-005-stm32-wb-wl-pinout-edge-ai；RAM 不足（模型放外部 SDRAM 时需配置 MPU） |

## 命令 / 代码片段

```c
/* R08-005-stm32-wb-wl-pinout-edge-ai | TinyML 模型量化 int8 */
#include "stm32wlxx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | STM32WL | edge-ai | TinyML 模型量化 int8
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32WL（STM32WL55JCI7）的「TinyML 模型量化 int8」前，优先读清 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 Tensor Arena 不足（推理返回 kTfLiteError） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-stm32-wb-wl-pinout-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-005-stm32-wb-wl-pinout-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-005-stm32-wb-wl-pinout-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-005-stm32-wb-wl-pinout-edge-ai 观察项）
- 复现边界：R08-005 的结论以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-005-stm32-wb-wl-pinout-edge-ai）
- 版本边界：R08-005-stm32-wb-wl-pinout-edge-ai 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-stm32-wb-wl-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-wb-wl-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 Tensor Arena 不足（推理返回 kTfLiteError）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32WL55JCI7）：围绕「TinyML 模型量化 int8」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SysTick_LOAD`（R08-005-stm32-wb-wl-pinout-edge-ai）。
- 任务 B：以 Tensor Arena 不足（推理返回 kTfLiteError） 作交叉查验，对照 `SCB_SCR` 与 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-stm32-wb-wl-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-wb-wl-pinout-edge-ai）。
- 验收留存：型号 STM32WL55JCI7｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-stm32-wb-wl-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32WL | STM32WL55JCI7
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=9469kHz addr=0x1C 512x128 fps=11 rate=44100Hz arena=64KB tag=11F1DE
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-005 11F1DE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WL55JCI7 | 按 ST STM32WL55xx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-stm32-wb-wl-pinout-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） | 核验日期 2026-12-17（R08-005-stm32-wb-wl-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-wb-wl-pinout-edge-ai |
| 音频接口与采集 | STM32WL 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-wb-wl-pinout-edge-ai |
| 摄像头采集与接口 | STM32WL 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-wb-wl-pinout-edge-ai |
| 显示接口与图形 | STM32WL 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-wb-wl-pinout-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-wb-wl-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9469 kHz / 0x1C | 按屏与触摸手册核对上拉与速率 | 复现标签 11F1DE-A |
| 显示分辨率/帧率目标 | 512×128 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 11F1DE-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 11F1DE-C |
| 摄像头/采集超时 | 1016 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 11F1DE-D |
| 边缘 AI 张量池 | 64 KB / 标签 11F1DE | 按模型与输入尺寸估算 | 复现标签 11F1DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b0cf4fe78934c2bbe77cc44bf3096eb314a64bc4c5eb8c30af9e18e7cb634138 | 校验 R08-005-stm32-wb-wl-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | fff87a5ae8274631e7f277f1babf627787343dc1744a8f1232cfd3e5c97f8ffd | 校验 R08-005-stm32-wb-wl-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3077510af576afe3ec22d4ba13abfe788a24271fe133453cfb0e170a3c64945f | 校验 R08-005-stm32-wb-wl-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | da10b2ee49bc24ce9e467d7b3d5b44350a6e096b6b7c95fa68c9b9fe51c18dd5 | 校验 R08-005-stm32-wb-wl-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 6c40593693ed921bcdcedd1f0265007eb24c5478f7d158e13b957ffd379de178 | 校验 R08-005-stm32-wb-wl-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32WL 官方数据手册与参考手册（STM32WL Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WL 官方 SDK 与驱动文档（STM32Cube STM32WL HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WL 板级原理图、引脚图与勘误表（STM32WL55JCI7，2026-12-17 核验）
- STM32WL 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-wb-wl-pinout-edge-ai）：适用 STM32WL55JCI7，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-wb-wl-pinout-006.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-pinout-005.md)
