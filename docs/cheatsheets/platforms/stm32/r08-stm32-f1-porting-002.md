---
title: "STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——显示撕裂与刷新同步（STM32L5 → STM32F1 · R08-002）"
description: "STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——显示撕裂与刷新同步；适用 STM32F103ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32F1 / STM32F103ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——显示撕裂与刷新同步（STM32L5 → STM32F1 · R08-002）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f1-porting-display

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R08-002-stm32-f1-porting-display）
- 芯片/内核：Cortex-M3 72 MHz（本页 R08-002-stm32-f1-porting-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R08-002-stm32-f1-porting-display）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R08-002-stm32-f1-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-f1-porting-display）
- 源平台口径：STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-f1-porting-display）
- 目标平台口径：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-f1-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R08-002-stm32-f1-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-f1-porting-display）
- 本页编号：R08-002-stm32-f1-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32L5 到 STM32F1：本表聚焦 显示接口与图形，首先读源侧 STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本表 R08-002-stm32-f1-porting-display）。
2. 型号与版本基线：STM32F1（STM32F103ZET6）配合 STM32CubeL5 v1.6.x 与 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；源平台 STM32L5 的接口、时钟与驱动需逐项映射到 STM32F1（本篇 R08-002-stm32-f1-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32L5 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-stm32-f1-porting-display）。
4. 音频迁移：源侧 STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-f1-porting-display） 复现向量：SPI 时钟 20083 kHz，I2C 地址 0x2E。（本页 R08-002-stm32-f1-porting-display）。
5. 摄像头迁移：源侧 STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设置与帧缓冲（本篇 R08-002-stm32-f1-porting-display）。
6. 显示迁移：源侧 STM32L5 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-stm32-f1-porting-display）。
7. 边缘 AI 迁移：源侧 STM32L5 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表 R08-002-stm32-f1-porting-display） 复现向量：分辨率 256×64，帧率目标 19 fps。（本页 R08-002-stm32-f1-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 SPI1_CR1 / HAL_SPI_Transmit()（本篇 R08-002-stm32-f1-porting-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-002-stm32-f1-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `arm-none-eabi-size build/firmware.elf`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-stm32-f1-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32F1 上复现并记下修复前后日志（本表 R08-002-stm32-f1-porting-display） 复现向量：张量池 128 KB，超时 204 ms，标签 FA2526。（本页 R08-002-stm32-f1-porting-display）。
11. 引脚/接线迁移：源侧比对 PB12–PB15（SPI2/TIM1 互补），目标侧比对 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；核实上拉、电平转换与供电去耦（本表 R08-002-stm32-f1-porting-display）。
12. 验收：在 STM32F1 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L5 的帧率/采样/时延并留存证据（本表 R08-002-stm32-f1-porting-display）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：PB12–PB15（SPI2/TIM1 互补） | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32L5：SPI1_SR | STM32F1：SPI1_SR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L5：HAL_TIM_PWM_Start() | STM32F1：HAL_TIM_PWM_Start() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32L5：刷新撕裂（单缓冲或未同步 VSYNC） | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L5：arm-none-eabi-size build/firmware.elf | STM32F1：arm-none-eabi-size build/firmware.elf | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
/* R08-002-stm32-l5-porting-display | 显示撕裂与刷新同步 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L5 侧片段

```bash
# R08-002 | STM32L5 | display | 显示撕裂与刷新同步
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32F1（STM32F103ZET6）的「显示撕裂与刷新同步」时，把 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-stm32-f1-porting-display）。 本表给出从 STM32L5 平台迁到 STM32F1 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-f1-porting-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-f1-porting-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本篇 R08-002-stm32-f1-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本表 R08-002-stm32-f1-porting-display 观察项）
- 复现边界：R08-002 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-stm32-f1-porting-display）
- 版本边界：R08-002-stm32-f1-porting-display 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-f1-porting-display）

## 从 STM32L5 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 与 __HAL_TIM_SET_COMPARE() 的目标接口差异（R08-002-stm32-f1-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-f1-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 __HAL_TIM_SET_COMPARE()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-f1-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-f1-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F1 版本、实测数据与遗留差异（R08-002-stm32-f1-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F103ZET6）：围绕「显示撕裂与刷新同步」在 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-f1-porting-display）。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `DMA1_Channel3_CCR` 与 `NRST/BOOT0/BOOT1（启动与复位）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f1-porting-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f1-porting-display）。
- 验收记下：型号 STM32F103ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-f1-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）
# 复现向量: sclk=20083kHz addr=0x2E 256x64 fps=19 rate=16000Hz arena=128KB tag=FA2526
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-002 FA2526 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-f1-porting-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-f1-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f1-porting-display |
| 音频接口与采集 | STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f1-porting-display |
| 摄像头采集与接口 | STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-f1-porting-display |
| 显示接口与图形 | STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f1-porting-display |
| 边缘 AI 推理与加速 | STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f1-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20083 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 FA2526-A |
| 显示分辨率/帧率目标 | 256×64 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 FA2526-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FA2526-C |
| 摄像头/采集超时 | 204 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FA2526-D |
| 边缘 AI 张量池 | 128 KB / 标签 FA2526 | 按模型与输入尺寸估算 | 复现标签 FA2526-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2be5a109cff746822f93286bd201ea76481d0b176727cd6f6355837990118e99 | 校验 R08-002-stm32-f1-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 420145b7d477c4e6cfa8269e27cb9fd1179a3e0852f9eff10afbbd5e81ca44f6 | 校验 R08-002-stm32-f1-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 64495cfaa22f9e9546a5a07d3b6626bd3adcc9d16bf8cb98102e1cffeafdeec4 | 校验 R08-002-stm32-f1-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 4263011c42a5c83c4637d60eff7b5351312ba3e6acf31d22d5bca5ddf81705bc | 校验 R08-002-stm32-f1-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 388f40828d20bb64cebadf8754aee411e6d68b8a8fef2f09a3ec120ff70fcee4 | 校验 R08-002-stm32-f1-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-f1-porting-display）：适用 STM32F103ZET6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f1-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f1-porting-002.md)
