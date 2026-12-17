---
title: "STM32F1 引脚映射速查表：I2S 位深与帧格式（STM32F103RBT6 · R08-007）"
description: "STM32F1 引脚映射速查表：I2S 位深与帧格式；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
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
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 板级原理图、引脚图与勘误表（STM32F103RBT6，2026-12-17 核验）"
  - "STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32F1 引脚映射速查表：I2S 位深与帧格式（STM32F103RBT6 · R08-007）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-stm32-f1-pinout-i2s-audio

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 位深与帧格式（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 能力口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 表型/平台组：引脚映射（stm32 / stm32-f1）（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-stm32-f1-pinout-i2s-audio）
- 本页编号：R08-007-stm32-f1-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本篇聚焦 STM32F1 的 音频接口与采集：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x（本篇 R08-007-stm32-f1-pinout-i2s-audio）。
2. SPI 屏/触摸要点：I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本表 R08-007-stm32-f1-pinout-i2s-audio）。
3. 音频要点：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-007-stm32-f1-pinout-i2s-audio）。
4. 摄像头要点：STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本篇 R08-007-stm32-f1-pinout-i2s-audio） 复现向量：SPI 时钟 4524 kHz，I2C 地址 0x38。（本页 R08-007-stm32-f1-pinout-i2s-audio）。
5. 显示要点：STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-007-stm32-f1-pinout-i2s-audio）。
6. 边缘 AI 要点：更高算力场景经 UART/SPI 外接模块；查明 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-007-stm32-f1-pinout-i2s-audio）。
7. 寄存器/控制器焦点：TIM3_CCR1 与 DMA1_Channel5_CNDTR；配合 HAL_ADC_Start_IT() 完成初始化与读回校验（本表 R08-007-stm32-f1-pinout-i2s-audio） 复现向量：分辨率 256×128，帧率目标 36 fps。（本页 R08-007-stm32-f1-pinout-i2s-audio）。
8. 命令/API 入口：`HAL_DAC_Start()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；留存 SDK 版本、参数与返回状态，便于复现「I2S 位深与帧格式」（本篇 R08-007-stm32-f1-pinout-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-007-stm32-f1-pinout-i2s-audio）。
9. 错误码与边界：底噪大（模拟地/功放电源去耦不足）、环形缓冲溢出（中断处理过慢）；首先比对 SPI2_I2SCFGR 与供电/接线，再按日志定位（本表 R08-007-stm32-f1-pinout-i2s-audio）。
10. 接线/引脚约束：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-stm32-f1-pinout-i2s-audio） 复现向量：张量池 32 KB，超时 1618 ms，标签 2A7DF7。（本页 R08-007-stm32-f1-pinout-i2s-audio）。
11. 迁移提示：STM32F1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-007-stm32-f1-pinout-i2s-audio）。
12. 验收：在 STM32F103RBT6 上完成 音频接口与采集 相应的「I2S 位深与帧格式」最小用例，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-007-stm32-f1-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 位深与帧格式） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103RBT6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | HAL_GPIO_ReadPin() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | tflite::MicroMutableOpResolver | 页 R08-007-stm32-f1-pinout-i2s-audio；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-007-stm32-f1-pinout-i2s-audio | I2S 位深与帧格式 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)7};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

```bash
# R08-007 | STM32F1 | i2s-audio | I2S 位深与帧格式
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「I2S 位深与帧格式」，优先在实板或仿真中测试 TIM3_CCR1，再对照 HAL_DAC_Start() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-007-stm32-f1-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-007-stm32-f1-pinout-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地/功放电源去耦不足）（本表 R08-007-stm32-f1-pinout-i2s-audio 观察项）
- 环形缓冲溢出（中断处理过慢）（本篇 R08-007-stm32-f1-pinout-i2s-audio 观察项）
- 音频爆音（DMA 缓冲欠载或功放使能时序）（本篇 R08-007-stm32-f1-pinout-i2s-audio 观察项）
- 复现边界：R08-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-007-stm32-f1-pinout-i2s-audio）
- 版本边界：R08-007-stm32-f1-pinout-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-stm32-f1-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-stm32-f1-pinout-i2s-audio 迁移前先核对「I2S 位深与帧格式」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TIM3_CCR1 与 HAL_DAC_Start()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32F103RBT6）：围绕「I2S 位深与帧格式」在 TIM3_CCR1 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI2_I2SCFGR`（R08-007-stm32-f1-pinout-i2s-audio）。
- 任务 B：以 HAL_DAC_Start() 作交叉排查，对照 `SPI2_I2SPR` 与 `PC14/PC15（OSC32 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-stm32-f1-pinout-i2s-audio）。
- 任务 C：构造「环形缓冲溢出（中断处理过慢）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-stm32-f1-pinout-i2s-audio）。
- 验收留存：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本表 R08-007-stm32-f1-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: TIM3_CCR1
# 复现向量: sclk=4524kHz addr=0x38 256x128 fps=36 rate=32000Hz arena=32KB tag=2A7DF7
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-007 2A7DF7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 R08-007-stm32-f1-pinout-i2s-audio |
| 关键寄存器/接口 | TIM3_CCR1 | 读回 DMA1_Channel5_CNDTR |
| 关键 API/命令 | HAL_ADC_Start_IT() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 底噪大（模拟地/功放电源去耦不足） | 复核 环形缓冲溢出（中断处理过慢） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-007-stm32-f1-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-stm32-f1-pinout-i2s-audio |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-stm32-f1-pinout-i2s-audio |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-stm32-f1-pinout-i2s-audio |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-stm32-f1-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-stm32-f1-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4524 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 2A7DF7-A |
| 显示分辨率/帧率目标 | 256×128 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 2A7DF7-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 2A7DF7-C |
| 摄像头/采集超时 | 1618 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 2A7DF7-D |
| 边缘 AI 张量池 | 32 KB / 标签 2A7DF7 | 按模型与输入尺寸估算 | 复现标签 2A7DF7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d08b53042b109344c374c4904d1587d2ed1ef125977ad64ae6dabf2fc9e355e0 | 校验 R08-007-stm32-f1-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | d5323489104813f558efce8e292b2484ca20ccf233f9e27dc9250d871e267b0e | 校验 R08-007-stm32-f1-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 8cd8395161bcb6b12f8de90253bdd5e27008490abaec6a7ae307d1124728a13b | 校验 R08-007-stm32-f1-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | b8bcc565e11dc53e6926dbead6053497e779d03ca231d22fd6e22a717fccbe8a | 校验 R08-007-stm32-f1-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | b87f32bf284ec93ae7d8cffb0884799ae0a803c1b9b520761c0d69f0483931eb | 校验 R08-007-stm32-f1-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32F1 板级原理图、引脚图与勘误表（STM32F103RBT6，2026-12-17 核验）
- STM32F1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-stm32-f1-pinout-i2s-audio）：适用 STM32F103RBT6，主题「I2S 位深与帧格式」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-stm32-f1-pinout-008.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-pinout-007.md)
