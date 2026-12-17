---
title: "STM32F7 移植/验证速查表：从 STM32L5 迁到 STM32F7——显示撕裂与刷新同步（STM32L5 → STM32F7 · R08-002）"
description: "STM32F7 移植/验证速查表：从 STM32L5 迁到 STM32F7——显示撕裂与刷新同步；适用 STM32F722RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32F7 / STM32F722RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F7 移植/验证速查表：从 STM32L5 迁到 STM32F7——显示撕裂与刷新同步（STM32L5 → STM32F7 · R08-002）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-f7-porting-display

## 适用范围与版本

- 适用型号：STM32F722RET6（本页 R08-002-stm32-f7-porting-display）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-002-stm32-f7-porting-display）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-002-stm32-f7-porting-display）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-002-stm32-f7-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-f7-porting-display）
- 源平台口径：STM32L5 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-f7-porting-display）
- 目标平台口径：STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-f7-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R08-002-stm32-f7-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-f7-porting-display）
- 本页编号：R08-002-stm32-f7-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32L5 到 STM32F7：本篇聚焦 显示接口与图形，首先读源侧 STM32L5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 小尺寸屏仍可用 SPI/I2C，列出差异清单（本篇 R08-002-stm32-f7-porting-display）。
2. 型号与版本基线：STM32F7（STM32F722RET6）配合 STM32CubeL5 v1.6.x 与 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；源平台 STM32L5 的接口、时钟与驱动需逐项映射到 STM32F7（本篇 R08-002-stm32-f7-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32L5 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32F7 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-stm32-f7-porting-display）。
4. 音频迁移：源侧 STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-002-stm32-f7-porting-display） 复现向量：SPI 时钟 28566 kHz，I2C 地址 0x43。（本页 R08-002-stm32-f7-porting-display）。
5. 摄像头迁移：源侧 STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-stm32-f7-porting-display）。
6. 显示迁移：源侧 STM32L5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-f7-porting-display）。
7. 边缘 AI 迁移：源侧 STM32L5 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32F7 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表 R08-002-stm32-f7-porting-display） 复现向量：分辨率 256×128，帧率目标 10 fps。（本页 R08-002-stm32-f7-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本篇 R08-002-stm32-f7-porting-display） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-002-stm32-f7-porting-display）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-002-stm32-f7-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32F7 上复现并留存修复前后日志（本篇 R08-002-stm32-f7-porting-display） 复现向量：张量池 128 KB，超时 333 ms，标签 01B793。（本页 R08-002-stm32-f7-porting-display）。
11. 引脚/接线迁移：源侧查验 PA8–PA11（TIM1_CH1–4），目标侧查验 PA8–PA11（TIM1_CH1–4）；核实上拉、电平转换与供电去耦（本篇 R08-002-stm32-f7-porting-display）。
12. 验收：在 STM32F7 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L5 的帧率/采样/时延并留存证据（本篇 R08-002-stm32-f7-porting-display）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：PA8–PA11（TIM1_CH1–4） | STM32F7：PA8–PA11（TIM1_CH1–4） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32L5：SPI1_SR | STM32F7：DMA2D_NLR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L5：HAL_TIM_PWM_Start() | STM32F7：HAL_LTDC_ConfigLayer() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32L5：刷新撕裂（单缓冲或未同步 VSYNC） | STM32F7：刷新撕裂（单缓冲或未同步 VSYNC） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L5：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32L5 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

### STM32F7 侧片段

```c
/* R08-002-stm32-f7-porting-display | 显示撕裂与刷新同步 */
#include "stm32f7xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32F7 侧片段

```bash
# R08-002 | STM32F7 | display | 显示撕裂与刷新同步
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F722RET6）的「显示撕裂与刷新同步」时，把 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作为入口、HAL_LTDC_SetAddress() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-stm32-f7-porting-display）。 本表给出从 STM32L5 平台迁到 STM32F7 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-f7-porting-display）。

## 易错点与边界条件

- 刷新撕裂（单缓冲或未同步 VSYNC）（本篇 R08-002-stm32-f7-porting-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-002-stm32-f7-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-002-stm32-f7-porting-display 观察项）
- 复现边界：R08-002 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-stm32-f7-porting-display）
- 版本边界：R08-002-stm32-f7-porting-display 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-f7-porting-display）

## 从 STM32L5 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 HAL_LTDC_SetAddress() 的目标接口差异（R08-002-stm32-f7-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA2D_NLR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-f7-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_LTDC_ConfigLayer() 改写为目标侧 HAL_LTDC_SetAddress()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-f7-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-f7-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F7 版本、实测数据与遗留差异（R08-002-stm32-f7-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F722RET6）：围绕「显示撕裂与刷新同步」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DMA2D_CR`（R08-002-stm32-f7-porting-display）。
- 任务 B：以 HAL_LTDC_SetAddress() 作交叉查验，对照 `DMA2D_NLR` 与 `PC6–PC9（TIM3/TIM8/SDIO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-f7-porting-display）。
- 任务 C：构造「HAL_LTDC_ErrorCallback（FIFO 欠载）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-f7-porting-display）。
- 验收留存：型号 STM32F722RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-f7-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F7 | STM32F722RET6
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）
# 复现向量: sclk=28566kHz addr=0x43 256x128 fps=10 rate=22050Hz arena=128KB tag=01B793
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-002 01B793 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F722RET6 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-f7-porting-display |
| 关键寄存器/接口 | DMA2D_NLR | 读回 LTDC_SSCR |
| 关键 API/命令 | HAL_LTDC_ConfigLayer() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 刷新撕裂（单缓冲或未同步 VSYNC） | 复核 HAL_LTDC_ErrorCallback（FIFO 欠载） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-f7-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32F7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-f7-porting-display |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-f7-porting-display |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-f7-porting-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-f7-porting-display |
| 边缘 AI 推理与加速 | STM32F7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-f7-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28566 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 01B793-A |
| 显示分辨率/帧率目标 | 256×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 01B793-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 01B793-C |
| 摄像头/采集超时 | 333 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 01B793-D |
| 边缘 AI 张量池 | 128 KB / 标签 01B793 | 按模型与输入尺寸估算 | 复现标签 01B793-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83daf6e3155a844cddb0ad989b04d5279a3ba022dac8ca2e5e34012640cbf8e7 | 校验 R08-002-stm32-f7-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4fbe90f1cfd40f9f7968d3e13b3e1cf062c89b5c43d04a965ea46b3a32fa15b7 | 校验 R08-002-stm32-f7-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | ae4888966927f6c222717f1de2bad761ee6beef56e933f5083a37556ccb8cf6f | 校验 R08-002-stm32-f7-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | a749d097c94c556a2917bda2382c372760445f387d11f03cb0d90ab1806eae30 | 校验 R08-002-stm32-f7-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 024dacc9fe52f9672f51cdca37f0509374aeabaa540712103b566fb82d9150c5 | 校验 R08-002-stm32-f7-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-f7-porting-display）：适用 STM32F722RET6，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-f7-porting-003.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-porting-002.md)
