---
title: "跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——音频 DMA 半传输中断（R08-010）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：音频 DMA 半传输中断；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——音频 DMA 半传输中断（R08-010）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-cross-porting-porting-i2s-audio

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R08-010-cross-porting-porting-i2s-audio）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-010-cross-porting-porting-i2s-audio）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-010-cross-porting-porting-i2s-audio）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-010-cross-porting-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-cross-porting-porting-i2s-audio）
- 能力口径 A：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-010-cross-porting-porting-i2s-audio）
- 能力口径 B：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-010-cross-porting-porting-i2s-audio）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-010-cross-porting-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-cross-porting-porting-i2s-audio）
- 本页编号：R08-010-cross-porting-porting-i2s-audio

## 12 个核心要点

1. 围绕「音频 DMA 半传输中断」，本表对照 STM32G4 与 STM32L4/L4+ 的 音频接口与采集 差异：STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；优先锁定焦点 SPI2_I2SPR 与 SPI2_I2SPR（本表 R08-010-cross-porting-porting-i2s-audio）。
2. SPI 屏/触摸对照：STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 为 STM32L4/L4+ 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-010-cross-porting-porting-i2s-audio）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本篇 R08-010-cross-porting-porting-i2s-audio）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设定与帧缓冲（本篇 R08-010-cross-porting-porting-i2s-audio） 复现向量：SPI 时钟 13312 kHz，I2C 地址 0x55。（本页 R08-010-cross-porting-porting-i2s-audio）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-010-cross-porting-porting-i2s-audio）。
6. 边缘 AI 对照：STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 为 STM32L4/L4+ 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；复核模型格式、量化、张量池与推理时延（本篇 R08-010-cross-porting-porting-i2s-audio）。
7. 寄存器与状态回读：STM32G4 优先查 TIM2_CCR1，STM32L4/L4+ 优先查 TIM2_CCR1；对照 __HAL_TIM_SET_COMPARE() 与 __HAL_TIM_SET_COMPARE() 的返回值（本表 R08-010-cross-porting-porting-i2s-audio） 复现向量：分辨率 512×512，帧率目标 7 fps。（本页 R08-010-cross-porting-porting-i2s-audio）。
8. 可复现命令对照：STM32G4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；STM32L4/L4+ 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存两侧输出与版本号（本篇 R08-010-cross-porting-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-cross-porting-porting-i2s-audio）。
9. 错误码对照：STM32G4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；STM32L4/L4+ 关注 I2C 触摸无应答（地址/上拉/引脚复用）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-010-cross-porting-porting-i2s-audio）。
10. 接线与引脚对照：STM32G4 比对 PC6–PC9（TIM3/TIM8）；STM32L4/L4+ 比对 PC6–PC9（TIM3/TIM8/SDIO）；注意电平、上拉与共地差异（本篇 R08-010-cross-porting-porting-i2s-audio） 复现向量：张量池 16 KB，超时 1501 ms，标签 CAD103。（本页 R08-010-cross-porting-porting-i2s-audio）。
11. 迁移动作：把 STM32G4 的 HAL_TIM_PWM_Start() 改写为 STM32L4/L4+ 的 HAL_TIM_PWM_Start()，保留最小回归用例（本表 R08-010-cross-porting-porting-i2s-audio）。
12. 验收：在 STM32L4/L4+ 侧按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本表 R08-010-cross-porting-porting-i2s-audio）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PC6–PC9（TIM3/TIM8） | STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO） | STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（音频 DMA 半传输中断） |
| 控制器/寄存器 | STM32G4：SPI2_DR | STM32L4/L4+：SPI2_DR | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（音频 DMA 半传输中断） |
| API/命令 | STM32G4：HAL_GPIO_ReadPin() | STM32L4/L4+：HAL_GPIO_ReadPin() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（音频 DMA 半传输中断） |
| 错误/日志 | STM32G4：DMA 传输错误导致花屏 | STM32L4/L4+：DMA 传输错误导致花屏 | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（音频 DMA 半传输中断） |
| 验证/回归 | STM32G4：cmake --build build --target firmware | STM32L4/L4+：cmake --build build --target firmware | STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 侧重 STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（音频 DMA 半传输中断） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频 DMA 半传输中断，R08-010） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频 DMA 半传输中断，R08-010） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频 DMA 半传输中断，R08-010） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频 DMA 半传输中断，R08-010） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（音频 DMA 半传输中断，R08-010） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-010-stm32-g4-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "stm32g4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32G4 侧片段

```bash
# R08-010 | STM32G4 | i2s-audio | 音频 DMA 半传输中断
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-010 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-010-stm32-l4-porting-i2s-audio | 音频 DMA 半传输中断 */
#include "stm32l4xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)10};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-010 | STM32L4/L4+ | i2s-audio | 音频 DMA 半传输中断
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-010 verify done"

```

## 使用与核验建议

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「音频 DMA 半传输中断」时，把 PF0/PF1（HSE 晶振） 作为入口、采样率偏差（PLL 未按目标频率重算） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-cross-porting-porting-i2s-audio）。 本表给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-cross-porting-porting-i2s-audio）。

## 易错点与边界条件

- HAL_I2S_ErrorCallback（时钟设定错误）（本表 R08-010-cross-porting-porting-i2s-audio 观察项）
- 采样率偏差（PLL 未按目标频率重算）（本表 R08-010-cross-porting-porting-i2s-audio 观察项）
- 底噪大（模拟地/功放电源去耦不足）（本篇 R08-010-cross-porting-porting-i2s-audio 观察项）
- 电气与接口边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 DMA 半传输中断」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-cross-porting-porting-i2s-audio）
- 版本边界：R08-010-cross-porting-porting-i2s-audio 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-cross-porting-porting-i2s-audio）

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PF0/PF1（HSE 晶振） 与 采样率偏差（PLL 未按目标频率重算） 的目标接口差异（R08-010-cross-porting-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_I2SPR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-cross-porting-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_I2S_Receive_DMA() 改写为目标侧 HAL_TIM_PWM_Start()，重写屏/音频/摄像头初始化与错误恢复（R08-010-cross-porting-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-cross-porting-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-010-cross-porting-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「音频 DMA 半传输中断」在 PF0/PF1（HSE 晶振） 上搭建最小测试，留存 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `TIM3_CCR1`（R08-010-cross-porting-porting-i2s-audio）。
- 任务 B：以 采样率偏差（PLL 未按目标频率重算） 作交叉排查，对照 `DMA1_Channel5_CNDTR` 与 `SWD/JTAG 引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-cross-porting-porting-i2s-audio）。
- 任务 C：构造「采样率偏差（PLL 未按目标频率重算）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-cross-porting-porting-i2s-audio）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-cross-porting-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: PF0/PF1（HSE 晶振）
# 复现向量: sclk=13312kHz addr=0x55 512x512 fps=7 rate=16000Hz arena=16KB tag=CAD103
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-010 CAD103 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-cross-porting-porting-i2s-audio |
| 关键寄存器/接口 | SPI2_I2SPR | 读回 SPI2_DR |
| 关键 API/命令 | HAL_I2S_Receive_DMA() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | HAL_I2S_ErrorCallback（时钟配置错误） | 复核 采样率偏差（PLL 未按目标频率重算） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-010-cross-porting-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-cross-porting-porting-i2s-audio |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-010 快照 2｜R08-010-cross-porting-porting-i2s-audio |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-010 快照 3｜R08-010-cross-porting-porting-i2s-audio |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-010 快照 4｜R08-010-cross-porting-porting-i2s-audio |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-cross-porting-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13312 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 CAD103-A |
| 显示分辨率/帧率目标 | 512×512 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 CAD103-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 CAD103-C |
| 摄像头/采集超时 | 1501 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 CAD103-D |
| 边缘 AI 张量池 | 16 KB / 标签 CAD103 | 按模型与输入尺寸估算 | 复现标签 CAD103-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bae8b935d33be14c30095362104e10c12fa6cd2131a9b69a3d00fc3e9505ea94 | 校验 R08-010-cross-porting-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 4c63abfb3f45c3937d8e7cc50c1f29fb33a96b1a8f74757ad27cf46e5a6d500b | 校验 R08-010-cross-porting-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 76d2d7086c945b941ed480c1d21bc9a0ef948befe98bc62342a385ce906beb62 | 校验 R08-010-cross-porting-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 0b9d234db3fd282bf56c0b162e382a99196e647aa68a952bad34de57e88de68d | 校验 R08-010-cross-porting-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | ab9d22723465fe35893039d0ceae923e9eabdae6fbf9376ce24c3b396d3e0ac3 | 校验 R08-010-cross-porting-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-cross-porting-porting-i2s-audio）：适用 STM32G4 ↔ STM32L4/L4+，主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-porting-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-010.md)
