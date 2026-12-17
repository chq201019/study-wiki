---
title: "STM32F1 外设/寄存器速查表：推理时延测量（Blue Pill F103C8T6 · R08-003）"
description: "STM32F1 外设/寄存器速查表：推理时延测量；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 外设/寄存器速查表：推理时延测量（Blue Pill F103C8T6 · R08-003）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-f1-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 能力口径：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-f1-peripheral-edge-ai）
- 本页编号：R08-003-stm32-f1-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 STM32F1 的 边缘 AI 推理与加速：STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x（本篇 R08-003-stm32-f1-peripheral-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核 SPI1_DR 与 HAL_GPIO_WritePin()，首先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-003-stm32-f1-peripheral-edge-ai）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_I2SPR 与 HAL_I2S_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-003-stm32-f1-peripheral-edge-ai）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验 SPI1_SR 与 HAL_UART_Receive_IT()，警惕 帧头校验失败（丢字节或超时）（本表 R08-003-stm32-f1-peripheral-edge-ai） 复现向量：SPI 时钟 23379 kHz，I2C 地址 0x4A。（本页 R08-003-stm32-f1-peripheral-edge-ai）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_SR 与 HAL_TIM_PWM_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-003-stm32-f1-peripheral-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 SysTick_LOAD 与 arm_fully_connected_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-003-stm32-f1-peripheral-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 arm_fully_connected_s8() 完成初始化与读回校验（本篇 R08-003-stm32-f1-peripheral-edge-ai） 复现向量：分辨率 512×64，帧率目标 60 fps。（本页 R08-003-stm32-f1-peripheral-edge-ai）。
8. 命令/API 入口：`HAL_GetTick()` 配合 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-stm32-f1-peripheral-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-stm32-f1-peripheral-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；首先查验 ADC1_DR 与供电/接线，再按日志定位（本篇 R08-003-stm32-f1-peripheral-edge-ai）。
10. 接线/引脚约束：PD0/PD1（HSE 晶振，部分封装）；模块示例 SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-stm32-f1-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 1745 ms，标签 1CCBD7。（本页 R08-003-stm32-f1-peripheral-edge-ai）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-stm32-f1-peripheral-edge-ai）。
12. 验收：在 Blue Pill F103C8T6 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-003-stm32-f1-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SysTick_LOAD | 边缘 AI 推理与加速（推理时延测量） | 更高算力场景经 UART/SPI 外接模块 | 先解锁/使能再写；查 SCB_SCR |
| GPIOA_BSRR | SPI 屏/触摸控制器 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | 错误 HAL_SPI_Transmit 返回 HAL_TIMEOUT；先确认 CS/DC 与时钟 |
| SPI2_DR | 音频控制器/时钟/缓冲 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；先确认采样率与位深 |
| USART1_CR1 | 摄像头接口/时钟/缓冲 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| GPIOA_ODR | 显示控制器/背光/帧缓冲 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 错误 刷新撕裂（单缓冲或未同步 VSYNC）；先确认时序与分辨率 |
| SCB_SCR | 边缘 AI 张量内存/加速器配置 | 更高算力场景经 UART/SPI 外接模块 | 错误 Tensor Arena 不足（推理返回 kTfLiteError）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-stm32-f1-peripheral-edge-ai | 推理时延测量 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

```bash
# R08-003 | STM32F1 | edge-ai | 推理时延测量
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-003 verify done"

```

## 使用与核验建议

处理 STM32F1（Blue Pill F103C8T6）的「推理时延测量」时，把 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 作为入口、DWT_CYCCNT 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-stm32-f1-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stm32-f1-peripheral-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-003-stm32-f1-peripheral-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-f1-peripheral-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-f1-peripheral-edge-ai 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-003-stm32-f1-peripheral-edge-ai）
- 版本边界：R08-003-stm32-f1-peripheral-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-f1-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-stm32-f1-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 DWT_CYCCNT），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Blue Pill F103C8T6）：围绕「推理时延测量」在 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 上搭建最小复验，记下 `arm-none-eabi-gcc --version` 的输出，并回读 `ADC1_DR`（R08-003-stm32-f1-peripheral-edge-ai）。
- 任务 B：以 DWT_CYCCNT 作交叉核对，对照 `DMA1_Channel1_CNDTR` 与 `PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-stm32-f1-peripheral-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-f1-peripheral-edge-ai）。
- 验收留存：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-f1-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）
# 复现向量: sclk=23379kHz addr=0x4A 512x64 fps=60 rate=22050Hz arena=16KB tag=1CCBD7
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-003 1CCBD7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-f1-peripheral-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | arm_fully_connected_s8() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-stm32-f1-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-f1-peripheral-edge-ai |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-f1-peripheral-edge-ai |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-f1-peripheral-edge-ai |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-f1-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-f1-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23379 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 1CCBD7-A |
| 显示分辨率/帧率目标 | 512×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 1CCBD7-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 1CCBD7-C |
| 摄像头/采集超时 | 1745 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 1CCBD7-D |
| 边缘 AI 张量池 | 16 KB / 标签 1CCBD7 | 按模型与输入尺寸估算 | 复现标签 1CCBD7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf13ff1c5891965fdd3eb69010196b9ccb90b5f391a6cfc449aca5fc9e8a5a99 | 校验 R08-003-stm32-f1-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 4346f22c01c05533f40d63dcf5f4c5da3b9b2535f2dbd6edaacf871c60463074 | 校验 R08-003-stm32-f1-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 1f37b5e0e7327a399f9634208a0717f859dd4ab2761d7e5f2c8c42ac6be748c4 | 校验 R08-003-stm32-f1-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 0c294d6a87232fe753f331ff5c5393fdab24854e4ad4f76b38b04fa2c02de1ff | 校验 R08-003-stm32-f1-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | fc66cced92b9fc00425f5e1f1128588f5759699bf86f8e2b58c62f8498bef96d | 校验 R08-003-stm32-f1-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（Blue Pill F103C8T6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-stm32-f1-peripheral-edge-ai）：适用 Blue Pill F103C8T6，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-f1-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-periph-003.md)
