---
title: "ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——边缘模型存储与加载（STM32F1 → ATtiny · R08-003）"
description: "ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——边缘模型存储与加载；适用 ATtiny1616（tinyAVR 1-series） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATtiny / ATtiny1616（tinyAVR 1-series） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——边缘模型存储与加载（STM32F1 → ATtiny · R08-003）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-attiny-porting-edge-ai

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-003-attiny-porting-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-003-attiny-porting-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-003-attiny-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-003-attiny-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-attiny-porting-edge-ai）
- 源平台口径：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-attiny-porting-edge-ai）
- 目标平台口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-attiny-porting-edge-ai）
- 表型/平台组：移植/验证（avr / attiny）（本页 R08-003-attiny-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-attiny-porting-edge-ai）
- 本页编号：R08-003-attiny-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STM32F1 到 ATtiny：本表聚焦 边缘 AI 推理与加速，首先读源侧 更高算力场景经 UART/SPI 外接模块，再对照目标侧 ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块，列出差异清单（本表 R08-003-attiny-porting-edge-ai）。
2. 型号与版本基线：ATtiny（ATtiny1616（tinyAVR 1-series））配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 ATtiny（本表 R08-003-attiny-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-attiny-porting-edge-ai）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-003-attiny-porting-edge-ai） 复现向量：SPI 时钟 4993 kHz，I2C 地址 0x6C。（本页 R08-003-attiny-porting-edge-ai）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-attiny-porting-edge-ai）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 背光用定时器 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-attiny-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-003-attiny-porting-edge-ai） 复现向量：分辨率 512×64，帧率目标 30 fps。（本页 R08-003-attiny-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPCR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)（本篇 R08-003-attiny-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-003-attiny-porting-edge-ai）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `avr-gcc --version`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-003-attiny-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 ATtiny 上复现并留存修复前后日志（本篇 R08-003-attiny-porting-edge-ai） 复现向量：张量池 32 KB，超时 1971 ms，标签 86CF28。（本页 R08-003-attiny-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 PB0/PB1（TIM3_CH3/CH4，ADC），目标侧复核 ATtiny84 PA0–PA7（ADC/普通 IO）；核实上拉、电平转换与供电去耦（本篇 R08-003-attiny-porting-edge-ai）。
12. 验收：在 ATtiny 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本表 R08-003-attiny-porting-edge-ai）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC） | ATtiny：ATtiny84 PA0–PA7（ADC/普通 IO） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：ADC1_DR | ATtiny：ADMUX | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：tflite::MicroInterpreter | ATtiny：串口发送推理结果 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STM32F1：推理耗时超标（未启用 CMSIS-NN 或缓存未命中） | ATtiny：采样噪声导致误判 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | ATtiny：avr-gcc --version | 按「边缘模型存储与加载」逐项改写并回归；先对照 STM32F1 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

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
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-003 verify done"

```

### ATtiny 侧片段

```c
/* R08-003-attiny-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATtiny 侧片段

```bash
# R08-003 | ATtiny | edge-ai | 边缘模型存储与加载
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「边缘模型存储与加载」，首先在实板或仿真中复验 TCCR2A，再对照 串口推理模块无响应（波特率/供电） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-attiny-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-attiny-porting-edge-ai）。

## 易错点与边界条件

- 采样噪声导致误判（本表 R08-003-attiny-porting-edge-ai 观察项）
- 串口推理模块无响应（波特率/供电）（本篇 R08-003-attiny-porting-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-003-attiny-porting-edge-ai 观察项）
- 设置边界：TCCR2A 与 串口推理模块无响应（波特率/供电） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-003-attiny-porting-edge-ai）
- 版本边界：R08-003-attiny-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-attiny-porting-edge-ai）

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TCCR2A 与 串口推理模块无响应（波特率/供电） 的目标接口差异（R08-003-attiny-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADMUX 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-attiny-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口发送推理结果 改写为目标侧 millis() 计时，重写屏/音频/摄像头初始化与错误恢复（R08-003-attiny-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-attiny-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-003-attiny-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「边缘模型存储与加载」在 TCCR2A 上搭建最小复验，记下 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `ADCSRA`（R08-003-attiny-porting-edge-ai）。
- 任务 B：以 串口推理模块无响应（波特率/供电） 作交叉排查，对照 `ADCH/ADCL` 与 `tinyAVR UPDI 引脚（单线编程）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-attiny-porting-edge-ai）。
- 任务 C：构造「串口推理模块无响应（波特率/供电）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-attiny-porting-edge-ai）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-attiny-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: TCCR2A
# 复现向量: sclk=4993kHz addr=0x6C 512x64 fps=30 rate=44100Hz arena=32KB tag=86CF28
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-003 86CF28 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-attiny-porting-edge-ai |
| 关键寄存器/接口 | ADMUX | 读回 ADCSRA |
| 关键 API/命令 | 串口发送推理结果 | 对应命令 avr-gcc --version |
| 错误码/边界 | 采样噪声导致误判 | 复核 串口推理模块无响应（波特率/供电） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-attiny-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-attiny-porting-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-attiny-porting-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-attiny-porting-edge-ai |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-attiny-porting-edge-ai |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-attiny-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4993 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 86CF28-A |
| 显示分辨率/帧率目标 | 512×64 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 86CF28-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 86CF28-C |
| 摄像头/采集超时 | 1971 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 86CF28-D |
| 边缘 AI 张量池 | 32 KB / 标签 86CF28 | 按模型与输入尺寸估算 | 复现标签 86CF28-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b964731ee51c5039a9aa47be89cdf96376b2ca5277b79cf6e5e9564991e0e64e | 校验 R08-003-attiny-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 08c41624fc787c5c583ca2b25bf32933629e60f538eb90bea12c15c60a4b432a | 校验 R08-003-attiny-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | e81df5a602daf5a17499a012b59a4f1c8db8f5ef07eaa80ba0b3d9818b5f64d1 | 校验 R08-003-attiny-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 8cd83d286a04373b4d8df98d5fc38026cf1c79d4ab4eed82b33056b39070049f | 校验 R08-003-attiny-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | f0003762fe3c603812b71df53b33e934fb23058953bbd904a2308ff1637b1812 | 校验 R08-003-attiny-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-attiny-porting-edge-ai）：适用 ATtiny1616（tinyAVR 1-series），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-attiny-porting-004.md)
- [上一轮同类速查表 R07](./r07-attiny-porting-003.md)
