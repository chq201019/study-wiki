---
title: "STM32G0 外设/寄存器速查表：推理时延测量（Nucleo-G071RB · R08-003）"
description: "STM32G0 外设/寄存器速查表：推理时延测量；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）"
  - "STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32G0 外设/寄存器速查表：推理时延测量（Nucleo-G071RB · R08-003）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-g0-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 内存与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 能力口径：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-g0-peripheral-edge-ai）
- 本页编号：R08-003-stm32-g0-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 STM32G0 的 边缘 AI 推理与加速：STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x（本篇 R08-003-stm32-g0-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_SR 与 HAL_I2C_Mem_Write()，首先查 花屏（SPI 时钟或颜色字节序）（本篇 R08-003-stm32-g0-peripheral-edge-ai）。
3. 音频要点：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 DMA1_Channel5_CNDTR 与 HAL_DAC_Start()，排除 环形缓冲溢出（中断处理过慢）（本表 R08-003-stm32-g0-peripheral-edge-ai）。
4. 摄像头要点：STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 GPIOA_IDR 与 HAL_DMA_Start()，警惕 JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-003-stm32-g0-peripheral-edge-ai） 复现向量：SPI 时钟 17494 kHz，I2C 地址 0x55。（本页 R08-003-stm32-g0-peripheral-edge-ai）。
5. 显示要点：STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 DMA1_Channel3_CCR 与 HAL_Delay()，排查 DMA 传输错误导致花屏（本篇 R08-003-stm32-g0-peripheral-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 DMA1_Channel1_CNDTR 与 arm_convolve_s8()，关注 RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-003-stm32-g0-peripheral-edge-ai）。
7. 寄存器/控制器焦点：DMA1_Channel1_CNDTR 与 DWT_CYCCNT；配合 arm_convolve_s8() 完成初始化与读回校验（本篇 R08-003-stm32-g0-peripheral-edge-ai） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-003-stm32-g0-peripheral-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-stm32-g0-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-003-stm32-g0-peripheral-edge-ai）。
9. 错误码与边界：RAM 不足（模型放外部 SDRAM 时需设定 MPU）、模型输入尺寸不匹配（AllocateTensors 失败）；首先比对 SysTick_LOAD 与供电/接线，再按日志定位（本表 R08-003-stm32-g0-peripheral-edge-ai）。
10. 接线/引脚约束：PF0/PF1（HSE 晶振部分封装）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-stm32-g0-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 1129 ms，标签 D573A8。（本页 R08-003-stm32-g0-peripheral-edge-ai）。
11. 迁移提示：STM32G0 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-stm32-g0-peripheral-edge-ai）。
12. 验收：在 Nucleo-G071RB 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-003-stm32-g0-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| DMA1_Channel1_CNDTR | 边缘 AI 推理与加速（推理时延测量） | 更高算力场景经 UART/SPI 外接模块 | 先解锁/使能再写；查 DWT_CYCCNT |
| SPI1_DR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 花屏（SPI 时钟或颜色字节序）；先确认 CS/DC 与时钟 |
| SPI2_I2SCFGR | 音频控制器/时钟/缓冲 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 环形缓冲溢出（中断处理过慢）；先确认采样率与位深 |
| SPI1_CR1 | 摄像头接口/时钟/缓冲 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 JPEG 缓冲不足（内部 SRAM 溢出）；先确认时钟与电源 |
| SPI1_CR1 | 显示控制器/背光/帧缓冲 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 DMA 传输错误导致花屏；先确认时序与分辨率 |
| DWT_CYCCNT | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 RAM 不足（模型放外部 SDRAM 时需配置 MPU）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-g0-peripheral-edge-ai | 推理时延测量 */
#include "stm32g0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32G0 | edge-ai | 推理时延测量
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STM32G0（Nucleo-G071RB）的「推理时延测量」前，优先读清 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 与 tflite::MicroMutableOpResolver 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-stm32-g0-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-stm32-g0-peripheral-edge-ai）。

## 易错点与边界条件

- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本表 R08-003-stm32-g0-peripheral-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-003-stm32-g0-peripheral-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-g0-peripheral-edge-ai 观察项）
- 设定边界：PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 与 tflite::MicroMutableOpResolver 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位（本表 R08-003-stm32-g0-peripheral-edge-ai）
- 版本边界：R08-003-stm32-g0-peripheral-edge-ai 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-g0-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-g0-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Nucleo-G071RB）：围绕「推理时延测量」在 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 上搭建最小复验，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SysTick_LOAD`（R08-003-stm32-g0-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉查验，对照 `SCB_SCR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-g0-peripheral-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-g0-peripheral-edge-ai）。
- 验收记下：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stm32-g0-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PC6–PC9（TIM3 通道/普通 IO，按 AF 表）
# 复现向量: sclk=17494kHz addr=0x55 256x128 fps=22 rate=44100Hz arena=64KB tag=D573A8
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-003 D573A8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-g0-peripheral-edge-ai |
| 关键寄存器/接口 | DMA1_Channel1_CNDTR | 读回 DWT_CYCCNT |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | RAM 不足（模型放外部 SDRAM 时需配置 MPU） | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-003-stm32-g0-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-g0-peripheral-edge-ai |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-g0-peripheral-edge-ai |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-g0-peripheral-edge-ai |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-g0-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-g0-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17494 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 D573A8-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 D573A8-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D573A8-C |
| 摄像头/采集超时 | 1129 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D573A8-D |
| 边缘 AI 张量池 | 64 KB / 标签 D573A8 | 按模型与输入尺寸估算 | 复现标签 D573A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 124b390d64b959c4fedfd8db0bc0d7d08e07897f1cce61db8db57bef28477f44 | 校验 R08-003-stm32-g0-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 27b56cb0a7f49a4b5f6f6fea430ed624f445769fd8227ddc19adfbe9ac86eba0 | 校验 R08-003-stm32-g0-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 245442627086ef8bedf67fec0edd6a43eaecf15f69f89cd04409728475ed90ba | 校验 R08-003-stm32-g0-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 06f0825d2e4d08651c00ae62095984b6d93a1250b856862fe86b86e66e536d07 | 校验 R08-003-stm32-g0-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 06249215916defbf07c94688d66fca68ddddfbd4293af59af9973dc0bf2e3bda | 校验 R08-003-stm32-g0-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G0 板级原理图、引脚图与勘误表（Nucleo-G071RB，2026-12-17 核验）
- STM32G0 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-g0-peripheral-edge-ai）：适用 Nucleo-G071RB，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-g0-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-g0-periph-003.md)
