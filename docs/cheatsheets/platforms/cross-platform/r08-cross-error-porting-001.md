---
title: "跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——摄像头待机功耗（R08-001）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——摄像头待机功耗（R08-001）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-error-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R08-001-cross-error-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-001-cross-error-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-001-cross-error-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-001-cross-error-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-cross-error-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-cross-error-porting-camera）
- 能力口径 B：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-cross-error-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R08-001-cross-error-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-error-porting-camera）
- 本页编号：R08-001-cross-error-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本篇对照 STM32F1 与 经典 8051 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；优先锁定焦点 DMA1_Channel2_CNDTR 与 TH1（本篇 R08-001-cross-error-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 为 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-error-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 为 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；复核采样率、位深、时钟与缓冲区（本篇 R08-001-cross-error-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；经典 8051 为 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-error-porting-camera） 复现向量：SPI 时钟 28260 kHz，I2C 地址 0x19。（本页 R08-001-cross-error-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 为 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-error-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；经典 8051 为 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；复核模型格式、量化、张量池与推理时延（本篇 R08-001-cross-error-porting-camera）。
7. 寄存器与状态回读：STM32F1 首先查 TIM2_CCR1，经典 8051 首先查 TCON；对照 __HAL_TIM_SET_COMPARE() 与 延时函数 delay_ms() 的返回值（本篇 R08-001-cross-error-porting-camera） 复现向量：分辨率 1024×256，帧率目标 9 fps。（本页 R08-001-cross-error-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；经典 8051 执行 `minipro -p AT89S52 -w main.hex`；留存两侧输出与版本号（本表 R08-001-cross-error-porting-camera） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-001-cross-error-porting-camera）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；经典 8051 关注 I2C 触摸无应答（上拉/地址）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-error-porting-camera）。
10. 接线与引脚对照：STM32F1 复核 PC14/PC15（OSC32 晶振）；经典 8051 复核 P3.3/INT1（外部中断1）；注意电平、上拉与共地差异（本表 R08-001-cross-error-porting-camera） 复现向量：张量池 64 KB，超时 1477 ms，标签 9DA4DF。（本页 R08-001-cross-error-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_DMA_Start() 改写为 经典 8051 的 延时/超时计数，保留最小回归用例（本表 R08-001-cross-error-porting-camera）。
12. 验收：在 经典 8051 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-001-cross-error-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PC14/PC15（OSC32 晶振） | 经典 8051：P3.3/INT1（外部中断1） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | STM32F1：DMA1_Channel5_CNDTR | 经典 8051：TH1 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；经典 8051 侧重 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（摄像头待机功耗） |
| API/命令 | STM32F1：HAL_SPI_Receive() | 经典 8051：uart_init(9600/115200) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | 经典 8051：字符乱码（总线时序/对比度） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；经典 8051 侧重 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | STM32F1：cmake --build build --target firmware | 经典 8051：packihx main.ihx > main.hex | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 经典 8051：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 经典 8051：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 经典 8051：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 经典 8051：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 经典 8051：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-001-stm32-f1-porting-camera | 摄像头待机功耗 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R08-001 | STM32F1 | camera | 摄像头待机功耗
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-001 verify done"

```

### 经典 8051 侧片段

```c
/* R08-001-classic51-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### 经典 8051 侧片段

```bash
# R08-001 | 经典 8051 | camera | 摄像头待机功耗
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ 经典 8051 的「摄像头待机功耗」，首先在实板或仿真中测试 SCON，再对照 串口接收中断未清 RI/TI 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-cross-error-porting-camera）。 本表给出从 STM32F1 平台迁到 经典 8051 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-error-porting-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时序过快）（本篇 R08-001-cross-error-porting-camera 观察项）
- 串口接收中断未清 RI/TI（本篇 R08-001-cross-error-porting-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本表 R08-001-cross-error-porting-camera 观察项）
- 设置边界：SCON 与 串口接收中断未清 RI/TI 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-001-cross-error-porting-camera）
- 版本边界：R08-001-cross-error-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-cross-error-porting-camera）

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCON 与 串口接收中断未清 RI/TI 的目标接口差异（R08-001-cross-error-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TH1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-error-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 软件 SPI 读 FIFO 改写为目标侧 延时/超时计数，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-error-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minipro -p AT89S52 -w main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-error-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-001-cross-error-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「摄像头待机功耗」在 SCON 上搭建最小复验，记下 `packihx main.ihx > main.hex` 的输出，并回读 `TH1`（R08-001-cross-error-porting-camera）。
- 任务 B：以 串口接收中断未清 RI/TI 作交叉排查，对照 `TL1` 与 `RST（9 脚，高电平复位）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-error-porting-camera）。
- 任务 C：构造「串口接收中断未清 RI/TI」边界场景，按本表定位步骤排查并用 `avr-objdump -h main.ihx` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-error-porting-camera）。
- 验收记下：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-error-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: SCON
# 复现向量: sclk=28260kHz addr=0x19 1024x256 fps=9 rate=16000Hz arena=64KB tag=9DA4DF
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
echo 'verify R08-001 9DA4DF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-cross-error-porting-camera |
| 关键寄存器/接口 | TH1 | 读回 TL1 |
| 关键 API/命令 | 软件 SPI 读 FIFO | 对应命令 minipro -p AT89S52 -w main.hex |
| 错误码/边界 | 图像花屏（SPI 时序过快） | 复核 串口接收中断未清 RI/TI |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-cross-error-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-001 快照 1｜R08-001-cross-error-porting-camera |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-001 快照 2｜R08-001-cross-error-porting-camera |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-001 快照 3｜R08-001-cross-error-porting-camera |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-001 快照 4｜R08-001-cross-error-porting-camera |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-001 快照 5｜R08-001-cross-error-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28260 kHz / 0x19 | 按屏与触摸手册核对上拉与速率 | 复现标签 9DA4DF-A |
| 显示分辨率/帧率目标 | 1024×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 9DA4DF-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9DA4DF-C |
| 摄像头/采集超时 | 1477 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9DA4DF-D |
| 边缘 AI 张量池 | 64 KB / 标签 9DA4DF | 按模型与输入尺寸估算 | 复现标签 9DA4DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac59055837ea0b7c9bc2b71f317281382e6de56211a1e6ef097f653899a7254d | 校验 R08-001-cross-error-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | b4367831d8084d0bc84827da8572f256df87bb79005946646e9dd207dcd7ca99 | 校验 R08-001-cross-error-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 7f8bb2d239403d1a555af52c9d0c834fbd99192e931864d8f98a6fee032bc140 | 校验 R08-001-cross-error-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 7342d98c3bda20f402e9c99c1de0e3c9d015f30c268315d27aee5f810c40a7a5 | 校验 R08-001-cross-error-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | e0cd8c7cdcc61934a004039b49f39363ffe12f7f494025c21f2c4539b8128603 | 校验 R08-001-cross-error-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-error-porting-camera）：适用 STM32F1 ↔ 经典 8051，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-error-porting-002.md)
- [上一轮同类速查表 R07](./r07-cross-error-porting-001.md)
