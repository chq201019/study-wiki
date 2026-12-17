---
title: "STM32H7 移植/验证速查表：从 STM32F3 迁到 STM32H7——低功耗显示刷新策略（STM32F3 → STM32H7 · R08-004）"
description: "STM32H7 移植/验证速查表：从 STM32F3 迁到 STM32H7——低功耗显示刷新策略；适用 STM32H745ZIT6（双核） 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 → STM32H7 / STM32H745ZIT6（双核） / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32H7 移植/验证速查表：从 STM32F3 迁到 STM32H7——低功耗显示刷新策略（STM32F3 → STM32H7 · R08-004）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-h7-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）（本页 R08-004-stm32-h7-porting-spi-lcd）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）（本页 R08-004-stm32-h7-porting-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-004-stm32-h7-porting-spi-lcd）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册（本页 R08-004-stm32-h7-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stm32-h7-porting-spi-lcd）
- 源平台口径：STM32F3 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-h7-porting-spi-lcd）
- 目标平台口径：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-stm32-h7-porting-spi-lcd）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R08-004-stm32-h7-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stm32-h7-porting-spi-lcd）
- 本页编号：R08-004-stm32-h7-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F3 到 STM32H7：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 STM32F3 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，列出差异清单（本篇 R08-004-stm32-h7-porting-spi-lcd）。
2. 型号与版本基线：STM32H7（STM32H745ZIT6（双核））配合 STM32CubeF3 v1.11.x 与 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册；源平台 STM32F3 的接口、时钟与驱动需逐项映射到 STM32H7（本篇 R08-004-stm32-h7-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F3 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-stm32-h7-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；重新计算采样率/位深/时钟与缓冲（本表 R08-004-stm32-h7-porting-spi-lcd） 复现向量：SPI 时钟 3498 kHz，I2C 地址 0x1F。（本页 R08-004-stm32-h7-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-stm32-h7-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F3 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stm32-h7-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表 R08-004-stm32-h7-porting-spi-lcd） 复现向量：分辨率 256×512，帧率目标 34 fps。（本页 R08-004-stm32-h7-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_DR / HAL_GPIO_WritePin() 改写为 SPI1_DR / HAL_GPIO_WritePin()（本表 R08-004-stm32-h7-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-004-stm32-h7-porting-spi-lcd）。
9. 命令改写：源侧 `cmake --build build --target firmware` 改为目标侧 `cmake --build build --target firmware`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-004-stm32-h7-porting-spi-lcd）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 I2C 触摸无应答（地址/上拉/引脚复用）；在 STM32H7 上复现并记下修复前后日志（本表 R08-004-stm32-h7-porting-spi-lcd） 复现向量：张量池 128 KB，超时 428 ms，标签 4B359A。（本页 R08-004-stm32-h7-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 PB0/PB1（TIM3_CH3/CH4），目标侧比对 PB6/PB7（I2C1/TIM4）；查明上拉、电平转换与供电去耦（本篇 R08-004-stm32-h7-porting-spi-lcd）。
12. 验收：在 STM32H7 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F3 的帧率/采样/时延并留存证据（本篇 R08-004-stm32-h7-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F3 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F3：PB0/PB1（TIM3_CH3/CH4） | STM32H7：PB6/PB7（I2C1/TIM4） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F3 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F3：SPI1_SR | STM32H7：SPI1_SR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F3 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F3：HAL_I2C_Mem_Write() | STM32H7：HAL_I2C_Mem_Write() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F3 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F3：HAL_SPI_Transmit 返回 HAL_TIMEOUT | STM32H7：HAL_SPI_Transmit 返回 HAL_TIMEOUT | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F3 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F3：cmake --build build --target firmware | STM32H7：cmake --build build --target firmware | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F3 与 STM32H7 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32F3 侧片段

```c
/* R08-004-stm32-f3-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F3 侧片段

```bash
# R08-004 | STM32F3 | spi-lcd | 低功耗显示刷新策略
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

### STM32H7 侧片段

```c
/* R08-004-stm32-h7-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32H7 侧片段

```bash
# R08-004 | STM32H7 | spi-lcd | 低功耗显示刷新策略
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「低功耗显示刷新策略」时，把 PB0/PB1（TIM3_CH3/4） 作为入口、HAL_SPI_Transmit_DMA() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-stm32-h7-porting-spi-lcd）。 本表给出从 STM32F3 平台迁到 STM32H7 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stm32-h7-porting-spi-lcd）。

## 易错点与边界条件

- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本篇 R08-004-stm32-h7-porting-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-004-stm32-h7-porting-spi-lcd 观察项）
- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-004-stm32-h7-porting-spi-lcd 观察项）
- 设定边界：PB0/PB1（TIM3_CH3/4） 与 HAL_SPI_Transmit_DMA() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位（本篇 R08-004-stm32-h7-porting-spi-lcd）
- 版本边界：R08-004-stm32-h7-porting-spi-lcd 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-h7-porting-spi-lcd）

## 从 STM32F3 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F3 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB0/PB1（TIM3_CH3/4） 与 HAL_SPI_Transmit_DMA() 的目标接口差异（R08-004-stm32-h7-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stm32-h7-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2C_Mem_Write() 改写为目标侧 HAL_GPIO_WritePin()，重写屏/音频/摄像头初始化与错误恢复（R08-004-stm32-h7-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stm32-h7-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-004-stm32-h7-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32H745ZIT6（双核））：围绕「低功耗显示刷新策略」在 PB0/PB1（TIM3_CH3/4） 上搭建最小测试，留存 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `SPI1_DR`（R08-004-stm32-h7-porting-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉排查，对照 `GPIOA_BSRR` 与 `PF0–PF15（FMC/ADC，按封装）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-h7-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/引脚复用）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-h7-porting-spi-lcd）。
- 验收记下：型号 STM32H745ZIT6（双核）｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-h7-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: PB0/PB1（TIM3_CH3/4）
# 复现向量: sclk=3498kHz addr=0x1F 256x512 fps=34 rate=48000Hz arena=128KB tag=4B359A
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 4B359A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H745ZIT6（双核） | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stm32-h7-porting-spi-lcd |
| 关键寄存器/接口 | SPI1_SR | 读回 SPI1_DR |
| 关键 API/命令 | HAL_I2C_Mem_Write() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | HAL_SPI_Transmit 返回 HAL_TIMEOUT | 复核 I2C 触摸无应答（地址/上拉/引脚复用） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17（R08-004-stm32-h7-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-h7-porting-spi-lcd |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-h7-porting-spi-lcd |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-h7-porting-spi-lcd |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-h7-porting-spi-lcd |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-h7-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3498 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 4B359A-A |
| 显示分辨率/帧率目标 | 256×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 4B359A-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4B359A-C |
| 摄像头/采集超时 | 428 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4B359A-D |
| 边缘 AI 张量池 | 128 KB / 标签 4B359A | 按模型与输入尺寸估算 | 复现标签 4B359A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 65c615b0e729f0697b8fcb82f3bff521a03817fed73544ed7259da277f9d7201 | 校验 R08-004-stm32-h7-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 7bfed791b2b01bcb8296356f8074d19b117c4f05a280467f3955092b2809b3e0 | 校验 R08-004-stm32-h7-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | c1c286c51b7e82fa7330ef719f9a9b71a8c573ecb77b9e41342059821e471c49 | 校验 R08-004-stm32-h7-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 401e1ce6bc2f0f42e7ad04f999abdc536415370ed581e20421b8206080f4ccbc | 校验 R08-004-stm32-h7-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | dab6599c7cd841cce32923a996b200c5d0b60eaac53e59ee28a23d6e55fb45a9 | 校验 R08-004-stm32-h7-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stm32-h7-porting-spi-lcd）：适用 STM32H745ZIT6（双核），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stm32-h7-porting-005.md)
- [上一轮同类速查表 R07](./r07-stm32-h7-porting-004.md)
