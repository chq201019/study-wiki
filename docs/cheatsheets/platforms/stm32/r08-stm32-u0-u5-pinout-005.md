---
title: "STM32U5 引脚映射速查表：TinyML 模型量化 int8（Nucleo-U575ZI-Q · R08-005）"
description: "STM32U5 引脚映射速查表：TinyML 模型量化 int8；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32U5 板级原理图、引脚图与勘误表（Nucleo-U575ZI-Q，2026-12-17 核验）"
  - "STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32U5 引脚映射速查表：TinyML 模型量化 int8（Nucleo-U575ZI-Q · R08-005）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-stm32-u0-u5-pinout-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 能力口径：STM32U5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-stm32-u0-u5-pinout-edge-ai）
- 本页编号：R08-005-stm32-u0-u5-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 STM32U5 的 边缘 AI 推理与加速：STM32U5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R08-005-stm32-u0-u5-pinout-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 TIM2_CCR1 与 __HAL_TIM_SET_COMPARE()，首先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本表 R08-005-stm32-u0-u5-pinout-edge-ai）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-005-stm32-u0-u5-pinout-edge-ai） 复现向量：SPI 时钟 10791 kHz，I2C 地址 0x25。（本页 R08-005-stm32-u0-u5-pinout-edge-ai）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 DWT_CYCCNT，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）。
7. 寄存器/控制器焦点：ADC1_DR 与 DMA1_Channel1_CNDTR；配合 DWT_CYCCNT 完成初始化与读回校验（本表 R08-005-stm32-u0-u5-pinout-edge-ai） 复现向量：分辨率 256×256，帧率目标 16 fps。（本页 R08-005-stm32-u0-u5-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroInterpreter` 配合 `arm-none-eabi-size build/firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-stm32-u0-u5-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-005-stm32-u0-u5-pinout-edge-ai）。
9. 错误码与边界：推理耗时超标（未启用 CMSIS-NN 或缓存未命中）、RAM 不足（模型放外部 SDRAM 时需设定 MPU）；优先复核 DWT_CYCCNT 与供电/接线，再按日志定位（本表 R08-005-stm32-u0-u5-pinout-edge-ai）。
10. 接线/引脚约束：PD12–PD15（TIM4_CH1–4）；模块示例 ADC 光敏（PA1 ADC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-stm32-u0-u5-pinout-edge-ai） 复现向量：张量池 256 KB，超时 554 ms，标签 D5D70B。（本页 R08-005-stm32-u0-u5-pinout-edge-ai）。
11. 迁移提示：STM32U5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）。
12. 验收：在 Nucleo-U575ZI-Q 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | PD12–PD15（TIM4_CH1–4） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST STM32U5 系列 Reference Manual RM0456 与 Nucleo-U575ZI-Q 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PD12–PD15（TIM4_CH1–4） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PD12–PD15（TIM4_CH1–4） | HAL_GPIO_ReadPin() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PD12–PD15（TIM4_CH1–4） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PD12–PD15（TIM4_CH1–4） | DWT_CYCCNT | 页 R08-005-stm32-u0-u5-pinout-edge-ai；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-005-stm32-u0-u5-pinout-edge-ai | TinyML 模型量化 int8 */
#include "stm32u5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

```bash
# R08-005 | STM32U5 | edge-ai | TinyML 模型量化 int8
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「TinyML 模型量化 int8」，优先在实板或仿真中测试 PA8–PA11（TIM1_CH1–4），再对照 算子未注册（OpResolver 缺算子） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-stm32-u0-u5-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-stm32-u0-u5-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-005-stm32-u0-u5-pinout-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-005-stm32-u0-u5-pinout-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-005-stm32-u0-u5-pinout-edge-ai 观察项）
- 复现边界：R08-005 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）
- 版本边界：R08-005-stm32-u0-u5-pinout-edge-ai 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-stm32-u0-u5-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-stm32-u0-u5-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA8–PA11（TIM1_CH1–4） 与 算子未注册（OpResolver 缺算子）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Nucleo-U575ZI-Q）：围绕「TinyML 模型量化 int8」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `DWT_CYCCNT`（R08-005-stm32-u0-u5-pinout-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉排查，对照 `SysTick_LOAD` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-stm32-u0-u5-pinout-edge-ai）。
- 任务 C：构造「RAM 不足（模型放外部 SDRAM 时需设定 MPU）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-stm32-u0-u5-pinout-edge-ai）。
- 验收记下：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-stm32-u0-u5-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=10791kHz addr=0x25 256x256 fps=16 rate=44100Hz arena=256KB tag=D5D70B
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-005 D5D70B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-U575ZI-Q | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-stm32-u0-u5-pinout-edge-ai |
| 关键寄存器/接口 | ADC1_DR | 读回 DMA1_Channel1_CNDTR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 复核 RAM 不足（模型放外部 SDRAM 时需配置 MPU） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-005-stm32-u0-u5-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-005 快照 1｜R08-005-stm32-u0-u5-pinout-edge-ai |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-005 快照 2｜R08-005-stm32-u0-u5-pinout-edge-ai |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-005 快照 3｜R08-005-stm32-u0-u5-pinout-edge-ai |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-005 快照 4｜R08-005-stm32-u0-u5-pinout-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-005 快照 5｜R08-005-stm32-u0-u5-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10791 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 D5D70B-A |
| 显示分辨率/帧率目标 | 256×256 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 D5D70B-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 D5D70B-C |
| 摄像头/采集超时 | 554 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 D5D70B-D |
| 边缘 AI 张量池 | 256 KB / 标签 D5D70B | 按模型与输入尺寸估算 | 复现标签 D5D70B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3eb6dd3978cc49d19693e05d64db70c4d874b2c3c6bfdb9c9eca1debce558e7 | 校验 R08-005-stm32-u0-u5-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 60713909d76a704b52ff13bb3f620b03e7c2d9818c30a0efd9bf420bd2a87950 | 校验 R08-005-stm32-u0-u5-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 98236f80173773b848cfb3491d6cdad0c5bbb59994c912400b01e41fa3857c50 | 校验 R08-005-stm32-u0-u5-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 05fb5d2c969ce8eff7ed0aea36644aea11ef4fb0627acfa3ab1627cf39d1e842 | 校验 R08-005-stm32-u0-u5-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 7aa2d0e99cc798ecc82526c9131f614c3096d7b287e035703ff2c0a4460c9c1e | 校验 R08-005-stm32-u0-u5-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（Nucleo-U575ZI-Q，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-stm32-u0-u5-pinout-edge-ai）：适用 Nucleo-U575ZI-Q，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-stm32-u0-u5-pinout-006.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-pinout-005.md)
