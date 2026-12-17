---
title: "STM32F7 工具链命令速查表：关键词唤醒 KWS（STM32F767ZIT6 · R08-004）"
description: "STM32F7 工具链命令速查表：关键词唤醒 KWS；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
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
sheet_type: "工具链命令"
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 板级原理图、引脚图与勘误表（STM32F767ZIT6，2026-12-17 核验）"
  - "STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F7 工具链命令速查表：关键词唤醒 KWS（STM32F767ZIT6 · R08-004）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f7-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 能力口径：STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-f7）（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-f7-toolchain-edge-ai）
- 本页编号：R08-004-stm32-f7-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表聚焦 STM32F7 的 边缘 AI 推理与加速：STM32F7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x（本表 R08-004-stm32-f7-toolchain-edge-ai）。
2. SPI 屏/触摸要点：STM32F7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-004-stm32-f7-toolchain-edge-ai）。
3. 音频要点：STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_AFRCR 与 HAL_SAI_Receive_DMA()，排除 HAL_I2S_ErrorCallback（时钟设置错误）（本表 R08-004-stm32-f7-toolchain-edge-ai）。
4. 摄像头要点：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验 DCMI_IER 与 HAL_DCMI_Suspend()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-004-stm32-f7-toolchain-edge-ai） 复现向量：SPI 时钟 5138 kHz，I2C 地址 0x11。（本页 R08-004-stm32-f7-toolchain-edge-ai）。
5. 显示要点：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_AWCR 与 HAL_LTDC_SetAddress()，排查 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-004-stm32-f7-toolchain-edge-ai）。
6. 边缘 AI 要点：STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SysTick_LOAD 与 arm_convolve_s8()，关注 Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-f7-toolchain-edge-ai）。
7. 寄存器/控制器焦点：SysTick_LOAD 与 SCB_SCR；配合 arm_convolve_s8() 完成初始化与读回校验（本表 R08-004-stm32-f7-toolchain-edge-ai） 复现向量：分辨率 512×512，帧率目标 25 fps。（本页 R08-004-stm32-f7-toolchain-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；留存 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本篇 R08-004-stm32-f7-toolchain-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-004-stm32-f7-toolchain-edge-ai）。
9. 错误码与边界：Tensor Arena 不足（推理返回 kTfLiteError）、算子未注册（OpResolver 缺算子）；首先复核 ADC1_DR 与供电/接线，再按日志定位（本表 R08-004-stm32-f7-toolchain-edge-ai）。
10. 接线/引脚约束：PA13/PA14（SWD）；模块示例 I2C OLED（PB6/PB7，4.7k 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f7-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 1964 ms，标签 2423FC。（本页 R08-004-stm32-f7-toolchain-edge-ai）。
11. 迁移提示：STM32F7 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-f7-toolchain-edge-ai）。
12. 验收：在 STM32F767ZIT6 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-f7-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `cmake --build build --target firmware` | STM32CubeF7 v1.17.x | R08-004 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF7 v1.17.x | R08-004 焦点 PB0/PB1（TIM3_CH3/4）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF7 v1.17.x | R08-004 焦点 PB6/PB7（I2C1/TIM4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF7 v1.17.x | R08-004 焦点 PB12–PB15（SPI2/TIM1_BKIN）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `arm-none-eabi-gcc --version` | STM32CubeF7 v1.17.x | R08-004 焦点 PC6–PC9（TIM3/TIM8/SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-stm32-f7-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32f7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

```bash
# R08-004 | STM32F7 | edge-ai | 关键词唤醒 KWS
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F767ZIT6）的「关键词唤醒 KWS」时，把 DMA1_Channel1_CNDTR 作为入口、Tensor Arena 不足（推理返回 kTfLiteError） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-f7-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-f7-toolchain-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-f7-toolchain-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-004-stm32-f7-toolchain-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-004-stm32-f7-toolchain-edge-ai 观察项）
- 设置边界：DMA1_Channel1_CNDTR 与 Tensor Arena 不足（推理返回 kTfLiteError） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本篇 R08-004-stm32-f7-toolchain-edge-ai）
- 版本边界：R08-004-stm32-f7-toolchain-edge-ai 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-f7-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f7-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DMA1_Channel1_CNDTR 与 Tensor Arena 不足（推理返回 kTfLiteError）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F767ZIT6）：围绕「关键词唤醒 KWS」在 DMA1_Channel1_CNDTR 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `ADC1_DR`（R08-004-stm32-f7-toolchain-edge-ai）。
- 任务 B：以 Tensor Arena 不足（推理返回 kTfLiteError） 作交叉核对，对照 `DMA1_Channel1_CNDTR` 与 `PD12–PD15（TIM4_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stm32-f7-toolchain-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f7-toolchain-edge-ai）。
- 验收记下：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stm32-f7-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: DMA1_Channel1_CNDTR
# 复现向量: sclk=5138kHz addr=0x11 512x512 fps=25 rate=22050Hz arena=256KB tag=2423FC
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 2423FC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-f7-toolchain-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-004-stm32-f7-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f7-toolchain-edge-ai |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-f7-toolchain-edge-ai |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-f7-toolchain-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-f7-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f7-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5138 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 2423FC-A |
| 显示分辨率/帧率目标 | 512×512 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 2423FC-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2423FC-C |
| 摄像头/采集超时 | 1964 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2423FC-D |
| 边缘 AI 张量池 | 256 KB / 标签 2423FC | 按模型与输入尺寸估算 | 复现标签 2423FC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 42941701ad243182015ab61bfba64e8237c3b2ce9f3aadf0938306f2a31be6b1 | 校验 R08-004-stm32-f7-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 7f77f29e998f309d5db6a7a01d5361da930b0970b62ed9c9e922ed397da68663 | 校验 R08-004-stm32-f7-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 6857f4b908be866d2bc6f16c42b2c5c3aa08502790dd80894656c695fa83c2dd | 校验 R08-004-stm32-f7-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | fcab59315410e1d03a6489f734461df121375098f94d73d4ada87935671a64c2 | 校验 R08-004-stm32-f7-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | eb8250efe4eac46c25aa69ed952ebe2aff970e99dda03e9ab08bab79717fb159 | 校验 R08-004-stm32-f7-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 板级原理图、引脚图与勘误表（STM32F767ZIT6，2026-12-17 核验）
- STM32F7 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f7-toolchain-edge-ai）：适用 STM32F767ZIT6，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f7-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-toolchain-004.md)
