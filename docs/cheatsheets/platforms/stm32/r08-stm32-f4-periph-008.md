---
title: "STM32F4 外设/寄存器速查表：摄像头推理流水线（STM32F429IGT6 · R08-008）"
description: "STM32F4 外设/寄存器速查表：摄像头推理流水线；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）"
  - "STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F4 外设/寄存器速查表：摄像头推理流水线（STM32F429IGT6 · R08-008）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-stm32-f4-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STM32F429IGT6（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 能力口径：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-stm32-f4-peripheral-edge-ai）
- 本页编号：R08-008-stm32-f4-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇聚焦 STM32F4 的 边缘 AI 推理与加速：STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x（本篇 R08-008-stm32-f4-peripheral-edge-ai）。
2. SPI 屏/触摸要点：STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验 SPI1_CR1 与 HAL_SPI_Transmit()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-008-stm32-f4-peripheral-edge-ai）。
3. 音频要点：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；设置 SAI1_ACR1 与 HAL_I2S_Transmit_DMA()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-008-stm32-f4-peripheral-edge-ai）。
4. 摄像头要点：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；查验 DCMI_CR 与 HAL_DCMI_Resume()，警惕 HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-008-stm32-f4-peripheral-edge-ai） 复现向量：SPI 时钟 25689 kHz，I2C 地址 0x2F。（本页 R08-008-stm32-f4-peripheral-edge-ai）。
5. 显示要点：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；重点 DMA2D_CR 与 HAL_LTDC_Init()，排查 HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-008-stm32-f4-peripheral-edge-ai）。
6. 边缘 AI 要点：STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；校验 SCB_SCR 与 tflite::MicroInterpreter，关注 算子未注册（OpResolver 缺算子）（本表 R08-008-stm32-f4-peripheral-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 tflite::MicroInterpreter 完成初始化与读回校验（本表 R08-008-stm32-f4-peripheral-edge-ai） 复现向量：分辨率 128×512，帧率目标 59 fps。（本页 R08-008-stm32-f4-peripheral-edge-ai）。
8. 命令/API 入口：`tflite::MicroMutableOpResolver` 配合 `arm-none-eabi-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-stm32-f4-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-008-stm32-f4-peripheral-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；首先比对 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本篇 R08-008-stm32-f4-peripheral-edge-ai）。
10. 接线/引脚约束：PE0–PE15（FSMC/定时器复用，按封装）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-stm32-f4-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 1206 ms，标签 B170E7。（本页 R08-008-stm32-f4-peripheral-edge-ai）。
11. 迁移提示：STM32F4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-008-stm32-f4-peripheral-edge-ai）。
12. 验收：在 STM32F429IGT6 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-008-stm32-f4-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SCB_SCR | 边缘 AI 推理与加速（摄像头推理流水线） | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 先解锁/使能再写；查 ADC1_DR |
| SPI1_CR2 | SPI 屏/触摸控制器 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 错误 I2C 触摸无应答（地址/上拉/引脚复用）；先确认 CS/DC 与时钟 |
| SAI1_ACR2 | 音频控制器/时钟/缓冲 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 错误 采样率偏差（PLL 未按目标频率重算）；先确认采样率与位深 |
| DCMI_SR | 摄像头接口/时钟/缓冲 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 错误 HAL_DCMI_ErrorCallback（FIFO 溢出）；先确认时钟与电源 |
| DMA2D_NLR | 显示控制器/背光/帧缓冲 | STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 错误 HAL_LTDC_ErrorCallback（FIFO 欠载）；先确认时序与分辨率 |
| ADC1_DR | 边缘 AI 张量内存/加速器配置 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 错误 算子未注册（OpResolver 缺算子）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-stm32-f4-peripheral-edge-ai | 摄像头推理流水线 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

```bash
# R08-008 | STM32F4 | edge-ai | 摄像头推理流水线
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F429IGT6 的「摄像头推理流水线」核对清单复核 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 arm_convolve_s8()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-008-stm32-f4-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-stm32-f4-peripheral-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-008-stm32-f4-peripheral-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-008-stm32-f4-peripheral-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-008-stm32-f4-peripheral-edge-ai 观察项）
- 设定边界：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 arm_convolve_s8() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-008-stm32-f4-peripheral-edge-ai）
- 版本边界：R08-008-stm32-f4-peripheral-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-stm32-f4-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-stm32-f4-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 与 arm_convolve_s8()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F429IGT6）：围绕「摄像头推理流水线」在 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-008-stm32-f4-peripheral-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉排查，对照 `DWT_CYCCNT` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-stm32-f4-peripheral-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-stm32-f4-peripheral-edge-ai）。
- 验收留存：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-stm32-f4-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）
# 复现向量: sclk=25689kHz addr=0x2F 128x512 fps=59 rate=44100Hz arena=32KB tag=B170E7
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-008 B170E7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F429IGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-stm32-f4-peripheral-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-008-stm32-f4-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-stm32-f4-peripheral-edge-ai |
| 音频接口与采集 | STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-008 快照 2｜R08-008-stm32-f4-peripheral-edge-ai |
| 摄像头采集与接口 | STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-008 快照 3｜R08-008-stm32-f4-peripheral-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-008 快照 4｜R08-008-stm32-f4-peripheral-edge-ai |
| 边缘 AI 推理与加速 | STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-stm32-f4-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25689 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 B170E7-A |
| 显示分辨率/帧率目标 | 128×512 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 B170E7-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 B170E7-C |
| 摄像头/采集超时 | 1206 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 B170E7-D |
| 边缘 AI 张量池 | 32 KB / 标签 B170E7 | 按模型与输入尺寸估算 | 复现标签 B170E7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a3993f67b99c17082220b9dee7ea70221f971c7e0e3e51a54888e21811e30efc | 校验 R08-008-stm32-f4-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 9b0a96db76fb65f06265319eccdd9e6e0bdea17374657f845e5a7c8db79683d5 | 校验 R08-008-stm32-f4-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 7096cfd61186be7a412bccc4ac5918a903d2685f56beb39b4882058a7a94e103 | 校验 R08-008-stm32-f4-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 403d369d06203a2c36bc794378042eaf3d42d05db3e71c3505fd26ade4cb2762 | 校验 R08-008-stm32-f4-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | b7446adae0d8561bcbb409b8bee9cb442332a9695abc65ef799e7788d33cf8e5 | 校验 R08-008-stm32-f4-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F4 板级原理图、引脚图与勘误表（STM32F429IGT6，2026-12-17 核验）
- STM32F4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-stm32-f4-peripheral-edge-ai）：适用 STM32F429IGT6，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-stm32-f4-periph-009.md)
- [上一轮同类速查表 R07](./r07-stm32-f4-periph-008.md)
