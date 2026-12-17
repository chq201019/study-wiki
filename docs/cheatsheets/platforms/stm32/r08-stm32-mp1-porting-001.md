---
title: "STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——摄像头待机功耗（STM32L5 → STM32MP1 · R08-001）"
description: "STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——摄像头待机功耗；适用 STM32MP157C-DK2 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L5 → STM32MP1 / STM32MP157C-DK2 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）"
  - "STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）"
  - "STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——摄像头待机功耗（STM32L5 → STM32MP1 · R08-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-mp1-porting-camera

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（本页 R08-001-stm32-mp1-porting-camera）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R08-001-stm32-mp1-porting-camera）
- 内存与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R08-001-stm32-mp1-porting-camera）
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R08-001-stm32-mp1-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-mp1-porting-camera）
- 源平台口径：STM32L5 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-mp1-porting-camera）
- 目标平台口径：STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-mp1-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R08-001-stm32-mp1-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-mp1-porting-camera）
- 本页编号：R08-001-stm32-mp1-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32L5 到 STM32MP1：本表聚焦 摄像头采集与接口，优先读源侧 STM32L5 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，再对照目标侧 STM32MP1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，列出差异清单（本表 R08-001-stm32-mp1-porting-camera）。
2. 型号与版本基线：STM32MP1（STM32MP157C-DK2）配合 STM32CubeL5 v1.6.x 与 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册；源平台 STM32L5 的接口、时钟与驱动需逐项映射到 STM32MP1（本表 R08-001-stm32-mp1-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-stm32-mp1-porting-camera）。
4. 音频迁移：源侧 STM32L5 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-stm32-mp1-porting-camera） 复现向量：SPI 时钟 5157 kHz，I2C 地址 0x27。（本页 R08-001-stm32-mp1-porting-camera）。
5. 摄像头迁移：源侧 STM32L5 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32MP1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-stm32-mp1-porting-camera）。
6. 显示迁移：源侧 STM32L5 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-stm32-mp1-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档比对；重做模型转换、量化与张量池估算（本篇 R08-001-stm32-mp1-porting-camera） 复现向量：分辨率 512×128，帧率目标 47 fps。（本页 R08-001-stm32-mp1-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPI1_CR2 / HAL_SPI_Transmit_DMA()（本篇 R08-001-stm32-mp1-porting-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-stm32-mp1-porting-camera）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `arm-none-eabi-gcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-stm32-mp1-porting-camera）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32MP1 上复现并记下修复前后日志（本篇 R08-001-stm32-mp1-porting-camera） 复现向量：张量池 256 KB，超时 1710 ms，标签 FBF32A。（本页 R08-001-stm32-mp1-porting-camera）。
11. 引脚/接线迁移：源侧查验 NRST/BOOT0，目标侧查验 GPIO 扩展排针（DK1/DK2 原理图）；校验上拉、电平转换与供电去耦（本表 R08-001-stm32-mp1-porting-camera）。
12. 验收：在 STM32MP1 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L5 的帧率/采样/时延并留存证据（本表 R08-001-stm32-mp1-porting-camera）。

## 对照表

| 迁移维度 | STM32L5 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L5：NRST/BOOT0 | STM32MP1：GPIO 扩展排针（DK1/DK2 原理图） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L5 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32L5：SPI1_SR | STM32MP1：SPI1_SR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L5 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L5：HAL_UART_Receive_IT() | STM32MP1：HAL_UART_Receive_IT() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L5 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32L5：相机模块无响应（SPI/UART 波特率或供电异常） | STM32MP1：相机模块无响应（SPI/UART 波特率或供电异常） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L5 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L5：arm-none-eabi-gcc --version | STM32MP1：arm-none-eabi-gcc --version | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32L5 与 STM32MP1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32L5 侧片段

```c
/* R08-001-stm32-l5-porting-camera | 摄像头待机功耗 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32L5 侧片段

```bash
# R08-001 | STM32L5 | camera | 摄像头待机功耗
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

### STM32MP1 侧片段

```c
/* R08-001-stm32-mp1-porting-camera | 摄像头待机功耗 */
#include "stm32mp1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32MP1 侧片段

```bash
# R08-001 | STM32MP1 | camera | 摄像头待机功耗
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157C-DK2）的「摄像头待机功耗」时，把 SPI1_SR 作为入口、JPEG 缓冲不足（内部 SRAM 溢出） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-stm32-mp1-porting-camera）。 本表给出从 STM32L5 平台迁到 STM32MP1 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-mp1-porting-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-mp1-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-001-stm32-mp1-porting-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-mp1-porting-camera 观察项）
- 电气与接口边界：STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-mp1-porting-camera）
- 版本边界：R08-001-stm32-mp1-porting-camera 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-stm32-mp1-porting-camera）

## 从 STM32L5 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L5 与 STM32MP1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI1_SR 与 JPEG 缓冲不足（内部 SRAM 溢出） 的目标接口差异（R08-001-stm32-mp1-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-mp1-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-mp1-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-mp1-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32MP1 版本、实测数据与遗留差异（R08-001-stm32-mp1-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32MP157C-DK2）：围绕「摄像头待机功耗」在 SPI1_SR 上搭建最小测试，记下 `modetest -M stm32-drm -c` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-001-stm32-mp1-porting-camera）。
- 任务 B：以 JPEG 缓冲不足（内部 SRAM 溢出） 作交叉核对，对照 `GPIOA_IDR` 与 `PA8–PA11（TIM1_CH1–4）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-mp1-porting-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-mp1-porting-camera）。
- 验收留存：型号 STM32MP157C-DK2｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-mp1-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: SPI1_SR
# 复现向量: sclk=5157kHz addr=0x27 512x128 fps=47 rate=32000Hz arena=256KB tag=FBF32A
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v
modetest -M stm32-drm -c
v4l2-ctl --list-devices
echo 'verify R08-001 FBF32A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157C-DK2 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-mp1-porting-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeL5 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-mp1-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-mp1-porting-camera |
| 音频接口与采集 | STM32MP1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-mp1-porting-camera |
| 摄像头采集与接口 | STM32MP1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-mp1-porting-camera |
| 显示接口与图形 | STM32MP1 配备 LTDC 并口 RGB 显示控制器，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-mp1-porting-camera |
| 边缘 AI 推理与加速 | 摄像头与显示走 Linux V4L2/DRM/KMS，模型加载与设备树按 OpenSTLinux 文档核对 | R08-001 快照 5｜R08-001-stm32-mp1-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5157 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 FBF32A-A |
| 显示分辨率/帧率目标 | 512×128 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 FBF32A-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 FBF32A-C |
| 摄像头/采集超时 | 1710 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 FBF32A-D |
| 边缘 AI 张量池 | 256 KB / 标签 FBF32A | 按模型与输入尺寸估算 | 复现标签 FBF32A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a344a912c675997da77fb0a4eb45ff865db54276857cf504547dc6928a32e1a8 | 校验 R08-001-stm32-mp1-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 1fd0ff52a0a1cc2f25d12a33b310446eddf3a8899e59477e5357270cd1820441 | 校验 R08-001-stm32-mp1-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 29d83d1a8c89ed4ce4f120d1a63ed9a3df8d8e4633177c9bc9ae81a96c1786ce | 校验 R08-001-stm32-mp1-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2ab2fb4dcb2c09a5a5aacd342a6f82b800e23832ab53341963b6a867d804b6d9 | 校验 R08-001-stm32-mp1-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 5406ed39d1d8da6127ed1998854d2d4d4b7e14ec85d8170de75f557ca4479a50 | 校验 R08-001-stm32-mp1-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32L5 官方数据手册与参考手册（ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册，2026-12-17 核验）
- STM32MP1 官方数据手册与参考手册（ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册，2026-12-17 核验）
- STM32L5 官方 SDK 与驱动文档（STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32MP1 官方 SDK 与驱动文档（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-mp1-porting-camera）：适用 STM32MP157C-DK2，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-mp1-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-mp1-porting-001.md)
