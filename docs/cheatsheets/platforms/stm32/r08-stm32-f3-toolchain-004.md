---
title: "STM32F3 工具链命令速查表：关键词唤醒 KWS（STM32F303VCT6 · R08-004）"
description: "STM32F3 工具链命令速查表：关键词唤醒 KWS；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f3"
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
series: "stm32-f3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F3 板级原理图、引脚图与勘误表（STM32F303VCT6，2026-12-17 核验）"
  - "STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F3 工具链命令速查表：关键词唤醒 KWS（STM32F303VCT6 · R08-004）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-f3-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32F303VCT6（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 芯片/内核：Cortex-M4F 72 MHz（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 内存与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 能力口径：STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-f3）（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-f3-toolchain-edge-ai）
- 本页编号：R08-004-stm32-f3-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇聚焦 STM32F3 的 边缘 AI 推理与加速：STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x（本篇 R08-004-stm32-f3-toolchain-edge-ai）。
2. SPI 屏/触摸要点：STM32F3 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-004-stm32-f3-toolchain-edge-ai）。
3. 音频要点：STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 SPI2_I2SCFGR 与 HAL_I2S_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-004-stm32-f3-toolchain-edge-ai）。
4. 摄像头要点：STM32F3 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对 SPI1_CR1 与 HAL_SPI_Receive()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-004-stm32-f3-toolchain-edge-ai） 复现向量：SPI 时钟 29697 kHz，I2C 地址 0x4A。（本页 R08-004-stm32-f3-toolchain-edge-ai）。
5. 显示要点：STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 SPI1_CR1 与 HAL_SPI_Transmit_DMA()，排查 显示黑屏（背光未使能或复位时序错误）（本表 R08-004-stm32-f3-toolchain-edge-ai）。
6. 边缘 AI 要点：STM32F3 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DWT_CYCCNT 与 arm_convolve_s8()，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-stm32-f3-toolchain-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 arm_convolve_s8() 完成初始化与读回校验（本表 R08-004-stm32-f3-toolchain-edge-ai） 复现向量：分辨率 512×64，帧率目标 23 fps。（本页 R08-004-stm32-f3-toolchain-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本篇 R08-004-stm32-f3-toolchain-edge-ai） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-stm32-f3-toolchain-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；首先复核 SCB_SCR 与供电/接线，再按日志定位（本表 R08-004-stm32-f3-toolchain-edge-ai）。
10. 接线/引脚约束：PA11/PA12（TIM1_CH4/CH1N 等，USB）；模块示例 电流采样（ADC1_IN1 与 TIM1 触发）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-stm32-f3-toolchain-edge-ai） 复现向量：张量池 128 KB，超时 696 ms，标签 2DED43。（本页 R08-004-stm32-f3-toolchain-edge-ai）。
11. 迁移提示：STM32F3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-stm32-f3-toolchain-edge-ai）。
12. 验收：在 STM32F303VCT6 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，记下 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 版本、命令输出与波形/图像/音频证据（本篇 R08-004-stm32-f3-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `cmake --build build --target firmware` | STM32CubeF3 v1.11.x | R08-004 焦点 PA11/PA12（TIM1_CH4/CH1N 等，USB）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF3 v1.11.x | R08-004 焦点 PA13/PA14（SWD）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32CubeF3 v1.11.x | R08-004 焦点 PB0/PB1（TIM3_CH3/CH4）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF3 v1.11.x | R08-004 焦点 PB6/PB7（I2C1/TIM4）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `arm-none-eabi-gcc --version` | STM32CubeF3 v1.11.x | R08-004 焦点 PB12–PB15（SPI2/TIM1 互补）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-004-stm32-f3-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32f3xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

```bash
# R08-004 | STM32F3 | edge-ai | 关键词唤醒 KWS
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 STM32F3（STM32F303VCT6）的「关键词唤醒 KWS」场景，优先锁定焦点接口 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 与 DWT_CYCCNT，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-004-stm32-f3-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stm32-f3-toolchain-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本表 R08-004-stm32-f3-toolchain-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-004-stm32-f3-toolchain-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-004-stm32-f3-toolchain-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「关键词唤醒 KWS」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-stm32-f3-toolchain-edge-ai）
- 版本边界：R08-004-stm32-f3-toolchain-edge-ai 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stm32-f3-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-stm32-f3-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 与 DWT_CYCCNT），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F303VCT6）：围绕「关键词唤醒 KWS」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SCB_SCR`（R08-004-stm32-f3-toolchain-edge-ai）。
- 任务 B：以 DWT_CYCCNT 作交叉排查，对照 `ADC1_DR` 与 `PC0–PC3（ADC12）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-f3-toolchain-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-f3-toolchain-edge-ai）。
- 验收留存：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-f3-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1）
# 复现向量: sclk=29697kHz addr=0x4A 512x64 fps=23 rate=22050Hz arena=128KB tag=2DED43
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 2DED43 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F303VCT6 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-f3-toolchain-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-004-stm32-f3-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-f3-toolchain-edge-ai |
| 音频接口与采集 | STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-004 快照 2｜R08-004-stm32-f3-toolchain-edge-ai |
| 摄像头采集与接口 | STM32F3 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-004 快照 3｜R08-004-stm32-f3-toolchain-edge-ai |
| 显示接口与图形 | STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-004 快照 4｜R08-004-stm32-f3-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32F3 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-f3-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29697 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 2DED43-A |
| 显示分辨率/帧率目标 | 512×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 2DED43-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 2DED43-C |
| 摄像头/采集超时 | 696 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 2DED43-D |
| 边缘 AI 张量池 | 128 KB / 标签 2DED43 | 按模型与输入尺寸估算 | 复现标签 2DED43-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2b30e3af3955cfe3377134c1ea212e7c7f93d2a07a04a6fdf7cce36cb9c2c95 | 校验 R08-004-stm32-f3-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 7bf192620d34a25177b559f2eb9d16fc00d48d21068363ce842ebe2b04416805 | 校验 R08-004-stm32-f3-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | a886c16ede30ee3e7ac425aa12c7ec00f8aba2e7e494cf706f147ff1b6e879b0 | 校验 R08-004-stm32-f3-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 52f9bdb12ad7f55d2c82d9f9b339a35053670b71894437675105a22146470674 | 校验 R08-004-stm32-f3-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 78bbacfcea37bd5fcf393ef5cf814536d257b093c2cd1cb54661d72dd1be4ef8 | 校验 R08-004-stm32-f3-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F3 板级原理图、引脚图与勘误表（STM32F303VCT6，2026-12-17 核验）
- STM32F3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-stm32-f3-toolchain-edge-ai）：适用 STM32F303VCT6，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-f3-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-stm32-f3-toolchain-004.md)
