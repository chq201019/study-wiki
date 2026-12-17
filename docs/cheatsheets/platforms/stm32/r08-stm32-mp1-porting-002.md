---
title: "STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——显示撕裂与刷新同步（STM32F2 → STM32MP1 · R08-002）"
description: "STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——显示撕裂与刷新同步；适用 STM32MP157F-DK2 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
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
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32MP1 / STM32MP157F-DK2 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——显示撕裂与刷新同步（STM32F2 → STM32MP1 · R08-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-mp1-porting-display

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R08-002-stm32-mp1-porting-display）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-002-stm32-mp1-porting-display）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-002-stm32-mp1-porting-display）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-002-stm32-mp1-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stm32-mp1-porting-display）
- 源平台口径：STM32F2 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-mp1-porting-display）
- 目标平台口径：STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-002-stm32-mp1-porting-display）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R08-002-stm32-mp1-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-mp1-porting-display）
- 本页编号：R08-002-stm32-mp1-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F2 到 STM32MP1：本表聚焦 显示接口与图形，优先读源侧 STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 小尺寸屏仍可用 SPI/I2C，列出差异清单（本表 R08-002-stm32-mp1-porting-display）。
2. 型号与版本基线：STM32MP1（STM32MP157F-DK2）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的接口、时钟与驱动需逐项映射到 STM32MP1（本篇 R08-002-stm32-mp1-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F2 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32MP1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-stm32-mp1-porting-display）。
4. 音频迁移：源侧 STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-stm32-mp1-porting-display） 复现向量：SPI 时钟 5087 kHz，I2C 地址 0x4E。（本页 R08-002-stm32-mp1-porting-display）。
5. 摄像头迁移：源侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-stm32-mp1-porting-display）。
6. 显示迁移：源侧 STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-stm32-mp1-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F2 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN；重做模型转换、量化与张量池估算（本篇 R08-002-stm32-mp1-porting-display） 复现向量：分辨率 256×512，帧率目标 52 fps。（本页 R08-002-stm32-mp1-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本表 R08-002-stm32-mp1-porting-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-stm32-mp1-porting-display）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake --build build --target firmware`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-stm32-mp1-porting-display）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT；在 STM32MP1 上复现并留存修复前后日志（本篇 R08-002-stm32-mp1-porting-display） 复现向量：张量池 256 KB，超时 977 ms，标签 5E0D5E。（本页 R08-002-stm32-mp1-porting-display）。
11. 引脚/接线迁移：源侧比对 NRST/BOOT0/SWD 引脚，目标侧比对 Linux gpiochip 引脚（pinctrl 映射）；核实上拉、电平转换与供电去耦（本表 R08-002-stm32-mp1-porting-display）。
12. 验收：在 STM32MP1 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F2 的帧率/采样/时延并留存证据（本表 R08-002-stm32-mp1-porting-display）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：NRST/BOOT0/SWD 引脚 | STM32MP1：Linux gpiochip 引脚（pinctrl 映射） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F2：SPI1_CR1 | STM32MP1：LTDC_BPCR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F2：HAL_SPI_Transmit_DMA() | STM32MP1：HAL_LTDC_ConfigLayer() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F2：显示黑屏（背光未使能或复位时序错误） | STM32MP1：显示黑屏（背光未使能或复位时序错误） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F2：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32MP1：cmake --build build --target firmware | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F2 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

### STM32MP1 侧片段

```c
/* R08-002-stm32-mp1-porting-display | 显示撕裂与刷新同步 */
#include "stm32mp1xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)2;
}

```

### STM32MP1 侧片段

```bash
# R08-002 | STM32MP1 | display | 显示撕裂与刷新同步
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP157F-DK2）的「显示撕裂与刷新同步」场景，首先锁定焦点接口 PA13/PA14（SWD 调试 M4） 与 HAL_LTDC_SetAddress()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-002-stm32-mp1-porting-display）。 本表给出从 STM32F2 平台迁到 STM32MP1 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-mp1-porting-display）。

## 易错点与边界条件

- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-mp1-porting-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-002-stm32-mp1-porting-display 观察项）
- HAL_LTDC_ErrorCallback（FIFO 欠载）（本表 R08-002-stm32-mp1-porting-display 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD 调试 M4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-002-stm32-mp1-porting-display）
- 版本边界：R08-002-stm32-mp1-porting-display 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stm32-mp1-porting-display）

## 从 STM32F2 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32MP1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWD 调试 M4） 与 HAL_LTDC_SetAddress() 的目标接口差异（R08-002-stm32-mp1-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LTDC_BPCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-mp1-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_LTDC_ConfigLayer() 改写为目标侧 HAL_LTDC_SetAddress()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-mp1-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-mp1-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32MP1 版本、实测数据与遗留差异（R08-002-stm32-mp1-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32MP157F-DK2）：围绕「显示撕裂与刷新同步」在 PA13/PA14（SWD 调试 M4） 上搭建最小测试，记下 `v4l2-ctl --list-devices` 的输出，并回读 `LTDC_AWCR`（R08-002-stm32-mp1-porting-display）。
- 任务 B：以 HAL_LTDC_SetAddress() 作交叉查验，对照 `LTDC_TWCR` 与 `PA13/PA14（SWD 调试 M4）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-mp1-porting-display）。
- 任务 C：构造「刷新撕裂（单缓冲或未同步 VSYNC）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-mp1-porting-display）。
- 验收留存：型号 STM32MP157F-DK2｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-mp1-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PA13/PA14（SWD 调试 M4）
# 复现向量: sclk=5087kHz addr=0x4E 256x512 fps=52 rate=22050Hz arena=256KB tag=5E0D5E
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
arecord -l
echo 'verify R08-002 5E0D5E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stm32-mp1-porting-display |
| 关键寄存器/接口 | LTDC_BPCR | 读回 LTDC_AWCR |
| 关键 API/命令 | HAL_LTDC_ConfigLayer() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 显示黑屏（背光未使能或复位时序错误） | 复核 刷新撕裂（单缓冲或未同步 VSYNC） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-002-stm32-mp1-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32MP1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-mp1-porting-display |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-mp1-porting-display |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-mp1-porting-display |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-mp1-porting-display |
| 边缘 AI 推理与加速 | STM32MP1 边缘 AI 在 Cortex-A7 Linux 侧可用 GPU/NEON 与 TFLite/ONNX Runtime，Cortex-M4 侧运行 CMSIS-NN | R08-002 快照 5｜R08-002-stm32-mp1-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5087 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 5E0D5E-A |
| 显示分辨率/帧率目标 | 256×512 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 5E0D5E-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5E0D5E-C |
| 摄像头/采集超时 | 977 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5E0D5E-D |
| 边缘 AI 张量池 | 256 KB / 标签 5E0D5E | 按模型与输入尺寸估算 | 复现标签 5E0D5E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e354e8aab2e7bfb0707dbb17b33d247b0d7835d0fe1143632b042238af54e587 | 校验 R08-002-stm32-mp1-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 3bf0c409cb8a2665fd584c36cf6cc9c71fe307d384192045fb5a8d6c51f2791f | 校验 R08-002-stm32-mp1-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | ef3271ed9f41ef14ebe485e8fc2c95663a3cbe6531e67e1ee94de87a0b8b45c6 | 校验 R08-002-stm32-mp1-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 2d1cf3df7bafcd324131de98a4415ce62a99db0c1fa7ed14a22c52c81960f26f | 校验 R08-002-stm32-mp1-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 533a99da560c8503cb56700ed0936636a869de4535638143e314fb7f9c7be567 | 校验 R08-002-stm32-mp1-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-mp1-porting-display）：适用 STM32MP157F-DK2，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-mp1-porting-001.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-porting-002.md)
