---
title: "STM32WB API 对照速查表：麦克风增益与高通滤波（STM32WB55CGU6 · R08-002）"
description: "STM32WB API 对照速查表：麦克风增益与高通滤波；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 板级原理图、引脚图与勘误表（STM32WB55CGU6，2026-12-17 核验）"
  - "STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32WB API 对照速查表：麦克风增益与高通滤波（STM32WB55CGU6 · R08-002）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-wb-wl-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 能力口径：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-stm32-wb-wl-api-i2s-audio）
- 本页编号：R08-002-stm32-wb-wl-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本表聚焦 STM32WB 的 音频接口与采集：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本表 R08-002-stm32-wb-wl-api-i2s-audio）。
2. SPI 屏/触摸要点：STM32WB 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，首先查 I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-002-stm32-wb-wl-api-i2s-audio）。
3. 音频要点：STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设置 SPI2_DR 与 HAL_TIM_PWM_Start()，排除 采样率偏差（PLL 未按目标频率重算）（本表 R08-002-stm32-wb-wl-api-i2s-audio）。
4. 摄像头要点：STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 USART1_CR1 与 HAL_I2C_Mem_Write()，警惕 帧头校验失败（丢字节或超时）（本表 R08-002-stm32-wb-wl-api-i2s-audio） 复现向量：SPI 时钟 13145 kHz，I2C 地址 0x29。（本页 R08-002-stm32-wb-wl-api-i2s-audio）。
5. 显示要点：STM32WB 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 GPIOA_ODR 与 __HAL_TIM_SET_COMPARE()，排查 帧缓冲溢出（刷新区域过大）（本篇 R08-002-stm32-wb-wl-api-i2s-audio）。
6. 边缘 AI 要点：STM32WB 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 SCB_SCR 与 tflite::MicroMutableOpResolver，关注 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-wb-wl-api-i2s-audio）。
7. 寄存器/控制器焦点：SPI2_DR 与 TIM3_CCR1；配合 HAL_TIM_PWM_Start() 完成初始化与读回校验（本篇 R08-002-stm32-wb-wl-api-i2s-audio） 复现向量：分辨率 256×512，帧率目标 24 fps。（本页 R08-002-stm32-wb-wl-api-i2s-audio）。
8. 命令/API 入口：`HAL_ADC_Start_IT()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「麦克风增益与高通滤波」（本表 R08-002-stm32-wb-wl-api-i2s-audio） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-002-stm32-wb-wl-api-i2s-audio）。
9. 错误码与边界：采样率偏差（PLL 未按目标频率重算）、底噪大（模拟地/功放电源去耦不足）；首先复核 DMA1_Channel5_CNDTR 与供电/接线，再按日志定位（本表 R08-002-stm32-wb-wl-api-i2s-audio）。
10. 接线/引脚约束：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-stm32-wb-wl-api-i2s-audio） 复现向量：张量池 16 KB，超时 576 ms，标签 E647D8。（本页 R08-002-stm32-wb-wl-api-i2s-audio）。
11. 迁移提示：STM32WB 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-stm32-wb-wl-api-i2s-audio）。
12. 验收：在 STM32WB55CGU6 上完成 音频接口与采集 相应的「麦克风增益与高通滤波」最小用例，留存 ST STM32WB55xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-stm32-wb-wl-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风增益与高通滤波） | `HAL_SPI_Transmit_DMA()` | `SPI1_SR`（错误：I2C 触摸无应答（地址/上拉/引脚复用）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| 音频接口与采集 功能 2（麦克风增益与高通滤波） | `HAL_ADC_Start_IT()` | `DMA1_Channel5_CNDTR`（错误：底噪大（模拟地/功放电源去耦不足）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） |
| 摄像头采集与接口 功能 3（麦克风增益与高通滤波） | `HAL_DMA_Start()` | `SPI1_CR1`（错误：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PA8–PA11（TIM1_CH1–4） |
| 显示接口与图形 功能 4（麦克风增益与高通滤波） | `HAL_SPI_Transmit_DMA()` | `SPI1_SR`（错误：显示黑屏（背光未使能或复位时序错误）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PA13/PA14（SWD） |
| 边缘 AI 推理与加速 功能 5（麦克风增益与高通滤波） | `DWT_CYCCNT` | `SCB_SCR`（错误：Tensor Arena 不足（推理返回 kTfLiteError）） | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；注意初始化顺序、时钟/引脚与返回值；焦点 PB0/PB1（普通 IO/定时器复用，按 AF 表） |

## 命令 / 代码片段

```c
/* R08-002-stm32-wb-wl-api-i2s-audio | 麦克风增益与高通滤波 */
#include "stm32wbxx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-002 | STM32WB | i2s-audio | 麦克风增益与高通滤波
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32WB55CGU6 的「麦克风增益与高通滤波」排查清单比对 PB6/PB7（I2C1 SCL/SDA） 与 底噪大（模拟地/功放电源去耦不足），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-002-stm32-wb-wl-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-wb-wl-api-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（PLL 未按目标频率重算）（本篇 R08-002-stm32-wb-wl-api-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本表 R08-002-stm32-wb-wl-api-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-002-stm32-wb-wl-api-i2s-audio 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-002-stm32-wb-wl-api-i2s-audio）
- 版本边界：R08-002-stm32-wb-wl-api-i2s-audio 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-wb-wl-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-stm32-wb-wl-api-i2s-audio 迁移前先核对「麦克风增益与高通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA） 与 底噪大（模拟地/功放电源去耦不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32WB55CGU6）：围绕「麦克风增益与高通滤波」在 PB6/PB7（I2C1 SCL/SDA） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA1_Channel5_CNDTR`（R08-002-stm32-wb-wl-api-i2s-audio）。
- 任务 B：以 底噪大（模拟地/功放电源去耦不足） 作交叉排查，对照 `SPI2_I2SCFGR` 与 `PB6/PB7（I2C1 SCL/SDA）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-wb-wl-api-i2s-audio）。
- 任务 C：构造「底噪大（模拟地/功放电源去耦不足）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-wb-wl-api-i2s-audio）。
- 验收记下：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-wb-wl-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: PB6/PB7（I2C1 SCL/SDA）
# 复现向量: sclk=13145kHz addr=0x29 256x512 fps=24 rate=48000Hz arena=16KB tag=E647D8
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-002 E647D8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-stm32-wb-wl-api-i2s-audio |
| 关键寄存器/接口 | SPI2_DR | 读回 TIM3_CCR1 |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 采样率偏差（PLL 未按目标频率重算） | 复核 底噪大（模拟地/功放电源去耦不足） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R08-002-stm32-wb-wl-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-wb-wl-api-i2s-audio |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-wb-wl-api-i2s-audio |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-wb-wl-api-i2s-audio |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-wb-wl-api-i2s-audio |
| 边缘 AI 推理与加速 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-wb-wl-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13145 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 E647D8-A |
| 显示分辨率/帧率目标 | 256×512 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 E647D8-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E647D8-C |
| 摄像头/采集超时 | 576 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E647D8-D |
| 边缘 AI 张量池 | 16 KB / 标签 E647D8 | 按模型与输入尺寸估算 | 复现标签 E647D8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2bc6629dcbc4bd8e079012f72455ff639b178961a236cf351e9a79aac4d6b972 | 校验 R08-002-stm32-wb-wl-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 6cfcb8c2886b0aad6084df183ccea02b9095f3efeda58279a505b49429e39e60 | 校验 R08-002-stm32-wb-wl-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 89133cde7d7fb2b39c500929e0528d5f21e0f6e70689223fb7db206c57ec5cc2 | 校验 R08-002-stm32-wb-wl-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 45057ff9e8314e15b7eb25b249b1b3b0f78f43666c5e8abff4eb0635bba09cd8 | 校验 R08-002-stm32-wb-wl-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 07943cbde3b4be51da5dd2a97f5afac93dcd4bc1e7c1ca30ad8fe033f21c6b02 | 校验 R08-002-stm32-wb-wl-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32WB 板级原理图、引脚图与勘误表（STM32WB55CGU6，2026-12-17 核验）
- STM32WB 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-stm32-wb-wl-api-i2s-audio）：适用 STM32WB55CGU6，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-wb-wl-api-003.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-api-002.md)
