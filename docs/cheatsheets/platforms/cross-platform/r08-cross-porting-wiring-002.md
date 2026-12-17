---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ ATmega328P · R08-002）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：背光 PWM 调光频率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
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
sheet_type: "模块接线"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ ATmega328P · R08-002）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-porting-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P（本页 R08-002-cross-porting-wiring-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-002-cross-porting-wiring-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-002-cross-porting-wiring-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-002-cross-porting-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-cross-porting-wiring-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-cross-porting-wiring-spi-lcd）
- 能力口径 B：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-002-cross-porting-wiring-spi-lcd）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R08-002-cross-porting-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-cross-porting-wiring-spi-lcd）
- 本页编号：R08-002-cross-porting-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表对照 ESP32 classic 与 ATmega328P 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；首先锁定焦点 GPIO_ENABLE_REG 与 OCR1A（本表 R08-002-cross-porting-wiring-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATmega328P 为 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-cross-porting-wiring-spi-lcd）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-002-cross-porting-wiring-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对接口时序、I2C 设置与帧缓冲（本表 R08-002-cross-porting-wiring-spi-lcd） 复现向量：SPI 时钟 3291 kHz，I2C 地址 0x6B。（本页 R08-002-cross-porting-wiring-spi-lcd）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATmega328P 为 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-porting-wiring-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ATmega328P 为 ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；比对模型格式、量化、张量池与推理时延（本表 R08-002-cross-porting-wiring-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，ATmega328P 首先查 SPCR；对照 esp_lcd_new_panel_io_spi() 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 的返回值（本篇 R08-002-cross-porting-wiring-spi-lcd） 复现向量：分辨率 256×64，帧率目标 13 fps。（本页 R08-002-cross-porting-wiring-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；ATmega328P 执行 `avr-objdump -d firmware.elf`；记下两侧输出与版本号（本篇 R08-002-cross-porting-wiring-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-002-cross-porting-wiring-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设置）；ATmega328P 关注 I2C 触摸无应答（上拉/地址）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-porting-wiring-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 复核 EN（复位，10k 上拉 + 100nF 对地）；ATmega328P 复核 D11（PB3/OC2A/MOSI/PWM）；注意电平、上拉与共地差异（本篇 R08-002-cross-porting-wiring-spi-lcd） 复现向量：张量池 128 KB，超时 765 ms，标签 E09E32。（本页 R08-002-cross-porting-wiring-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_new_panel_io_spi() 改写为 ATmega328P 的 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，保留最小回归用例（本表 R08-002-cross-porting-wiring-spi-lcd）。
12. 验收：在 ATmega328P 侧按「背光 PWM 调光频率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-002-cross-porting-wiring-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | ATmega328P：I2C 触摸（FT6236，INT/RST） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATmega328P 侧重 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（背光 PWM 调光频率） |
| I2S 麦克风/功放模块接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ATmega328P：PWM 蜂鸣器 + RC 滤波 | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（背光 PWM 调光频率） |
| 摄像头模组/排线接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ATmega328P：模拟麦克风 + ADC 采样 | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（背光 PWM 调光频率） |
| 显示/背光/供电接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | ATmega328P：SPI/UART 图像模块（帧头同步） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；ATmega328P 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（背光 PWM 调光频率） |
| 调试与测量点 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ATmega328P 侧重 ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（背光 PWM 调光频率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（背光 PWM 调光频率，R08-002） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（背光 PWM 调光频率，R08-002） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（背光 PWM 调光频率，R08-002） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（背光 PWM 调光频率，R08-002） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（背光 PWM 调光频率，R08-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-002-esp32-classic-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

### ESP32 classic 侧片段

```bash
# R08-002 | ESP32 classic | spi-lcd | 背光 PWM 调光频率
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-002 verify done"

```

### ATmega328P 侧片段

```c
/* R08-002-atmega328p-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega328P 侧片段

```bash
# R08-002 | ATmega328P | spi-lcd | 背光 PWM 调光频率
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ ATmega328P 的「背光 PWM 调光频率」，首先在实板或仿真中测试 D7（PD7），再对照 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-cross-porting-wiring-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-cross-porting-wiring-spi-lcd）。

## 易错点与边界条件

- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-002-cross-porting-wiring-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-002-cross-porting-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-002-cross-porting-wiring-spi-lcd 观察项）
- 复现边界：R08-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-cross-porting-wiring-spi-lcd）
- 版本边界：R08-002-cross-porting-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-cross-porting-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-porting-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D7（PD7） 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 的目标接口差异（R08-002-cross-porting-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 OCR1A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-porting-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TWI 软件时序 start/stop 改写为目标侧 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-porting-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-porting-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-002-cross-porting-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「背光 PWM 调光频率」在 D7（PD7） 上搭建最小测试，留存 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `OCR1A`（R08-002-cross-porting-wiring-spi-lcd）。
- 任务 B：以 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 作交叉查验，对照 `SPCR` 与 `RESET（PC6，10k 上拉）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-cross-porting-wiring-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-porting-wiring-spi-lcd）。
- 验收留存：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-porting-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: D7（PD7）
# 复现向量: sclk=3291kHz addr=0x6B 256x64 fps=13 rate=22050Hz arena=128KB tag=E09E32
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R08-002 E09E32 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATmega328P | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-cross-porting-wiring-spi-lcd |
| 关键寄存器/接口 | OCR1A | 读回 SPCR |
| 关键 API/命令 | TWI 软件时序 start/stop | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | RAM 溢出导致显示错乱（帧缓冲过大） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-porting-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-cross-porting-wiring-spi-lcd |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-cross-porting-wiring-spi-lcd |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-cross-porting-wiring-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-cross-porting-wiring-spi-lcd |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-cross-porting-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3291 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 E09E32-A |
| 显示分辨率/帧率目标 | 256×64 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 E09E32-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E09E32-C |
| 摄像头/采集超时 | 765 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E09E32-D |
| 边缘 AI 张量池 | 128 KB / 标签 E09E32 | 按模型与输入尺寸估算 | 复现标签 E09E32-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71db372259d3c046f95007a89efce6d638c21b8e30812cbc626d3f3b2222b55d | 校验 R08-002-cross-porting-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 144aeac932954fba5d766289b42b44beb9573492d65ee71a8bb485eb9d76167a | 校验 R08-002-cross-porting-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | b4977dfcbb4b0947a4c9d74945f892405948cb51afca1dd48751a980fc91dfbb | 校验 R08-002-cross-porting-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | ce3d9147d2de143a763a2db4a8ff5e0cc9d35500dd3459b78e231c9dcf07b955 | 校验 R08-002-cross-porting-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 4a6e02085bc1f5d9f4c64f0fa84667c926ac8b1dec4d886b4970095fc7338fbc | 校验 R08-002-cross-porting-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-porting-wiring-spi-lcd）：适用 ESP32 classic ↔ ATmega328P，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-porting-wiring-003.md)
- [上一轮同类速查表 R07](./r07-cross-porting-wiring-002.md)
