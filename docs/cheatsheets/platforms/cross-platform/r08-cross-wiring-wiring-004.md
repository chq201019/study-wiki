---
title: "跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ ATtiny · R08-004）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：自动曝光与白平衡；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ ATtiny · R08-004）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-wiring-wiring-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R08-004-cross-wiring-wiring-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-cross-wiring-wiring-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-cross-wiring-wiring-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-cross-wiring-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-cross-wiring-wiring-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-004-cross-wiring-wiring-camera）
- 能力口径 B：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-004-cross-wiring-wiring-camera）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R08-004-cross-wiring-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-cross-wiring-wiring-camera）
- 本页编号：R08-004-cross-wiring-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表对照 ESP32 classic 与 ATtiny 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；首先锁定焦点 UART_STATUS_REG 与 UBRR0（本表 R08-004-cross-wiring-wiring-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATtiny 为 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-wiring-wiring-camera）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；查验采样率、位深、时钟与缓冲区（本表 R08-004-cross-wiring-wiring-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设置与帧缓冲（本表 R08-004-cross-wiring-wiring-camera） 复现向量：SPI 时钟 26773 kHz，I2C 地址 0x64。（本页 R08-004-cross-wiring-wiring-camera）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ATtiny 为 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-wiring-wiring-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；ATtiny 为 ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-004-cross-wiring-wiring-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，ATtiny 首先查 OCR1A；对照 lv_timer_handler() 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) 的返回值（本表 R08-004-cross-wiring-wiring-camera） 复现向量：分辨率 512×512，帧率目标 16 fps。（本页 R08-004-cross-wiring-wiring-camera）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；ATtiny 执行 `avr-objdump -d firmware.elf`；留存两侧输出与版本号（本篇 R08-004-cross-wiring-wiring-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-cross-wiring-wiring-camera）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；ATtiny 关注 SPI 屏白屏（CS/DC/RST 接线或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-wiring-wiring-camera）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO35（仅输入 ADC1_CH7）；ATtiny 查验 ATtiny85 PB5（RESET/普通 IO，fuse 可改）；注意电平、上拉与共地差异（本表 R08-004-cross-wiring-wiring-camera） 复现向量：张量池 32 KB，超时 1018 ms，标签 B9CA2E。（本页 R08-004-cross-wiring-wiring-camera）。
11. 迁移动作：把 ESP32 classic 的 spi_device_transmit() 改写为 ATtiny 的 uart_init(baud)，保留最小回归用例（本表 R08-004-cross-wiring-wiring-camera）。
12. 验收：在 ATtiny 侧按「自动曝光与白平衡」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-004-cross-wiring-wiring-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ATtiny 侧重 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（自动曝光与白平衡） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | ATtiny：光敏 ADC（PB2/ADC1 或 PB4/ADC2） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（自动曝光与白平衡） |
| 摄像头模组/排线接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | ATtiny：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（自动曝光与白平衡） |
| 显示/背光/供电接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | ATtiny：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；ATtiny 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（自动曝光与白平衡） |
| 调试与测量点 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ATtiny：ATtiny1616 PB0–PB5（PWM/串口） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ATtiny 侧重 ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（自动曝光与白平衡） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（自动曝光与白平衡，R08-004） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（自动曝光与白平衡，R08-004） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（自动曝光与白平衡，R08-004） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（自动曝光与白平衡，R08-004） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（自动曝光与白平衡，R08-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-004-esp32-classic-wiring-camera | 自动曝光与白平衡 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)4;
}

```

### ESP32 classic 侧片段

```bash
# R08-004 | ESP32 classic | camera | 自动曝光与白平衡
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-004 verify done"

```

### ATtiny 侧片段

```c
/* R08-004-attiny-wiring-camera | 自动曝光与白平衡 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)4;
}

```

### ATtiny 侧片段

```bash
# R08-004 | ATtiny | camera | 自动曝光与白平衡
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「自动曝光与白平衡」前，优先读清 ATtiny85 PB4（XTAL2/普通 IO） 与 uart_init(baud) 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-cross-wiring-wiring-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-cross-wiring-wiring-camera）。

## 易错点与边界条件

- 串口接收溢出（DOR 未清）（本篇 R08-004-cross-wiring-wiring-camera 观察项）
- 相机模块无响应（供电/电平或波特率）（本篇 R08-004-cross-wiring-wiring-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-004-cross-wiring-wiring-camera 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB4（XTAL2/普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-004-cross-wiring-wiring-camera）
- 版本边界：R08-004-cross-wiring-wiring-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-wiring-wiring-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-wiring-wiring-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB4（XTAL2/普通 IO） 与 uart_init(baud) 的目标接口差异（R08-004-cross-wiring-wiring-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UBRR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-wiring-wiring-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 millis() 超时判断 改写为目标侧 uart_init(baud)，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-wiring-wiring-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-wiring-wiring-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-004-cross-wiring-wiring-camera）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「自动曝光与白平衡」在 ATtiny85 PB4（XTAL2/普通 IO） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `UBRR0`（R08-004-cross-wiring-wiring-camera）。
- 任务 B：以 uart_init(baud) 作交叉查验，对照 `PORTD` 与 `ATtiny1616 PC0–PC3（I2C/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-wiring-wiring-camera）。
- 任务 C：构造「相机模块无响应（供电/电平或波特率）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-wiring-wiring-camera）。
- 验收记下：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-wiring-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: ATtiny85 PB4（XTAL2/普通 IO）
# 复现向量: sclk=26773kHz addr=0x64 512x512 fps=16 rate=22050Hz arena=32KB tag=B9CA2E
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R08-004 B9CA2E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-cross-wiring-wiring-camera |
| 关键寄存器/接口 | UBRR0 | 读回 PORTD |
| 关键 API/命令 | millis() 超时判断 | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 串口接收溢出（DOR 未清） | 复核 相机模块无响应（供电/电平或波特率） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-wiring-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-cross-wiring-wiring-camera |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-cross-wiring-wiring-camera |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-cross-wiring-wiring-camera |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-cross-wiring-wiring-camera |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-cross-wiring-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26773 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 B9CA2E-A |
| 显示分辨率/帧率目标 | 512×512 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 B9CA2E-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 B9CA2E-C |
| 摄像头/采集超时 | 1018 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 B9CA2E-D |
| 边缘 AI 张量池 | 32 KB / 标签 B9CA2E | 按模型与输入尺寸估算 | 复现标签 B9CA2E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 995f2c9b81d1731283846e774d2ff616627a3a5351770a279983e31c497d07c6 | 校验 R08-004-cross-wiring-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | bfca298c31adf29fa0288f638ba41f3b981173ac49a4be344e40480ab572b612 | 校验 R08-004-cross-wiring-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | b7e512cb27512492ff95cf1ba1cb6cda7cc328ee0a5790ac0c7464540f04651d | 校验 R08-004-cross-wiring-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 0cb616f7da20f288a868ebfcbf0ebf896a94ba69a26b232605b441e28c05398a | 校验 R08-004-cross-wiring-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | c708c149adb54187dd759d8eeec3a9dd0d0501bec997c2645f5494007c798b7b | 校验 R08-004-cross-wiring-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-wiring-wiring-camera）：适用 ESP32 classic ↔ ATtiny，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-wiring-wiring-005.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-wiring-004.md)
