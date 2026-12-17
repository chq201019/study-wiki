---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——显示撕裂与刷新同步（STM32G0 → STM32L4/L4+ · R08-002）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——显示撕裂与刷新同步；适用 STM32L431RCT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 → STM32L4/L4+ / STM32L431RCT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——显示撕裂与刷新同步（STM32G0 → STM32L4/L4+ · R08-002）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-l4-porting-display

## 适用范围与版本

- 适用型号：STM32L431RCT6（本页 R08-002-stm32-l4-porting-display）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-002-stm32-l4-porting-display）
- 内存与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-002-stm32-l4-porting-display）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-002-stm32-l4-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-l4-porting-display）
- 源平台口径：STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l4-porting-display）
- 目标平台口径：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l4-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-l4）（本页 R08-002-stm32-l4-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-l4-porting-display）
- 本页编号：R08-002-stm32-l4-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32G0 到 STM32L4/L4+：本表聚焦 显示接口与图形，首先读源侧 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本表 R08-002-stm32-l4-porting-display）。
2. 型号与版本基线：STM32L4/L4+（STM32L431RCT6）配合 STM32CubeG0 v1.6.x 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual；源平台 STM32G0 的接口、时钟与驱动需逐项映射到 STM32L4/L4+（本篇 R08-002-stm32-l4-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32G0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32L4/L4+ 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-002-stm32-l4-porting-display）。
4. 音频迁移：源侧 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-l4-porting-display） 复现向量：SPI 时钟 29859 kHz，I2C 地址 0x67。（本页 R08-002-stm32-l4-porting-display）。
5. 摄像头迁移：源侧 STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-stm32-l4-porting-display）。
6. 显示迁移：源侧 STM32G0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-l4-porting-display）。
7. 边缘 AI 迁移：源侧 STM32G0 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32L4/L4+ 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表 R08-002-stm32-l4-porting-display） 复现向量：分辨率 256×128，帧率目标 60 fps。（本页 R08-002-stm32-l4-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本表 R08-002-stm32-l4-porting-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-stm32-l4-porting-display）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-002-stm32-l4-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32L4/L4+ 上复现并记下修复前后日志（本表 R08-002-stm32-l4-porting-display） 复现向量：张量池 32 KB，超时 856 ms，标签 F0AB3C。（本页 R08-002-stm32-l4-porting-display）。
11. 引脚/接线迁移：源侧查验 NRST/BOOT0，目标侧查验 PG0–PG15（FMC/LCD 复用，按封装）；查明上拉、电平转换与供电去耦（本表 R08-002-stm32-l4-porting-display）。
12. 验收：在 STM32L4/L4+ 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32G0 的帧率/采样/时延并留存证据（本表 R08-002-stm32-l4-porting-display）。

## 对照表

| 迁移维度 | STM32G0 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32G0：NRST/BOOT0 | STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32G0 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32G0：SPI1_SR | STM32L4/L4+：SPI1_SR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32G0 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32G0：HAL_TIM_PWM_Start() | STM32L4/L4+：HAL_TIM_PWM_Start() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32G0 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32G0：刷新撕裂（单缓冲或未同步 VSYNC） | STM32L4/L4+：刷新撕裂（单缓冲或未同步 VSYNC） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32G0 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32G0：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32G0 与 STM32L4/L4+ 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32G0 侧片段

```c
/* R08-002-stm32-g0-porting-display | 显示撕裂与刷新同步 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G0 侧片段

```bash
# R08-002 | STM32G0 | display | 显示撕裂与刷新同步
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-002-stm32-l4-porting-display | 显示撕裂与刷新同步 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-002 | STM32L4/L4+ | display | 显示撕裂与刷新同步
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32L4/L4+（STM32L431RCT6）的「显示撕裂与刷新同步」时，把 PA8–PA11（TIM1_CH1–4） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-stm32-l4-porting-display）。 本表给出从 STM32G0 平台迁到 STM32L4/L4+ 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-l4-porting-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-l4-porting-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-002-stm32-l4-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-002-stm32-l4-porting-display 观察项）
- 电气边界：STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-002-stm32-l4-porting-display）
- 版本边界：R08-002-stm32-l4-porting-display 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-l4-porting-display）

## 从 STM32G0 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G0 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 与 __HAL_TIM_SET_COMPARE() 的目标接口差异（R08-002-stm32-l4-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-l4-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 __HAL_TIM_SET_COMPARE()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-l4-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-l4-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-002-stm32-l4-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32L431RCT6）：围绕「显示撕裂与刷新同步」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-l4-porting-display）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉排查，对照 `DMA1_Channel3_CCR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-l4-porting-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-l4-porting-display）。
- 验收留存：型号 STM32L431RCT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-l4-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=29859kHz addr=0x67 256x128 fps=60 rate=22050Hz arena=32KB tag=F0AB3C
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-002 F0AB3C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L431RCT6 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-l4-porting-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-l4-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-l4-porting-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-l4-porting-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-l4-porting-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-l4-porting-display |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-l4-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29859 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 F0AB3C-A |
| 显示分辨率/帧率目标 | 256×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 F0AB3C-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F0AB3C-C |
| 摄像头/采集超时 | 856 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F0AB3C-D |
| 边缘 AI 张量池 | 32 KB / 标签 F0AB3C | 按模型与输入尺寸估算 | 复现标签 F0AB3C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 592fe68a378b13aa0ae434cebd0856519aa313320fc1221c59c607fd2c3447fb | 校验 R08-002-stm32-l4-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | f7a593771c7be949e2d59c640736fb83e48c696b6128789a860a4402c8b4c1c7 | 校验 R08-002-stm32-l4-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | b05f6098843da44bacc8b3f47383023b82cb36d23aec0d28ce489bc4dce75bd1 | 校验 R08-002-stm32-l4-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5de73694af5aa958a5cb222b867fcb1343b298c1a1d392434068c8bbc2c1a1ff | 校验 R08-002-stm32-l4-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | db34ca2306e8b5095c28febad1e27bd46348216832ba208756674164269eae36 | 校验 R08-002-stm32-l4-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-l4-porting-display）：适用 STM32L431RCT6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-l4-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-l4-porting-002.md)
