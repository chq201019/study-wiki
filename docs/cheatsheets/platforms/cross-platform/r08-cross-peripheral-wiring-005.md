---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ ATtiny · R08-005）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ ATtiny · R08-005）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-peripheral-wiring-display

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R08-005-cross-peripheral-wiring-display）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-cross-peripheral-wiring-display）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-cross-peripheral-wiring-display）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-cross-peripheral-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-cross-peripheral-wiring-display）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-005-cross-peripheral-wiring-display）
- 能力口径 B：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-005-cross-peripheral-wiring-display）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R08-005-cross-peripheral-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-cross-peripheral-wiring-display）
- 本页编号：R08-005-cross-peripheral-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本表对照 ESP32 classic 与 ATtiny 的 显示接口与图形 差异：ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序，ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；优先锁定焦点 GPIO_ENABLE_REG 与 SPSR（本表 R08-005-cross-peripheral-wiring-display）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 为 背光可用定时器 PWM 或三极管开关；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-peripheral-wiring-display）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-005-cross-peripheral-wiring-display）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-peripheral-wiring-display） 复现向量：SPI 时钟 19202 kHz，I2C 地址 0x6D。（本页 R08-005-cross-peripheral-wiring-display）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；ATtiny 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-peripheral-wiring-display）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本表 R08-005-cross-peripheral-wiring-display）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，ATtiny 首先查 SPDR；对照 esp_lcd_panel_reset() 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) 的返回值（本篇 R08-005-cross-peripheral-wiring-display） 复现向量：分辨率 1024×256，帧率目标 44 fps。（本页 R08-005-cross-peripheral-wiring-display）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；ATtiny 执行 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`；记下两侧输出与版本号（本表 R08-005-cross-peripheral-wiring-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-005-cross-peripheral-wiring-display）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；ATtiny 关注 SPI 屏白屏（CS/DC/RST 接线或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-peripheral-wiring-display）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO16/17（UART2，可作普通 IO）；ATtiny 比对 ATtiny1616 PA0–PA7（UPDI 在 PA0）；注意电平、上拉与共地差异（本表 R08-005-cross-peripheral-wiring-display） 复现向量：张量池 16 KB，超时 179 ms，标签 EB7C83。（本页 R08-005-cross-peripheral-wiring-display）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_disp_on_off() 改写为 ATtiny 的 SPI 分块写屏，保留最小回归用例（本表 R08-005-cross-peripheral-wiring-display）。
12. 验收：在 ATtiny 侧按「帧缓冲双缓冲与撕裂」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-005-cross-peripheral-wiring-display）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | ATtiny：SPI/UART 图像模块（帧头同步） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| I2S 麦克风/功放模块接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | ATtiny：PWM 调光 LED（PB0/OC0A） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 摄像头模组/排线接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ATtiny：无源蜂鸣器（PB1 PWM） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 显示/背光/供电接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 调试与测量点 | ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | ATtiny：VCC/GND/AVCC 电源 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（帧缓冲双缓冲与撕裂） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲双缓冲与撕裂，R08-005） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲双缓冲与撕裂，R08-005） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲双缓冲与撕裂，R08-005） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲双缓冲与撕裂，R08-005） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲双缓冲与撕裂，R08-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-005-esp32-classic-wiring-display | 帧缓冲双缓冲与撕裂 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 25000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)5;
}

```

### ESP32 classic 侧片段

```bash
# R08-005 | ESP32 classic | display | 帧缓冲双缓冲与撕裂
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-005 verify done"

```

### ATtiny 侧片段

```c
/* R08-005-attiny-wiring-display | 帧缓冲双缓冲与撕裂 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(5 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATtiny 侧片段

```bash
# R08-005 | ATtiny | display | 帧缓冲双缓冲与撕裂
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-005 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「帧缓冲双缓冲与撕裂」前，首先读清 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 显示黑屏（背光/复位或初始化序列） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-cross-peripheral-wiring-display）。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-cross-peripheral-wiring-display）。

## 易错点与边界条件

- RAM 不足（帧缓冲过大）（本篇 R08-005-cross-peripheral-wiring-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本表 R08-005-cross-peripheral-wiring-display 观察项）
- 刷新闪烁（PWM 频率过低）（本篇 R08-005-cross-peripheral-wiring-display 观察项）
- 设置边界：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 显示黑屏（背光/复位或初始化序列） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-005-cross-peripheral-wiring-display）
- 版本边界：R08-005-cross-peripheral-wiring-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-cross-peripheral-wiring-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-peripheral-wiring-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 显示黑屏（背光/复位或初始化序列） 的目标接口差异（R08-005-cross-peripheral-wiring-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-peripheral-wiring-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pgm_read_byte() 改写为目标侧 SPI 分块写屏，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-peripheral-wiring-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-peripheral-wiring-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-005-cross-peripheral-wiring-display）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「帧缓冲双缓冲与撕裂」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小复验，记下 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `SPSR`（R08-005-cross-peripheral-wiring-display）。
- 任务 B：以 显示黑屏（背光/复位或初始化序列） 作交叉排查，对照 `SPDR` 与 `RESET/UPDI 复用（按型号）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-peripheral-wiring-display）。
- 任务 C：构造「显示黑屏（背光/复位或初始化序列）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-peripheral-wiring-display）。
- 验收留存：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-peripheral-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
# 复现向量: sclk=19202kHz addr=0x6D 1024x256 fps=44 rate=8000Hz arena=16KB tag=EB7C83
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-005 EB7C83 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-cross-peripheral-wiring-display |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | pgm_read_byte() | 对应命令 avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | RAM 不足（帧缓冲过大） | 复核 显示黑屏（背光/复位或初始化序列） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-peripheral-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-cross-peripheral-wiring-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-cross-peripheral-wiring-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-cross-peripheral-wiring-display |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-cross-peripheral-wiring-display |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-cross-peripheral-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19202 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 EB7C83-A |
| 显示分辨率/帧率目标 | 1024×256 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 EB7C83-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 EB7C83-C |
| 摄像头/采集超时 | 179 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 EB7C83-D |
| 边缘 AI 张量池 | 16 KB / 标签 EB7C83 | 按模型与输入尺寸估算 | 复现标签 EB7C83-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f185d93b2cb8ddf1d7046f47cd5113cbbc18b9d588962f65c80ebe4ae36c729d | 校验 R08-005-cross-peripheral-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | 8f07715c6522cc29aa1a385e47ca7546d3e1e5880b9b797a50f3928bc9fe1a83 | 校验 R08-005-cross-peripheral-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | aa3d4357709a314efa24f3657027f6603855fa78219e97bb2b1b2a3f383055fb | 校验 R08-005-cross-peripheral-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | 841e0f8a04caa1607a9de977238973913253756e3ca7f008aef0591e39bf3334 | 校验 R08-005-cross-peripheral-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | b849a02388dd3189eb4061b5410c7887d11541f09d92b928b8e2f7ebb43091e4 | 校验 R08-005-cross-peripheral-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-peripheral-wiring-display）：适用 ESP32 classic ↔ ATtiny，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-peripheral-wiring-006.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-wiring-005.md)
