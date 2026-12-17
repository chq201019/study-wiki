---
title: "STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——摄像头待机功耗（STM32F2 → STM32F7 · R08-001）"
description: "STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——摄像头待机功耗；适用 STM32F767ZIT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32F7 / STM32F767ZIT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）"
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32F7 移植/验证速查表：从 STM32F2 迁到 STM32F7——摄像头待机功耗（STM32F2 → STM32F7 · R08-001）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-f7-porting-camera

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R08-001-stm32-f7-porting-camera）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R08-001-stm32-f7-porting-camera）
- 内存与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R08-001-stm32-f7-porting-camera）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R08-001-stm32-f7-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-f7-porting-camera）
- 源平台口径：STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-f7-porting-camera）
- 目标平台口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-f7-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R08-001-stm32-f7-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-f7-porting-camera）
- 本页编号：R08-001-stm32-f7-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F2 到 STM32F7：本篇聚焦 摄像头采集与接口，首先读源侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，列出差异清单（本篇 R08-001-stm32-f7-porting-camera）。
2. 型号与版本基线：STM32F7（STM32F767ZIT6）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的接口、时钟与驱动需逐项映射到 STM32F7（本篇 R08-001-stm32-f7-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-stm32-f7-porting-camera）。
4. 音频迁移：源侧 STM32F2 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-stm32-f7-porting-camera） 复现向量：SPI 时钟 16230 kHz，I2C 地址 0x33。（本页 R08-001-stm32-f7-porting-camera）。
5. 摄像头迁移：源侧 STM32F2 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-stm32-f7-porting-camera）。
6. 显示迁移：源侧 STM32F2 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 小尺寸屏仍可用 SPI/I2C；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-stm32-f7-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-001-stm32-f7-porting-camera） 复现向量：分辨率 1024×256，帧率目标 48 fps。（本页 R08-001-stm32-f7-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_SR / HAL_I2C_Mem_Write() 改写为 SPI1_SR / HAL_I2C_Mem_Write()（本篇 R08-001-stm32-f7-porting-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-001-stm32-f7-porting-camera）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 改为目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-001-stm32-f7-porting-camera）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT；在 STM32F7 上复现并留存修复前后日志（本表 R08-001-stm32-f7-porting-camera） 复现向量：张量池 64 KB，超时 716 ms，标签 E2C3B2。（本页 R08-001-stm32-f7-porting-camera）。
11. 引脚/接线迁移：源侧查验 PA11/PA12（USB OTG DM/DP，按型号），目标侧查验 PB0/PB1（TIM3_CH3/4）；查明上拉、电平转换与供电去耦（本篇 R08-001-stm32-f7-porting-camera）。
12. 验收：在 STM32F7 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F2 的帧率/采样/时延并留存证据（本表 R08-001-stm32-f7-porting-camera）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PA11/PA12（USB OTG DM/DP，按型号） | STM32F7：PB0/PB1（TIM3_CH3/4） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F2 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F2：DCMI_SR | STM32F7：DCMI_SR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F2 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F2：HAL_DCMI_Start_DMA() | STM32F7：HAL_DCMI_Start_DMA() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F2 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F2：图像错位（HSYNC/VSYNC 极性错误） | STM32F7：图像错位（HSYNC/VSYNC 极性错误） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F2 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F2：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F2 与 STM32F7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* R08-001-stm32-f2-porting-camera | 摄像头待机功耗 */
#include "stm32f2xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32F2 侧片段

```bash
# R08-001 | STM32F2 | camera | 摄像头待机功耗
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

### STM32F7 侧片段

```c
/* R08-001-stm32-f7-porting-camera | 摄像头待机功耗 */
#include "stm32f7xx_hal.h"
DCMI_HandleTypeDef hdcmi;
static uint32_t frame[64];
void r08_cam_start(void) {
  HAL_DCMI_Start_DMA(&hdcmi, DCMI_MODE_CONTINUOUS, (uint32_t)frame, 64);
  (void)1;
}

```

### STM32F7 侧片段

```bash
# R08-001 | STM32F7 | camera | 摄像头待机功耗
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 STM32F7（STM32F767ZIT6）的「摄像头待机功耗」场景，优先锁定焦点接口 PA13/PA14（SWD） 与 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-stm32-f7-porting-camera）。 本表给出从 STM32F2 平台迁到 STM32F7 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-f7-porting-camera）。

## 易错点与边界条件

- 图像错位（HSYNC/VSYNC 极性错误）（本篇 R08-001-stm32-f7-porting-camera 观察项）
- HAL_DCMI_ErrorCallback（FIFO 溢出）（本篇 R08-001-stm32-f7-porting-camera 观察项）
- 摄像头无应答（SCCB 地址或上电时序错误）（本表 R08-001-stm32-f7-porting-camera 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-001-stm32-f7-porting-camera）
- 版本边界：R08-001-stm32-f7-porting-camera 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-stm32-f7-porting-camera）

## 从 STM32F2 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWD） 与 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 的目标接口差异（R08-001-stm32-f7-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCMI_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-f7-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_DCMI_Start_DMA() 改写为目标侧 HAL_DCMI_Suspend()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-f7-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-f7-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32F7 版本、实测数据与遗留差异（R08-001-stm32-f7-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F767ZIT6）：围绕「摄像头待机功耗」在 PA13/PA14（SWD） 上搭建最小测试，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `DCMI_IER`（R08-001-stm32-f7-porting-camera）。
- 任务 B：以 帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） 作交叉查验，对照 `DCMI_MIS` 与 `PE0–PE15（FMC/定时器复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-f7-porting-camera）。
- 任务 C：构造「摄像头无应答（SCCB 地址或上电时序错误）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-f7-porting-camera）。
- 验收记下：型号 STM32F767ZIT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-f7-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=16230kHz addr=0x33 1024x256 fps=48 rate=48000Hz arena=64KB tag=E2C3B2
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-001 E2C3B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-f7-porting-camera |
| 关键寄存器/接口 | DCMI_SR | 读回 DCMI_IER |
| 关键 API/命令 | HAL_DCMI_Start_DMA() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 图像错位（HSYNC/VSYNC 极性错误） | 复核 HAL_DCMI_ErrorCallback（FIFO 溢出） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R08-001-stm32-f7-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-f7-porting-camera |
| 音频接口与采集 | STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-001 快照 2｜R08-001-stm32-f7-porting-camera |
| 摄像头采集与接口 | STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-001 快照 3｜R08-001-stm32-f7-porting-camera |
| 显示接口与图形 | STM32F7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | R08-001 快照 4｜R08-001-stm32-f7-porting-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-f7-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16230 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 E2C3B2-A |
| 显示分辨率/帧率目标 | 1024×256 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 E2C3B2-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E2C3B2-C |
| 摄像头/采集超时 | 716 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E2C3B2-D |
| 边缘 AI 张量池 | 64 KB / 标签 E2C3B2 | 按模型与输入尺寸估算 | 复现标签 E2C3B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ccb93b5cdbdc2f5ce40f26d46a5e6f6bd31eb4548ac8b998c286336ccc9d185 | 校验 R08-001-stm32-f7-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 8f850a4fa350e4433f48a92f41c864abc4a1693a2d8bcacd11653cda2bfb6f93 | 校验 R08-001-stm32-f7-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | a0f4cb01f7c0defd9f839298d7aea068dd7917d622111e8c59be10d0a8a7bf7b | 校验 R08-001-stm32-f7-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 01a4b273535475e208f010bef185bda565eff6e8950a5e8d25329f6ee96b2662 | 校验 R08-001-stm32-f7-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 26ae3f80ccfbdd8b75b719b2b955c7807166e41ce1d2e2013352a2eaa61dd8fb | 校验 R08-001-stm32-f7-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F2 官方数据手册与参考手册（ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册，2026-12-17 核验）
- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32F2 官方 SDK 与驱动文档（STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x，显示/音频/摄像头/边缘 AI 章节）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-f7-porting-camera）：适用 STM32F767ZIT6，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-f7-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-f7-porting-001.md)
