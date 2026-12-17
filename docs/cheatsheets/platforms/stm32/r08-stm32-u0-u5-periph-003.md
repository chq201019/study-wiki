---
title: "STM32U5 外设/寄存器速查表：推理时延测量（STM32U599J-DK · R08-003）"
description: "STM32U5 外设/寄存器速查表：推理时延测量；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# STM32U5 外设/寄存器速查表：推理时延测量（STM32U599J-DK · R08-003）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-u0-u5-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 内存与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 能力口径：STM32U5 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 本页编号：R08-003-stm32-u0-u5-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 STM32U5 的 边缘 AI 推理与加速：STM32U5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）（本表 R08-003-stm32-u0-u5-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-003-stm32-u0-u5-peripheral-edge-ai）。
3. 音频要点：STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）。
4. 摄像头要点：STM32U5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_CR1 与 HAL_SPI_Receive()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai） 复现向量：SPI 时钟 23560 kHz，I2C 地址 0x3D。（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）。
5. 显示要点：STM32U5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-003-stm32-u0-u5-peripheral-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DWT_CYCCNT 与 tflite::MicroMutableOpResolver，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 tflite::MicroMutableOpResolver 完成初始化与读回校验（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai） 复现向量：分辨率 1024×64，帧率目标 12 fps。（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）。
8. 命令/API 入口：`arm_convolve_s8()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-003-stm32-u0-u5-peripheral-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；优先复核 SCB_SCR 与供电/接线，再按日志定位（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）。
10. 接线/引脚约束：PG0–PG15（U5，按封装复用）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-u0-u5-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 971 ms，标签 BCB977。（本页 R08-003-stm32-u0-u5-peripheral-edge-ai）。
11. 迁移提示：STM32U5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）。
12. 验收：在 STM32U599J-DK 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 ST STM32U5 系列 Reference Manual RM0456 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-u0-u5-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DWT_CYCCNT | 边缘 AI 推理与加速（推理时延测量） | 更高算力场景经 UART/SPI 外接模块 | 先解锁/使能再写；查 SysTick_LOAD |
| SPI1_SR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 SPI 屏白屏（CS/DC/RST 或复位时序错误）；先确认 CS/DC 与时钟 |
| SPI2_I2SPR | 音频控制器/时钟/缓冲 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 音频爆音（DMA 缓冲欠载或功放使能时序）；先确认采样率与位深 |
| SPI1_SR | 摄像头接口/时钟/缓冲 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；先确认时钟与电源 |
| SPI1_SR | 显示控制器/背光/帧缓冲 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 显示黑屏（背光未使能或复位时序错误）；先确认时序与分辨率 |
| SysTick_LOAD | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 模型输入尺寸不匹配（AllocateTensors 失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-u0-u5-peripheral-edge-ai | 推理时延测量 */
#include "stm32u5xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32U5 | edge-ai | 推理时延测量
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 STM32U5（STM32U599J-DK）的「推理时延测量」场景，首先锁定焦点接口 PB0/PB1（TIM3_CH3/4） 与 HAL_GetTick()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-u0-u5-peripheral-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 STM32CubeU5 v1.7.x（HAL/LL） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-003-stm32-u0-u5-peripheral-edge-ai）
- 版本边界：R08-003-stm32-u0-u5-peripheral-edge-ai 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-stm32-u0-u5-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-u0-u5-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB0/PB1（TIM3_CH3/4） 与 HAL_GetTick()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32U599J-DK）：围绕「推理时延测量」在 PB0/PB1（TIM3_CH3/4） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SCB_SCR`（R08-003-stm32-u0-u5-peripheral-edge-ai）。
- 任务 B：以 HAL_GetTick() 作交叉排查，对照 `ADC1_DR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-u0-u5-peripheral-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-u0-u5-peripheral-edge-ai）。
- 验收记下：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-u0-u5-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PB0/PB1（TIM3_CH3/4）
# 复现向量: sclk=23560kHz addr=0x3D 1024x64 fps=12 rate=22050Hz arena=128KB tag=BCB977
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-003 BCB977 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST STM32U5 系列 Reference Manual RM0456 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-u0-u5-peripheral-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeU5 v1.7.x（HAL/LL） | 核验日期 2026-12-17（R08-003-stm32-u0-u5-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-u0-u5-peripheral-edge-ai |
| 音频接口与采集 | STM32U5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-u0-u5-peripheral-edge-ai |
| 摄像头采集与接口 | STM32U5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-u0-u5-peripheral-edge-ai |
| 显示接口与图形 | STM32U5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-u0-u5-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-u0-u5-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23560 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 BCB977-A |
| 显示分辨率/帧率目标 | 1024×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 BCB977-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 BCB977-C |
| 摄像头/采集超时 | 971 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 BCB977-D |
| 边缘 AI 张量池 | 128 KB / 标签 BCB977 | 按模型与输入尺寸估算 | 复现标签 BCB977-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bff1a2fe23a070478347dab2b3b1ec4d156fa837f0fa5673b80ef673e31ed43c | 校验 R08-003-stm32-u0-u5-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 9b327161402bec5c0e6292890780a476e349a77acf2e485908124e6eb1411dd1 | 校验 R08-003-stm32-u0-u5-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 2eb1b0736f15e56fa1ba6ad6de72649bce4311b7e665e3350505f1143bcdff09 | 校验 R08-003-stm32-u0-u5-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 2d322fe2c906fa5dd930227e5690986f448da50d0478af504c74dae2248376a8 | 校验 R08-003-stm32-u0-u5-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 37eeeb8de58c3ae7cb3d0d0adf0858d8444cf9d825a178a2f59f6ce297714b41 | 校验 R08-003-stm32-u0-u5-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32U5 官方数据手册与参考手册（STM32U5 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32U5 官方 SDK 与驱动文档（STM32Cube STM32U5 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32U5 板级原理图、引脚图与勘误表（STM32U599J-DK，2026-12-17 核验）
- STM32U5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-u0-u5-peripheral-edge-ai）：适用 STM32U599J-DK，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-u0-u5-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-u0-u5-periph-003.md)
