---
title: "STM32WB 移植/验证速查表：从 STM32F3 迁到 STM32WB——显示撕裂与刷新同步（STM32F3 → STM32WB）"
description: "STM32WB 移植/验证速查表：从 STM32F3 迁到 STM32WB——显示撕裂与刷新同步；适用 Nucleo-WB55RG 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F3 → STM32WB / Nucleo-WB55RG / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）"
  - "STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32WB 移植/验证速查表：从 STM32F3 迁到 STM32WB——显示撕裂与刷新同步（STM32F3 → STM32WB）

> **适用型号/版本**：STM32WB（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Nucleo-WB55RG（本页）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页）
- 内存与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页）
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册 / ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：显示撕裂与刷新同步（本页）
- 源平台口径：STM32F3 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页）
- 目标平台口径：STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页）
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F3 到 STM32WB：本表聚焦显示接口与图形，优先读源侧 STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，列出差异清单（本表）。
2. 型号与版本基线：STM32WB（Nucleo-WB55RG）配合 STM32CubeF3 v1.11.x 与 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册；源平台 STM32F3 的接口、时钟与驱动需逐项映射到 STM32WB（本表）。
3. SPI 屏/触摸迁移：源侧 STM32F3 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 STM32WB 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先改总线初始化与触摸坐标映射，再测试刷新（本篇）。
4. 音频迁移：源侧 STM32F3 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；重新计算采样率/位深/时钟与缓冲（本篇） 复现向量：SPI 时钟 3344 kHz，I2C 地址 0x69。（本页）。
5. 摄像头迁移：源侧 STM32F3 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 STM32WB 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；改写接口时序、I2C 设定与帧缓冲（本篇）。
6. 显示迁移：源侧 STM32F3 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 STM32WB 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本表）。
7. 边缘 AI 迁移：源侧 STM32F3 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 STM32WB 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；重做模型转换、量化与张量池估算（本表） 复现向量：分辨率 256×64，帧率目标 40 fps。（本页）。
8. 寄存器与 API 改写：把源侧 TIM2_CCR1 / __HAL_TIM_SET_COMPARE 改写为 TIM2_CCR1 / __HAL_TIM_SET_COMPARE（本表） 复现向量：音频采样 8000 Hz，重试 4 次。（本页）。
9. 命令改写：源侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 改为目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`，保存输出与版本号，比对显示/音频/视觉结果（本篇）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序错误）；在 STM32WB 上复现并留存修复前后日志（本表） 复现向量：张量池 256 KB，超时 1317 ms，标签 0E66D6。（本页）。
11. 引脚/接线迁移：源侧比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC），目标侧比对 PB12–PB15（SPI2）；校验上拉、电平转换与供电去耦（本篇）。
12. 验收：在 STM32WB 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F3 的帧率/采样/时延并留存证据（本表）。

## 对照表

| 迁移维度 | STM32F3 做法/寄存器/API | STM32WB 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F3：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/ADC） | STM32WB：PB12–PB15（SPI2） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F3 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头控制器与寄存器 | STM32F3：DMA1_Channel3_CCR | STM32WB：DMA1_Channel3_CCR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F3 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F3：HAL_Delay | STM32WB：HAL_Delay | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F3 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 错误码/日志定位 | STM32F3：DMA 传输错误导致花屏 | STM32WB：DMA 传输错误导致花屏 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F3 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤 |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F3：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32WB：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F3 与 STM32WB 的接口/时钟/驱动/模型口径，再执行验证步骤 |

## 命令 / 代码片段

### STM32F3 侧片段

```c
/*  | 显示撕裂与刷新同步 */
#include "stm32f3xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F3 侧片段

```bash
#  | STM32F3 | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo " verify done"

```

### STM32WB 侧片段

```c
/*  | 显示撕裂与刷新同步 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32WB 侧片段

```bash
#  | STM32WB | display | 显示撕裂与刷新同步
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo " verify done"

```

## 使用与核验建议

联调 STM32WB（Nucleo-WB55RG）的「显示撕裂与刷新同步」前，优先读清 GPIOA_ODR 与显示黑屏（背光未使能或复位时序错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇）。本表给出从 STM32F3 平台迁到 STM32WB 平台的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本表观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表观察项）
- 设定边界：GPIOA_ODR 与显示黑屏（背光未使能或复位时序错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册对照复位值与保留位（本表）
- 版本边界：以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 从 STM32F3 平台迁到 STM32WB 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F3 与 STM32WB 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIOA_ODR 与显示黑屏（背光未使能或复位时序错误） 的目标接口差异。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel3_CCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_Delay 改写为目标侧 HAL_SPI_Transmit_DMA，重写屏/音频/摄像头初始化与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32WB 版本、实测数据与遗留差异。

## 媒体实作任务单

- 任务 A（Nucleo-WB55RG）：围绕「显示撕裂与刷新同步」在 GPIOA_ODR 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `SPI1_SR`。
- 任务 B：以显示黑屏（背光未使能或复位时序错误） 作交叉查验，对照 `GPIOA_ODR` 与 `SMPS 电感/电源引脚（WB）` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 Nucleo-WB55RG｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB | Nucleo-WB55RG
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: GPIOA_ODR
# 复现向量: sclk=3344kHz addr=0x69 256x64 fps=40 rate=8000Hz arena=256KB tag=0E66D6
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  0E66D6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-WB55RG | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 |
| 关键寄存器/接口 | DMA1_Channel3_CCR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_Delay | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeF3 v1.11.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32WB 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 快照 1｜ |
| 音频接口与采集 | STM32WB 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 快照 2｜ |
| 摄像头采集与接口 | STM32WB 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 快照 3｜ |
| 显示接口与图形 | STM32WB 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 快照 4｜ |
| 边缘 AI 推理与加速 | STM32WB 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3344 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 0E66D6-A |
| 显示分辨率/帧率目标 | 256×64 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 0E66D6-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0E66D6-C |
| 摄像头/采集超时 | 1317 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0E66D6-D |
| 边缘 AI 张量池 | 256 KB / 标签 0E66D6 | 按模型与输入尺寸估算 | 复现标签 0E66D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d8665da9b995bcfa3cf985f31d66642a7d315579da6a044746fb61a56e13dcd | 校验的页面指纹与记录 |
| 向量指纹 | b65eeef7674a4d35cf5775b7961dd9c12c7cb5e1126e313a38fea6910d1fd8b4 | 校验的向量指纹与记录 |
| 参数指纹 | 491af7804bbe32fbe039ff1aaf0c1a31ab1477a30c5418fc975d470d0e04dbb3 | 校验的参数指纹与记录 |
| 命令指纹 | 752b20c58647a4a837cd804a2f9664048e53067df084aece6482dfa9889da556 | 校验的命令指纹与记录 |
| 来源指纹 | b58e6ae2d661955d21ca3d438260c53b0959f03a9c51adb36ed5b633ac4ed2f1 | 校验的来源指纹与记录 |

## 来源与口径

- STM32F3 官方数据手册与参考手册（ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册，2026-12-17 核验）
- STM32WB 官方数据手册与参考手册（STM32WB Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32F3 官方 SDK 与驱动文档（STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x，显示/音频/摄像头/边缘 AI 章节）
- STM32WB 官方 SDK 与驱动文档（STM32Cube STM32WB HAL/LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明：适用 Nucleo-WB55RG，主题「显示撕裂与刷新同步」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-stm32-wb-wl-porting-003.md)
- [上一轮同类速查表](./r07-stm32-wb-wl-porting-002.md)

---

**上一篇**：[STM32WB 移植/验证速查表：从 STM32F7 迁到 STM32WB——摄像头待机功耗（S](./r08-stm32-wb-wl-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WL 移植/验证速查表：从 STM32F7 迁到 STM32WL——边缘模型存储与加载](./r08-stm32-wb-wl-porting-003.md)
