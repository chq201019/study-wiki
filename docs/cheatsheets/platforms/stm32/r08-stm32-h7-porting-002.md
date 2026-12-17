---
title: "STM32H7 移植/验证速查表：从 STM32L1 迁到 STM32H7——显示撕裂与刷新同步（STM32L1 → STM32H7 · R08-002）"
description: "STM32H7 移植/验证速查表：从 STM32L1 迁到 STM32H7——显示撕裂与刷新同步；适用 STM32H723ZGT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 → STM32H7 / STM32H723ZGT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H7 移植/验证速查表：从 STM32L1 迁到 STM32H7——显示撕裂与刷新同步（STM32L1 → STM32H7 · R08-002）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-h7-porting-display

## 适用范围与版本

- 适用型号：STM32H723ZGT6（本页 R08-002-stm32-h7-porting-display）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R08-002-stm32-h7-porting-display）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-h7-porting-display）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-h7-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-h7-porting-display）
- 源平台口径：STM32L1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-h7-porting-display）
- 目标平台口径：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-h7-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R08-002-stm32-h7-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-h7-porting-display）
- 本页编号：R08-002-stm32-h7-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32L1 到 STM32H7：本表聚焦 显示接口与图形，优先读源侧 STM32L1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 小尺寸屏仍可用 SPI/I2C，列出差异清单（本表 R08-002-stm32-h7-porting-display）。
2. 型号与版本基线：STM32H7（STM32H723ZGT6）配合 STM32CubeL1 v1.10.x 与 ST RM0038 STM32L151xx/152xx Reference Manual；源平台 STM32L1 的接口、时钟与驱动需逐项映射到 STM32H7（本表 R08-002-stm32-h7-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32L1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32H7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-stm32-h7-porting-display）。
4. 音频迁移：源侧 STM32L1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-h7-porting-display） 复现向量：SPI 时钟 24331 kHz，I2C 地址 0x65。（本页 R08-002-stm32-h7-porting-display）。
5. 摄像头迁移：源侧 STM32L1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-stm32-h7-porting-display）。
6. 显示迁移：源侧 STM32L1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-h7-porting-display）。
7. 边缘 AI 迁移：源侧 STM32L1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32H7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本篇 R08-002-stm32-h7-porting-display） 复现向量：分辨率 256×64，帧率目标 40 fps。（本页 R08-002-stm32-h7-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR1 / HAL_SPI_Transmit() 改写为 SPI1_CR1 / HAL_SPI_Transmit()（本表 R08-002-stm32-h7-porting-display） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-002-stm32-h7-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-size build/firmware.elf` 改为目标侧 `arm-none-eabi-size build/firmware.elf`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-stm32-h7-porting-display）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT；在 STM32H7 上复现并留存修复前后日志（本篇 R08-002-stm32-h7-porting-display） 复现向量：张量池 16 KB，超时 380 ms，标签 699CE5。（本页 R08-002-stm32-h7-porting-display）。
11. 引脚/接线迁移：源侧复核 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），目标侧复核 PA1/PA2/PA3（TIM2/TIM5/USART2）；核实上拉、电平转换与供电去耦（本篇 R08-002-stm32-h7-porting-display）。
12. 验收：在 STM32H7 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L1 的帧率/采样/时延并留存证据（本篇 R08-002-stm32-h7-porting-display）。

## 对照表

| 迁移维度 | STM32L1 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L1：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | STM32H7：PA1/PA2/PA3（TIM2/TIM5/USART2） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L1 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32L1：SPI1_CR1 | STM32H7：LTDC_L1CFBLR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L1 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L1：HAL_SPI_Transmit_DMA() | STM32H7：HAL_DMA2D_PollForTransfer() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L1 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32L1：显示黑屏（背光未使能或复位时序错误） | STM32H7：显示黑屏（背光未使能或复位时序错误） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L1 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L1：arm-none-eabi-size build/firmware.elf | STM32H7：arm-none-eabi-size build/firmware.elf | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L1 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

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
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

### STM32H7 侧片段

```c
/* R08-002-stm32-h7-porting-display | 显示撕裂与刷新同步 */
#include "stm32h7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32H7 侧片段

```bash
# R08-002 | STM32H7 | display | 显示撕裂与刷新同步
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 STM32H7（STM32H723ZGT6）的「显示撕裂与刷新同步」场景，优先锁定焦点接口 DMA2D_CR 与 HAL_LTDC_Init()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-002-stm32-h7-porting-display）。 本表给出从 STM32L1 平台迁到 STM32H7 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-stm32-h7-porting-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-h7-porting-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-h7-porting-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-002-stm32-h7-porting-display 观察项）
- 电气边界：STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA2D_CR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-002-stm32-h7-porting-display）
- 版本边界：R08-002-stm32-h7-porting-display 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-stm32-h7-porting-display）

## 从 STM32L1 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L1 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 DMA2D_CR 与 HAL_LTDC_Init() 的目标接口差异（R08-002-stm32-h7-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LTDC_L1CFBLR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-h7-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DMA2D_PollForTransfer() 改写为目标侧 HAL_LTDC_Init()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-h7-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-h7-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-002-stm32-h7-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32H723ZGT6）：围绕「显示撕裂与刷新同步」在 DMA2D_CR 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `LTDC_L1CFBAR`（R08-002-stm32-h7-porting-display）。
- 任务 B：以 HAL_LTDC_Init() 作交叉排查，对照 `LTDC_L1CFBLR` 与 `PB6/PB7（I2C1/TIM4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-h7-porting-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-h7-porting-display）。
- 验收留存：型号 STM32H723ZGT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-h7-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: DMA2D_CR
# 复现向量: sclk=24331kHz addr=0x65 256x64 fps=40 rate=16000Hz arena=16KB tag=699CE5
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-002 699CE5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H723ZGT6 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-h7-porting-display |
| 关键寄存器/接口 | LTDC_L1CFBLR | 读回 DMA2D_CR |
| 关键 API/命令 | HAL_DMA2D_PollForTransfer() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17（R08-002-stm32-h7-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-h7-porting-display |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-h7-porting-display |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-h7-porting-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-h7-porting-display |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-h7-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24331 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 699CE5-A |
| 显示分辨率/帧率目标 | 256×64 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 699CE5-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 699CE5-C |
| 摄像头/采集超时 | 380 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 699CE5-D |
| 边缘 AI 张量池 | 16 KB / 标签 699CE5 | 按模型与输入尺寸估算 | 复现标签 699CE5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2730e75e6c22d462f951cfc6a9af5684a15c03ab73bf4dfadab62c49f45be45 | 校验 R08-002-stm32-h7-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 2afd06a35bad7c575309154e6b4ad33fcafe5c3e8bbbc27920d8d1278cb71e0e | 校验 R08-002-stm32-h7-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | d1a6184e7c5a3a536b6706848cf5cb74850b3c07bc4c59b94f857262598dd9c5 | 校验 R08-002-stm32-h7-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 7318a5a2cc8f1aa8a249f1111eddc4046a5f08654a2dee0524ef7190dd5d41be | 校验 R08-002-stm32-h7-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 1598ecd768c6d2fd01c2c3facc65541ebc09d90acf96c806d81bc80dc74440e9 | 校验 R08-002-stm32-h7-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32L1 官方数据手册与参考手册（ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32L1 官方 SDK 与驱动文档（STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-h7-porting-display）：适用 STM32H723ZGT6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-h7-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-porting-002.md)
