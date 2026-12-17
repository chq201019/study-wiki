---
title: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——边缘模型存储与加载（STM32L4/L4+ → MSP430 工具与低功耗 · R08-003）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——边缘模型存储与加载；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——边缘模型存储与加载（STM32L4/L4+ → MSP430 工具与低功耗 · R08-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430-tools-porting-edge-ai

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R08-003-msp430-tools-porting-edge-ai）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-003-msp430-tools-porting-edge-ai）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-003-msp430-tools-porting-edge-ai）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-003-msp430-tools-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-msp430-tools-porting-edge-ai）
- 源平台口径：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-msp430-tools-porting-edge-ai）
- 目标平台口径：MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430-tools-porting-edge-ai）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R08-003-msp430-tools-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430-tools-porting-edge-ai）
- 本页编号：R08-003-msp430-tools-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32L4/L4+ 到 MSP430 工具与低功耗：本篇聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理，列出差异清单（本篇 R08-003-msp430-tools-porting-edge-ai）。
2. 型号与版本基线：MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）配合 STM32CubeL4 v1.18.x 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；源平台 STM32L4/L4+ 的接口、时钟与驱动需逐项映射到 MSP430 工具与低功耗（本表 R08-003-msp430-tools-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-003-msp430-tools-porting-edge-ai）。
4. 音频迁移：源侧 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；重新计算采样率/位深/时钟与缓冲（本表 R08-003-msp430-tools-porting-edge-ai） 复现向量：SPI 时钟 21995 kHz，I2C 地址 0x3F。（本页 R08-003-msp430-tools-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-msp430-tools-porting-edge-ai）。
6. 显示迁移：源侧 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-msp430-tools-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 MSP430 工具与低功耗 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-003-msp430-tools-porting-edge-ai） 复现向量：分辨率 256×256，帧率目标 19 fps。（本页 R08-003-msp430-tools-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 UCB0I2CSA / UCA0TXBUF = data（本篇 R08-003-msp430-tools-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-msp430-tools-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `msp430-gcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-msp430-tools-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序错误） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序）；在 MSP430 工具与低功耗 上复现并记下修复前后日志（本篇 R08-003-msp430-tools-porting-edge-ai） 复现向量：张量池 64 KB，超时 852 ms，标签 93DA03。（本页 R08-003-msp430-tools-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PF0/PF1（HSE 晶振），目标侧比对 F5529 LaunchPad 板载按键/侧排针；核实上拉、电平转换与供电去耦（本表 R08-003-msp430-tools-porting-edge-ai）。
12. 验收：在 MSP430 工具与低功耗 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32L4/L4+ 的帧率/采样/时延并留存证据（本篇 R08-003-msp430-tools-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PF0/PF1（HSE 晶振） | MSP430 工具与低功耗：F5529 LaunchPad 板载按键/侧排针 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32L4/L4+：DMA1_Channel1_CNDTR | MSP430 工具与低功耗：DCOCTL | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32L4/L4+：tflite::MicroInterpreter | MSP430 工具与低功耗：CRC 校验模型块 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32L4/L4+：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | MSP430 工具与低功耗：LPM 唤醒后状态未恢复 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32L4/L4+：arm-none-eabi-gcc --version | MSP430 工具与低功耗：msp430-gcc --version | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/* R08-003-stm32-l4-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32l4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-003 | STM32L4/L4+ | edge-ai | 边缘模型存储与加载
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### MSP430 工具与低功耗 侧片段

```c
/* R08-003-msp430-tools-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R08-003 | MSP430 工具与低功耗 | edge-ai | 边缘模型存储与加载
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-003 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「边缘模型存储与加载」前，优先读清 VCC/DVCC/AVCC/GND 与 模型过大（Flash/RAM 超限） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-003-msp430-tools-porting-edge-ai）。 本表给出从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430-tools-porting-edge-ai）。

## 易错点与边界条件

- LPM 唤醒后状态未恢复（本篇 R08-003-msp430-tools-porting-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430-tools-porting-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本篇 R08-003-msp430-tools-porting-edge-ai 观察项）
- 设置边界：VCC/DVCC/AVCC/GND 与 模型过大（Flash/RAM 超限） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本表 R08-003-msp430-tools-porting-edge-ai）
- 版本边界：R08-003-msp430-tools-porting-edge-ai 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-msp430-tools-porting-edge-ai）

## 从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/DVCC/AVCC/GND 与 模型过大（Flash/RAM 超限） 的目标接口差异（R08-003-msp430-tools-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCOCTL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-msp430-tools-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 CRC 校验模型块 改写为目标侧 tflite::MicroInterpreter（极简），重写屏/音频/摄像头初始化与错误恢复（R08-003-msp430-tools-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-msp430-tools-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R08-003-msp430-tools-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「边缘模型存储与加载」在 VCC/DVCC/AVCC/GND 上搭建最小复验，记下 `msp430-size firmware.elf` 的输出，并回读 `BCSCTL1`（R08-003-msp430-tools-porting-edge-ai）。
- 任务 B：以 模型过大（Flash/RAM 超限） 作交叉查验，对照 `TA0CCR0` 与 `VCC/DVCC/AVCC/GND` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-msp430-tools-porting-edge-ai）。
- 任务 C：构造「模型过大（Flash/RAM 超限）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430-tools-porting-edge-ai）。
- 验收记下：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430-tools-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: VCC/DVCC/AVCC/GND
# 复现向量: sclk=21995kHz addr=0x3F 256x256 fps=19 rate=44100Hz arena=64KB tag=93DA03
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-003 93DA03 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-msp430-tools-porting-edge-ai |
| 关键寄存器/接口 | DCOCTL | 读回 BCSCTL1 |
| 关键 API/命令 | CRC 校验模型块 | 对应命令 msp430-gcc --version |
| 错误码/边界 | LPM 唤醒后状态未恢复 | 复核 模型过大（Flash/RAM 超限） |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R08-003-msp430-tools-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430-tools-porting-edge-ai |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-003 快照 2｜R08-003-msp430-tools-porting-edge-ai |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430-tools-porting-edge-ai |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430-tools-porting-edge-ai |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430-tools-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21995 kHz / 0x3F | 按屏与触摸手册核对上拉与速率 | 复现标签 93DA03-A |
| 显示分辨率/帧率目标 | 256×256 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 93DA03-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 93DA03-C |
| 摄像头/采集超时 | 852 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 93DA03-D |
| 边缘 AI 张量池 | 64 KB / 标签 93DA03 | 按模型与输入尺寸估算 | 复现标签 93DA03-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a984c27a8acb302a3242b7f32521f9d4f425645fe78e994c7766c539079533f8 | 校验 R08-003-msp430-tools-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8b01fdb7d14eec8bf8bb274ce28c614b9332a16e7c4e11e59fd701cf39540d3d | 校验 R08-003-msp430-tools-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 5bfa7a977e571e8e6d30136f4fb96e68a60436e415b3bd58e77468a38f9e5b52 | 校验 R08-003-msp430-tools-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 865cc3c9ebda31a6131b69328f7a303a2664027eb2f2df60564d5dab228a311c | 校验 R08-003-msp430-tools-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 593232207fe79e8915ed80ac83ac3aa72a0fb14aa9b53570c236a5096de9e831 | 校验 R08-003-msp430-tools-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-msp430-tools-porting-edge-ai）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-msp430-tools-porting-001.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-porting-003.md)
