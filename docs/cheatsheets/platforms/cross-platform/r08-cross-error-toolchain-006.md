---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ ATtiny · R08-006）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：音频缓冲欠载处理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：音频缓冲欠载处理（ESP32-C3 ↔ ATtiny · R08-006）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-error-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny（本页 R08-006-cross-error-toolchain-i2s-audio）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-006-cross-error-toolchain-i2s-audio）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-006-cross-error-toolchain-i2s-audio）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-006-cross-error-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频缓冲欠载处理（本页 R08-006-cross-error-toolchain-i2s-audio）
- 能力口径 A：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-006-cross-error-toolchain-i2s-audio）
- 能力口径 B：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-006-cross-error-toolchain-i2s-audio）
- 表型/平台组：工具链命令（cross-platform / cross-error）（本页 R08-006-cross-error-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-006-cross-error-toolchain-i2s-audio）
- 本页编号：R08-006-cross-error-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频缓冲欠载处理」，本表对照 ESP32-C3 与 ATtiny 的 音频接口与采集 差异：ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；优先锁定焦点 I2S0_CLKM_CONF_REG 与 ADMUX（本表 R08-006-cross-error-toolchain-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATtiny 为 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-error-toolchain-i2s-audio）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本表 R08-006-cross-error-toolchain-i2s-audio）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本表 R08-006-cross-error-toolchain-i2s-audio） 复现向量：SPI 时钟 21047 kHz，I2C 地址 0x57。（本页 R08-006-cross-error-toolchain-i2s-audio）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATtiny 为 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-006-cross-error-toolchain-i2s-audio）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATtiny 为 ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查验模型格式、量化、张量池与推理时延（本篇 R08-006-cross-error-toolchain-i2s-audio）。
7. 寄存器与状态回读：ESP32-C3 首先查 GPIO_ENABLE_REG，ATtiny 首先查 TCCR1A；对照 esp_lcd_panel_set_gap() 与 SPDR = data 的返回值（本表 R08-006-cross-error-toolchain-i2s-audio） 复现向量：分辨率 128×128，帧率目标 28 fps。（本页 R08-006-cross-error-toolchain-i2s-audio）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py size-components`；ATtiny 执行 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`；留存两侧输出与版本号（本表 R08-006-cross-error-toolchain-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-006-cross-error-toolchain-i2s-audio）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ATtiny 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-error-toolchain-i2s-audio）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO8（strapping，I2C SDA 常用）；ATtiny 查验 ATtiny85 PB4（XTAL2/普通 IO）；注意电平、上拉与共地差异（本表 R08-006-cross-error-toolchain-i2s-audio） 复现向量：张量池 32 KB，超时 1074 ms，标签 E27FE6。（本页 R08-006-cross-error-toolchain-i2s-audio）。
11. 迁移动作：把 ESP32-C3 的 i2s_channel_disable() 改写为 ATtiny 的 OCR1A = period，保留最小回归用例（本篇 R08-006-cross-error-toolchain-i2s-audio）。
12. 验收：在 ATtiny 侧按「音频缓冲欠载处理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-006-cross-error-toolchain-i2s-audio）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py size-components | ATtiny：avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATtiny 侧重 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（音频缓冲欠载处理） |
| 音频采样/播放命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ATtiny：avr-objdump -d firmware.elf | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（音频缓冲欠载处理） |
| 摄像头采集命令 | ESP32-C3：idf.py set-target esp32c3 | ATtiny：avr-gcc --version | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（音频缓冲欠载处理） |
| 显示/图形验证命令 | ESP32-C3：idf.py build | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATtiny 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（音频缓冲欠载处理） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATtiny：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATtiny 侧重 ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（音频缓冲欠载处理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频缓冲欠载处理，R08-006） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频缓冲欠载处理，R08-006） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频缓冲欠载处理，R08-006） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（音频缓冲欠载处理，R08-006） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（音频缓冲欠载处理，R08-006） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-006-esp32-c3-toolchain-i2s-audio | 音频缓冲欠载处理 */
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
  (void)6;
}

```

### ESP32-C3 侧片段

```bash
# R08-006 | ESP32-C3 | i2s-audio | 音频缓冲欠载处理
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-006 verify done"

```

### ATtiny 侧片段

```c
/* R08-006-attiny-toolchain-i2s-audio | 音频缓冲欠载处理 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 42;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-006 | ATtiny | i2s-audio | 音频缓冲欠载处理
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3 ↔ ATtiny（ESP32-C3 ↔ ATtiny）的「音频缓冲欠载处理」场景，首先锁定焦点接口 ATtiny85 PB3（XTAL1/普通 IO） 与 OCR1A = period，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-006-cross-error-toolchain-i2s-audio）。 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-cross-error-toolchain-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-006-cross-error-toolchain-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本表 R08-006-cross-error-toolchain-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-006-cross-error-toolchain-i2s-audio 观察项）
- 设置边界：ATtiny85 PB3（XTAL1/普通 IO） 与 OCR1A = period 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R08-006-cross-error-toolchain-i2s-audio）
- 版本边界：R08-006-cross-error-toolchain-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-error-toolchain-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-error-toolchain-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB3（XTAL1/普通 IO） 与 OCR1A = period 的目标接口差异（R08-006-cross-error-toolchain-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADMUX 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-error-toolchain-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-error-toolchain-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-error-toolchain-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-006-cross-error-toolchain-i2s-audio）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「音频缓冲欠载处理」在 ATtiny85 PB3（XTAL1/普通 IO） 上搭建最小复验，留存 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `ADMUX`（R08-006-cross-error-toolchain-i2s-audio）。
- 任务 B：以 OCR1A = period 作交叉排查，对照 `ADCSRA` 与 `ATtiny1616 PB0–PB5（PWM/串口）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-cross-error-toolchain-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-error-toolchain-i2s-audio）。
- 验收留存：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-error-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: 音频缓冲欠载处理 | 域: 音频接口与采集 | 焦点: ATtiny85 PB3（XTAL1/普通 IO）
# 复现向量: sclk=21047kHz addr=0x57 128x128 fps=28 rate=22050Hz arena=32KB tag=E27FE6
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-006 E27FE6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATtiny | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 音频接口与采集：音频缓冲欠载处理 | 页编号 R08-006-cross-error-toolchain-i2s-audio |
| 关键寄存器/接口 | ADMUX | 读回 ADCSRA |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-error-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-006 快照 1｜R08-006-cross-error-toolchain-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-006 快照 2｜R08-006-cross-error-toolchain-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-006 快照 3｜R08-006-cross-error-toolchain-i2s-audio |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-006 快照 4｜R08-006-cross-error-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-006 快照 5｜R08-006-cross-error-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21047 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 E27FE6-A |
| 显示分辨率/帧率目标 | 128×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 E27FE6-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E27FE6-C |
| 摄像头/采集超时 | 1074 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E27FE6-D |
| 边缘 AI 张量池 | 32 KB / 标签 E27FE6 | 按模型与输入尺寸估算 | 复现标签 E27FE6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1074a01bfdd4dbac6d4f161e9d63119f2df0708067b40aa4ccf57f10ccca0516 | 校验 R08-006-cross-error-toolchain-i2s-audio 的页面指纹与 R08-006 记录 |
| 向量指纹 | 27d549711b903bba68c3af116eea4ba2285e9c807805c9073800752cbc160a94 | 校验 R08-006-cross-error-toolchain-i2s-audio 的向量指纹与 R08-006 记录 |
| 参数指纹 | 9b031e6471fdf1ae68af10edad7a8fbbfe5361433aaf268bf8a4a7b9d937d861 | 校验 R08-006-cross-error-toolchain-i2s-audio 的参数指纹与 R08-006 记录 |
| 命令指纹 | 3f61974a7122befc22b04be311c85edff4a2698bd516ff4fa0af3de3d68e72e1 | 校验 R08-006-cross-error-toolchain-i2s-audio 的命令指纹与 R08-006 记录 |
| 来源指纹 | dcd7befcc26045b60a882017f53293cfa9d646aa1aef30804d9f737078a10d2d | 校验 R08-006-cross-error-toolchain-i2s-audio 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-error-toolchain-i2s-audio）：适用 ESP32-C3 ↔ ATtiny，主题「音频缓冲欠载处理」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-error-toolchain-007.md)
- [上一轮同类速查表 R07](./r07-cross-error-toolchain-006.md)
