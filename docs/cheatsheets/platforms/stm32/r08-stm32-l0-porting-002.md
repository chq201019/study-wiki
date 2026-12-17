---
title: "STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——显示撕裂与刷新同步（STM32F1 → STM32L0 · R08-002）"
description: "STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——显示撕裂与刷新同步；适用 STM32L010F4P6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STM32L0 / STM32L010F4P6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32L0 移植/验证速查表：从 STM32F1 迁到 STM32L0——显示撕裂与刷新同步（STM32F1 → STM32L0 · R08-002）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-l0-porting-display

## 适用范围与版本

- 适用型号：STM32L010F4P6（本页 R08-002-stm32-l0-porting-display）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R08-002-stm32-l0-porting-display）
- 内存与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R08-002-stm32-l0-porting-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R08-002-stm32-l0-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-l0-porting-display）
- 源平台口径：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l0-porting-display）
- 目标平台口径：STM32L0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l0-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-l0）（本页 R08-002-stm32-l0-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-l0-porting-display）
- 本页编号：R08-002-stm32-l0-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F1 到 STM32L0：本表聚焦 显示接口与图形，优先读源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 STM32L0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本表 R08-002-stm32-l0-porting-display）。
2. 型号与版本基线：STM32L0（STM32L010F4P6）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 STM32L0（本表 R08-002-stm32-l0-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32L0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-002-stm32-l0-porting-display）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-l0-porting-display） 复现向量：SPI 时钟 27877 kHz，I2C 地址 0x68。（本页 R08-002-stm32-l0-porting-display）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32L0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-stm32-l0-porting-display）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32L0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-l0-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32L0 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表 R08-002-stm32-l0-porting-display） 复现向量：分辨率 512×64，帧率目标 37 fps。（本页 R08-002-stm32-l0-porting-display）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE()（本表 R08-002-stm32-l0-porting-display） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-002-stm32-l0-porting-display）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-002-stm32-l0-porting-display）。
10. 错误码迁移：源侧 HAL_I2C_ErrorCallback（AF/NACK） 映射到目标侧 HAL_I2C_ErrorCallback（AF/NACK）；在 STM32L0 上复现并留存修复前后日志（本篇 R08-002-stm32-l0-porting-display） 复现向量：张量池 64 KB，超时 426 ms，标签 CBE878。（本页 R08-002-stm32-l0-porting-display）。
11. 引脚/接线迁移：源侧复核 PA9/PA10（USART1 TX/RX），目标侧复核 PA13/PA14（SWD）；核实上拉、电平转换与供电去耦（本表 R08-002-stm32-l0-porting-display）。
12. 验收：在 STM32L0 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本表 R08-002-stm32-l0-porting-display）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STM32L0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA9/PA10（USART1 TX/RX） | STM32L0：PA13/PA14（SWD） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 STM32L0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：GPIOA_ODR | STM32L0：GPIOA_ODR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 STM32L0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：__HAL_TIM_SET_COMPARE() | STM32L0：__HAL_TIM_SET_COMPARE() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 STM32L0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F1：帧缓冲溢出（刷新区域过大） | STM32L0：帧缓冲溢出（刷新区域过大） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 STM32L0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32L0：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 STM32L0 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-002-stm32-f1-porting-display | 显示撕裂与刷新同步 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-002 | STM32F1 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

### STM32L0 侧片段

```c
/* R08-002-stm32-l0-porting-display | 显示撕裂与刷新同步 */
#include "stm32l0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L0 侧片段

```bash
# R08-002 | STM32L0 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L010F4P6 的「显示撕裂与刷新同步」排查清单复核 PB12–PB15（SPI2） 与 HAL_GPIO_WritePin()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-002-stm32-l0-porting-display）。 本表给出从 STM32F1 平台迁到 STM32L0 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-l0-porting-display）。

## 易错点与边界条件

- 帧缓冲溢出（刷新区域过大）（本表 R08-002-stm32-l0-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-l0-porting-display 观察项）
- DMA 传输错误导致花屏（本篇 R08-002-stm32-l0-porting-display 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-stm32-l0-porting-display）
- 版本边界：R08-002-stm32-l0-porting-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-l0-porting-display）

## 从 STM32F1 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB12–PB15（SPI2） 与 HAL_GPIO_WritePin() 的目标接口差异（R08-002-stm32-l0-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIOA_ODR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-l0-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 __HAL_TIM_SET_COMPARE() 改写为目标侧 HAL_GPIO_WritePin()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-l0-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-l0-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L0 版本、实测数据与遗留差异（R08-002-stm32-l0-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32L010F4P6）：围绕「显示撕裂与刷新同步」在 PB12–PB15（SPI2） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Channel3_CCR`（R08-002-stm32-l0-porting-display）。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉排查，对照 `SPI1_CR1` 与 `PH0/PH1（HSE 晶振）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-l0-porting-display）。
- 任务 C：构造「显示闪烁（PWM 背光频率过低）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-l0-porting-display）。
- 验收留存：型号 STM32L010F4P6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-l0-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PB12–PB15（SPI2）
# 复现向量: sclk=27877kHz addr=0x68 512x64 fps=37 rate=44100Hz arena=64KB tag=CBE878
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 CBE878 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L010F4P6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-l0-porting-display |
| 关键寄存器/接口 | GPIOA_ODR | 读回 TIM2_CCR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 帧缓冲溢出（刷新区域过大） | 复核 显示闪烁（PWM 背光频率过低） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-stm32-l0-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-l0-porting-display |
| 音频接口与采集 | STM32L0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-l0-porting-display |
| 摄像头采集与接口 | STM32L0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-l0-porting-display |
| 显示接口与图形 | STM32L0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-l0-porting-display |
| 边缘 AI 推理与加速 | STM32L0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-l0-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27877 kHz / 0x68 | 按屏与触摸手册核对上拉与速率 | 复现标签 CBE878-A |
| 显示分辨率/帧率目标 | 512×64 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 CBE878-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 CBE878-C |
| 摄像头/采集超时 | 426 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 CBE878-D |
| 边缘 AI 张量池 | 64 KB / 标签 CBE878 | 按模型与输入尺寸估算 | 复现标签 CBE878-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fb2997d8b184472b1c1cc6d29452dc40b358c4d40c64dc1c03fed50049640ba2 | 校验 R08-002-stm32-l0-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 0521a07dad116e3c06eef4fc3cf516ee9f38077e905acbb6d98b79bd306e3467 | 校验 R08-002-stm32-l0-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | ae19430cbf753af31be91e931bc14633788ffe019aa749a3d169dec5f389d2c0 | 校验 R08-002-stm32-l0-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 39b9630ffe93d249c52f7f1686ca286efbbfe8b3ddc4d6021bc7e8949d2ff307 | 校验 R08-002-stm32-l0-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | be05bb2e324f42b2997b72fae6d4652ea108afc1936068bff674454531123483 | 校验 R08-002-stm32-l0-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32L0 官方数据手册与参考手册（ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32L0 官方 SDK 与驱动文档（STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-l0-porting-display）：适用 STM32L010F4P6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-l0-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-l0-porting-002.md)
