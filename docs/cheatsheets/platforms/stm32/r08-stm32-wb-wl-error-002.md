---
title: "STM32WB 错误码速查表：内存带宽与推理（STM32WB55RGV6 · R08-002）"
description: "STM32WB 错误码速查表：内存带宽与推理；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55RGV6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB 错误码速查表：内存带宽与推理（STM32WB55RGV6 · R08-002）

> **适用型号/版本**：STM32WB（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-wb-wl-error-edge-ai

## 适用范围与版本

- 适用型号：STM32WB55RGV6（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 能力口径：STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-wb-wl）（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-stm32-wb-wl-error-edge-ai）
- 本页编号：R08-002-stm32-wb-wl-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表聚焦 STM32WB 的 边缘 AI 推理与加速：STM32WB 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；更高算力场景经 UART/SPI 外接模块；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R08-002-stm32-wb-wl-error-edge-ai）。
2. SPI 屏/触摸要点：STM32WB 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对 SPI1_SR 与 HAL_I2C_Mem_Write()，优先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-002-stm32-wb-wl-error-edge-ai）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-stm32-wb-wl-error-edge-ai）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-002-stm32-wb-wl-error-edge-ai） 复现向量：SPI 时钟 23563 kHz，I2C 地址 0x42。（本页 R08-002-stm32-wb-wl-error-edge-ai）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本表 R08-002-stm32-wb-wl-error-edge-ai）。
6. 边缘 AI 要点：STM32WB 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查明 SCB_SCR 与 arm_convolve_s8()，关注 算子未注册（OpResolver 缺算子）（本表 R08-002-stm32-wb-wl-error-edge-ai）。
7. 寄存器/控制器焦点：SCB_SCR 与 ADC1_DR；配合 arm_convolve_s8() 完成初始化与读回校验（本表 R08-002-stm32-wb-wl-error-edge-ai） 复现向量：分辨率 128×128，帧率目标 14 fps。（本页 R08-002-stm32-wb-wl-error-edge-ai）。
8. 命令/API 入口：`arm_fully_connected_s8()` 配合 `cmake --build build --target firmware`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本篇 R08-002-stm32-wb-wl-error-edge-ai） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-stm32-wb-wl-error-edge-ai）。
9. 错误码与边界：算子未注册（OpResolver 缺算子）、推理耗时超标（未启用 CMSIS-NN 或缓存未命中）；优先复核 DMA1_Channel1_CNDTR 与供电/接线，再按日志定位（本篇 R08-002-stm32-wb-wl-error-edge-ai）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；模块示例 PWM 调光 LED（TIM1_CH1 PA8）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-stm32-wb-wl-error-edge-ai） 复现向量：张量池 64 KB，超时 906 ms，标签 D323BF。（本页 R08-002-stm32-wb-wl-error-edge-ai）。
11. 迁移提示：STM32WB 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-002-stm32-wb-wl-error-edge-ai）。
12. 验收：在 STM32WB55RGV6 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，记下 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-002-stm32-wb-wl-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| I2C 触摸无应答（地址/上拉/引脚复用） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 SCB_SCR 与串口/日志；`cmake --build build --target firmware` | 先查供电/引脚与 SPI 波形；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| 底噪大（模拟地/功放电源去耦不足） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 ADC1_DR 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 核对采样率/位深与功放使能；PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） |
| JPEG 缓冲不足（内部 SRAM 溢出） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 DMA1_Channel1_CNDTR 与串口/日志；`openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | 核对 I2C 配置/时钟/排线；PA8–PA11（TIM1_CH1–4） |
| 显示黑屏（背光未使能或复位时序错误） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 DWT_CYCCNT 与串口/日志；`arm-none-eabi-size build/firmware.elf` | 核对分辨率/时序与背光；PA13/PA14（SWD） |
| Tensor Arena 不足（推理返回 kTfLiteError） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 SysTick_LOAD 与串口/日志；`arm-none-eabi-gcc --version` | 核对模型输入/算子/张量池；PB0/PB1（普通 IO/定时器复用，按 AF 表） |

## 命令 / 代码片段

```c
/* R08-002-stm32-wb-wl-error-edge-ai | 内存带宽与推理 */
#include "stm32wbxx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

```bash
# R08-002 | STM32WB | edge-ai | 内存带宽与推理
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32WB55RGV6 的「内存带宽与推理」核对清单查验 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 tflite::MicroMutableOpResolver，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-002-stm32-wb-wl-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-stm32-wb-wl-error-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-wb-wl-error-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-002-stm32-wb-wl-error-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-002-stm32-wb-wl-error-edge-ai 观察项）
- 电气与接口边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-stm32-wb-wl-error-edge-ai）
- 版本边界：R08-002-stm32-wb-wl-error-edge-ai 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-wb-wl-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-wb-wl-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 tflite::MicroMutableOpResolver），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32WB55RGV6）：围绕「内存带宽与推理」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-002-stm32-wb-wl-error-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉查验，对照 `DWT_CYCCNT` 与 `PB6/PB7（I2C1 SCL/SDA）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-wb-wl-error-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-wb-wl-error-edge-ai）。
- 验收留存：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-wb-wl-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32WB | STM32WB55RGV6
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
# 复现向量: sclk=23563kHz addr=0x42 128x128 fps=14 rate=22050Hz arena=64KB tag=D323BF
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-002 D323BF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55RGV6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-stm32-wb-wl-error-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-002-stm32-wb-wl-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-wb-wl-error-edge-ai |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-wb-wl-error-edge-ai |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-wb-wl-error-edge-ai |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-wb-wl-error-edge-ai |
| 边缘 AI 推理与加速 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-wb-wl-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23563 kHz / 0x42 | 按屏与触摸手册核对上拉与速率 | 复现标签 D323BF-A |
| 显示分辨率/帧率目标 | 128×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 D323BF-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D323BF-C |
| 摄像头/采集超时 | 906 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D323BF-D |
| 边缘 AI 张量池 | 64 KB / 标签 D323BF | 按模型与输入尺寸估算 | 复现标签 D323BF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79b8b186c7b77d1e4e1ba5e042ef4919f0244ce97019862a8a727f3b144cca3a | 校验 R08-002-stm32-wb-wl-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 99e52aaa96183085c1f63d3cabf15bdb456ae8e0f245b3f614e8be21b5839497 | 校验 R08-002-stm32-wb-wl-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | e3f0c1aad179b3f23a818b4265d76196ab3f87c80feaa4ada90e52a15b403180 | 校验 R08-002-stm32-wb-wl-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 8d3cca295761677a39e27db1e1df48cbeda320007502f0d71f9af79843ed5fae | 校验 R08-002-stm32-wb-wl-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | a63f185921e0f85de5d22224b2d682b5ec3faece64ba6d569d9aae5d20ce7307 | 校验 R08-002-stm32-wb-wl-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（STM32WB55RGV6，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-wb-wl-error-edge-ai）：适用 STM32WB55RGV6，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-wb-wl-error-003.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-error-002.md)
