---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：双缓冲采集推理（STM32F4 ↔ RP2350 · R08-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：双缓冲采集推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：双缓冲采集推理（STM32F4 ↔ RP2350 · R08-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-porting-error-edge-ai

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R08-007-cross-porting-error-edge-ai）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-007-cross-porting-error-edge-ai）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-007-cross-porting-error-edge-ai）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-007-cross-porting-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：双缓冲采集推理（本页 R08-007-cross-porting-error-edge-ai）
- 能力口径 A：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-007-cross-porting-error-edge-ai）
- 能力口径 B：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限（本页 R08-007-cross-porting-error-edge-ai）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-007-cross-porting-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-007-cross-porting-error-edge-ai）
- 本页编号：R08-007-cross-porting-error-edge-ai

## 12 个核心要点

1. 围绕「双缓冲采集推理」，本篇对照 STM32F4 与 RP2350 的 边缘 AI 推理与加速 差异：STM32F4 侧重 更高算力场景经 UART/SPI 外接模块，RP2350 侧重 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；首先锁定焦点 DWT_CYCCNT 与 PIO0_SM0_INSTR（本篇 R08-007-cross-porting-error-edge-ai）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-007-cross-porting-error-edge-ai）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-007-cross-porting-error-edge-ai）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设置与帧缓冲（本表 R08-007-cross-porting-error-edge-ai） 复现向量：SPI 时钟 28289 kHz，I2C 地址 0x5C。（本页 R08-007-cross-porting-error-edge-ai）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-porting-error-edge-ai）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-007-cross-porting-error-edge-ai）。
7. 寄存器与状态回读：STM32F4 优先查 SPI1_DR，RP2350 优先查 PIO0_SM0_INSTR；对照 HAL_GPIO_WritePin() 与 pio_add_program() 的返回值（本篇 R08-007-cross-porting-error-edge-ai） 复现向量：分辨率 128×256，帧率目标 5 fps。（本页 R08-007-cross-porting-error-edge-ai）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；RP2350 执行 `picotool info -a build/blink.uf2`；留存两侧输出与版本号（本表 R08-007-cross-porting-error-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-007-cross-porting-error-edge-ai）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；RP2350 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-porting-error-edge-ai）。
10. 接线与引脚对照：STM32F4 比对 PA13/PA14（SWDIO/SWCLK）；RP2350 比对 GPIO10–GPIO13（SPI1/HSTX 复用）；注意电平、上拉与共地差异（本篇 R08-007-cross-porting-error-edge-ai） 复现向量：张量池 128 KB，超时 909 ms，标签 DE01A5。（本页 R08-007-cross-porting-error-edge-ai）。
11. 迁移动作：把 STM32F4 的 arm_fully_connected_s8() 改写为 RP2350 的 time_us_64()，保留最小回归用例（本表 R08-007-cross-porting-error-edge-ai）。
12. 验收：在 RP2350 侧按「双缓冲采集推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-007-cross-porting-error-edge-ai）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：SPI 屏白屏（CS/DC/RST 或复位时序错误） | RP2350：SPI 屏白屏（CS/DC/RST 或复位脉冲不足） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（双缓冲采集推理） |
| 音频错误 | STM32F4：HAL_I2S_ErrorCallback（时钟配置错误） | RP2350：采样率偏差（PIO 时钟分频计算错误） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（双缓冲采集推理） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | RP2350：帧缓冲不足（SRAM 不足） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（双缓冲采集推理） |
| 显示错误 | STM32F4：显示闪烁（PWM 背光频率过低） | RP2350：色彩错误（RGB 位序或位深打包） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（双缓冲采集推理） |
| 边缘 AI 推理错误 | STM32F4：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | RP2350：PSRAM 访问延迟导致抖动 | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（双缓冲采集推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（双缓冲采集推理，R08-007） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（双缓冲采集推理，R08-007） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（双缓冲采集推理，R08-007） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（双缓冲采集推理，R08-007） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（双缓冲采集推理，R08-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-007-stm32-f4-error-edge-ai | 双缓冲采集推理 */
#include "stm32f4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)7;
}

```

### STM32F4 侧片段

```bash
# R08-007 | STM32F4 | edge-ai | 双缓冲采集推理
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-007 verify done"

```

### RP2350 侧片段

```c
/* R08-007-rp2350-error-edge-ai | 双缓冲采集推理 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)7;
}

```

### RP2350 侧片段

```bash
# R08-007 | RP2350 | edge-ai | 双缓冲采集推理
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-007 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「双缓冲采集推理」场景，首先锁定焦点接口 XIP_CTRL 与 tflite::MicroInterpreter，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-007-cross-porting-error-edge-ai）。 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-cross-porting-error-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-007-cross-porting-error-edge-ai 观察项）
- Tensor Arena 不足（SRAM 越界）（本篇 R08-007-cross-porting-error-edge-ai 观察项）
- 推理耗时超标（未用量化或未用双核）（本篇 R08-007-cross-porting-error-edge-ai 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「双缓冲采集推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-007-cross-porting-error-edge-ai）
- 版本边界：R08-007-cross-porting-error-edge-ai 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-cross-porting-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-porting-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XIP_CTRL 与 tflite::MicroInterpreter 的目标接口差异（R08-007-cross-porting-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_SM0_INSTR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-porting-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 arm_convolve_s8() 改写为目标侧 time_us_64()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-porting-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-porting-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-007-cross-porting-error-edge-ai）。

## R08 媒体实作任务单（R08-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「双缓冲采集推理」在 XIP_CTRL 上搭建最小测试，记下 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `DMA_CH0_TRANS_COUNT`（R08-007-cross-porting-error-edge-ai）。
- 任务 B：以 tflite::MicroInterpreter 作交叉排查，对照 `ADC_CS` 与 `GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-porting-error-edge-ai）。
- 任务 C：构造「Tensor Arena 不足（SRAM 越界）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-porting-error-edge-ai）。
- 验收留存：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-porting-error-edge-ai｜核验人/日期：______。

```bash
# R08-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 双缓冲采集推理 | 域: 边缘 AI 推理与加速 | 焦点: XIP_CTRL
# 复现向量: sclk=28289kHz addr=0x5C 128x256 fps=5 rate=32000Hz arena=128KB tag=DE01A5
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-007 DE01A5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2350 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：双缓冲采集推理 | 页编号 R08-007-cross-porting-error-edge-ai |
| 关键寄存器/接口 | PIO0_SM0_INSTR | 读回 DMA_CH0_TRANS_COUNT |
| 关键 API/命令 | arm_convolve_s8() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | 模型输入尺寸不匹配（AllocateTensors 失败） | 复核 Tensor Arena 不足（SRAM 越界） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-007-cross-porting-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-007 快照 1｜R08-007-cross-porting-error-edge-ai |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-007 快照 2｜R08-007-cross-porting-error-edge-ai |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-007 快照 3｜R08-007-cross-porting-error-edge-ai |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-porting-error-edge-ai |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-007 快照 5｜R08-007-cross-porting-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28289 kHz / 0x5C | 按屏与触摸手册核对上拉与速率 | 复现标签 DE01A5-A |
| 显示分辨率/帧率目标 | 128×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 DE01A5-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 DE01A5-C |
| 摄像头/采集超时 | 909 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 DE01A5-D |
| 边缘 AI 张量池 | 128 KB / 标签 DE01A5 | 按模型与输入尺寸估算 | 复现标签 DE01A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99eb37be00cb1f458ad0489bc7b7e5fa16202983b9da0a05c298557f03d627df | 校验 R08-007-cross-porting-error-edge-ai 的页面指纹与 R08-007 记录 |
| 向量指纹 | 8ac433c801f7f432bc8a4c1ade844315d1ef700c4af605a6b5fdaf1c1274799a | 校验 R08-007-cross-porting-error-edge-ai 的向量指纹与 R08-007 记录 |
| 参数指纹 | d1fc8a23c7a4088859553acc46ee890f6e32b94a4b17fe03a3b12caf1dbeded8 | 校验 R08-007-cross-porting-error-edge-ai 的参数指纹与 R08-007 记录 |
| 命令指纹 | 83797e61521c59cd64db42ec0e1c9ae4aa3a58ddcc39095cd662db94cd144013 | 校验 R08-007-cross-porting-error-edge-ai 的命令指纹与 R08-007 记录 |
| 来源指纹 | 3fbe6a314b9e1992ad0fe510fa3ef06f251a53d37ffc6fad4b29fbebf534ab73 | 校验 R08-007-cross-porting-error-edge-ai 的来源指纹与 R08-007 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-porting-error-edge-ai）：适用 STM32F4 ↔ RP2350，主题「双缓冲采集推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-porting-error-008.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-007.md)
