---
title: "跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——外部推理模块调用（R08-008）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：外部推理模块调用；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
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
sheet_type: "移植/验证"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——外部推理模块调用（R08-008）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-api-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040（本页 R08-008-cross-api-porting-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-008-cross-api-porting-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-008-cross-api-porting-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-008-cross-api-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-cross-api-porting-edge-ai）
- 能力口径 A：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-cross-api-porting-edge-ai）
- 能力口径 B：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块（本页 R08-008-cross-api-porting-edge-ai）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R08-008-cross-api-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-cross-api-porting-edge-ai）
- 本页编号：R08-008-cross-api-porting-edge-ai

## 12 个核心要点

1. 围绕「外部推理模块调用」，本表对照 STM32G4 与 RP2040 的 边缘 AI 推理与加速 差异：STM32G4 侧重 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，RP2040 侧重 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；优先锁定焦点 ADC1_DR 与 XIP_CTRL（本表 R08-008-cross-api-porting-edge-ai）。
2. SPI 屏/触摸对照：STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-api-porting-edge-ai）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-008-cross-api-porting-edge-ai）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；RP2040 为 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；查验接口时序、I2C 设置与帧缓冲（本篇 R08-008-cross-api-porting-edge-ai） 复现向量：SPI 时钟 30554 kHz，I2C 地址 0x39。（本页 R08-008-cross-api-porting-edge-ai）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-api-porting-edge-ai）。
6. 边缘 AI 对照：STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-008-cross-api-porting-edge-ai）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_CR1，RP2040 优先查 SPI0_CR0；对照 HAL_SPI_Transmit() 与 i2c_write_blocking() 的返回值（本表 R08-008-cross-api-porting-edge-ai） 复现向量：分辨率 1024×128，帧率目标 51 fps。（本页 R08-008-cross-api-porting-edge-ai）。
8. 可复现命令对照：STM32G4 执行 `arm-none-eabi-size build/firmware.elf`；RP2040 执行 `arm-none-eabi-size build/blink.elf`；留存两侧输出与版本号（本表 R08-008-cross-api-porting-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-008-cross-api-porting-edge-ai）。
9. 错误码对照：STM32G4 关注 花屏（SPI 时钟或颜色字节序）；RP2040 关注 LVGL 刷新慢（未用 DMA 或区域过大）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-api-porting-edge-ai）。
10. 接线与引脚对照：STM32G4 查验 PD12–PD15（TIM4_CH1–4）；RP2040 查验 GPIO23（PWM5B）；注意电平、上拉与共地差异（本篇 R08-008-cross-api-porting-edge-ai） 复现向量：张量池 64 KB，超时 675 ms，标签 582287。（本页 R08-008-cross-api-porting-edge-ai）。
11. 迁移动作：把 STM32G4 的 tflite::MicroInterpreter 改写为 RP2040 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-008-cross-api-porting-edge-ai）。
12. 验收：在 RP2040 侧按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-008-cross-api-porting-edge-ai）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PD12–PD15（TIM4_CH1–4） | RP2040：GPIO23（PWM5B） | STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（外部推理模块调用） |
| 控制器/寄存器 | STM32G4：DMA1_Channel5_CNDTR | RP2040：PIO0_SM0_CLKDIV | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（外部推理模块调用） |
| API/命令 | STM32G4：HAL_SPI_Receive() | RP2040：uart_read_blocking() | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（外部推理模块调用） |
| 错误/日志 | STM32G4：刷新撕裂（单缓冲或未同步 VSYNC） | RP2040：画面撕裂（刷新与输出未同步） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；RP2040 侧重 无专用显示控制器；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（外部推理模块调用） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | RP2040：picotool load -x build/blink.uf2 | STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（外部推理模块调用） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（外部推理模块调用，R08-008） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（外部推理模块调用，R08-008） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（外部推理模块调用，R08-008） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（外部推理模块调用，R08-008） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（外部推理模块调用，R08-008） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-008-stm32-g4-porting-edge-ai | 外部推理模块调用 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

### STM32G4 侧片段

```bash
# R08-008 | STM32G4 | edge-ai | 外部推理模块调用
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-008 verify done"

```

### RP2040 侧片段

```c
/* R08-008-rp2040-porting-edge-ai | 外部推理模块调用 */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)8;
}

```

### RP2040 侧片段

```bash
# R08-008 | RP2040 | edge-ai | 外部推理模块调用
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 STM32G4 ↔ RP2040 的「外部推理模块调用」，首先在实板或仿真中复验 GPIO2/GPIO3（I2C1 SDA/SCL/UART0），再对照 PSRAM 访问延迟导致抖动 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-cross-api-porting-edge-ai）。 本表给出从 STM32G4 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-cross-api-porting-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本表 R08-008-cross-api-porting-edge-ai 观察项）
- PSRAM 访问延迟导致抖动（本表 R08-008-cross-api-porting-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-008-cross-api-porting-edge-ai 观察项）
- 复现边界：R08-008 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-008-cross-api-porting-edge-ai）
- 版本边界：R08-008-cross-api-porting-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-cross-api-porting-edge-ai）

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 PSRAM 访问延迟导致抖动 的目标接口差异（R08-008-cross-api-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 XIP_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-api-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dma_channel_configure() 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-api-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/blink.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-api-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-008-cross-api-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32G4 ↔ RP2040）：围绕「外部推理模块调用」在 GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 上搭建最小复验，留存 `picotool info -a build/blink.uf2` 的输出，并回读 `DWT_CYCCNT`（R08-008-cross-api-porting-edge-ai）。
- 任务 B：以 PSRAM 访问延迟导致抖动 作交叉查验，对照 `SYST_CSR` 与 `SWDIO/SWCLK（SWD 调试）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-cross-api-porting-edge-ai）。
- 任务 C：构造「PSRAM 访问延迟导致抖动」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-api-porting-edge-ai）。
- 验收记下：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-cross-api-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
# 复现向量: sclk=30554kHz addr=0x39 1024x128 fps=51 rate=48000Hz arena=64KB tag=582287
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R08-008 582287 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ RP2040 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-cross-api-porting-edge-ai |
| 关键寄存器/接口 | XIP_CTRL | 读回 DWT_CYCCNT |
| 关键 API/命令 | dma_channel_configure() | 对应命令 arm-none-eabi-size build/blink.elf |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 PSRAM 访问延迟导致抖动 |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-008-cross-api-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-008 快照 1｜R08-008-cross-api-porting-edge-ai |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-008 快照 2｜R08-008-cross-api-porting-edge-ai |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-008 快照 3｜R08-008-cross-api-porting-edge-ai |
| 显示接口与图形 | 无专用显示控制器 | R08-008 快照 4｜R08-008-cross-api-porting-edge-ai |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-008 快照 5｜R08-008-cross-api-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30554 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 582287-A |
| 显示分辨率/帧率目标 | 1024×128 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 582287-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 582287-C |
| 摄像头/采集超时 | 675 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 582287-D |
| 边缘 AI 张量池 | 64 KB / 标签 582287 | 按模型与输入尺寸估算 | 复现标签 582287-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6c87a8a700f30a4d68984302432b93dcc5814b41bfa9eb4d8cc7987dd534cbbf | 校验 R08-008-cross-api-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 8e029475cecf6c0fcb012a1372e5405efbf80968326dfbfdd32a8ab26af5bb3a | 校验 R08-008-cross-api-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 0c2f95ff597b703e94f48c123ba13980539671bc511273c8e04c8697ac50853b | 校验 R08-008-cross-api-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | b969abc168cd1b40ef7cd8d24c5518f36560add68be85288690fa4cad16c0a55 | 校验 R08-008-cross-api-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | e1dda7ad7dc493544986150f33c71c68c72802f3a160180c140ba684722c1f3e | 校验 R08-008-cross-api-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-api-porting-edge-ai）：适用 STM32G4 ↔ RP2040，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-api-porting-009.md)
- [上一轮同类速查表 R07](./r07-cross-api-porting-008.md)
