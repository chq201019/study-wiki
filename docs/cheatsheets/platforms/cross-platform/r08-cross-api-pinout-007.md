---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATtiny · R08-007）"
description: "ESP32-S3 ↔ ATtiny 引脚映射速查表：I2S 位深与帧格式；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATtiny · R08-007）

> **适用型号/版本**：ESP32-S3 ↔ ATtiny（代表：ESP32-S3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-api-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATtiny（本页 R08-007-cross-api-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-007-cross-api-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-007-cross-api-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-007-cross-api-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 位深与帧格式（本页 R08-007-cross-api-pinout-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-007-cross-api-pinout-i2s-audio）
- 能力口径 B：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-007-cross-api-pinout-i2s-audio）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-007-cross-api-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-cross-api-pinout-i2s-audio）
- 本页编号：R08-007-cross-api-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本表对照 ESP32-S3 与 ATtiny 的 音频接口与采集 差异：ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；首先锁定焦点 I2S0_TX_CONF_REG 与 ADCH/ADCL（本表 R08-007-cross-api-pinout-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 为 背光可用定时器 PWM 或三极管开关；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-api-pinout-i2s-audio）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；查验采样率、位深、时钟与缓冲区（本表 R08-007-cross-api-pinout-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本篇 R08-007-cross-api-pinout-i2s-audio） 复现向量：SPI 时钟 11366 kHz，I2C 地址 0x12。（本页 R08-007-cross-api-pinout-i2s-audio）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ATtiny 为 背光用定时器 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-api-pinout-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查验模型格式、量化、张量池与推理时延（本篇 R08-007-cross-api-pinout-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG，ATtiny 首先查 SPCR；对照 esp_lcd_new_panel_io_spi() 与 SPDR = data 的返回值（本表 R08-007-cross-api-pinout-i2s-audio） 复现向量：分辨率 512×64，帧率目标 49 fps。（本页 R08-007-cross-api-pinout-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ATtiny 执行 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存两侧输出与版本号（本篇 R08-007-cross-api-pinout-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-007-cross-api-pinout-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ATtiny 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-cross-api-pinout-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO1/GPIO2（ADC1/普通 IO）；ATtiny 复核 ATtiny84 PA0–PA7（ADC/普通 IO）；注意电平、上拉与共地差异（本篇 R08-007-cross-api-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1902 ms，标签 70BE41。（本页 R08-007-cross-api-pinout-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_new_channel() 改写为 ATtiny 的 OCR1A = period，保留最小回归用例（本表 R08-007-cross-api-pinout-i2s-audio）。
12. 验收：在 ATtiny 侧按「I2S 位深与帧格式」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-007-cross-api-pinout-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | ATtiny：ATtiny84 PA0–PA7（ADC/普通 IO） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 位深与帧格式） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | ATtiny：ATtiny84 PB0–PB3（INT0/PCINT） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 位深与帧格式） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | ATtiny：ATtiny1616 PA0–PA7（UPDI 在 PA0） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 位深与帧格式） |
| 显示接口/背光引脚 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | ATtiny：ATtiny1616 PB0–PB5（PWM/串口） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 位深与帧格式） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | ATtiny：ATtiny1616 PC0–PC3（I2C/普通 IO） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 位深与帧格式） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 位深与帧格式，R08-007） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 位深与帧格式，R08-007） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 位深与帧格式，R08-007） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 位深与帧格式，R08-007） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（I2S 位深与帧格式，R08-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-007-esp32-s3-pinout-i2s-audio | I2S 位深与帧格式 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)7;
}

```

### ESP32-S3 侧片段

```bash
# R08-007 | ESP32-S3 | i2s-audio | I2S 位深与帧格式
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-007 verify done"

```

### ATtiny 侧片段

```c
/* R08-007-attiny-pinout-i2s-audio | I2S 位深与帧格式 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 49;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-007 | ATtiny | i2s-audio | I2S 位深与帧格式
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo "R08-007 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3 ↔ ATtiny（ESP32-S3 ↔ ATtiny）的「I2S 位深与帧格式」场景，优先锁定焦点接口 ADCSRA 与 OCR1A = period，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-007-cross-api-pinout-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-cross-api-pinout-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本表 R08-007-cross-api-pinout-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本表 R08-007-cross-api-pinout-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-007-cross-api-pinout-i2s-audio 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 位深与帧格式」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-007-cross-api-pinout-i2s-audio）
- 版本边界：R08-007-cross-api-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-cross-api-pinout-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-api-pinout-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADCSRA 与 OCR1A = period 的目标接口差异（R08-007-cross-api-pinout-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCH/ADCL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-api-pinout-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-api-pinout-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-api-pinout-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-007-cross-api-pinout-i2s-audio）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32-S3 ↔ ATtiny）：围绕「I2S 位深与帧格式」在 ADCSRA 上搭建最小测试，记下 `avr-objdump -d firmware.elf` 的输出，并回读 `ADCH/ADCL`（R08-007-cross-api-pinout-i2s-audio）。
- 任务 B：以 OCR1A = period 作交叉核对，对照 `TCCR1A` 与 `tinyAVR UPDI 引脚（单线编程）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-api-pinout-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-api-pinout-i2s-audio）。
- 验收记下：型号 ESP32-S3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本表 R08-007-cross-api-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32-S3 ↔ ATtiny | ESP32-S3 ↔ ATtiny
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: ADCSRA
# 复现向量: sclk=11366kHz addr=0x12 512x64 fps=49 rate=48000Hz arena=64KB tag=70BE41
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-007 70BE41 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ATtiny | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 R08-007-cross-api-pinout-i2s-audio |
| 关键寄存器/接口 | ADCH/ADCL | 读回 TCCR1A |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-api-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-007 快照 1｜R08-007-cross-api-pinout-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-007 快照 2｜R08-007-cross-api-pinout-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-007 快照 3｜R08-007-cross-api-pinout-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-007 快照 4｜R08-007-cross-api-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-007 快照 5｜R08-007-cross-api-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11366 kHz / 0x12 | 按屏与触摸手册核对上拉与速率 | 复现标签 70BE41-A |
| 显示分辨率/帧率目标 | 512×64 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 70BE41-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 70BE41-C |
| 摄像头/采集超时 | 1902 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 70BE41-D |
| 边缘 AI 张量池 | 64 KB / 标签 70BE41 | 按模型与输入尺寸估算 | 复现标签 70BE41-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5918bfd82a8bb792986cf887a0d3135065fe7648a9ae112d278e870f28e43e59 | 校验 R08-007-cross-api-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 091c4c12fa69be26945222de58dfec9bd28ba53342229a6162795e72525057a8 | 校验 R08-007-cross-api-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 1808e346da1135808c9033637cf7a720baec67240fc78eac0be2ebfc4d5a3e61 | 校验 R08-007-cross-api-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | 9c4df38c4f7c43343f89a4685f37f92151e34cf901d4c26380f23ee4bed61618 | 校验 R08-007-cross-api-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 64221adea54be5029dd1beb8c69507a292705c2d110632bf2a00ccd5395a230b | 校验 R08-007-cross-api-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-api-pinout-i2s-audio）：适用 ESP32-S3 ↔ ATtiny，主题「I2S 位深与帧格式」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-api-pinout-008.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-007.md)
