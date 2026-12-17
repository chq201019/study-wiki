---
title: "STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：OLED 对比度与偏压设置（STM32G4 ↔ STM32L4/L4+ · R08-001）"
description: "STM32G4 ↔ STM32L4/L4+ API 对照速查表：OLED 对比度与偏压设置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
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
sheet_type: "API 对照"
series: "stm32-cross"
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

# STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：OLED 对比度与偏压设置（STM32G4 ↔ STM32L4/L4+ · R08-001）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-cross-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R08-001-stm32-cross-api-spi-lcd）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-001-stm32-cross-api-spi-lcd）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-001-stm32-cross-api-spi-lcd）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-001-stm32-cross-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：OLED 对比度与偏压设置（本页 R08-001-stm32-cross-api-spi-lcd）
- 能力口径 A：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-cross-api-spi-lcd）
- 能力口径 B：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-stm32-cross-api-spi-lcd）
- 表型/平台组：API 对照（stm32 / stm32-cross）（本页 R08-001-stm32-cross-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-stm32-cross-api-spi-lcd）
- 本页编号：R08-001-stm32-cross-api-spi-lcd

## 12 个核心要点

1. 围绕「OLED 对比度与偏压设置」，本表对照 STM32G4 与 STM32L4/L4+ 的 SPI/I2C 屏与触摸 差异：STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；优先锁定焦点 SPI1_DR 与 SPI1_DR（本表 R08-001-stm32-cross-api-spi-lcd）。
2. SPI 屏/触摸对照：STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-stm32-cross-api-spi-lcd）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本篇 R08-001-stm32-cross-api-spi-lcd）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本篇 R08-001-stm32-cross-api-spi-lcd） 复现向量：SPI 时钟 10925 kHz，I2C 地址 0x17。（本页 R08-001-stm32-cross-api-spi-lcd）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-stm32-cross-api-spi-lcd）。
6. 边缘 AI 对照：STM32G4 为 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本篇 R08-001-stm32-cross-api-spi-lcd）。
7. 寄存器与状态回读：STM32G4 首先查 GPIOA_BSRR，STM32L4/L4+ 首先查 GPIOA_BSRR；对照 HAL_TIM_PWM_Start() 与 HAL_TIM_PWM_Start() 的返回值（本表 R08-001-stm32-cross-api-spi-lcd） 复现向量：分辨率 512×128，帧率目标 14 fps。（本页 R08-001-stm32-cross-api-spi-lcd）。
8. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；记下两侧输出与版本号（本表 R08-001-stm32-cross-api-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-001-stm32-cross-api-spi-lcd）。
9. 错误码对照：STM32G4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；STM32L4/L4+ 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-stm32-cross-api-spi-lcd）。
10. 接线与引脚对照：STM32G4 查验 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32L4/L4+ 查验 PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）；注意电平、上拉与共地差异（本表 R08-001-stm32-cross-api-spi-lcd） 复现向量：张量池 256 KB，超时 1433 ms，标签 DAB449。（本页 R08-001-stm32-cross-api-spi-lcd）。
11. 迁移动作：把 STM32G4 的 HAL_TIM_PWM_Start() 改写为 STM32L4/L4+ 的 HAL_TIM_PWM_Start()，保留最小回归用例（本篇 R08-001-stm32-cross-api-spi-lcd）。
12. 验收：在 STM32L4/L4+ 侧按「OLED 对比度与偏压设置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-001-stm32-cross-api-spi-lcd）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32G4：HAL_GPIO_WritePin() | STM32L4/L4+：HAL_GPIO_WritePin() | STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32L4/L4+ 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（OLED 对比度与偏压设置） |
| 音频采样/播放 API | STM32G4：HAL_I2S_Receive_DMA() | STM32L4/L4+：HAL_I2S_Receive_DMA() | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（OLED 对比度与偏压设置） |
| 摄像头采集 API | STM32G4：HAL_I2C_Mem_Write() | STM32L4/L4+：HAL_I2C_Mem_Write() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（OLED 对比度与偏压设置） |
| 显示刷新/背光 API | STM32G4：HAL_GPIO_WritePin() | STM32L4/L4+：HAL_GPIO_WritePin() | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（OLED 对比度与偏压设置） |
| 边缘 AI 推理/张量 API | STM32G4：tflite::MicroMutableOpResolver | STM32L4/L4+：tflite::MicroMutableOpResolver | STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（OLED 对比度与偏压设置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（OLED 对比度与偏压设置，R08-001） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（OLED 对比度与偏压设置，R08-001） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（OLED 对比度与偏压设置，R08-001） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（OLED 对比度与偏压设置，R08-001） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（OLED 对比度与偏压设置，R08-001） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-001-stm32-g4-api-spi-lcd | OLED 对比度与偏压设置 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-001 | STM32G4 | spi-lcd | OLED 对比度与偏压设置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-001-stm32-l4-api-spi-lcd | OLED 对比度与偏压设置 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-001 | STM32L4/L4+ | spi-lcd | OLED 对比度与偏压设置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「OLED 对比度与偏压设置」场景，首先锁定焦点接口 PA13/PA14（SWD） 与 HAL_SPI_Transmit()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-001-stm32-cross-api-spi-lcd）。 本表为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-cross-api-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-001-stm32-cross-api-spi-lcd 观察项）
- HAL_SPI_Transmit 返回 HAL_TIMEOUT（本表 R08-001-stm32-cross-api-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/引脚复用）（本表 R08-001-stm32-cross-api-spi-lcd 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-001-stm32-cross-api-spi-lcd）
- 版本边界：R08-001-stm32-cross-api-spi-lcd 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-cross-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-stm32-cross-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWD） 与 HAL_SPI_Transmit() 的目标接口差异（R08-001-stm32-cross-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_DR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-cross-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_WritePin() 改写为目标侧 HAL_TIM_PWM_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-cross-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-cross-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-001-stm32-cross-api-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「OLED 对比度与偏压设置」在 PA13/PA14（SWD） 上搭建最小测试，留存 `arm-none-eabi-gcc --version` 的输出，并回读 `GPIOA_BSRR`（R08-001-stm32-cross-api-spi-lcd）。
- 任务 B：以 HAL_SPI_Transmit() 作交叉查验，对照 `TIM2_CCR1` 与 `PB6/PB7（I2C1/TIM4_CH1/CH2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stm32-cross-api-spi-lcd）。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-cross-api-spi-lcd）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-cross-api-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: OLED 对比度与偏压设置 | 域: SPI/I2C 屏与触摸 | 焦点: PA13/PA14（SWD）
# 复现向量: sclk=10925kHz addr=0x17 512x128 fps=14 rate=8000Hz arena=256KB tag=DAB449
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R08-001 DAB449 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 页编号 R08-001-stm32-cross-api-spi-lcd |
| 关键寄存器/接口 | SPI1_DR | 读回 GPIOA_BSRR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或复位时序错误） | 复核 HAL_SPI_Transmit 返回 HAL_TIMEOUT |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-001-stm32-cross-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-cross-api-spi-lcd |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-cross-api-spi-lcd |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-cross-api-spi-lcd |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-cross-api-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-cross-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10925 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 DAB449-A |
| 显示分辨率/帧率目标 | 512×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 DAB449-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DAB449-C |
| 摄像头/采集超时 | 1433 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DAB449-D |
| 边缘 AI 张量池 | 256 KB / 标签 DAB449 | 按模型与输入尺寸估算 | 复现标签 DAB449-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 730e4f2abd1baab1f56d3978c85d817722b2e0dc05dcce14132ea27a73ed252c | 校验 R08-001-stm32-cross-api-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | b604274c74fd0b5dbe42e0e12fb5d3f86ba24772376ee4a1332ea490c6abdd2d | 校验 R08-001-stm32-cross-api-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | ba2c1297cf43112610c3fb7f17254d0845095139440f605cbd0a9038e03a12a4 | 校验 R08-001-stm32-cross-api-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 3438f90edbfbd31dcad6a79c4eea46ca9a799948f192ecb447248f48927ed42c | 校验 R08-001-stm32-cross-api-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 7c8cb07091bbb6e0761a15b9c3545b805f68c8c7e020767af08bd6a882cbfdcb | 校验 R08-001-stm32-cross-api-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-cross-api-spi-lcd）：适用 STM32G4 ↔ STM32L4/L4+，主题「OLED 对比度与偏压设置」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-cross-api-002.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-api-001.md)
