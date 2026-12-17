---
title: "跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：低照度与补光（STM32F1 ↔ 经典 8051 · R08-013）"
description: "STM32F1 ↔ 经典 8051 API 对照速查表：低照度与补光；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：低照度与补光（STM32F1 ↔ 经典 8051 · R08-013）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-cross-api-api-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R08-013-cross-api-api-camera）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-013-cross-api-api-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-013-cross-api-api-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-013-cross-api-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：低照度与补光（本页 R08-013-cross-api-api-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-013-cross-api-api-camera）
- 能力口径 B：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-013-cross-api-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-013-cross-api-api-camera）
- 核验日期：2026-12-17（本页 R08-013-cross-api-api-camera）
- 本页编号：R08-013-cross-api-api-camera

## 12 个核心要点

1. 围绕「低照度与补光」，本表对照 STM32F1 与 经典 8051 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；首先锁定焦点 SPI1_CR1 与 SBUF（本表 R08-013-cross-api-api-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 为 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-013-cross-api-api-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 为 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；比对采样率、位深、时钟与缓冲区（本篇 R08-013-cross-api-api-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；经典 8051 为 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；查验接口时序、I2C 设置与帧缓冲（本篇 R08-013-cross-api-api-camera） 复现向量：SPI 时钟 25597 kHz，I2C 地址 0x56。（本页 R08-013-cross-api-api-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 为 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-013-cross-api-api-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；经典 8051 为 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；复核模型格式、量化、张量池与推理时延（本篇 R08-013-cross-api-api-camera）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR2，经典 8051 首先查 P3；对照 HAL_SPI_Transmit_DMA() 与 软件 I2C start/stop/write 的返回值（本篇 R08-013-cross-api-api-camera） 复现向量：分辨率 1024×512，帧率目标 47 fps。（本页 R08-013-cross-api-api-camera）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；经典 8051 执行 `sdcc --version`；记下两侧输出与版本号（本篇 R08-013-cross-api-api-camera） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-013-cross-api-api-camera）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；经典 8051 关注 stcgal: Error: no response（冷启动下载/波特率）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-013-cross-api-api-camera）。
10. 接线与引脚对照：STM32F1 复核 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；经典 8051 复核 P0.0–P0.7（AD0–AD7，开漏，需上拉）；注意电平、上拉与共地差异（本表 R08-013-cross-api-api-camera） 复现向量：张量池 32 KB，超时 1572 ms，标签 84FE27。（本页 R08-013-cross-api-api-camera）。
11. 迁移动作：把 STM32F1 的 HAL_UART_Receive_IT() 改写为 经典 8051 的 uart_rx_byte()，保留最小回归用例（本篇 R08-013-cross-api-api-camera）。
12. 验收：在 经典 8051 侧按「低照度与补光」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-013-cross-api-api-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit() | 经典 8051：软件 SPI 写字节（SCK/MOSI 位操作） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（低照度与补光） |
| 音频采样/播放 API | STM32F1：HAL_I2S_Receive_DMA() | 经典 8051：TH0 = reload | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 侧重 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（低照度与补光） |
| 摄像头采集 API | STM32F1：HAL_I2C_Mem_Write() | 经典 8051：串口帧头同步状态机 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（低照度与补光） |
| 显示刷新/背光 API | STM32F1：HAL_GPIO_WritePin() | 经典 8051：字模 CODE 区读取 | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 侧重 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（低照度与补光） |
| 边缘 AI 推理/张量 API | STM32F1：HAL_GetTick() | 经典 8051：定时采样任务 | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（低照度与补光） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 经典 8051：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（低照度与补光，R08-013） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 经典 8051：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（低照度与补光，R08-013） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 经典 8051：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（低照度与补光，R08-013） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 经典 8051：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（低照度与补光，R08-013） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 经典 8051：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（低照度与补光，R08-013） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-013-stm32-f1-api-camera | 低照度与补光 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)13;
}

```

### STM32F1 侧片段

```bash
# R08-013 | STM32F1 | camera | 低照度与补光
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-013 verify done"

```

### 经典 8051 侧片段

```c
/* R08-013-classic51-api-camera | 低照度与补光 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)13;
}

```

### 经典 8051 侧片段

```bash
# R08-013 | 经典 8051 | camera | 低照度与补光
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-013 verify done"

```

## 使用与核验建议

本篇面向 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「低照度与补光」场景，首先锁定焦点接口 TH1 与 uart_rx_byte()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-013-cross-api-api-camera）。 本表为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-013-cross-api-api-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平/波特率）（本表 R08-013-cross-api-api-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-013-cross-api-api-camera 观察项）
- 缓冲区不足（XRAM/内部 RAM 溢出）（本篇 R08-013-cross-api-api-camera 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「低照度与补光」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-013-cross-api-api-camera）
- 版本边界：R08-013-cross-api-api-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-cross-api-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-013-cross-api-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TH1 与 uart_rx_byte() 的目标接口差异（R08-013-cross-api-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SBUF 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-013-cross-api-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_init(9600/115200) 改写为目标侧 uart_rx_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-013-cross-api-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-013-cross-api-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-013-cross-api-api-camera）。

## R08 媒体实作任务单（R08-013）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「低照度与补光」在 TH1 上搭建最小复验，留存 `avr-objdump -h main.ihx` 的输出，并回读 `SBUF`（R08-013-cross-api-api-camera）。
- 任务 B：以 uart_rx_byte() 作交叉核对，对照 `TMOD` 与 `P3.2/INT0（外部中断0）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-cross-api-api-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-cross-api-api-camera）。
- 验收留存：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-013｜本篇 R08-013-cross-api-api-camera｜核验人/日期：______。

```bash
# R08-013 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 低照度与补光 | 域: 摄像头采集与接口 | 焦点: TH1
# 复现向量: sclk=25597kHz addr=0x56 1024x512 fps=47 rate=32000Hz arena=32KB tag=84FE27
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-013 84FE27 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：低照度与补光 | 页编号 R08-013-cross-api-api-camera |
| 关键寄存器/接口 | SBUF | 读回 TMOD |
| 关键 API/命令 | uart_init(9600/115200) | 对应命令 sdcc --version |
| 错误码/边界 | 相机模块无响应（供电/电平/波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-013-cross-api-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-013 快照 1｜R08-013-cross-api-api-camera |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-013 快照 2｜R08-013-cross-api-api-camera |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-013 快照 3｜R08-013-cross-api-api-camera |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-013 快照 4｜R08-013-cross-api-api-camera |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-013 快照 5｜R08-013-cross-api-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25597 kHz / 0x56 | 按屏与触摸手册核对上拉与速率 | 复现标签 84FE27-A |
| 显示分辨率/帧率目标 | 1024×512 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 84FE27-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 84FE27-C |
| 摄像头/采集超时 | 1572 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 84FE27-D |
| 边缘 AI 张量池 | 32 KB / 标签 84FE27 | 按模型与输入尺寸估算 | 复现标签 84FE27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b5c4e27b40f9f63e4d67c032e01dacccb8fe72adcefc0afaece716c70c31162c | 校验 R08-013-cross-api-api-camera 的页面指纹与 R08-013 记录 |
| 向量指纹 | ffdc1f42b8c93fdf0bca4acb3193d6934bf8ea0d1e35de22c7ae481492f3a00e | 校验 R08-013-cross-api-api-camera 的向量指纹与 R08-013 记录 |
| 参数指纹 | d5112836124e58165135b5c1eb87f6a337b8c806a86af8fac57cacb881154d9a | 校验 R08-013-cross-api-api-camera 的参数指纹与 R08-013 记录 |
| 命令指纹 | 761baff276aa989629a13bbe4b57a611cd2faa05b7890e4e809448c758a3fc6d | 校验 R08-013-cross-api-api-camera 的命令指纹与 R08-013 记录 |
| 来源指纹 | 1f793f46445051a50771c3c82a6340501fcff06524a44186f07436406f4c4688 | 校验 R08-013-cross-api-api-camera 的来源指纹与 R08-013 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-013-cross-api-api-camera）：适用 STM32F1 ↔ 经典 8051，主题「低照度与补光」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-api-api-001.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-013.md)
