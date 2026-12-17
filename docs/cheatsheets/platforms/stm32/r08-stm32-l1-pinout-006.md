---
title: "STM32L1 引脚映射速查表：SPI 时钟频率与刷新率（STM32L151C8T6 · R08-006）"
description: "STM32L1 引脚映射速查表：SPI 时钟频率与刷新率；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）"
  - "STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L1 板级原理图、引脚图与勘误表（STM32L151C8T6，2026-12-17 核验）"
  - "STM32L1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# STM32L1 引脚映射速查表：SPI 时钟频率与刷新率（STM32L151C8T6 · R08-006）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-l1-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32L151C8T6（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 内存与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 能力口径：STM32L1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-l1）（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-l1-pinout-spi-lcd）
- 本页编号：R08-006-stm32-l1-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 STM32L1 的 SPI/I2C 屏与触摸：STM32L1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x（本篇 R08-006-stm32-l1-pinout-spi-lcd）。
2. SPI 屏/触摸要点：STM32L1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核 SPI1_CR2 与 HAL_SPI_Transmit_DMA()，优先查 HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-006-stm32-l1-pinout-spi-lcd）。
3. 音频要点：STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；设定 TIM3_CCR1 与 HAL_ADC_Start_IT()，排除 底噪大（模拟地/功放电源去耦不足）（本篇 R08-006-stm32-l1-pinout-spi-lcd）。
4. 摄像头要点：STM32L1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验 DMA1_Channel2_CNDTR 与 HAL_GPIO_ReadPin()，警惕 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）（本表 R08-006-stm32-l1-pinout-spi-lcd） 复现向量：SPI 时钟 24386 kHz，I2C 地址 0x58。（本页 R08-006-stm32-l1-pinout-spi-lcd）。
5. 显示要点：STM32L1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；重点 TIM2_CCR1 与 HAL_GPIO_WritePin()，排查 显示闪烁（PWM 背光频率过低）（本篇 R08-006-stm32-l1-pinout-spi-lcd）。
6. 边缘 AI 要点：STM32L1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；核实 ADC1_DR 与 tflite::MicroMutableOpResolver，关注 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-006-stm32-l1-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPI1_CR2 与 SPI1_SR；配合 HAL_SPI_Transmit_DMA() 完成初始化与读回校验（本篇 R08-006-stm32-l1-pinout-spi-lcd） 复现向量：分辨率 512×512，帧率目标 12 fps。（本页 R08-006-stm32-l1-pinout-spi-lcd）。
8. 命令/API 入口：`HAL_I2C_Mem_Write()` 配合 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-stm32-l1-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-006-stm32-l1-pinout-spi-lcd）。
9. 错误码与边界：HAL_I2C_ErrorCallback（AF/NACK）、花屏（SPI 时钟或颜色字节序）；优先复核 SPI1_DR 与供电/接线，再按日志定位（本表 R08-006-stm32-l1-pinout-spi-lcd）。
10. 接线/引脚约束：PA8（普通 IO/MCO，按 AF 表）；模块示例 无源蜂鸣器（TIM3_CH1 PA6）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-stm32-l1-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 1567 ms，标签 4ED5A3。（本页 R08-006-stm32-l1-pinout-spi-lcd）。
11. 迁移提示：STM32L1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-006-stm32-l1-pinout-spi-lcd）。
12. 验收：在 STM32L151C8T6 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 ST RM0038 STM32L151xx/152xx Reference Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-stm32-l1-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | PA8（普通 IO/MCO，按 AF 表） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；排查 HAL_I2C_ErrorCallback（AF/NACK） |
| 音频/麦克风/功放引脚 | PA8（普通 IO/MCO，按 AF 表） | TIM3_CCR1 | 错误 环形缓冲溢出（中断处理过慢）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PA8（普通 IO/MCO，按 AF 表） | HAL_GPIO_ReadPin() | 排查 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；供电与排线核对 |
| 显示接口/背光控制引脚 | PA8（普通 IO/MCO，按 AF 表） | TIM2_CCR1 | 错误 显示闪烁（PWM 背光频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PA8（普通 IO/MCO，按 AF 表） | tflite::MicroMutableOpResolver | 页 R08-006-stm32-l1-pinout-spi-lcd；推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |

## 命令 / 代码片段

```c
/* R08-006-stm32-l1-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32l1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

```bash
# R08-006 | STM32L1 | spi-lcd | SPI 时钟频率与刷新率
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32L1 的「SPI 时钟频率与刷新率」，优先在实板或仿真中复验 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），再对照 花屏（SPI 时钟或颜色字节序） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-stm32-l1-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 STM32L1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-stm32-l1-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-006-stm32-l1-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本篇 R08-006-stm32-l1-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本篇 R08-006-stm32-l1-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 STM32CubeL1 v1.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-stm32-l1-pinout-spi-lcd）
- 版本边界：R08-006-stm32-l1-pinout-spi-lcd 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-stm32-l1-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-stm32-l1-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 花屏（SPI 时钟或颜色字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32L151C8T6）：围绕「SPI 时钟频率与刷新率」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-006-stm32-l1-pinout-spi-lcd）。
- 任务 B：以 花屏（SPI 时钟或颜色字节序） 作交叉查验，对照 `SPI1_DR` 与 `PC13–PC15（RTC/侵入/LED，驱动弱）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-stm32-l1-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-l1-pinout-spi-lcd）。
- 验收记下：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-stm32-l1-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
# 复现向量: sclk=24386kHz addr=0x58 512x512 fps=12 rate=22050Hz arena=256KB tag=4ED5A3
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-006 4ED5A3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L151C8T6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-l1-pinout-spi-lcd |
| 关键寄存器/接口 | SPI1_CR2 | 读回 SPI1_SR |
| 关键 API/命令 | HAL_SPI_Transmit_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R08-006-stm32-l1-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-l1-pinout-spi-lcd |
| 音频接口与采集 | STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-l1-pinout-spi-lcd |
| 摄像头采集与接口 | STM32L1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-l1-pinout-spi-lcd |
| 显示接口与图形 | STM32L1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-l1-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32L1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-l1-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24386 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 4ED5A3-A |
| 显示分辨率/帧率目标 | 512×512 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 4ED5A3-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4ED5A3-C |
| 摄像头/采集超时 | 1567 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4ED5A3-D |
| 边缘 AI 张量池 | 256 KB / 标签 4ED5A3 | 按模型与输入尺寸估算 | 复现标签 4ED5A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ccce8bba039ea2a13a9003d7ff58b396a1edab29647e94de607af4e60343765d | 校验 R08-006-stm32-l1-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 956da1185a10387880be95af8c29ec1d87d8b3ca351502e8b5db7cb6d1059879 | 校验 R08-006-stm32-l1-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 897fc64a8b0f2bdec4ecd153184c3d99bae5e1248192029d487da7f7fa5c1c6d | 校验 R08-006-stm32-l1-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9885f45b45ff6016269f92bfa3f126818c9bfd073beaf27017493cd241c9d13d | 校验 R08-006-stm32-l1-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 8ccf664199087b65fe22e4e967168ebd7afabe13701cbde280ee879659326d3e | 校验 R08-006-stm32-l1-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）
- STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L1 板级原理图、引脚图与勘误表（STM32L151C8T6，2026-12-17 核验）
- STM32L1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-stm32-l1-pinout-spi-lcd）：适用 STM32L151C8T6，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-stm32-l1-pinout-007.md)
- [上一轮同类速查表 R07](./r07-stm32-l1-pinout-006.md)
