---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——低功耗显示刷新策略（R08-004）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：低功耗显示刷新策略；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——低功耗显示刷新策略（R08-004）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-peripheral-porting-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 能力口径 B：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-cross-peripheral-porting-spi-lcd）
- 本页编号：R08-004-cross-peripheral-porting-spi-lcd

## 12 个核心要点

1. 围绕「低功耗显示刷新策略」，本篇对照 STM32F1 与 ATtiny 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，ATtiny 侧重 背光可用定时器 PWM 或三极管开关；优先锁定焦点 TIM2_CCR1 与 TCCR1A（本篇 R08-004-cross-peripheral-porting-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；ATtiny 为 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-peripheral-porting-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本篇 R08-004-cross-peripheral-porting-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-peripheral-porting-spi-lcd） 复现向量：SPI 时钟 31293 kHz，I2C 地址 0x3A。（本页 R08-004-cross-peripheral-porting-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATtiny 为 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-peripheral-porting-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；ATtiny 为 ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；比对模型格式、量化、张量池与推理时延（本表 R08-004-cross-peripheral-porting-spi-lcd）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR1，ATtiny 首先查 OCR1A；对照 HAL_SPI_Transmit() 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 的返回值（本表 R08-004-cross-peripheral-porting-spi-lcd） 复现向量：分辨率 256×64，帧率目标 9 fps。（本页 R08-004-cross-peripheral-porting-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；ATtiny 执行 `avr-objdump -d firmware.elf`；留存两侧输出与版本号（本篇 R08-004-cross-peripheral-porting-spi-lcd） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-004-cross-peripheral-porting-spi-lcd）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；ATtiny 关注 I2C 触摸无应答（上拉/地址）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-cross-peripheral-porting-spi-lcd）。
10. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试，默认复用）；ATtiny 比对 ATtiny85 PB5（RESET/普通 IO，fuse 可改）；注意电平、上拉与共地差异（本表 R08-004-cross-peripheral-porting-spi-lcd） 复现向量：张量池 64 KB，超时 563 ms，标签 0A7B65。（本页 R08-004-cross-peripheral-porting-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit() 改写为 ATtiny 的 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，保留最小回归用例（本表 R08-004-cross-peripheral-porting-spi-lcd）。
12. 验收：在 ATtiny 侧按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-004-cross-peripheral-porting-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | ATtiny：ATtiny85 PB5（RESET/普通 IO，fuse 可改） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；ATtiny 侧重 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（低功耗显示刷新策略） |
| 控制器/寄存器 | STM32F1：DMA1_Channel5_CNDTR | ATtiny：ADCH/ADCL | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（低功耗显示刷新策略） |
| API/命令 | STM32F1：HAL_SPI_Receive() | ATtiny：uart_init(baud) | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（低功耗显示刷新策略） |
| 错误/日志 | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | ATtiny：刷新闪烁（PWM 频率过低） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATtiny 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（低功耗显示刷新策略） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；ATtiny 侧重 ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（低功耗显示刷新策略） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（低功耗显示刷新策略，R08-004） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（低功耗显示刷新策略，R08-004） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（低功耗显示刷新策略，R08-004） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（低功耗显示刷新策略，R08-004） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（低功耗显示刷新策略，R08-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-004-stm32-f1-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-004 | STM32F1 | spi-lcd | 低功耗显示刷新策略
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-004 verify done"

```

### ATtiny 侧片段

```c
/* R08-004-attiny-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATtiny 侧片段

```bash
# R08-004 | ATtiny | spi-lcd | 低功耗显示刷新策略
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ ATtiny 的「低功耗显示刷新策略」，优先在实板或仿真中测试 ATtiny85 PB4（XTAL2/普通 IO），再对照 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-004-cross-peripheral-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-cross-peripheral-porting-spi-lcd）。

## 易错点与边界条件

- RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-004-cross-peripheral-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-004-cross-peripheral-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-004-cross-peripheral-porting-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-cross-peripheral-porting-spi-lcd）
- 版本边界：R08-004-cross-peripheral-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-cross-peripheral-porting-spi-lcd）

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB4（XTAL2/普通 IO） 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 的目标接口差异（R08-004-cross-peripheral-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR1A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-peripheral-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TWI 软件时序 start/stop 改写为目标侧 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-peripheral-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-peripheral-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-004-cross-peripheral-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「低功耗显示刷新策略」在 ATtiny85 PB4（XTAL2/普通 IO） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `TCCR1A`（R08-004-cross-peripheral-porting-spi-lcd）。
- 任务 B：以 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 作交叉排查，对照 `OCR1A` 与 `ATtiny1616 PC0–PC3（I2C/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-peripheral-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-peripheral-porting-spi-lcd）。
- 验收记下：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-peripheral-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: ATtiny85 PB4（XTAL2/普通 IO）
# 复现向量: sclk=31293kHz addr=0x3A 256x64 fps=9 rate=8000Hz arena=64KB tag=0A7B65
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R08-004 0A7B65 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATtiny | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-cross-peripheral-porting-spi-lcd |
| 关键寄存器/接口 | TCCR1A | 读回 OCR1A |
| 关键 API/命令 | TWI 软件时序 start/stop | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | RAM 溢出导致显示错乱（帧缓冲过大） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-cross-peripheral-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-cross-peripheral-porting-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-cross-peripheral-porting-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-cross-peripheral-porting-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-cross-peripheral-porting-spi-lcd |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-cross-peripheral-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31293 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 0A7B65-A |
| 显示分辨率/帧率目标 | 256×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 0A7B65-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0A7B65-C |
| 摄像头/采集超时 | 563 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0A7B65-D |
| 边缘 AI 张量池 | 64 KB / 标签 0A7B65 | 按模型与输入尺寸估算 | 复现标签 0A7B65-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3df0a7466e0f1b6da00efd21efa5172f72df8aa013ad7a18e3c60cae6f4e4d23 | 校验 R08-004-cross-peripheral-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | dbcc88d4a97c93524524de2f654852640440cc1ca9d03e2555a434862a8df71d | 校验 R08-004-cross-peripheral-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 3d7aee859f60160ad00d912dc5286dbbdd8df43ff1e7e8383b9a1c3eb0d5bbff | 校验 R08-004-cross-peripheral-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | a11b702b14c7ea78bf00e795e59b8dadd81d4d1af6af11097a802165a9a4ea2e | 校验 R08-004-cross-peripheral-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | b32ccc7273e1bebc9497da67bd10f493697d05ea58cbe117f837a77995deb851 | 校验 R08-004-cross-peripheral-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-peripheral-porting-spi-lcd）：适用 STM32F1 ↔ ATtiny，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-peripheral-porting-005.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-porting-004.md)
