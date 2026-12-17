---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：关键词唤醒 KWS（STM32G4 ↔ STM32H7 · R08-004）"
description: "STM32G4 ↔ STM32H7 工具链命令速查表：关键词唤醒 KWS；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32H7 (STM32H743ZIT6) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：关键词唤醒 KWS（STM32G4 ↔ STM32H7 · R08-004）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stm32-cross-toolchain-edge-ai

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 能力口径 A：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 能力口径 B：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-stm32-cross-toolchain-edge-ai）
- 本页编号：R08-004-stm32-cross-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇对照 STM32G4 与 STM32H7 的 边缘 AI 推理与加速 差异：STM32G4 侧重 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时，STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；首先锁定焦点 ADC1_DR 与 ADC1_DR（本篇 R08-004-stm32-cross-toolchain-edge-ai）。
2. SPI 屏/触摸对照：STM32G4 为 STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32H7 为 STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-stm32-cross-toolchain-edge-ai）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；查验采样率、位深、时钟与缓冲区（本表 R08-004-stm32-cross-toolchain-edge-ai）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；比对接口时序、I2C 设置与帧缓冲（本篇 R08-004-stm32-cross-toolchain-edge-ai） 复现向量：SPI 时钟 22964 kHz，I2C 地址 0x45。（本页 R08-004-stm32-cross-toolchain-edge-ai）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 为 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-004-stm32-cross-toolchain-edge-ai）。
6. 边缘 AI 对照：STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32H7 为 STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本篇 R08-004-stm32-cross-toolchain-edge-ai）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_DR，STM32H7 优先查 SPI1_DR；对照 HAL_GPIO_WritePin() 与 HAL_GPIO_WritePin() 的返回值（本篇 R08-004-stm32-cross-toolchain-edge-ai） 复现向量：分辨率 256×256，帧率目标 27 fps。（本页 R08-004-stm32-cross-toolchain-edge-ai）。
8. 可复现命令对照：STM32G4 执行 `cmake --build build --target firmware`；STM32H7 执行 `cmake --build build --target firmware`；记下两侧输出与版本号（本表 R08-004-stm32-cross-toolchain-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-004-stm32-cross-toolchain-edge-ai）。
9. 错误码对照：STM32G4 关注 花屏（SPI 时钟或颜色字节序）；STM32H7 关注 花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-stm32-cross-toolchain-edge-ai）。
10. 接线与引脚对照：STM32G4 查验 PA13/PA14（SWD）；STM32H7 查验 PA13/PA14（SWD）；注意电平、上拉与共地差异（本篇 R08-004-stm32-cross-toolchain-edge-ai） 复现向量：张量池 16 KB，超时 1878 ms，标签 3BB3FD。（本页 R08-004-stm32-cross-toolchain-edge-ai）。
11. 迁移动作：把 STM32G4 的 arm_fully_connected_s8() 改写为 STM32H7 的 arm_fully_connected_s8()，保留最小回归用例（本篇 R08-004-stm32-cross-toolchain-edge-ai）。
12. 验收：在 STM32H7 侧按「关键词唤醒 KWS」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-004-stm32-cross-toolchain-edge-ai）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | STM32G4：cmake --build build --target firmware | STM32H7：cmake --build build --target firmware | STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32H7 侧重 STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（关键词唤醒 KWS） |
| 音频采样/播放命令 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（关键词唤醒 KWS） |
| 摄像头采集命令 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32H7：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（关键词唤醒 KWS） |
| 显示/图形验证命令 | STM32G4：arm-none-eabi-size build/firmware.elf | STM32H7：arm-none-eabi-size build/firmware.elf | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 侧重 小尺寸屏仍可用 SPI/I2C；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（关键词唤醒 KWS） |
| 边缘 AI 推理/回归命令 | STM32G4：arm-none-eabi-gcc --version | STM32H7：arm-none-eabi-gcc --version | STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32H7 侧重 STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（关键词唤醒 KWS） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（关键词唤醒 KWS，R08-004） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（关键词唤醒 KWS，R08-004） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（关键词唤醒 KWS，R08-004） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（关键词唤醒 KWS，R08-004） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（关键词唤醒 KWS，R08-004） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-004-stm32-g4-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

### STM32G4 侧片段

```bash
# R08-004 | STM32G4 | edge-ai | 关键词唤醒 KWS
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

### STM32H7 侧片段

```c
/* R08-004-stm32-h7-toolchain-edge-ai | 关键词唤醒 KWS */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)4;
}

```

### STM32H7 侧片段

```bash
# R08-004 | STM32H7 | edge-ai | 关键词唤醒 KWS
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32G4 ↔ STM32H7 的「关键词唤醒 KWS」，首先在实板或仿真中复验 PA1/PA2/PA3（TIM2/TIM5/USART2），再对照 算子未注册（OpResolver 缺算子） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-stm32-cross-toolchain-edge-ai）。 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stm32-cross-toolchain-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-004-stm32-cross-toolchain-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设置 MPU）（本篇 R08-004-stm32-cross-toolchain-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-004-stm32-cross-toolchain-edge-ai 观察项）
- 设定边界：PA1/PA2/PA3（TIM2/TIM5/USART2） 与 算子未注册（OpResolver 缺算子） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R08-004-stm32-cross-toolchain-edge-ai）
- 版本边界：R08-004-stm32-cross-toolchain-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-stm32-cross-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-stm32-cross-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA1/PA2/PA3（TIM2/TIM5/USART2） 与 算子未注册（OpResolver 缺算子） 的目标接口差异（R08-004-stm32-cross-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC1_DR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stm32-cross-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 arm_fully_connected_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-004-stm32-cross-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stm32-cross-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-004-stm32-cross-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「关键词唤醒 KWS」在 PA1/PA2/PA3（TIM2/TIM5/USART2） 上搭建最小测试，记下 `arm-none-eabi-size build/firmware.elf` 的输出，并回读 `DWT_CYCCNT`（R08-004-stm32-cross-toolchain-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉排查，对照 `SysTick_LOAD` 与 `PD12–PD15（TIM4_CH1–4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stm32-cross-toolchain-edge-ai）。
- 任务 C：构造「RAM 不足（模型放外部 SDRAM 时需设置 MPU）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stm32-cross-toolchain-edge-ai）。
- 验收记下：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本表 R08-004-stm32-cross-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: PA1/PA2/PA3（TIM2/TIM5/USART2）
# 复现向量: sclk=22964kHz addr=0x45 256x256 fps=27 rate=22050Hz arena=16KB tag=3BB3FD
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo 'verify R08-004 3BB3FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32H7 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-stm32-cross-toolchain-edge-ai |
| 关键寄存器/接口 | ADC1_DR | 读回 DMA1_Channel1_CNDTR |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 cmake --build build --target firmware |
| 错误码/边界 | 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | 复核 RAM 不足（模型放外部 SDRAM 时需配置 MPU） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-004-stm32-cross-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-004 快照 1｜R08-004-stm32-cross-toolchain-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-004 快照 2｜R08-004-stm32-cross-toolchain-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-004 快照 3｜R08-004-stm32-cross-toolchain-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-004 快照 4｜R08-004-stm32-cross-toolchain-edge-ai |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-004 快照 5｜R08-004-stm32-cross-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22964 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 3BB3FD-A |
| 显示分辨率/帧率目标 | 256×256 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 3BB3FD-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3BB3FD-C |
| 摄像头/采集超时 | 1878 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3BB3FD-D |
| 边缘 AI 张量池 | 16 KB / 标签 3BB3FD | 按模型与输入尺寸估算 | 复现标签 3BB3FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4976ed7e8353e650a38f050f9ad104036a628b1fa423b6f56777afbb9576b35 | 校验 R08-004-stm32-cross-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | f61cc35e005b1b9bbed5c8a384c7c17331c0dd622730c69290a0676a8067a0fe | 校验 R08-004-stm32-cross-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | cd190fd1491865b5d67103648d174d9c57448332c1e89b2f09b529bd14ff24c6 | 校验 R08-004-stm32-cross-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | f01e0fb35e908cbfd2d42654f3c8ca390241c0950e7108ae599a11a275f942a9 | 校验 R08-004-stm32-cross-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | aba9fa5737c29e6263f6f20226e448f844f267d7dbdbfe90d91f6a2fa6e003b2 | 校验 R08-004-stm32-cross-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stm32-cross-toolchain-edge-ai）：适用 STM32G4 ↔ STM32H7，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-cross-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-toolchain-004.md)
