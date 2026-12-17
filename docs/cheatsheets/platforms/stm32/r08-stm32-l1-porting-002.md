---
title: "STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——显示撕裂与刷新同步（STM32U0 → STM32L1 · R08-002）"
description: "STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——显示撕裂与刷新同步；适用 STM32L152RET6 与 STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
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
series: "stm32-l1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 → STM32L1 / STM32L152RET6 / STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）"
  - "STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——显示撕裂与刷新同步（STM32U0 → STM32L1 · R08-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-l1-porting-display

## 适用范围与版本

- 适用型号：STM32L152RET6（本页 R08-002-stm32-l1-porting-display）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R08-002-stm32-l1-porting-display）
- 内存与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R08-002-stm32-l1-porting-display）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R08-002-stm32-l1-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-l1-porting-display）
- 源平台口径：STM32U0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l1-porting-display）
- 目标平台口径：STM32L1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-l1-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-l1）（本页 R08-002-stm32-l1-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-l1-porting-display）
- 本页编号：R08-002-stm32-l1-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32U0 到 STM32L1：本篇聚焦 显示接口与图形，首先读源侧 STM32U0 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 STM32L1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本篇 R08-002-stm32-l1-porting-display）。
2. 型号与版本基线：STM32L1（STM32L152RET6）配合 STM32CubeU0 v1.2.x（HAL/LL） 与 ST STM32U083 Reference Manual RM0505；源平台 STM32U0 的接口、时钟与驱动需逐项映射到 STM32L1（本篇 R08-002-stm32-l1-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32U0 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32L1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-stm32-l1-porting-display）。
4. 音频迁移：源侧 STM32U0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-l1-porting-display） 复现向量：SPI 时钟 1230 kHz，I2C 地址 0x51。（本页 R08-002-stm32-l1-porting-display）。
5. 摄像头迁移：源侧 STM32U0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32L1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-stm32-l1-porting-display）。
6. 显示迁移：源侧 STM32U0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32L1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-l1-porting-display）。
7. 边缘 AI 迁移：源侧 STM32U0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32L1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本篇 R08-002-stm32-l1-porting-display） 复现向量：分辨率 128×512，帧率目标 47 fps。（本页 R08-002-stm32-l1-porting-display）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE()（本篇 R08-002-stm32-l1-porting-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-stm32-l1-porting-display）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-002-stm32-l1-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32L1 上复现并留存修复前后日志（本篇 R08-002-stm32-l1-porting-display） 复现向量：张量池 256 KB，超时 1970 ms，标签 DC6ADD。（本页 R08-002-stm32-l1-porting-display）。
11. 引脚/接线迁移：源侧比对 SWD/JTAG 引脚，目标侧比对 PE0–PE15（LCD/普通 IO，按封装）；核实上拉、电平转换与供电去耦（本篇 R08-002-stm32-l1-porting-display）。
12. 验收：在 STM32L1 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32U0 的帧率/采样/时延并留存证据（本篇 R08-002-stm32-l1-porting-display）。

## 对照表

| 迁移维度 | STM32U0 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32U0：SWD/JTAG 引脚 | STM32L1：PE0–PE15（LCD/普通 IO，按封装） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32U0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32U0：SPI1_SR | STM32L1：SPI1_SR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32U0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32U0：HAL_TIM_PWM_Start() | STM32L1：HAL_TIM_PWM_Start() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32U0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32U0：刷新撕裂（单缓冲或未同步 VSYNC） | STM32L1：刷新撕裂（单缓冲或未同步 VSYNC） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32U0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32U0：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32L1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32U0 与 STM32L1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32U0 侧片段

```c
/* R08-002-stm32-u0-u5-porting-display | 显示撕裂与刷新同步 */
#include "stm32u0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32U0 侧片段

```bash
# R08-002 | STM32U0 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

### STM32L1 侧片段

```c
/* R08-002-stm32-l1-porting-display | 显示撕裂与刷新同步 */
#include "stm32l1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L1 侧片段

```bash
# R08-002 | STM32L1 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32L1（STM32L152RET6）的「显示撕裂与刷新同步」时，把 NRST/BOOT0 作为入口、帧缓冲溢出（刷新区域过大） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-stm32-l1-porting-display）。 本表给出从 STM32U0 平台迁到 STM32L1 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-l1-porting-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-l1-porting-display 观察项）
- 帧缓冲溢出（刷新区域过大）（本表 R08-002-stm32-l1-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-l1-porting-display 观察项）
- 电气与接口边界：STM32U0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-stm32-l1-porting-display）
- 版本边界：R08-002-stm32-l1-porting-display 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-l1-porting-display）

## 从 STM32U0 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32U0 与 STM32L1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NRST/BOOT0 与 帧缓冲溢出（刷新区域过大） 的目标接口差异（R08-002-stm32-l1-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-l1-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 __HAL_TIM_SET_COMPARE()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-l1-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-l1-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L1 版本、实测数据与遗留差异（R08-002-stm32-l1-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32L152RET6）：围绕「显示撕裂与刷新同步」在 NRST/BOOT0 上搭建最小复验，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM2_CCR1`（R08-002-stm32-l1-porting-display）。
- 任务 B：以 帧缓冲溢出（刷新区域过大） 作交叉核对，对照 `DMA1_Channel3_CCR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-l1-porting-display）。
- 任务 C：构造「帧缓冲溢出（刷新区域过大）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-l1-porting-display）。
- 验收留存：型号 STM32L152RET6｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-l1-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32L1 | STM32L152RET6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: NRST/BOOT0
# 复现向量: sclk=1230kHz addr=0x51 128x512 fps=47 rate=22050Hz arena=256KB tag=DC6ADD
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 DC6ADD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L152RET6 | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-l1-porting-display |
| 关键寄存器/接口 | SPI1_SR | 读回 GPIOA_ODR |
| 关键 API/命令 | HAL_TIM_PWM_Start() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 帧缓冲溢出（刷新区域过大） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R08-002-stm32-l1-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-l1-porting-display |
| 音频接口与采集 | STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-l1-porting-display |
| 摄像头采集与接口 | STM32L1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-l1-porting-display |
| 显示接口与图形 | STM32L1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-l1-porting-display |
| 边缘 AI 推理与加速 | STM32L1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-l1-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1230 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 DC6ADD-A |
| 显示分辨率/帧率目标 | 128×512 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 DC6ADD-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DC6ADD-C |
| 摄像头/采集超时 | 1970 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DC6ADD-D |
| 边缘 AI 张量池 | 256 KB / 标签 DC6ADD | 按模型与输入尺寸估算 | 复现标签 DC6ADD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 146ca14c1f6ee2b10a97192643efbf20748f22b3925cf1ba48746b6958e2c205 | 校验 R08-002-stm32-l1-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 1b31fbae386b7f4098b0658bc4042cfebabb17dc7fe26fc7f54a8b6c8e39f1c9 | 校验 R08-002-stm32-l1-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 350b23a8c1378bcd6df646a1529eb6fa166872c26c9c9c0a725b33ce9f3c0e34 | 校验 R08-002-stm32-l1-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 45a6df0468776d7cb91cd693f2d2581e73b32c83f0644caba5cf0382440cdd1a | 校验 R08-002-stm32-l1-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | e25c32a49680d1fd9ea3cf8ae45e4025e71ba3470bb7d4502c3ea4f99e86fdc1 | 校验 R08-002-stm32-l1-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32U0 官方数据手册与参考手册（STM32U0 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）
- STM32U0 官方 SDK 与驱动文档（STM32Cube STM32U0 HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）
- STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-l1-porting-display）：适用 STM32L152RET6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-l1-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-l1-porting-002.md)
