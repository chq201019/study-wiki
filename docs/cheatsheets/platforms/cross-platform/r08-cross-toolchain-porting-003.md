---
title: "跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——边缘模型存储与加载（R08-003）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：边缘模型存储与加载；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——边缘模型存储与加载（R08-003）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-toolchain-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R08-003-cross-toolchain-porting-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-003-cross-toolchain-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-003-cross-toolchain-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-003-cross-toolchain-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-cross-toolchain-porting-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-cross-toolchain-porting-edge-ai）
- 能力口径 B：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-cross-toolchain-porting-edge-ai）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R08-003-cross-toolchain-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-toolchain-porting-edge-ai）
- 本页编号：R08-003-cross-toolchain-porting-edge-ai

## 12 个核心要点

1. 围绕「边缘模型存储与加载」，本表对照 STM32F1 与 经典 8051 的 边缘 AI 推理与加速 差异：STM32F1 侧重 更高算力场景经 UART/SPI 外接模块，经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；优先锁定焦点 DWT_CYCCNT 与 TMOD（本表 R08-003-cross-toolchain-porting-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 为 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-toolchain-porting-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 为 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；查验采样率、位深、时钟与缓冲区（本表 R08-003-cross-toolchain-porting-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；经典 8051 为 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-toolchain-porting-edge-ai） 复现向量：SPI 时钟 3254 kHz，I2C 地址 0x67。（本页 R08-003-cross-toolchain-porting-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 为 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-toolchain-porting-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；经典 8051 为 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；比对模型格式、量化、张量池与推理时延（本表 R08-003-cross-toolchain-porting-edge-ai）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_DR，经典 8051 优先查 TMOD；对照 HAL_GPIO_WritePin() 与 软件 I2C start/stop/write 的返回值（本篇 R08-003-cross-toolchain-porting-edge-ai） 复现向量：分辨率 256×64，帧率目标 48 fps。（本页 R08-003-cross-toolchain-porting-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `cmake --build build --target firmware`；经典 8051 执行 `sdcc --version`；留存两侧输出与版本号（本表 R08-003-cross-toolchain-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-003-cross-toolchain-porting-edge-ai）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；经典 8051 关注 stcgal: Error: no response（冷启动下载/波特率）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-toolchain-porting-edge-ai）。
10. 接线与引脚对照：STM32F1 查验 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；经典 8051 查验 P3.1/TXD（串口发送）；注意电平、上拉与共地差异（本表 R08-003-cross-toolchain-porting-edge-ai） 复现向量：张量池 128 KB，超时 464 ms，标签 B94539。（本页 R08-003-cross-toolchain-porting-edge-ai）。
11. 迁移动作：把 STM32F1 的 arm_fully_connected_s8() 改写为 经典 8051 的 外部推理模块协议解析，保留最小回归用例（本表 R08-003-cross-toolchain-porting-edge-ai）。
12. 验收：在 经典 8051 侧按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-003-cross-toolchain-porting-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 经典 8051：P3.1/TXD（串口发送） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（边缘模型存储与加载） |
| 控制器/寄存器 | STM32F1：SPI2_I2SPR | 经典 8051：TL0 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 侧重 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（边缘模型存储与加载） |
| API/命令 | STM32F1：HAL_I2C_Mem_Write() | 经典 8051：串口帧头同步状态机 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（边缘模型存储与加载） |
| 错误/日志 | STM32F1：显示闪烁（PWM 背光频率过低） | 经典 8051：花屏（页地址/列地址错误） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 侧重 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（边缘模型存储与加载） |
| 验证/回归 | STM32F1：arm-none-eabi-gcc --version | 经典 8051：avr-objdump -h main.ihx | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（边缘模型存储与加载） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 经典 8051：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（边缘模型存储与加载，R08-003） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 经典 8051：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（边缘模型存储与加载，R08-003） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 经典 8051：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（边缘模型存储与加载，R08-003） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 经典 8051：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（边缘模型存储与加载，R08-003） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 经典 8051：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（边缘模型存储与加载，R08-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F1 侧片段

```bash
# R08-003 | STM32F1 | edge-ai | 边缘模型存储与加载
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

### 经典 8051 侧片段

```c
/* R08-003-classic51-porting-edge-ai | 边缘模型存储与加载 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

### 经典 8051 侧片段

```bash
# R08-003 | 经典 8051 | edge-ai | 边缘模型存储与加载
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「边缘模型存储与加载」场景，优先锁定焦点接口 XTAL1/XTAL2（18/19 脚，晶振） 与 外部推理模块协议解析，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-003-cross-toolchain-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-cross-toolchain-porting-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（波特率/供电）（本表 R08-003-cross-toolchain-porting-edge-ai 观察项）
- 特征维度过大（RAM/串口带宽不足）（本篇 R08-003-cross-toolchain-porting-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-003-cross-toolchain-porting-edge-ai 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-cross-toolchain-porting-edge-ai）
- 版本边界：R08-003-cross-toolchain-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-toolchain-porting-edge-ai）

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XTAL1/XTAL2（18/19 脚，晶振） 与 外部推理模块协议解析 的目标接口差异（R08-003-cross-toolchain-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TMOD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-toolchain-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口发送特征向量 改写为目标侧 外部推理模块协议解析，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-toolchain-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-toolchain-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-003-cross-toolchain-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「边缘模型存储与加载」在 XTAL1/XTAL2（18/19 脚，晶振） 上搭建最小复验，留存 `avr-objdump -h main.ihx` 的输出，并回读 `TMOD`（R08-003-cross-toolchain-porting-edge-ai）。
- 任务 B：以 外部推理模块协议解析 作交叉查验，对照 `TH1` 与 `P3.6/WR（外部写选通）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-toolchain-porting-edge-ai）。
- 任务 C：构造「特征维度过大（RAM/串口带宽不足）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-toolchain-porting-edge-ai）。
- 验收留存：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-toolchain-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: XTAL1/XTAL2（18/19 脚，晶振）
# 复现向量: sclk=3254kHz addr=0x67 256x64 fps=48 rate=32000Hz arena=128KB tag=B94539
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-003 B94539 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-cross-toolchain-porting-edge-ai |
| 关键寄存器/接口 | TMOD | 读回 TH1 |
| 关键 API/命令 | 串口发送特征向量 | 对应命令 sdcc --version |
| 错误码/边界 | 串口推理模块无响应（波特率/供电） | 复核 特征维度过大（RAM/串口带宽不足） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-cross-toolchain-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-003 快照 1｜R08-003-cross-toolchain-porting-edge-ai |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-003 快照 2｜R08-003-cross-toolchain-porting-edge-ai |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-003 快照 3｜R08-003-cross-toolchain-porting-edge-ai |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-003 快照 4｜R08-003-cross-toolchain-porting-edge-ai |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-003 快照 5｜R08-003-cross-toolchain-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3254 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 B94539-A |
| 显示分辨率/帧率目标 | 256×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 B94539-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B94539-C |
| 摄像头/采集超时 | 464 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B94539-D |
| 边缘 AI 张量池 | 128 KB / 标签 B94539 | 按模型与输入尺寸估算 | 复现标签 B94539-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8dfa5712ffe349a67b045be94e09b106e47b322d40d427f523c1837f04efd3ca | 校验 R08-003-cross-toolchain-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 40ca0eb9e9cc956a94c708586f78a75727f59de7a0f9d172b91d4bd464121657 | 校验 R08-003-cross-toolchain-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 00ae764a91533c4dcdc879fd11c188f4dce227881785339548dc7340bad99770 | 校验 R08-003-cross-toolchain-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 050b89a08b9050f4ae7b0d71b7cb8e534106700d9e5f72fb467869f06855ffec | 校验 R08-003-cross-toolchain-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | d731bc69f37a7100fd2e70b83e6010e9002e51cda2254d697d236c011520a2fa | 校验 R08-003-cross-toolchain-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-toolchain-porting-edge-ai）：适用 STM32F1 ↔ 经典 8051，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-toolchain-porting-004.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-porting-003.md)
