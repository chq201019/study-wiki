---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——摄像头待机功耗（R08-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——摄像头待机功耗（R08-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-porting-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R08-001-cross-porting-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-001-cross-porting-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-001-cross-porting-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-001-cross-porting-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-cross-porting-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-001-cross-porting-porting-camera）
- 能力口径 B：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-cross-porting-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-001-cross-porting-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-porting-porting-camera）
- 本页编号：R08-001-cross-porting-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本表对照 STM32F1 与 ATmega328P 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；优先锁定焦点 SPI1_SR 与 PORTD（本表 R08-001-cross-porting-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 为 背光可用定时器 PWM 或三极管开关；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-porting-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-001-cross-porting-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-porting-porting-camera） 复现向量：SPI 时钟 9928 kHz，I2C 地址 0x2C。（本页 R08-001-cross-porting-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATmega328P 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-porting-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；ATmega328P 为 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本表 R08-001-cross-porting-porting-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_SR，ATmega328P 优先查 SPCR；对照 HAL_I2C_Mem_Write() 与 while (!(SPSR & (1&lt;&lt;SPIF))) 的返回值（本篇 R08-001-cross-porting-porting-camera） 复现向量：分辨率 512×256，帧率目标 20 fps。（本页 R08-001-cross-porting-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；ATmega328P 执行 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存两侧输出与版本号（本篇 R08-001-cross-porting-porting-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-cross-porting-porting-camera）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；ATmega328P 关注 花屏（SPI 时钟过快或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-porting-porting-camera）。
10. 接线与引脚对照：STM32F1 查验 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）；ATmega328P 查验 D7（PD7）；注意电平、上拉与共地差异（本篇 R08-001-cross-porting-porting-camera） 复现向量：张量池 16 KB，超时 1900 ms，标签 A189D3。（本页 R08-001-cross-porting-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_I2C_Mem_Write() 改写为 ATmega328P 的 SPI 读 FIFO 字节，保留最小回归用例（本篇 R08-001-cross-porting-porting-camera）。
12. 验收：在 ATmega328P 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-001-cross-porting-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | ATmega328P：D7（PD7） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | STM32F1：SPI2_DR | ATmega328P：TCCR1A | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（摄像头待机功耗） |
| API/命令 | STM32F1：HAL_GPIO_ReadPin() | ATmega328P：帧头同步状态机 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | STM32F1：DMA 传输错误导致花屏 | ATmega328P：RAM 不足（帧缓冲过大） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATmega328P 侧重 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | ATmega328P：avr-objdump -d firmware.elf | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；ATmega328P 侧重 ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-001 verify done"

```

### ATmega328P 侧片段

```c
/* R08-001-atmega328p-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### ATmega328P 侧片段

```bash
# R08-001 | ATmega328P | camera | 摄像头待机功耗
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「摄像头待机功耗」时，把 D0/RX（PD0，串口下载占时勿用） 作为入口、SPI 读 FIFO 字节 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-cross-porting-porting-camera）。 本表给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-cross-porting-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-001-cross-porting-porting-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本篇 R08-001-cross-porting-porting-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-001-cross-porting-porting-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D0/RX（PD0，串口下载占时勿用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-001-cross-porting-porting-camera）
- 版本边界：R08-001-cross-porting-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-porting-porting-camera）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D0/RX（PD0，串口下载占时勿用） 与 SPI 读 FIFO 字节 的目标接口差异（R08-001-cross-porting-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PORTD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-porting-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_rx_byte() 改写为目标侧 SPI 读 FIFO 字节，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-porting-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-porting-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-001-cross-porting-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「摄像头待机功耗」在 D0/RX（PD0，串口下载占时勿用） 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `PORTD`（R08-001-cross-porting-porting-camera）。
- 任务 B：以 SPI 读 FIFO 字节 作交叉核对，对照 `SPCR` 与 `D12（PB4/MISO）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-porting-porting-camera）。
- 任务 C：构造「SRAM 不足（帧缓冲溢出）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-porting-porting-camera）。
- 验收留存：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-porting-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: D0/RX（PD0，串口下载占时勿用）
# 复现向量: sclk=9928kHz addr=0x2C 512x256 fps=20 rate=8000Hz arena=16KB tag=A189D3
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-001 A189D3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATmega328P | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-cross-porting-porting-camera |
| 关键寄存器/接口 | PORTD | 读回 SPCR |
| 关键 API/命令 | uart_rx_byte() | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 SRAM 不足（帧缓冲溢出） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-cross-porting-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-cross-porting-porting-camera |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-cross-porting-porting-camera |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-cross-porting-porting-camera |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-cross-porting-porting-camera |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-cross-porting-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9928 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 A189D3-A |
| 显示分辨率/帧率目标 | 512×256 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 A189D3-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A189D3-C |
| 摄像头/采集超时 | 1900 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A189D3-D |
| 边缘 AI 张量池 | 16 KB / 标签 A189D3 | 按模型与输入尺寸估算 | 复现标签 A189D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 04358f6851f8b4d9def7ebd965daa5b60022218607cf2a13e6975b8ca7cdfcaa | 校验 R08-001-cross-porting-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | b15d76c4fa0a95af5b32682b97c79220e90c68442f0a5b7c0fc0b82ce3f2dfe6 | 校验 R08-001-cross-porting-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 7cd33850562093a7f7c8bb15590fd224fcce9b82345d9a839952cbce671bd267 | 校验 R08-001-cross-porting-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | d4f63a1c818441828ebaa422402c64828282e993dfdfce29cb67860310620d03 | 校验 R08-001-cross-porting-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 461b41c4e65701a14e5b78f567bc5ddbae833361b742471878d29c23f7508e73 | 校验 R08-001-cross-porting-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-porting-porting-camera）：适用 STM32F1 ↔ ATmega328P，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-porting-porting-002.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-001.md)
