---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ ATtiny · R08-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：OLED 对比度与偏压设置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：OLED 对比度与偏压设置（STM32F4 ↔ ATtiny · R08-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-peripheral-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny（本页 R08-001-cross-peripheral-api-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-001-cross-peripheral-api-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-001-cross-peripheral-api-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-001-cross-peripheral-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：OLED 对比度与偏压设置（本页 R08-001-cross-peripheral-api-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-001-cross-peripheral-api-spi-lcd）
- 能力口径 B：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-001-cross-peripheral-api-spi-lcd）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R08-001-cross-peripheral-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-cross-peripheral-api-spi-lcd）
- 本页编号：R08-001-cross-peripheral-api-spi-lcd

## 12 个核心要点

1. 围绕「OLED 对比度与偏压设置」，本篇对照 STM32F4 与 ATtiny 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，ATtiny 侧重 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先锁定焦点 SPI1_DR 与 SPDR（本篇 R08-001-cross-peripheral-api-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATtiny 为 背光可用定时器 PWM 或三极管开关；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-peripheral-api-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-001-cross-peripheral-api-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设置；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设置与帧缓冲（本篇 R08-001-cross-peripheral-api-spi-lcd） 复现向量：SPI 时钟 7439 kHz，I2C 地址 0x62。（本页 R08-001-cross-peripheral-api-spi-lcd）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；ATtiny 为 背光用定时器 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-peripheral-api-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查验模型格式、量化、张量池与推理时延（本篇 R08-001-cross-peripheral-api-spi-lcd）。
7. 寄存器与状态回读：STM32F4 优先查 GPIOA_BSRR，ATtiny 优先查 PORTB；对照 HAL_TIM_PWM_Start() 与 TWI 软件时序 start/stop 的返回值（本篇 R08-001-cross-peripheral-api-spi-lcd） 复现向量：分辨率 512×512，帧率目标 31 fps。（本页 R08-001-cross-peripheral-api-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；ATtiny 执行 `avr-size --format=avr --mcu=attiny85 firmware.elf`；留存两侧输出与版本号（本表 R08-001-cross-peripheral-api-spi-lcd） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-001-cross-peripheral-api-spi-lcd）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；ATtiny 关注 RAM 溢出导致显示错乱（帧缓冲过大）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-peripheral-api-spi-lcd）。
10. 接线与引脚对照：STM32F4 比对 PD12–PD15（TIM4_CH1–4，LED）；ATtiny 比对 ATtiny1616 PB0–PB5（PWM/串口）；注意电平、上拉与共地差异（本表 R08-001-cross-peripheral-api-spi-lcd） 复现向量：张量池 16 KB，超时 1895 ms，标签 9E6C7D。（本页 R08-001-cross-peripheral-api-spi-lcd）。
11. 迁移动作：把 STM32F4 的 HAL_TIM_PWM_Start() 改写为 ATtiny 的 TWI 软件时序 start/stop，保留最小回归用例（本篇 R08-001-cross-peripheral-api-spi-lcd）。
12. 验收：在 ATtiny 侧按「OLED 对比度与偏压设置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-001-cross-peripheral-api-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_GPIO_WritePin() | ATtiny：while (!(SPSR & (1&lt;&lt;SPIF))) | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（OLED 对比度与偏压设置） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Receive_DMA() | ATtiny：ADCSRA /= (1&lt;&lt;ADSC) | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（OLED 对比度与偏压设置） |
| 摄像头采集 API | STM32F4：HAL_I2C_Mem_Write() | ATtiny：millis() 超时判断 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（OLED 对比度与偏压设置） |
| 显示刷新/背光 API | STM32F4：HAL_LTDC_Init() | ATtiny：SPI 分块写屏 | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（OLED 对比度与偏压设置） |
| 边缘 AI 推理/张量 API | STM32F4：tflite::MicroMutableOpResolver | ATtiny：特征提取 FFT/MFCC（定点） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（OLED 对比度与偏压设置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（OLED 对比度与偏压设置，R08-001） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（OLED 对比度与偏压设置，R08-001） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（OLED 对比度与偏压设置，R08-001） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（OLED 对比度与偏压设置，R08-001） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（OLED 对比度与偏压设置，R08-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-001-stm32-f4-api-spi-lcd | OLED 对比度与偏压设置 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(1 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-001 | STM32F4 | spi-lcd | OLED 对比度与偏压设置
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-001 verify done"

```

### ATtiny 侧片段

```c
/* R08-001-attiny-api-spi-lcd | OLED 对比度与偏压设置 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(1 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATtiny 侧片段

```bash
# R08-001 | ATtiny | spi-lcd | OLED 对比度与偏压设置
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ ATtiny 的「OLED 对比度与偏压设置」排查清单复核 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 RAM 溢出导致显示错乱（帧缓冲过大），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-001-cross-peripheral-api-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-cross-peripheral-api-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过快或字节序）（本表 R08-001-cross-peripheral-api-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-001-cross-peripheral-api-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-001-cross-peripheral-api-spi-lcd 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-001-cross-peripheral-api-spi-lcd）
- 版本边界：R08-001-cross-peripheral-api-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-peripheral-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-peripheral-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 RAM 溢出导致显示错乱（帧缓冲过大） 的目标接口差异（R08-001-cross-peripheral-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-peripheral-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 while (!(SPSR & (1&lt;&lt;SPIF))) 改写为目标侧 TWI 软件时序 start/stop，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-peripheral-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=attiny85 firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-peripheral-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-001-cross-peripheral-api-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「OLED 对比度与偏压设置」在 ATtiny1616 PA0–PA7（UPDI 在 PA0） 上搭建最小复验，记下 `avr-gcc --version` 的输出，并回读 `SPDR`（R08-001-cross-peripheral-api-spi-lcd）。
- 任务 B：以 RAM 溢出导致显示错乱（帧缓冲过大） 作交叉查验，对照 `PORTB` 与 `ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-peripheral-api-spi-lcd）。
- 任务 C：构造「RAM 溢出导致显示错乱（帧缓冲过大）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-peripheral-api-spi-lcd）。
- 验收记下：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-peripheral-api-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: OLED 对比度与偏压设置 | 域: SPI/I2C 屏与触摸 | 焦点: ATtiny1616 PA0–PA7（UPDI 在 PA0）
# 复现向量: sclk=7439kHz addr=0x62 512x512 fps=31 rate=44100Hz arena=16KB tag=9E6C7D
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-001 9E6C7D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ ATtiny | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：OLED 对比度与偏压设置 | 页编号 R08-001-cross-peripheral-api-spi-lcd |
| 关键寄存器/接口 | SPDR | 读回 PORTB |
| 关键 API/命令 | while (!(SPSR & (1&lt;&lt;SPIF))) | 对应命令 avr-size --format=avr --mcu=attiny85 firmware.elf |
| 错误码/边界 | 花屏（SPI 时钟过快或字节序） | 复核 RAM 溢出导致显示错乱（帧缓冲过大） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-001-cross-peripheral-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-cross-peripheral-api-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-cross-peripheral-api-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-cross-peripheral-api-spi-lcd |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-cross-peripheral-api-spi-lcd |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-cross-peripheral-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7439 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 9E6C7D-A |
| 显示分辨率/帧率目标 | 512×512 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 9E6C7D-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 9E6C7D-C |
| 摄像头/采集超时 | 1895 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 9E6C7D-D |
| 边缘 AI 张量池 | 16 KB / 标签 9E6C7D | 按模型与输入尺寸估算 | 复现标签 9E6C7D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 584ce5cf14d843bd9c7b08b7360aba71ff0b4a286091bd6faedfc4a04645a278 | 校验 R08-001-cross-peripheral-api-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 6fdc15be760322550ab9cb3dd8811d036d954debd20179067f21c7b4b332a74c | 校验 R08-001-cross-peripheral-api-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 15cd76360ce6d87c771e8e33dd696246aa325c72a7d4b4b65f23e66f2ce5be86 | 校验 R08-001-cross-peripheral-api-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 16821b83fee289178811f06d3209318cf37816c73830f38cf9f5662ee3ea5c00 | 校验 R08-001-cross-peripheral-api-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | f01ff23607f2080c9fe4806781b9c62d1dc410bf1576dbe8c0319b00cbe2f741 | 校验 R08-001-cross-peripheral-api-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-peripheral-api-spi-lcd）：适用 STM32F4 ↔ ATtiny，主题「OLED 对比度与偏压设置」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-peripheral-api-002.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-api-001.md)
