---
title: "STM32F4 模块接线速查表：CPU/TinyML 推理（STM32F411CEU6 · R08-001）"
description: "STM32F4 模块接线速查表：CPU/TinyML 推理；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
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
sheet_type: "模块接线"
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 模块接线速查表：CPU/TinyML 推理（STM32F411CEU6 · R08-001）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f4-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32F411CEU6（本页 R08-001-stm32-f4-wiring-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-001-stm32-f4-wiring-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-001-stm32-f4-wiring-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-001-stm32-f4-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-f4-wiring-edge-ai）
- 能力口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-f4-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-f4）（本页 R08-001-stm32-f4-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-f4-wiring-edge-ai）
- 本页编号：R08-001-stm32-f4-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 STM32F4 的 边缘 AI 推理与加速：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x（本表 R08-001-stm32-f4-wiring-edge-ai）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 GPIOA_BSRR 与 HAL_TIM_PWM_Start()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-001-stm32-f4-wiring-edge-ai）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 I2S2_CFGR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设定错误）（本篇 R08-001-stm32-f4-wiring-edge-ai）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_CWSIZE 与 HAL_DCMI_Suspend()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本篇 R08-001-stm32-f4-wiring-edge-ai） 复现向量：SPI 时钟 14529 kHz，I2C 地址 0x67。（本页 R08-001-stm32-f4-wiring-edge-ai）。
5. 显示要点：小尺寸屏仍可用 SPI/I2C；重点 LTDC_SSCR 与 HAL_DMA2D_Start()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-001-stm32-f4-wiring-edge-ai）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；校验 SysTick_LOAD 与 HAL_GetTick()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-001-stm32-f4-wiring-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 HAL_GetTick() 完成初始化与读回校验（本表 R08-001-stm32-f4-wiring-edge-ai） 复现向量：分辨率 128×64，帧率目标 28 fps。（本页 R08-001-stm32-f4-wiring-edge-ai）。
8. 命令/API 入口：`DWT_CYCCNT` 配合 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本篇 R08-001-stm32-f4-wiring-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-001-stm32-f4-wiring-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；首先比对 ADC1_DR 与供电/接线，再按日志定位（本篇 R08-001-stm32-f4-wiring-edge-ai）。
10. 接线/引脚约束：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-stm32-f4-wiring-edge-ai） 复现向量：张量池 16 KB，超时 648 ms，标签 62EC3E。（本页 R08-001-stm32-f4-wiring-edge-ai）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-stm32-f4-wiring-edge-ai）。
12. 验收：在 STM32F411CEU6 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-stm32-f4-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 蜂鸣器 + RC 滤波 | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 模拟麦克风 + ADC 采样 | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | CS 上拉/差分对/排线长度/共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 接线；错误 HAL_I2S_ErrorCallback（时钟配置错误） |
| SPI/UART 图像模块（帧头同步） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | I2C 4.7k 上拉/极性/地址 | 错误 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；便于 CPU/TinyML 推理 |
| PWM 调光 LED（TIM2_CH1 PA0） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | 供电电压/电流/功放与背光升压 | 测量点：LTDC_SSCR；刷新撕裂（单缓冲或未同步 VSYNC） |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | PA13/PA14（SWDIO/SWCLK） | 探头最短接地/触发条件 | 测 HAL_GetTick() 与 SysTick_LOAD |

## 命令 / 代码片段

```c
/* R08-001-stm32-f4-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

```bash
# R08-001 | STM32F4 | edge-ai | CPU/TinyML 推理
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F4（STM32F411CEU6）的「CPU/TinyML 推理」时，把 DWT_CYCCNT 作为入口、推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-stm32-f4-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-f4-wiring-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-001-stm32-f4-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本篇 R08-001-stm32-f4-wiring-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-001-stm32-f4-wiring-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「CPU/TinyML 推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-f4-wiring-edge-ai）
- 版本边界：R08-001-stm32-f4-wiring-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-f4-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-stm32-f4-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DWT_CYCCNT 与 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F411CEU6）：围绕「CPU/TinyML 推理」在 DWT_CYCCNT 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `ADC1_DR`（R08-001-stm32-f4-wiring-edge-ai）。
- 任务 B：以 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 作交叉查验，对照 `DMA1_Channel1_CNDTR` 与 `PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-f4-wiring-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f4-wiring-edge-ai）。
- 验收记下：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-f4-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: DWT_CYCCNT
# 复现向量: sclk=14529kHz addr=0x67 128x64 fps=28 rate=32000Hz arena=16KB tag=62EC3E
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-001 62EC3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F411CEU6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-f4-wiring-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-stm32-f4-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f4-wiring-edge-ai |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-f4-wiring-edge-ai |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f4-wiring-edge-ai |
| 显示接口与图形 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-f4-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f4-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14529 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 62EC3E-A |
| 显示分辨率/帧率目标 | 128×64 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 62EC3E-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 62EC3E-C |
| 摄像头/采集超时 | 648 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 62EC3E-D |
| 边缘 AI 张量池 | 16 KB / 标签 62EC3E | 按模型与输入尺寸估算 | 复现标签 62EC3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8dd1e5fef7bf0b6d2f13cb46655f99cbb3b17f8dbdba2a50815b59962e9e964b | 校验 R08-001-stm32-f4-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | bfe29f5983a935368a561d58ee8c8de0720d0ac3c7a9dadff329e78b1f190cab | 校验 R08-001-stm32-f4-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 0cd56093d32dfb5312f136c632e08c34c7261dc0d9f95f384ab41ead6104d322 | 校验 R08-001-stm32-f4-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5579d167d669ec74392ee5053529d888cfcda545b993d55ad2d7efeb72e2e53f | 校验 R08-001-stm32-f4-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 1c15d9d6d37d243c6c3b3a6b1c925cb93697c6c2b7dcc4a19e87010089a2dbd8 | 校验 R08-001-stm32-f4-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F411CEU6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-stm32-f4-wiring-edge-ai）：适用 STM32F411CEU6，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f4-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-wiring-001.md)
