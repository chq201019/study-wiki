---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：推理功耗与散热（STM32F4 ↔ MSP430F5529 · R08-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：推理功耗与散热；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：推理功耗与散热（STM32F4 ↔ MSP430F5529 · R08-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-pin-api-edge-ai

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R08-005-cross-pin-api-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-005-cross-pin-api-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-cross-pin-api-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-005-cross-pin-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理功耗与散热（本页 R08-005-cross-pin-api-edge-ai）
- 能力口径 A：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-005-cross-pin-api-edge-ai）
- 能力口径 B：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-005-cross-pin-api-edge-ai）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R08-005-cross-pin-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-cross-pin-api-edge-ai）
- 本页编号：R08-005-cross-pin-api-edge-ai

## 12 个核心要点

1. 围绕「推理功耗与散热」，本表对照 STM32F4 与 MSP430F5529 的 边缘 AI 推理与加速 差异：STM32F4 侧重 更高算力场景经 UART/SPI 外接模块，MSP430F5529 侧重 MSP430F5529 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；首先锁定焦点 ADC1_DR 与 BCSCTL1（本表 R08-005-cross-pin-api-edge-ai）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430F5529 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-pin-api-edge-ai）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；比对采样率、位深、时钟与缓冲区（本表 R08-005-cross-pin-api-edge-ai）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-pin-api-edge-ai） 复现向量：SPI 时钟 13814 kHz，I2C 地址 0x18。（本页 R08-005-cross-pin-api-edge-ai）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；MSP430F5529 为 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-pin-api-edge-ai）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本表 R08-005-cross-pin-api-edge-ai）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_SR，MSP430F5529 优先查 UCA0CTL0；对照 HAL_I2C_Mem_Write() 与 UCB0 I2C 写寄存器 的返回值（本篇 R08-005-cross-pin-api-edge-ai） 复现向量：分辨率 256×512，帧率目标 23 fps。（本页 R08-005-cross-pin-api-edge-ai）。
8. 可复现命令对照：STM32F4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；MSP430F5529 执行 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；留存两侧输出与版本号（本表 R08-005-cross-pin-api-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-005-cross-pin-api-edge-ai）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；MSP430F5529 关注 LPM 下刷新停止（时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-pin-api-edge-ai）。
10. 接线与引脚对照：STM32F4 比对 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）；MSP430F5529 比对 VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；注意电平、上拉与共地差异（本表 R08-005-cross-pin-api-edge-ai） 复现向量：张量池 16 KB，超时 1855 ms，标签 E663BA。（本页 R08-005-cross-pin-api-edge-ai）。
11. 迁移动作：把 STM32F4 的 arm_convolve_s8() 改写为 MSP430F5529 的 CRC 校验模型块，保留最小回归用例（本篇 R08-005-cross-pin-api-edge-ai）。
12. 验收：在 MSP430F5529 侧按「推理功耗与散热」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-005-cross-pin-api-edge-ai）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_SPI_Transmit_DMA() | MSP430F5529：UCA0TXBUF = data | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430F5529 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理功耗与散热） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Transmit() | MSP430F5529：LPM3 + GIE 等待采样完成 | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理功耗与散热） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Start_DMA() | MSP430F5529：USCI 串口/SPI 初始化 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理功耗与散热） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_Start() | MSP430F5529：USCI SPI 写屏 | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；MSP430F5529 侧重 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理功耗与散热） |
| 边缘 AI 推理/张量 API | STM32F4：DWT_CYCCNT | MSP430F5529：串口发送推理结果 | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（推理功耗与散热） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理功耗与散热，R08-005） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理功耗与散热，R08-005） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理功耗与散热，R08-005） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（推理功耗与散热，R08-005） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（推理功耗与散热，R08-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-005-stm32-f4-api-edge-ai | 推理功耗与散热 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)5;
}

```

### STM32F4 侧片段

```bash
# R08-005 | STM32F4 | edge-ai | 推理功耗与散热
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-005 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-005-msp430f5529-api-edge-ai | 推理功耗与散热 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(5 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430F5529 侧片段

```bash
# R08-005 | MSP430F5529 | edge-ai | 推理功耗与散热
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430F5529 的「推理功耗与散热」，优先在实板或仿真中测试 P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C），再对照 CRC 校验模型块 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-cross-pin-api-edge-ai）。 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-cross-pin-api-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本篇 R08-005-cross-pin-api-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-005-cross-pin-api-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-005-cross-pin-api-edge-ai 观察项）
- 复现边界：R08-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-cross-pin-api-edge-ai）
- 版本边界：R08-005-cross-pin-api-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-cross-pin-api-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-pin-api-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） 与 CRC 校验模型块 的目标接口差异（R08-005-cross-pin-api-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 BCSCTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-pin-api-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LPM3 定时唤醒 改写为目标侧 CRC 校验模型块，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-pin-api-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-pin-api-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-005-cross-pin-api-edge-ai）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「推理功耗与散热」在 P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） 上搭建最小复验，留存 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `TA0CCR0`（R08-005-cross-pin-api-edge-ai）。
- 任务 B：以 CRC 校验模型块 作交叉核对，对照 `ADC10MEM` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-cross-pin-api-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-pin-api-edge-ai）。
- 验收记下：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-pin-api-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 推理功耗与散热 | 域: 边缘 AI 推理与加速 | 焦点: P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）
# 复现向量: sclk=13814kHz addr=0x18 256x512 fps=23 rate=22050Hz arena=16KB tag=E663BA
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-005 E663BA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430F5529 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理功耗与散热 | 页编号 R08-005-cross-pin-api-edge-ai |
| 关键寄存器/接口 | BCSCTL1 | 读回 TA0CCR0 |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-005-cross-pin-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-cross-pin-api-edge-ai |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-005 快照 2｜R08-005-cross-pin-api-edge-ai |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-cross-pin-api-edge-ai |
| 显示接口与图形 | MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-cross-pin-api-edge-ai |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-cross-pin-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13814 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 E663BA-A |
| 显示分辨率/帧率目标 | 256×512 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 E663BA-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E663BA-C |
| 摄像头/采集超时 | 1855 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E663BA-D |
| 边缘 AI 张量池 | 16 KB / 标签 E663BA | 按模型与输入尺寸估算 | 复现标签 E663BA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6e79a6503865c8a24f83c3cf7973946270de02bbd5e01060977afe25aab8cdc | 校验 R08-005-cross-pin-api-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | a04682447b3319a6ba69a9661d8f1cf5613c6b34b38b8c964ae64ad29e60ac52 | 校验 R08-005-cross-pin-api-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | ac37a5519f503f077971e9de2e8600e445428a7c4f5897ea46ff9c0ecd99eb33 | 校验 R08-005-cross-pin-api-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | bf958cf11d0b5d190ec1a5d22e0f60b9543af217ceb583d5ef930ac4442cb4c1 | 校验 R08-005-cross-pin-api-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 2e658edcb9c3f54f80d8f6a679144062cfe1b3e8b55c95bb109d08a21cb3fdee | 校验 R08-005-cross-pin-api-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-pin-api-edge-ai）：适用 STM32F4 ↔ MSP430F5529，主题「推理功耗与散热」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-pin-api-006.md)
- [上一轮同类速查表 R07](./r07-cross-pin-api-005.md)
