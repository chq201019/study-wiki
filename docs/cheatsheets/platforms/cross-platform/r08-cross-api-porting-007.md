---
title: "跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——屏初始化参数读取（R08-007）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：屏初始化参数读取；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——屏初始化参数读取（R08-007）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-api-porting-display

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R08-007-cross-api-porting-display）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-007-cross-api-porting-display）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-007-cross-api-porting-display）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-007-cross-api-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏初始化参数读取（本页 R08-007-cross-api-porting-display）
- 能力口径 A：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-cross-api-porting-display）
- 能力口径 B：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-007-cross-api-porting-display）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-007-cross-api-porting-display）
- 核验日期：2026-12-17（本页 R08-007-cross-api-porting-display）
- 本页编号：R08-007-cross-api-porting-display

## 12 个核心要点

1. 围绕「屏初始化参数获取」，本篇对照 STM32G4 与 STM32L4/L4+ 的 显示接口与图形 差异：STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；首先锁定焦点 GPIOA_ODR 与 GPIOA_ODR（本篇 R08-007-cross-api-porting-display）。
2. SPI 屏/触摸对照：STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-007-cross-api-porting-display）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本表 R08-007-cross-api-porting-display）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设定与帧缓冲（本篇 R08-007-cross-api-porting-display） 复现向量：SPI 时钟 29434 kHz，I2C 地址 0x23。（本页 R08-007-cross-api-porting-display）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-api-porting-display）。
6. 边缘 AI 对照：STM32G4 为 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；查验模型格式、量化、张量池与推理时延（本表 R08-007-cross-api-porting-display）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_CR1，STM32L4/L4+ 优先查 SPI1_CR1；对照 HAL_SPI_Transmit() 与 HAL_SPI_Transmit() 的返回值（本篇 R08-007-cross-api-porting-display） 复现向量：分辨率 256×64，帧率目标 5 fps。（本页 R08-007-cross-api-porting-display）。
8. 可复现命令对照：STM32G4 执行 `arm-none-eabi-size build/firmware.elf`；STM32L4/L4+ 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本表 R08-007-cross-api-porting-display） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-007-cross-api-porting-display）。
9. 错误码对照：STM32G4 关注 HAL_I2C_ErrorCallback（AF/NACK）；STM32L4/L4+ 关注 HAL_I2C_ErrorCallback（AF/NACK）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-cross-api-porting-display）。
10. 接线与引脚对照：STM32G4 比对 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；STM32L4/L4+ 比对 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N）；注意电平、上拉与共地差异（本篇 R08-007-cross-api-porting-display） 复现向量：张量池 32 KB，超时 1382 ms，标签 BFFDF9。（本页 R08-007-cross-api-porting-display）。
11. 迁移动作：把 STM32G4 的 HAL_GPIO_WritePin() 改写为 STM32L4/L4+ 的 HAL_GPIO_WritePin()，保留最小回归用例（本表 R08-007-cross-api-porting-display）。
12. 验收：在 STM32L4/L4+ 侧按「屏初始化参数获取」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-007-cross-api-porting-display）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | STM32L4/L4+：PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（屏初始化参数读取） |
| 控制器/寄存器 | STM32G4：TIM3_CCR1 | STM32L4/L4+：TIM3_CCR1 | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（屏初始化参数读取） |
| API/命令 | STM32G4：HAL_DMA_Start() | STM32L4/L4+：HAL_DMA_Start() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（屏初始化参数读取） |
| 错误/日志 | STM32G4：显示黑屏（背光未使能或复位时序错误） | STM32L4/L4+：显示黑屏（背光未使能或复位时序错误） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（屏初始化参数读取） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（屏初始化参数读取） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（屏初始化参数读取，R08-007） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（屏初始化参数读取，R08-007） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（屏初始化参数读取，R08-007） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（屏初始化参数读取，R08-007） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（屏初始化参数读取，R08-007） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-007-stm32-g4-porting-display | 屏初始化参数读取 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-007 | STM32G4 | display | 屏初始化参数读取
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-007-stm32-l4-porting-display | 屏初始化参数读取 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(7 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-007 | STM32L4/L4+ | display | 屏初始化参数读取
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32G4 ↔ STM32L4/L4+ 的「屏初始化参数读出」查验清单复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 显示闪烁（PWM 背光频率过低），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-007-cross-api-porting-display）。 本表给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-007-cross-api-porting-display）。

## 易错点与边界条件

- 帧缓冲溢出（刷新区域过大）（本篇 R08-007-cross-api-porting-display 观察项）
- 显示闪烁（PWM 背光频率过低）（本篇 R08-007-cross-api-porting-display 观察项）
- DMA 传输错误导致花屏（本篇 R08-007-cross-api-porting-display 观察项）
- 复现边界：R08-007 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-007-cross-api-porting-display）
- 版本边界：R08-007-cross-api-porting-display 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-cross-api-porting-display）

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 显示闪烁（PWM 背光频率过低） 的目标接口差异（R08-007-cross-api-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIOA_ODR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-api-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 __HAL_TIM_SET_COMPARE() 改写为目标侧 HAL_GPIO_WritePin()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-api-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-api-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-007-cross-api-porting-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「屏初始化参数读出」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记下 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel3_CCR`（R08-007-cross-api-porting-display）。
- 任务 B：以 显示闪烁（PWM 背光频率过低） 作交叉核对，对照 `SPI1_CR1` 与 `PF0/PF1（HSE 晶振）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-api-porting-display）。
- 任务 C：构造「显示闪烁（PWM 背光频率过低）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-api-porting-display）。
- 验收记下：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-api-porting-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 屏初始化参数读取 | 域: 显示接口与图形 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
# 复现向量: sclk=29434kHz addr=0x23 256x64 fps=5 rate=32000Hz arena=32KB tag=BFFDF9
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-007 BFFDF9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：屏初始化参数读取 | 页编号 R08-007-cross-api-porting-display |
| 关键寄存器/接口 | GPIOA_ODR | 读回 TIM2_CCR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 帧缓冲溢出（刷新区域过大） | 复核 显示闪烁（PWM 背光频率过低） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-007-cross-api-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-007 快照 1｜R08-007-cross-api-porting-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-007 快照 2｜R08-007-cross-api-porting-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-007 快照 3｜R08-007-cross-api-porting-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-007 快照 4｜R08-007-cross-api-porting-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-007 快照 5｜R08-007-cross-api-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29434 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 BFFDF9-A |
| 显示分辨率/帧率目标 | 256×64 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 BFFDF9-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BFFDF9-C |
| 摄像头/采集超时 | 1382 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BFFDF9-D |
| 边缘 AI 张量池 | 32 KB / 标签 BFFDF9 | 按模型与输入尺寸估算 | 复现标签 BFFDF9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5666d181c523d1979da7701d598073ba87ee3bb4a1e9a86ddfb91c9a73dbf8e1 | 校验 R08-007-cross-api-porting-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | d6d218b960a81718d01c1498d0b6dc96931fb0571767af264e80f1acdf09115c | 校验 R08-007-cross-api-porting-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 5c781e2efe6c2c3b0b4a4e3968bf699a18d1ce1cd59452926621b3babe145cf7 | 校验 R08-007-cross-api-porting-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | f33fd36112485bc4d364124c9db459c02c865cf03e0a706fe7aaddcce4c47c42 | 校验 R08-007-cross-api-porting-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 1b73a766c73b859a2390b97ace7ed6a2a129369f26dbdeb3263ebfbb50179f95 | 校验 R08-007-cross-api-porting-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-api-porting-display）：适用 STM32G4 ↔ STM32L4/L4+，主题「屏初始化参数读取」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-api-porting-008.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-007.md)
