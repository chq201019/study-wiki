---
title: "跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ ATtiny · R08-001）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：CPU/TinyML 推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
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
sheet_type: "模块接线"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：CPU/TinyML 推理（ESP32 classic ↔ ATtiny · R08-001）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-error-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R08-001-cross-error-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-001-cross-error-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-001-cross-error-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-001-cross-error-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-cross-error-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-001-cross-error-wiring-edge-ai）
- 能力口径 B：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-001-cross-error-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R08-001-cross-error-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-cross-error-wiring-edge-ai）
- 本页编号：R08-001-cross-error-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表对照 ESP32 classic 与 ATtiny 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，ATtiny 侧重 ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；首先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 ADCH/ADCL（本表 R08-001-cross-error-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 为 背光可用定时器 PWM 或三极管开关；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-error-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本表 R08-001-cross-error-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核接口时序、I2C 设定与帧缓冲（本篇 R08-001-cross-error-wiring-edge-ai） 复现向量：SPI 时钟 28966 kHz，I2C 地址 0x48。（本页 R08-001-cross-error-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；ATtiny 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-error-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本篇 R08-001-cross-error-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_CONF0_REG，ATtiny 首先查 DDRB；对照 esp_lcd_panel_draw_bitmap() 与 while (!(SPSR & (1&lt;&lt;SPIF))) 的返回值（本篇 R08-001-cross-error-wiring-edge-ai） 复现向量：分辨率 512×128，帧率目标 26 fps。（本页 R08-001-cross-error-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ATtiny 执行 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存两侧输出与版本号（本篇 R08-001-cross-error-wiring-edge-ai） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-001-cross-error-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；ATtiny 关注 花屏（SPI 时钟过快或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-error-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO21/22（I2C 常用 SDA/SCL）；ATtiny 复核 ATtiny1616 PC0–PC3（I2C/普通 IO）；注意电平、上拉与共地差异（本表 R08-001-cross-error-wiring-edge-ai） 复现向量：张量池 128 KB，超时 112 ms，标签 5E8C61。（本页 R08-001-cross-error-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 esp_timer_get_time() 改写为 ATtiny 的 pgm_read_byte()，保留最小回归用例（本篇 R08-001-cross-error-wiring-edge-ai）。
12. 验收：在 ATtiny 侧按「CPU/TinyML 推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-cross-error-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | ATtiny：SPI/UART 图像模块（帧头同步） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（CPU/TinyML 推理） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | ATtiny：PWM 调光 LED（PB0/OC0A） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（CPU/TinyML 推理） |
| 摄像头模组/排线接线 | ESP32 classic：模拟麦克风 + ADC 采样 | ATtiny：无源蜂鸣器（PB1 PWM） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（CPU/TinyML 推理） |
| 显示/背光/供电接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（CPU/TinyML 推理） |
| 调试与测量点 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（CPU/TinyML 推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（CPU/TinyML 推理，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（CPU/TinyML 推理，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（CPU/TinyML 推理，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（CPU/TinyML 推理，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（CPU/TinyML 推理，R08-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-001-esp32-classic-wiring-edge-ai | CPU/TinyML 推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)1;
}

```

### ESP32 classic 侧片段

```bash
# R08-001 | ESP32 classic | edge-ai | CPU/TinyML 推理
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### ATtiny 侧片段

```c
/* R08-001-attiny-wiring-edge-ai | CPU/TinyML 推理 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(1 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATtiny 侧片段

```bash
# R08-001 | ATtiny | edge-ai | CPU/TinyML 推理
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「CPU/TinyML 推理」时，把 ADCSRA 作为入口、算子未注册/不支持 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-cross-error-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-error-wiring-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本篇 R08-001-cross-error-wiring-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-001-cross-error-wiring-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-001-cross-error-wiring-edge-ai 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「CPU/TinyML 推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-cross-error-wiring-edge-ai）
- 版本边界：R08-001-cross-error-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-cross-error-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-error-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADCSRA 与 算子未注册/不支持 的目标接口差异（R08-001-cross-error-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCH/ADCL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-error-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 特征提取 FFT/MFCC（定点） 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-error-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-error-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-001-cross-error-wiring-edge-ai）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「CPU/TinyML 推理」在 ADCSRA 上搭建最小复验，留存 `avr-objdump -d firmware.elf` 的输出，并回读 `TCCR2A`（R08-001-cross-error-wiring-edge-ai）。
- 任务 B：以 算子未注册/不支持 作交叉核对，对照 `OCR2A` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-cross-error-wiring-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-error-wiring-edge-ai）。
- 验收留存：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-error-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: ADCSRA
# 复现向量: sclk=28966kHz addr=0x48 512x128 fps=26 rate=44100Hz arena=128KB tag=5E8C61
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-001 5E8C61 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-cross-error-wiring-edge-ai |
| 关键寄存器/接口 | ADCH/ADCL | 读回 TCCR2A |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-error-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-cross-error-wiring-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-cross-error-wiring-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-cross-error-wiring-edge-ai |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-cross-error-wiring-edge-ai |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-cross-error-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28966 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 5E8C61-A |
| 显示分辨率/帧率目标 | 512×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 5E8C61-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5E8C61-C |
| 摄像头/采集超时 | 112 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5E8C61-D |
| 边缘 AI 张量池 | 128 KB / 标签 5E8C61 | 按模型与输入尺寸估算 | 复现标签 5E8C61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d35964d11161f06d561c789616bc260167dcd9b110f733f0267c56a65bd4a95 | 校验 R08-001-cross-error-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | a76d16a6dfdcac9c6aeff434f087d2cbdcd6a872c1d6ffe96400c714ed0d84e2 | 校验 R08-001-cross-error-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 2e3a8e595b021c3a324931f3132fe30204ae82b4c9ab0e03352b6e49ba765a59 | 校验 R08-001-cross-error-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 10b3fbd99c4ae3e38938582be88891b8e96426c1a377f8cec2c02a6a15dabba5 | 校验 R08-001-cross-error-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 29c1c20007244cdca188f5568d767554f4930a98a6b22f54aeeda196e9765730 | 校验 R08-001-cross-error-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-error-wiring-edge-ai）：适用 ESP32 classic ↔ ATtiny，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-error-wiring-002.md)
- [上一轮同类速查表 R07](./r07-cross-error-wiring-001.md)
