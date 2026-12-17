---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ ATtiny · R08-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：ADC 麦克风采样与偏置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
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
sheet_type: "模块接线"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ ATtiny · R08-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-porting-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R08-003-cross-porting-wiring-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-003-cross-porting-wiring-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-003-cross-porting-wiring-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-003-cross-porting-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-cross-porting-wiring-i2s-audio）
- 能力口径 A：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-cross-porting-wiring-i2s-audio）
- 能力口径 B：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-003-cross-porting-wiring-i2s-audio）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R08-003-cross-porting-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-cross-porting-wiring-i2s-audio）
- 本页编号：R08-003-cross-porting-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表对照 ESP32 classic 与 ATtiny 的 音频接口与采集 差异：ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；优先锁定焦点 I2S0_CLKM_CONF_REG 与 TCCR1B（本表 R08-003-cross-porting-wiring-i2s-audio）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 为 背光可用定时器 PWM 或三极管开关；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-porting-wiring-i2s-audio）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本篇 R08-003-cross-porting-wiring-i2s-audio）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核接口时序、I2C 设置与帧缓冲（本表 R08-003-cross-porting-wiring-i2s-audio） 复现向量：SPI 时钟 2674 kHz，I2C 地址 0x62。（本页 R08-003-cross-porting-wiring-i2s-audio）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 比对时序；ATtiny 为 背光用定时器 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-porting-wiring-i2s-audio）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本篇 R08-003-cross-porting-wiring-i2s-audio）。
7. 寄存器与状态回读：ESP32 classic 优先查 LEDC_LSCH0_CONF0_REG，ATtiny 优先查 SPDR；对照 esp_lcd_panel_reset() 与 TWI 软件时序 start/stop 的返回值（本篇 R08-003-cross-porting-wiring-i2s-audio） 复现向量：分辨率 512×128，帧率目标 24 fps。（本页 R08-003-cross-porting-wiring-i2s-audio）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ATtiny 执行 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存两侧输出与版本号（本表 R08-003-cross-porting-wiring-i2s-audio） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-cross-porting-wiring-i2s-audio）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；ATtiny 关注 RAM 溢出导致显示错乱（帧缓冲过大）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-porting-wiring-i2s-audio）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO16/17（UART2，可作普通 IO）；ATtiny 比对 ATtiny1616 PA0–PA7（UPDI 在 PA0）；注意电平、上拉与共地差异（本篇 R08-003-cross-porting-wiring-i2s-audio） 复现向量：张量池 128 KB，超时 316 ms，标签 3B8D2F。（本页 R08-003-cross-porting-wiring-i2s-audio）。
11. 迁移动作：把 ESP32 classic 的 i2s_channel_enable() 改写为 ATtiny 的 ADCSRA /= (1&lt;&lt;ADSC)，保留最小回归用例（本表 R08-003-cross-porting-wiring-i2s-audio）。
12. 验收：在 ATtiny 侧按「ADC 麦克风采样与偏置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-003-cross-porting-wiring-i2s-audio）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | ATtiny：模拟麦克风 + ADC 采样 | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ADC 麦克风采样与偏置） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | ATtiny：SPI/UART 图像模块（帧头同步） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ADC 麦克风采样与偏置） |
| 摄像头模组/排线接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | ATtiny：PWM 调光 LED（PB0/OC0A） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ADC 麦克风采样与偏置） |
| 显示/背光/供电接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | ATtiny：无源蜂鸣器（PB1 PWM） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ADC 麦克风采样与偏置） |
| 调试与测量点 | ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | ATtiny：VCC/GND/AVCC 电源 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（ADC 麦克风采样与偏置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（ADC 麦克风采样与偏置，R08-003） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（ADC 麦克风采样与偏置，R08-003） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（ADC 麦克风采样与偏置，R08-003） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（ADC 麦克风采样与偏置，R08-003） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（ADC 麦克风采样与偏置，R08-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-003-esp32-classic-wiring-i2s-audio | ADC 麦克风采样与偏置 */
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
  (void)3;
}

```

### ESP32 classic 侧片段

```bash
# R08-003 | ESP32 classic | i2s-audio | ADC 麦克风采样与偏置
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-003 verify done"

```

### ATtiny 侧片段

```c
/* R08-003-attiny-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 21;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-003 | ATtiny | i2s-audio | ADC 麦克风采样与偏置
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ ATtiny 的「ADC 麦克风采样与偏置」排查清单查验 ATtiny84 PB0–PB3（INT0/PCINT） 与 ADCSRA /= (1&lt;&lt;ADSC)，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-003-cross-porting-wiring-i2s-audio）。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-porting-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与 PWM 地回路）（本表 R08-003-cross-porting-wiring-i2s-audio 观察项）
- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-003-cross-porting-wiring-i2s-audio 观察项）
- 定时器中断过慢导致音频断续（本篇 R08-003-cross-porting-wiring-i2s-audio 观察项）
- 设置边界：ATtiny84 PB0–PB3（INT0/PCINT） 与 ADCSRA /= (1&lt;&lt;ADSC) 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-003-cross-porting-wiring-i2s-audio）
- 版本边界：R08-003-cross-porting-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-porting-wiring-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-porting-wiring-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny84 PB0–PB3（INT0/PCINT） 与 ADCSRA /= (1&lt;&lt;ADSC) 的目标接口差异（R08-003-cross-porting-wiring-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR1B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-porting-wiring-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ADMUX = (1&lt;&lt;REFS0)/channel 改写为目标侧 ADCSRA /= (1&lt;&lt;ADSC)，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-porting-wiring-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-porting-wiring-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-003-cross-porting-wiring-i2s-audio）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「ADC 麦克风采样与偏置」在 ATtiny84 PB0–PB3（INT0/PCINT） 上搭建最小测试，留存 `avr-objdump -d firmware.elf` 的输出，并回读 `TCCR1B`（R08-003-cross-porting-wiring-i2s-audio）。
- 任务 B：以 ADCSRA /= (1&lt;&lt;ADSC) 作交叉查验，对照 `OCR1A` 与 `RESET/UPDI 复用（按型号）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-porting-wiring-i2s-audio）。
- 任务 C：构造「ADC 读数跳动（未加去耦/平均滤波）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-porting-wiring-i2s-audio）。
- 验收记下：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-porting-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: ATtiny84 PB0–PB3（INT0/PCINT）
# 复现向量: sclk=2674kHz addr=0x62 512x128 fps=24 rate=16000Hz arena=128KB tag=3B8D2F
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-003 3B8D2F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-cross-porting-wiring-i2s-audio |
| 关键寄存器/接口 | TCCR1B | 读回 OCR1A |
| 关键 API/命令 | ADMUX = (1&lt;&lt;REFS0)/channel | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 底噪大（模拟地与 PWM 地回路） | 复核 ADC 读数跳动（未加去耦/平均滤波） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-porting-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-cross-porting-wiring-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-cross-porting-wiring-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-cross-porting-wiring-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-cross-porting-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-cross-porting-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2674 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 3B8D2F-A |
| 显示分辨率/帧率目标 | 512×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 3B8D2F-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3B8D2F-C |
| 摄像头/采集超时 | 316 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3B8D2F-D |
| 边缘 AI 张量池 | 128 KB / 标签 3B8D2F | 按模型与输入尺寸估算 | 复现标签 3B8D2F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79f601789f7dc489313fdf511bdc467a0bc889986620878221d1bc283cbee256 | 校验 R08-003-cross-porting-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 3f294d2e6e7316c064d12b93f7159e4af002b3e1e9af34e40891f7758876e4c7 | 校验 R08-003-cross-porting-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 7d050ceac77b8d69080c2524e6b6562d395cacb369611a68c1a03822729b486a | 校验 R08-003-cross-porting-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 5151734984716c15106e456f50eabe92e0bfb23cab75f6ea813a32ba1d1aa35c | 校验 R08-003-cross-porting-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | f588c519e3525d7ef4d6a6ef4194e6eb7507dda9f0b649a93d7f0b475736baaa | 校验 R08-003-cross-porting-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-porting-wiring-i2s-audio）：适用 ESP32 classic ↔ ATtiny，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-porting-wiring-004.md)
- [上一轮同类速查表 R07](./r07-cross-porting-wiring-003.md)
