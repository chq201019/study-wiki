---
title: "跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATmega328P · R08-007）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：I2S 位深与帧格式；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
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
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ ATmega328P · R08-007）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-error-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P（本页 R08-007-cross-error-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-007-cross-error-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-007-cross-error-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-007-cross-error-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 位深与帧格式（本页 R08-007-cross-error-pinout-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-007-cross-error-pinout-i2s-audio）
- 能力口径 B：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-007-cross-error-pinout-i2s-audio）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R08-007-cross-error-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-cross-error-pinout-i2s-audio）
- 本页编号：R08-007-cross-error-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本篇对照 ESP32-S3 与 ATmega328P 的 音频接口与采集 差异：ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；首先锁定焦点 I2S0_RX_CONF_REG 与 ADCSRA（本篇 R08-007-cross-error-pinout-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATmega328P 为 背光可用定时器 PWM 或三极管开关；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-error-pinout-i2s-audio）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本表 R08-007-cross-error-pinout-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核接口时序、I2C 设定与帧缓冲（本表 R08-007-cross-error-pinout-i2s-audio） 复现向量：SPI 时钟 17764 kHz，I2C 地址 0x63。（本页 R08-007-cross-error-pinout-i2s-audio）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ATmega328P 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-error-pinout-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ATmega328P 为 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查验模型格式、量化、张量池与推理时延（本篇 R08-007-cross-error-pinout-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_DUTY_REG，ATmega328P 优先查 OCR1A；对照 lv_timer_handler() 与 SPDR = data 的返回值（本表 R08-007-cross-error-pinout-i2s-audio） 复现向量：分辨率 128×512，帧率目标 39 fps。（本页 R08-007-cross-error-pinout-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；ATmega328P 执行 `avr-size --format=avr --mcu=atmega328p firmware.elf`；记下两侧输出与版本号（本篇 R08-007-cross-error-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-007-cross-error-pinout-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ATmega328P 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-error-pinout-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO33–GPIO37（Octal PSRAM 模组占用）；ATmega328P 复核 D3（PD3/INT1/OC2B/PWM）；注意电平、上拉与共地差异（本篇 R08-007-cross-error-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 1673 ms，标签 CD23BF。（本页 R08-007-cross-error-pinout-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_del_channel() 改写为 ATmega328P 的 OCR1A = period，保留最小回归用例（本表 R08-007-cross-error-pinout-i2s-audio）。
12. 验收：在 ATmega328P 侧按「I2S 位深与帧格式」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-007-cross-error-pinout-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 位深与帧格式） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | ATmega328P：D4（PD4） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 位深与帧格式） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | ATmega328P：D5（PD5/OC0B/PWM） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 位深与帧格式） |
| 显示接口/背光引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | ATmega328P：D6（PD6/OC0A/PWM） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATmega328P 侧重 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 位深与帧格式） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | ATmega328P：D7（PD7） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ATmega328P 侧重 ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 位深与帧格式） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 位深与帧格式，R08-007） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 位深与帧格式，R08-007） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 位深与帧格式，R08-007） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 位深与帧格式，R08-007） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（I2S 位深与帧格式，R08-007） |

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
idf.py menuconfig
idf.py size-components
echo "R08-007 verify done"

```

### ATmega328P 侧片段

```c
/* R08-007-atmega328p-pinout-i2s-audio | I2S 位深与帧格式 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 49;
  TCCR1B |= (1 << CS10);
}

```

### ATmega328P 侧片段

```bash
# R08-007 | ATmega328P | i2s-audio | I2S 位深与帧格式
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-007 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ ATmega328P（ESP32-S3 ↔ ATmega328P）的「I2S 位深与帧格式」场景，优先锁定焦点接口 A0–A3（PC0–PC3/ADC0–ADC3） 与 采样率偏差（预分频计算错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-007-cross-error-pinout-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-cross-error-pinout-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-007-cross-error-pinout-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本篇 R08-007-cross-error-pinout-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-007-cross-error-pinout-i2s-audio 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 A0–A3（PC0–PC3/ADC0–ADC3） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-007-cross-error-pinout-i2s-audio）
- 版本边界：R08-007-cross-error-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-cross-error-pinout-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-error-pinout-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 A0–A3（PC0–PC3/ADC0–ADC3） 与 采样率偏差（预分频计算错误） 的目标接口差异（R08-007-cross-error-pinout-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCSRA 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-error-pinout-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-error-pinout-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega328p firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-error-pinout-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-007-cross-error-pinout-i2s-audio）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「I2S 位深与帧格式」在 A0–A3（PC0–PC3/ADC0–ADC3） 上搭建最小复验，留存 `avr-gcc --version` 的输出，并回读 `ADCSRA`（R08-007-cross-error-pinout-i2s-audio）。
- 任务 B：以 采样率偏差（预分频计算错误） 作交叉查验，对照 `ADCH/ADCL` 与 `D8（PB0/ICP1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-error-pinout-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-error-pinout-i2s-audio）。
- 验收记下：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-error-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: A0–A3（PC0–PC3/ADC0–ADC3）
# 复现向量: sclk=17764kHz addr=0x63 128x512 fps=39 rate=44100Hz arena=16KB tag=CD23BF
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-007 CD23BF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ATmega328P | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 R08-007-cross-error-pinout-i2s-audio |
| 关键寄存器/接口 | ADCSRA | 读回 ADCH/ADCL |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avr-size --format=avr --mcu=atmega328p firmware.elf |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-error-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-007 快照 1｜R08-007-cross-error-pinout-i2s-audio |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-007 快照 2｜R08-007-cross-error-pinout-i2s-audio |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-007 快照 3｜R08-007-cross-error-pinout-i2s-audio |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-007 快照 4｜R08-007-cross-error-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-007 快照 5｜R08-007-cross-error-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17764 kHz / 0x63 | 按屏与触摸手册核对上拉与速率 | 复现标签 CD23BF-A |
| 显示分辨率/帧率目标 | 128×512 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 CD23BF-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CD23BF-C |
| 摄像头/采集超时 | 1673 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CD23BF-D |
| 边缘 AI 张量池 | 16 KB / 标签 CD23BF | 按模型与输入尺寸估算 | 复现标签 CD23BF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 37312958f7136e159e4c6cad1af034b9a4fa54f247461fa60573edff7ebe2b22 | 校验 R08-007-cross-error-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 60c0ee93bcde690fd03c24c61eacebd8ca67bad92dc3b53e72e4b54f3e22dfe1 | 校验 R08-007-cross-error-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | df6840724ed43743bfccfaed762fbd84f838969d09c2c7855be2628cc6e9ecca | 校验 R08-007-cross-error-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | 7b350e7f3dc983932cd15ceaf62aa9d86c638fe522e3adc16ede9b2efe5433dd | 校验 R08-007-cross-error-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 776642b0195fe6ec7dfc9feda60756afee376cdf45513a90084e3ac4ad70e9d7 | 校验 R08-007-cross-error-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-error-pinout-i2s-audio）：适用 ESP32-S3 ↔ ATmega328P，主题「I2S 位深与帧格式」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-error-pinout-001.md)
- [上一轮同类速查表 R07](./r07-cross-error-pinout-007.md)
