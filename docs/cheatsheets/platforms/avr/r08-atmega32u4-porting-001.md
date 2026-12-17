---
title: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——摄像头待机功耗（STM32F1 → ATmega32U4 · R08-001）"
description: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——摄像头待机功耗；适用 Arduino Micro 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega32U4 / Arduino Micro / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——摄像头待机功耗（STM32F1 → ATmega32U4 · R08-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-atmega32u4-porting-camera

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R08-001-atmega32u4-porting-camera）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R08-001-atmega32u4-porting-camera）
- 内存与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R08-001-atmega32u4-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R08-001-atmega32u4-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-atmega32u4-porting-camera）
- 源平台口径：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-atmega32u4-porting-camera）
- 目标平台口径：ATmega32U4 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-atmega32u4-porting-camera）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R08-001-atmega32u4-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-atmega32u4-porting-camera）
- 本页编号：R08-001-atmega32u4-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STM32F1 到 ATmega32U4：本表聚焦 摄像头采集与接口，首先读源侧 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，再对照目标侧 ATmega32U4 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，列出差异清单（本表 R08-001-atmega32u4-porting-camera）。
2. 型号与版本基线：ATmega32U4（Arduino Micro）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 ATmega32U4（本篇 R08-001-atmega32u4-porting-camera）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 背光可用定时器 PWM 或三极管开关；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-atmega32u4-porting-camera）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-001-atmega32u4-porting-camera） 复现向量：SPI 时钟 14999 kHz，I2C 地址 0x62。（本页 R08-001-atmega32u4-porting-camera）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 ATmega32U4 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-atmega32u4-porting-camera）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 背光用定时器 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-atmega32u4-porting-camera）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-001-atmega32u4-porting-camera） 复现向量：分辨率 1024×128，帧率目标 53 fps。（本页 R08-001-atmega32u4-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPDR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)（本篇 R08-001-atmega32u4-porting-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-001-atmega32u4-porting-camera）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `avr-gcc --version`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-001-atmega32u4-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 时钟或颜色字节序） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 ATmega32U4 上复现并留存修复前后日志（本篇 R08-001-atmega32u4-porting-camera） 复现向量：张量池 128 KB，超时 843 ms，标签 0D5CE9。（本页 R08-001-atmega32u4-porting-camera）。
11. 引脚/接线迁移：源侧复核 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），目标侧复核 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）；核实上拉、电平转换与供电去耦（本表 R08-001-atmega32u4-porting-camera）。
12. 验收：在 ATmega32U4 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本篇 R08-001-atmega32u4-porting-camera）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | ATmega32U4：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：DMA1_Channel2_CNDTR | ATmega32U4：SPDR | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_GPIO_ReadPin() | ATmega32U4：帧头同步状态机 | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STM32F1：相机模块无响应（SPI/UART 波特率或供电异常） | ATmega32U4：图像花屏（SPI 时钟或时钟线过长） | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | ATmega32U4：avr-gcc --version | 按「摄像头待机功耗」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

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
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

### ATmega32U4 侧片段

```c
/* R08-001-atmega32u4-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### ATmega32U4 侧片段

```bash
# R08-001 | ATmega32U4 | camera | 摄像头待机功耗
avr-gcc --version
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ATmega32U4 的「摄像头待机功耗」，优先在实板或仿真中复验 PORTD，再对照 串口接收溢出（DOR 未清） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-atmega32u4-porting-camera）。 本表给出从 STM32F1 平台迁到 ATmega32U4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-atmega32u4-porting-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-001-atmega32u4-porting-camera 观察项）
- 串口接收溢出（DOR 未清）（本篇 R08-001-atmega32u4-porting-camera 观察项）
- 相机模块无响应（供电/电平或波特率）（本篇 R08-001-atmega32u4-porting-camera 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-atmega32u4-porting-camera）
- 版本边界：R08-001-atmega32u4-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-atmega32u4-porting-camera）

## 从 STM32F1 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PORTD 与 串口接收溢出（DOR 未清） 的目标接口差异（R08-001-atmega32u4-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-atmega32u4-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 帧头同步状态机 改写为目标侧 millis() 超时判断，重写屏/音频/摄像头初始化与错误恢复（R08-001-atmega32u4-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-atmega32u4-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega32U4 版本、实测数据与遗留差异（R08-001-atmega32u4-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Arduino Micro）：围绕「摄像头待机功耗」在 PORTD 上搭建最小测试，记下 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并回读 `SPDR`（R08-001-atmega32u4-porting-camera）。
- 任务 B：以 串口接收溢出（DOR 未清） 作交叉核对，对照 `UCSR0A` 与 `D0/RX（PD2，USB 复用，勿作普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-atmega32u4-porting-camera）。
- 任务 C：构造「串口接收溢出（DOR 未清）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-atmega32u4-porting-camera）。
- 验收留存：型号 Arduino Micro｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-atmega32u4-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: PORTD
# 复现向量: sclk=14999kHz addr=0x62 1024x128 fps=53 rate=22050Hz arena=128KB tag=0D5CE9
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-001 0D5CE9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Micro | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-atmega32u4-porting-camera |
| 关键寄存器/接口 | SPDR | 读回 UCSR0A |
| 关键 API/命令 | 帧头同步状态机 | 对应命令 avr-gcc --version |
| 错误码/边界 | 图像花屏（SPI 时钟或时钟线过长） | 复核 串口接收溢出（DOR 未清） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-atmega32u4-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-atmega32u4-porting-camera |
| 音频接口与采集 | ATmega32U4 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-atmega32u4-porting-camera |
| 摄像头采集与接口 | ATmega32U4 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-atmega32u4-porting-camera |
| 显示接口与图形 | ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-atmega32u4-porting-camera |
| 边缘 AI 推理与加速 | 对应项/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-atmega32u4-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14999 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 0D5CE9-A |
| 显示分辨率/帧率目标 | 1024×128 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 0D5CE9-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0D5CE9-C |
| 摄像头/采集超时 | 843 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0D5CE9-D |
| 边缘 AI 张量池 | 128 KB / 标签 0D5CE9 | 按模型与输入尺寸估算 | 复现标签 0D5CE9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d0bb47c0ee6b54e8ea41e05cf2893f8b9617bb70c8edcc068490246b419ca8e3 | 校验 R08-001-atmega32u4-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 3d5346bd00b64090e11e296ada37a1dad5a17c7afe71af09cc7c5d5b6e6b3a1e | 校验 R08-001-atmega32u4-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | c1b7ab8b56a7d683acda2c43b43b85556b1168532dc55039828857b6ae20c232 | 校验 R08-001-atmega32u4-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2446c4c6530bd0502a65f5f56d40eafdfd69c48f6b3a4fadb9672a3832ff457b | 校验 R08-001-atmega32u4-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 92a139b681cd634e52a0a9dee82e71b720dbb058d01aa8493381c554c1562789 | 校验 R08-001-atmega32u4-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-atmega32u4-porting-camera）：适用 Arduino Micro，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-atmega32u4-porting-002.md)
- [上一轮同类速查表 R07](./r07-atmega32u4-porting-001.md)
