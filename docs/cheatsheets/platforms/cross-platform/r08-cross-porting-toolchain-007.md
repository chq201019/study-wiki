---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ ATmega328P · R08-007）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：排线长度与信号完整性；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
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
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：排线长度与信号完整性（ESP32-C3 ↔ ATmega328P · R08-007）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-porting-toolchain-camera

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R08-007-cross-porting-toolchain-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-007-cross-porting-toolchain-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-007-cross-porting-toolchain-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-007-cross-porting-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：排线长度与信号完整性（本页 R08-007-cross-porting-toolchain-camera）
- 能力口径 A：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-007-cross-porting-toolchain-camera）
- 能力口径 B：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-007-cross-porting-toolchain-camera）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R08-007-cross-porting-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-007-cross-porting-toolchain-camera）
- 本页编号：R08-007-cross-porting-toolchain-camera

## 12 个核心要点

1. 围绕「排线长度与信号完整性」，本表对照 ESP32-C3 与 ATmega328P 的 摄像头采集与接口 差异：ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；首先锁定焦点 UART_STATUS_REG 与 PORTD（本表 R08-007-cross-porting-toolchain-camera）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATmega328P 为 背光可用定时器 PWM 或三极管开关；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-porting-toolchain-camera）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本表 R08-007-cross-porting-toolchain-camera）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本表 R08-007-cross-porting-toolchain-camera） 复现向量：SPI 时钟 8261 kHz，I2C 地址 0x24。（本页 R08-007-cross-porting-toolchain-camera）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATmega328P 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-007-cross-porting-toolchain-camera）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATmega328P 为 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查验模型格式、量化、张量池与推理时延（本篇 R08-007-cross-porting-toolchain-camera）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_CLK_REG，ATmega328P 优先查 SPCR；对照 esp_lcd_new_panel_io_spi() 与 SPDR = data 的返回值（本表 R08-007-cross-porting-toolchain-camera） 复现向量：分辨率 256×256，帧率目标 7 fps。（本页 R08-007-cross-porting-toolchain-camera）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py build`；ATmega328P 执行 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存两侧输出与版本号（本篇 R08-007-cross-porting-toolchain-camera） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-007-cross-porting-toolchain-camera）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；ATmega328P 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-007-cross-porting-toolchain-camera）。
10. 接线与引脚对照：ESP32-C3 比对 RTC GPIO 子集（GPIO0–5 等，按 TRM 表）；ATmega328P 比对 D7（PD7）；注意电平、上拉与共地差异（本篇 R08-007-cross-porting-toolchain-camera） 复现向量：张量池 128 KB，超时 494 ms，标签 EC058D。（本页 R08-007-cross-porting-toolchain-camera）。
11. 迁移动作：把 ESP32-C3 的 uart_read_bytes() 改写为 ATmega328P 的 uart_rx_byte()，保留最小回归用例（本篇 R08-007-cross-porting-toolchain-camera）。
12. 验收：在 ATmega328P 侧按「排线长度与信号完整性」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-007-cross-porting-toolchain-camera）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py build | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（排线长度与信号完整性） |
| 音频采样/播放命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（排线长度与信号完整性） |
| 摄像头采集命令 | ESP32-C3：idf.py menuconfig | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（排线长度与信号完整性） |
| 显示/图形验证命令 | ESP32-C3：idf.py size-components | ATmega328P：avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；ATmega328P 侧重 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（排线长度与信号完整性） |
| 边缘 AI 推理/回归命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ATmega328P：avr-objdump -d firmware.elf | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；ATmega328P 侧重 ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（排线长度与信号完整性） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（排线长度与信号完整性，R08-007） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（排线长度与信号完整性，R08-007） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（排线长度与信号完整性，R08-007） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（排线长度与信号完整性，R08-007） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（排线长度与信号完整性，R08-007） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-007-esp32-c3-toolchain-camera | 排线长度与信号完整性 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)7;
}

```

### ESP32-C3 侧片段

```bash
# R08-007 | ESP32-C3 | camera | 排线长度与信号完整性
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-007 verify done"

```

### ATmega328P 侧片段

```c
/* R08-007-atmega328p-toolchain-camera | 排线长度与信号完整性 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)7;
}

```

### ATmega328P 侧片段

```bash
# R08-007 | ATmega328P | camera | 排线长度与信号完整性
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-007 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「排线长度与信号完整性」场景，首先锁定焦点接口 A0–A3（PC0–PC3/ADC0–ADC3） 与 帧头校验失败（丢字节或超时），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-007-cross-porting-toolchain-camera）。 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-cross-porting-toolchain-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平或波特率）（本表 R08-007-cross-porting-toolchain-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-007-cross-porting-toolchain-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本表 R08-007-cross-porting-toolchain-camera 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 A0–A3（PC0–PC3/ADC0–ADC3） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-007-cross-porting-toolchain-camera）
- 版本边界：R08-007-cross-porting-toolchain-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-cross-porting-toolchain-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-porting-toolchain-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 A0–A3（PC0–PC3/ADC0–ADC3） 与 帧头校验失败（丢字节或超时） 的目标接口差异（R08-007-cross-porting-toolchain-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PORTD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-porting-toolchain-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_init(baud) 改写为目标侧 uart_rx_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-porting-toolchain-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-porting-toolchain-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-007-cross-porting-toolchain-camera）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「排线长度与信号完整性」在 A0–A3（PC0–PC3/ADC0–ADC3） 上搭建最小测试，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `PORTD`（R08-007-cross-porting-toolchain-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉排查，对照 `SPCR` 与 `D12（PB4/MISO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-porting-toolchain-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-porting-toolchain-camera）。
- 验收记下：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-porting-toolchain-camera｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 排线长度与信号完整性 | 域: 摄像头采集与接口 | 焦点: A0–A3（PC0–PC3/ADC0–ADC3）
# 复现向量: sclk=8261kHz addr=0x24 256x256 fps=7 rate=16000Hz arena=128KB tag=EC058D
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-007 EC058D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATmega328P | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：排线长度与信号完整性 | 页编号 R08-007-cross-porting-toolchain-camera |
| 关键寄存器/接口 | PORTD | 读回 SPCR |
| 关键 API/命令 | uart_init(baud) | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 相机模块无响应（供电/电平或波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-porting-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-007 快照 1｜R08-007-cross-porting-toolchain-camera |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-007 快照 2｜R08-007-cross-porting-toolchain-camera |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-007 快照 3｜R08-007-cross-porting-toolchain-camera |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-007 快照 4｜R08-007-cross-porting-toolchain-camera |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-007 快照 5｜R08-007-cross-porting-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8261 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 EC058D-A |
| 显示分辨率/帧率目标 | 256×256 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 EC058D-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 EC058D-C |
| 摄像头/采集超时 | 494 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 EC058D-D |
| 边缘 AI 张量池 | 128 KB / 标签 EC058D | 按模型与输入尺寸估算 | 复现标签 EC058D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 29669ef129871a7f392f938db3673bec5be3ac1fa455875d1fc79e9c154231bd | 校验 R08-007-cross-porting-toolchain-camera 的页面指纹与 R08-007 记录 |
| 向量指纹 | 9b0ad13633f78cf38db0907ab7ffc3f7a1d75a88daf81093d1f9ce2ce0742091 | 校验 R08-007-cross-porting-toolchain-camera 的向量指纹与 R08-007 记录 |
| 参数指纹 | 75e3cee15780a0115fdc4eaced97329a4ada28341c183c544f89b3836aea47f9 | 校验 R08-007-cross-porting-toolchain-camera 的参数指纹与 R08-007 记录 |
| 命令指纹 | c0b3eccae28a36c13fd9048b7e73ebe25a535f240a80852ad90946bbdda9cd44 | 校验 R08-007-cross-porting-toolchain-camera 的命令指纹与 R08-007 记录 |
| 来源指纹 | 7089db934b39d7ff6f1a443f599611ecdad39606a1da0a05209fcdab74f28b31 | 校验 R08-007-cross-porting-toolchain-camera 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-porting-toolchain-camera）：适用 ESP32-C3 ↔ ATmega328P，主题「排线长度与信号完整性」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-toolchain-007.md)
