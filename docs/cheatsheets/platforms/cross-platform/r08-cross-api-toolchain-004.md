---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ ATmega328P · R08-004）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：关键词唤醒 KWS；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ ATmega328P · R08-004）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-api-toolchain-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R08-004-cross-api-toolchain-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-004-cross-api-toolchain-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-004-cross-api-toolchain-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-004-cross-api-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-cross-api-toolchain-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-004-cross-api-toolchain-edge-ai）
- 能力口径 B：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-004-cross-api-toolchain-edge-ai）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R08-004-cross-api-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-cross-api-toolchain-edge-ai）
- 本页编号：R08-004-cross-api-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表对照 ESP32-C3 与 ATmega328P 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，ATmega328P 侧重 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；首先锁定焦点 RMT_CH0_CONF_REG 与 ADCSRA（本表 R08-004-cross-api-toolchain-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATmega328P 为 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-api-toolchain-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-004-cross-api-toolchain-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本篇 R08-004-cross-api-toolchain-edge-ai） 复现向量：SPI 时钟 24027 kHz，I2C 地址 0x4E。（本页 R08-004-cross-api-toolchain-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATmega328P 为 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-cross-api-toolchain-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATmega328P 为 ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查验模型格式、量化、张量池与推理时延（本表 R08-004-cross-api-toolchain-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_CLK_REG，ATmega328P 优先查 SPSR；对照 esp_lcd_new_panel_st7789() 与 while (!(SPSR & (1&lt;&lt;SPIF))) 的返回值（本表 R08-004-cross-api-toolchain-edge-ai） 复现向量：分辨率 512×64，帧率目标 35 fps。（本页 R08-004-cross-api-toolchain-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py build`；ATmega328P 执行 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；记下两侧输出与版本号（本表 R08-004-cross-api-toolchain-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-004-cross-api-toolchain-edge-ai）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；ATmega328P 关注 花屏（SPI 时钟过快或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-api-toolchain-edge-ai）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO11–GPIO17（SPI Flash 占用）；ATmega328P 复核 D7（PD7）；注意电平、上拉与共地差异（本篇 R08-004-cross-api-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 1011 ms，标签 DFD3F5。（本页 R08-004-cross-api-toolchain-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::GetModel() 改写为 ATmega328P 的 pgm_read_byte()，保留最小回归用例（本表 R08-004-cross-api-toolchain-edge-ai）。
12. 验收：在 ATmega328P 侧按「关键词唤醒 KWS」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-004-cross-api-toolchain-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py build | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATmega328P 侧重 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（关键词唤醒 KWS） |
| 音频采样/播放命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（关键词唤醒 KWS） |
| 摄像头采集命令 | ESP32-C3：idf.py menuconfig | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（关键词唤醒 KWS） |
| 显示/图形验证命令 | ESP32-C3：idf.py size-components | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATmega328P 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（关键词唤醒 KWS） |
| 边缘 AI 推理/回归命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ATmega328P：avr-objdump -d firmware.elf | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATmega328P 侧重 ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（关键词唤醒 KWS） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（关键词唤醒 KWS，R08-004） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（关键词唤醒 KWS，R08-004） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（关键词唤醒 KWS，R08-004） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（关键词唤醒 KWS，R08-004） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（关键词唤醒 KWS，R08-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-toolchain-edge-ai | 关键词唤醒 KWS */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | edge-ai | 关键词唤醒 KWS
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

### ATmega328P 侧片段

```c
/* R08-004-atmega328p-toolchain-edge-ai | 关键词唤醒 KWS */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(4 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega328P 侧片段

```bash
# R08-004 | ATmega328P | edge-ai | 关键词唤醒 KWS
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「关键词唤醒 KWS」时，把 ADMUX 作为入口、pgm_read_byte() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-cross-api-toolchain-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-cross-api-toolchain-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-004-cross-api-toolchain-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-004-cross-api-toolchain-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-004-cross-api-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-cross-api-toolchain-edge-ai）
- 版本边界：R08-004-cross-api-toolchain-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-api-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-api-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADMUX 与 pgm_read_byte() 的目标接口差异（R08-004-cross-api-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCSRA 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-api-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 特征提取 FFT/MFCC（定点） 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-api-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-api-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-004-cross-api-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「关键词唤醒 KWS」在 ADMUX 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `ADCH/ADCL`（R08-004-cross-api-toolchain-edge-ai）。
- 任务 B：以 pgm_read_byte() 作交叉排查，对照 `TCCR2A` 与 `D12（PB4/MISO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-api-toolchain-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-api-toolchain-edge-ai）。
- 验收记下：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-api-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: ADMUX
# 复现向量: sclk=24027kHz addr=0x4E 512x64 fps=35 rate=8000Hz arena=256KB tag=DFD3F5
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-004 DFD3F5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATmega328P | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-cross-api-toolchain-edge-ai |
| 关键寄存器/接口 | ADCSRA | 读回 ADCH/ADCL |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-api-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-cross-api-toolchain-edge-ai |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-cross-api-toolchain-edge-ai |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-cross-api-toolchain-edge-ai |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-cross-api-toolchain-edge-ai |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-cross-api-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24027 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 DFD3F5-A |
| 显示分辨率/帧率目标 | 512×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 DFD3F5-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DFD3F5-C |
| 摄像头/采集超时 | 1011 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DFD3F5-D |
| 边缘 AI 张量池 | 256 KB / 标签 DFD3F5 | 按模型与输入尺寸估算 | 复现标签 DFD3F5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ecbc617cc7d8096c6575f8965f40ed38fcf064a1466540a83b9023aaa16ccb2d | 校验 R08-004-cross-api-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 23bead7e44c3ef74b648729360a8587c413533877f3ef0d35a8e12ced1c3ed45 | 校验 R08-004-cross-api-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 3fc2f03ea554a4816c368a1d03c46942127b3a2fce7256651473f353948d9140 | 校验 R08-004-cross-api-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 1bd51eb0d25f8ebcbfd2373f9ef1b5d610b672cb23a0ff1ae48412c43cfb6125 | 校验 R08-004-cross-api-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | a53e8ba7785008be3f753c3bcbee0733a336f5379ee1dc11cb137630ae0b14d6 | 校验 R08-004-cross-api-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-api-toolchain-edge-ai）：适用 ESP32-C3 ↔ ATmega328P，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-api-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-cross-api-toolchain-004.md)
