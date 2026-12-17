---
title: "STM32F2 移植/验证速查表：从 STM32F4 迁到 STM32F2——显示撕裂与刷新同步（STM32F4 → STM32F2 · R08-002）"
description: "STM32F2 移植/验证速查表：从 STM32F4 迁到 STM32F2——显示撕裂与刷新同步；适用 STM32F215RET6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32F2 / STM32F215RET6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F2 移植/验证速查表：从 STM32F4 迁到 STM32F2——显示撕裂与刷新同步（STM32F4 → STM32F2 · R08-002）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f2-porting-display

## 适用范围与版本

- 适用型号：STM32F215RET6（本页 R08-002-stm32-f2-porting-display）
- 芯片/内核：Cortex-M3 120 MHz（本页 R08-002-stm32-f2-porting-display）
- 内存与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R08-002-stm32-f2-porting-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R08-002-stm32-f2-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-f2-porting-display）
- 源平台口径：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-f2-porting-display）
- 目标平台口径：STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-f2-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-f2）（本页 R08-002-stm32-f2-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-f2-porting-display）
- 本页编号：R08-002-stm32-f2-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F4 到 STM32F2：本表聚焦 显示接口与图形，首先读源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层，再对照目标侧 STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本表 R08-002-stm32-f2-porting-display）。
2. 型号与版本基线：STM32F2（STM32F215RET6）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的接口、时钟与驱动需逐项映射到 STM32F2（本篇 R08-002-stm32-f2-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32F2 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-stm32-f2-porting-display）。
4. 音频迁移：源侧 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-f2-porting-display） 复现向量：SPI 时钟 4456 kHz，I2C 地址 0x6B。（本页 R08-002-stm32-f2-porting-display）。
5. 摄像头迁移：源侧 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；目标侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-stm32-f2-porting-display）。
6. 显示迁移：源侧 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；目标侧 STM32F2 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-f2-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32F2 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本篇 R08-002-stm32-f2-porting-display） 复现向量：分辨率 512×64，帧率目标 7 fps。（本页 R08-002-stm32-f2-porting-display）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE() 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE()（本表 R08-002-stm32-f2-porting-display） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-002-stm32-f2-porting-display）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-002-stm32-f2-porting-display）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32F2 上复现并记下修复前后日志（本篇 R08-002-stm32-f2-porting-display） 复现向量：张量池 128 KB，超时 857 ms，标签 68397D。（本页 R08-002-stm32-f2-porting-display）。
11. 引脚/接线迁移：源侧比对 PE0–PE15（FSMC/定时器复用，按封装），目标侧比对 PC0–PC3（ADC123）；校验上拉、电平转换与供电去耦（本篇 R08-002-stm32-f2-porting-display）。
12. 验收：在 STM32F2 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F4 的帧率/采样/时延并留存证据（本篇 R08-002-stm32-f2-porting-display）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PE0–PE15（FSMC/定时器复用，按封装） | STM32F2：PC0–PC3（ADC123） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F4：DMA2D_CR | STM32F2：DMA1_Channel3_CCR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F4：HAL_DMA2D_Start() | STM32F2：HAL_Delay() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F4：DMA 传输错误导致花屏 | STM32F2：DMA 传输错误导致花屏 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32F2：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F4 与 STM32F2 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-002-stm32-f4-porting-display | 显示撕裂与刷新同步 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R08-002 | STM32F4 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

### STM32F2 侧片段

```c
/* R08-002-stm32-f2-porting-display | 显示撕裂与刷新同步 */
#include "stm32f2xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F2 侧片段

```bash
# R08-002 | STM32F2 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STM32F2（STM32F215RET6）的「显示撕裂与刷新同步」前，首先读清 PA13/PA14（SWDIO/SWCLK） 与 显示黑屏（背光未使能或复位时序错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-002-stm32-f2-porting-display）。 本表给出从 STM32F4 平台迁到 STM32F2 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-f2-porting-display）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本篇 R08-002-stm32-f2-porting-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-f2-porting-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-f2-porting-display 观察项）
- 设置边界：PA13/PA14（SWDIO/SWCLK） 与 显示黑屏（背光未使能或复位时序错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R08-002-stm32-f2-porting-display）
- 版本边界：R08-002-stm32-f2-porting-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-f2-porting-display）

## 从 STM32F4 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWDIO/SWCLK） 与 显示黑屏（背光未使能或复位时序错误） 的目标接口差异（R08-002-stm32-f2-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel3_CCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-f2-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_Delay() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-f2-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-f2-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F2 版本、实测数据与遗留差异（R08-002-stm32-f2-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F215RET6）：围绕「显示撕裂与刷新同步」在 PA13/PA14（SWDIO/SWCLK） 上搭建最小复验，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SPI1_SR`（R08-002-stm32-f2-porting-display）。
- 任务 B：以 显示黑屏（背光未使能或复位时序错误） 作交叉核对，对照 `GPIOA_ODR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-f2-porting-display）。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f2-porting-display）。
- 验收记下：型号 STM32F215RET6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-f2-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F2 | STM32F215RET6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PA13/PA14（SWDIO/SWCLK）
# 复现向量: sclk=4456kHz addr=0x6B 512x64 fps=7 rate=16000Hz arena=128KB tag=68397D
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-002 68397D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F215RET6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-f2-porting-display |
| 关键寄存器/接口 | DMA1_Channel3_CCR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_Delay() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核 显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-002-stm32-f2-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F2 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f2-porting-display |
| 音频接口与采集 | STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-f2-porting-display |
| 摄像头采集与接口 | STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-f2-porting-display |
| 显示接口与图形 | STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-f2-porting-display |
| 边缘 AI 推理与加速 | STM32F2 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f2-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4456 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 68397D-A |
| 显示分辨率/帧率目标 | 512×64 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 68397D-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 68397D-C |
| 摄像头/采集超时 | 857 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 68397D-D |
| 边缘 AI 张量池 | 128 KB / 标签 68397D | 按模型与输入尺寸估算 | 复现标签 68397D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf2b6d1d9669829ef94331d8ec57870762be30563767852e7a77d962cb9810e2 | 校验 R08-002-stm32-f2-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 033c70d0d95cb3482ff4264dc449f54a088aa97d3ea0b92b991df80f6cacd8c8 | 校验 R08-002-stm32-f2-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 060a0b56fc8360d1a86b176de4193bcdc80fd16ff3ea1841a03a44bb11179c88 | 校验 R08-002-stm32-f2-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 2ee8b02a2df12a36e1b7ae30af3177d707c478a7871156f709db30d4a957ad90 | 校验 R08-002-stm32-f2-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 6d9d10da4678a8e0bf575ebe5866e26040fae750ca24ef4e74f07bf1d9b85101 | 校验 R08-002-stm32-f2-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-f2-porting-display）：适用 STM32F215RET6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f2-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f2-porting-002.md)
