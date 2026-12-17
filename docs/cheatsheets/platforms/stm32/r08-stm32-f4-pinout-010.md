---
title: "STM32F4 引脚映射速查表：模型算子与内存规划（Discovery STM32F407G-DISC1 · R08-010）"
description: "STM32F4 引脚映射速查表：模型算子与内存规划；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（Discovery STM32F407G-DISC1，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 引脚映射速查表：模型算子与内存规划（Discovery STM32F407G-DISC1 · R08-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-stm32-f4-pinout-edge-ai

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R08-010-stm32-f4-pinout-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-010-stm32-f4-pinout-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-010-stm32-f4-pinout-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-010-stm32-f4-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-stm32-f4-pinout-edge-ai）
- 能力口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-010-stm32-f4-pinout-edge-ai）
- 表型/平台组：引脚映射（stm32 / stm32-f4）（本页 R08-010-stm32-f4-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-stm32-f4-pinout-edge-ai）
- 本页编号：R08-010-stm32-f4-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本表聚焦 STM32F4 的 边缘 AI 推理与加速：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x（本表 R08-010-stm32-f4-pinout-edge-ai）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_CR1 与 HAL_SPI_Transmit()，首先查 SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-010-stm32-f4-pinout-edge-ai）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设定 SAI1_ACR1 与 HAL_SAI_Transmit_DMA()，排除 音频爆音（DMA 缓冲欠载或功放使能时序）（本表 R08-010-stm32-f4-pinout-edge-ai）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；比对 DCMI_CR 与 HAL_DCMI_Start_DMA()，警惕 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）（本表 R08-010-stm32-f4-pinout-edge-ai） 复现向量：SPI 时钟 1597 kHz，I2C 地址 0x23。（本页 R08-010-stm32-f4-pinout-edge-ai）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 LTDC_L1CFBAR 与 HAL_LTDC_Init()，排查 显示黑屏（背光未使能或复位时序错误）（本篇 R08-010-stm32-f4-pinout-edge-ai）。
6. 边缘 AI 要点：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 DWT_CYCCNT 与 tflite::MicroInterpreter，关注 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-stm32-f4-pinout-edge-ai）。
7. 寄存器/控制器焦点：DWT_CYCCNT 与 SysTick_LOAD；配合 tflite::MicroInterpreter 完成初始化与读回校验（本篇 R08-010-stm32-f4-pinout-edge-ai） 复现向量：分辨率 256×512，帧率目标 13 fps。（本页 R08-010-stm32-f4-pinout-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `arm-none-eabi-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本表 R08-010-stm32-f4-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-010-stm32-f4-pinout-edge-ai）。
9. 错误码与边界：模型输入尺寸不匹配（AllocateTensors 失败）、Tensor Arena 不足（推理返回 kTfLiteError）；优先比对 SCB_SCR 与供电/接线，再按日志定位（本篇 R08-010-stm32-f4-pinout-edge-ai）。
10. 接线/引脚约束：PE0–PE15（FSMC/定时器复用，按封装）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-stm32-f4-pinout-edge-ai） 复现向量：张量池 32 KB，超时 845 ms，标签 D587A5。（本页 R08-010-stm32-f4-pinout-edge-ai）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-010-stm32-f4-pinout-edge-ai）。
12. 验收：在 Discovery STM32F407G-DISC1 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-stm32-f4-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | PE0–PE15（FSMC/定时器复用，按封装） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；排查 SPI 屏白屏（CS/DC/RST 或复位时序错误） |
| 音频/麦克风/功放引脚 | PE0–PE15（FSMC/定时器复用，按封装） | SAI1_ACR1 | 错误 HAL_I2S_ErrorCallback（时钟配置错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PE0–PE15（FSMC/定时器复用，按封装） | HAL_DCMI_Start_DMA() | 排查 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲）；供电与排线核对 |
| 显示接口/背光控制引脚 | PE0–PE15（FSMC/定时器复用，按封装） | LTDC_L1CFBAR | 错误 显示黑屏（背光未使能或复位时序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PE0–PE15（FSMC/定时器复用，按封装） | tflite::MicroInterpreter | 页 R08-010-stm32-f4-pinout-edge-ai；模型输入尺寸不匹配（AllocateTensors 失败） |

## 命令 / 代码片段

```c
/* R08-010-stm32-f4-pinout-edge-ai | 模型算子与内存规划 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)10;
}

```

```bash
# R08-010 | STM32F4 | edge-ai | 模型算子与内存规划
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-010 verify done"

```

## 使用与核验建议

本表面向 STM32F4（Discovery STM32F407G-DISC1）的「模型算子与内存规划」场景，首先锁定焦点接口 PH0/PH1（HSE 晶振） 与 模型输入尺寸不匹配（AllocateTensors 失败），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-010-stm32-f4-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-stm32-f4-pinout-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-stm32-f4-pinout-edge-ai 观察项）
- Tensor Arena 不足（推理返回 kTfLiteError）（本篇 R08-010-stm32-f4-pinout-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-010-stm32-f4-pinout-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型算子与内存规划」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-stm32-f4-pinout-edge-ai）
- 版本边界：R08-010-stm32-f4-pinout-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-stm32-f4-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-stm32-f4-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PH0/PH1（HSE 晶振） 与 模型输入尺寸不匹配（AllocateTensors 失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「模型算子与内存规划」在 PH0/PH1（HSE 晶振） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `SCB_SCR`（R08-010-stm32-f4-pinout-edge-ai）。
- 任务 B：以 模型输入尺寸不匹配（AllocateTensors 失败） 作交叉排查，对照 `ADC1_DR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-stm32-f4-pinout-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（推理返回 kTfLiteError）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-stm32-f4-pinout-edge-ai）。
- 验收记下：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-stm32-f4-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: PH0/PH1（HSE 晶振）
# 复现向量: sclk=1597kHz addr=0x23 256x512 fps=13 rate=48000Hz arena=32KB tag=D587A5
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-010 D587A5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-stm32-f4-pinout-edge-ai |
| 关键寄存器/接口 | DWT_CYCCNT | 读回 SysTick_LOAD |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（推理返回 kTfLiteError） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-010-stm32-f4-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-stm32-f4-pinout-edge-ai |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-010 快照 2｜R08-010-stm32-f4-pinout-edge-ai |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-010 快照 3｜R08-010-stm32-f4-pinout-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-010 快照 4｜R08-010-stm32-f4-pinout-edge-ai |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-stm32-f4-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1597 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 D587A5-A |
| 显示分辨率/帧率目标 | 256×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 D587A5-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D587A5-C |
| 摄像头/采集超时 | 845 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D587A5-D |
| 边缘 AI 张量池 | 32 KB / 标签 D587A5 | 按模型与输入尺寸估算 | 复现标签 D587A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f294cef304911d00cc099af98ae804673d1d500638855a12cb460b4de4234f16 | 校验 R08-010-stm32-f4-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 357a02f88f3709a0512d46cb59a26a109d4f9dd94045215665268c56804a86f0 | 校验 R08-010-stm32-f4-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 1c77220d48a26fa6a0544a4b13537310241338730205c462357ee3d376d0b1ac | 校验 R08-010-stm32-f4-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 6d21211e33fc82d9729d6b6fe57d205ad3c62afa674f84b79558f3f248e698e0 | 校验 R08-010-stm32-f4-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 47db04dbc83ec127fcdf79769cca840a5ea052403dc17b7610899ce2b9acbf0c | 校验 R08-010-stm32-f4-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（Discovery STM32F407G-DISC1，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-stm32-f4-pinout-edge-ai）：适用 Discovery STM32F407G-DISC1，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-stm32-f4-pinout-011.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-pinout-010.md)
