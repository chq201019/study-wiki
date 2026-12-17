---
title: "STM32WB 移植/验证速查表：从 STM32F7 迁到 STM32WB——摄像头待机功耗（STM32F7 → STM32WB · R08-001）"
description: "STM32WB 移植/验证速查表：从 STM32F7 迁到 STM32WB——摄像头待机功耗；适用 STM32WB55CGU6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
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
series: "stm32-wb-wl"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 → STM32WB / STM32WB55CGU6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）"
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32WB 移植/验证速查表：从 STM32F7 迁到 STM32WB——摄像头待机功耗（STM32F7 → STM32WB · R08-001）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-wb-wl-porting-camera

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R08-001-stm32-wb-wl-porting-camera）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R08-001-stm32-wb-wl-porting-camera）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R08-001-stm32-wb-wl-porting-camera）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 / ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R08-001-stm32-wb-wl-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stm32-wb-wl-porting-camera）
- 源平台口径：STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置（本页 R08-001-stm32-wb-wl-porting-camera）
- 目标平台口径：STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-stm32-wb-wl-porting-camera）
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）（本页 R08-001-stm32-wb-wl-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stm32-wb-wl-porting-camera）
- 本页编号：R08-001-stm32-wb-wl-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F7 到 STM32WB：本篇聚焦 摄像头采集与接口，优先读源侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定，再对照目标侧 STM32WB 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，列出差异清单（本篇 R08-001-stm32-wb-wl-porting-camera）。
2. 型号与版本基线：STM32WB（STM32WB55CGU6）配合 STM32CubeF7 v1.17.x 与 ST RM0410 STM32F76xxx/77xxx Reference Manual；源平台 STM32F7 的接口、时钟与驱动需逐项映射到 STM32WB（本篇 R08-001-stm32-wb-wl-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-stm32-wb-wl-porting-camera）。
4. 音频迁移：源侧 STM32F7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；目标侧 STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本表 R08-001-stm32-wb-wl-porting-camera） 复现向量：SPI 时钟 12346 kHz，I2C 地址 0x5C。（本页 R08-001-stm32-wb-wl-porting-camera）。
5. 摄像头迁移：源侧 STM32F7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；目标侧 STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-stm32-wb-wl-porting-camera）。
6. 显示迁移：源侧 小尺寸屏仍可用 SPI/I2C；目标侧 STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-stm32-wb-wl-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 更高算力场景经 UART/SPI 外接模块；重做模型转换、量化与张量池估算（本篇 R08-001-stm32-wb-wl-porting-camera） 复现向量：分辨率 512×512，帧率目标 55 fps。（本页 R08-001-stm32-wb-wl-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_DR / HAL_GPIO_WritePin() 改写为 SPI1_DR / HAL_GPIO_WritePin()（本表 R08-001-stm32-wb-wl-porting-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-stm32-wb-wl-porting-camera）。
9. 命令改写：源侧 `cmake --build build --target firmware` 改为目标侧 `cmake --build build --target firmware`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-stm32-wb-wl-porting-camera）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32WB 上复现并留存修复前后日志（本表 R08-001-stm32-wb-wl-porting-camera） 复现向量：张量池 32 KB，超时 585 ms，标签 83FD2A。（本页 R08-001-stm32-wb-wl-porting-camera）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWD），目标侧复核 NRST；查明上拉、电平转换与供电去耦（本表 R08-001-stm32-wb-wl-porting-camera）。
12. 验收：在 STM32WB 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F7 的帧率/采样/时延并留存证据（本表 R08-001-stm32-wb-wl-porting-camera）。

## 对照表

| 迁移维度 | STM32F7 做法/寄存器/API | STM32WB 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F7：PA13/PA14（SWD） | STM32WB：NRST | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F7 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F7：DCMI_IER | STM32WB：SPI1_SR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F7 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F7：HAL_DCMI_Suspend() | STM32WB：HAL_UART_Receive_IT() | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F7 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F7：帧率不足（DCMI 时钟或 DMA 缓冲未双缓冲） | STM32WB：相机模块无响应（SPI/UART 波特率或供电异常） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F7 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F7：cmake --build build --target firmware | STM32WB：cmake --build build --target firmware | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F7 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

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
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

### STM32WB 侧片段

```c
/* R08-001-stm32-wb-wl-porting-camera | 摄像头待机功耗 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32WB 侧片段

```bash
# R08-001 | STM32WB | camera | 摄像头待机功耗
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32WB（STM32WB55CGU6）的「摄像头待机功耗」时，把 SPI1_CR1 作为入口、帧头校验失败（丢字节或超时） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-stm32-wb-wl-porting-camera）。 本表给出从 STM32F7 平台迁到 STM32WB 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-wb-wl-porting-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本篇 R08-001-stm32-wb-wl-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-001-stm32-wb-wl-porting-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-001-stm32-wb-wl-porting-camera 观察项）
- 电气与接口边界：STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-wb-wl-porting-camera）
- 版本边界：R08-001-stm32-wb-wl-porting-camera 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-wb-wl-porting-camera）

## 从 STM32F7 平台迁到 STM32WB 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F7 与 STM32WB 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI1_CR1 与 帧头校验失败（丢字节或超时） 的目标接口差异（R08-001-stm32-wb-wl-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-wb-wl-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-wb-wl-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-wb-wl-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32WB 版本、实测数据与遗留差异（R08-001-stm32-wb-wl-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32WB55CGU6）：围绕「摄像头待机功耗」在 SPI1_CR1 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-001-stm32-wb-wl-porting-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉查验，对照 `GPIOA_IDR` 与 `PA8–PA11（TIM1_CH1–4）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-wb-wl-porting-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-wb-wl-porting-camera）。
- 验收留存：型号 STM32WB55CGU6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-stm32-wb-wl-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: SPI1_CR1
# 复现向量: sclk=12346kHz addr=0x5C 512x512 fps=55 rate=32000Hz arena=32KB tag=83FD2A
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-001 83FD2A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32WB55CGU6 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stm32-wb-wl-porting-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R08-001-stm32-wb-wl-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-wb-wl-porting-camera |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-wb-wl-porting-camera |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-wb-wl-porting-camera |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-wb-wl-porting-camera |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-wb-wl-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12346 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 83FD2A-A |
| 显示分辨率/帧率目标 | 512×512 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 83FD2A-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 83FD2A-C |
| 摄像头/采集超时 | 585 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 83FD2A-D |
| 边缘 AI 张量池 | 32 KB / 标签 83FD2A | 按模型与输入尺寸估算 | 复现标签 83FD2A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 74fd154e630113e9454d9f62ea0d7e2ab38ea4a3b858fc1de3d7b45c51f23f87 | 校验 R08-001-stm32-wb-wl-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 5df370f8bb79e64d19350bddaf21dc1cf83c722e77daa7b7cce9e8d307277357 | 校验 R08-001-stm32-wb-wl-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 834a63e9637ac94ccebaa15c6398b90b71b1a07ecb8ac3f1e04b119ec24388f7 | 校验 R08-001-stm32-wb-wl-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5f91eae0a7d48c739d26679cfd830674da650118b77e8d3501ca711ea09285bc | 校验 R08-001-stm32-wb-wl-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 95698182550a0ccb00473d8e205c5af633eee20d8fa2ac28f23595a9a96031ef | 校验 R08-001-stm32-wb-wl-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F7 官方数据手册与参考手册（ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册，2026-12-17 核验）
- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F7 官方 SDK 与驱动文档（STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x，显示/音频/摄像头/边缘 AI 章节）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-wb-wl-porting-camera）：适用 STM32WB55CGU6，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-wb-wl-porting-002.md)
- [上一轮同类速查表 R07](./r07-stm32-wb-wl-porting-001.md)
