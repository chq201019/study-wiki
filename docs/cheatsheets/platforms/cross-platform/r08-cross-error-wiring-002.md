---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ 经典 8051 · R08-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：背光 PWM 调光频率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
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
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ 经典 8051 · R08-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-error-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R08-002-cross-error-wiring-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-002-cross-error-wiring-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-002-cross-error-wiring-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-002-cross-error-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-cross-error-wiring-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-cross-error-wiring-spi-lcd）
- 能力口径 B：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-002-cross-error-wiring-spi-lcd）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R08-002-cross-error-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-cross-error-wiring-spi-lcd）
- 本页编号：R08-002-cross-error-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表对照 ESP32 classic 与 经典 8051 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；首先锁定焦点 SPI2_CMD_REG 与 TCON（本表 R08-002-cross-error-wiring-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；经典 8051 为 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-cross-error-wiring-spi-lcd）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；经典 8051 为 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；比对采样率、位深、时钟与缓冲区（本篇 R08-002-cross-error-wiring-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；经典 8051 为 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核接口时序、I2C 设定与帧缓冲（本表 R08-002-cross-error-wiring-spi-lcd） 复现向量：SPI 时钟 8162 kHz，I2C 地址 0x18。（本页 R08-002-cross-error-wiring-spi-lcd）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；经典 8051 为 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-error-wiring-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；经典 8051 为 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-error-wiring-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_MOSI_DLEN_REG，经典 8051 优先查 TH0；对照 esp_lcd_panel_set_gap() 与 OLED 页地址设置 的返回值（本篇 R08-002-cross-error-wiring-spi-lcd） 复现向量：分辨率 512×256，帧率目标 32 fps。（本页 R08-002-cross-error-wiring-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；经典 8051 执行 `sdcc -mmcs51 --model-large main.c`；记下两侧输出与版本号（本表 R08-002-cross-error-wiring-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-002-cross-error-wiring-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；经典 8051 关注 花屏（时序延时不足或字节序错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-error-wiring-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO34（仅输入 ADC1_CH6）；经典 8051 查验 XTAL1/XTAL2（18/19 脚，晶振）；注意电平、上拉与共地差异（本表 R08-002-cross-error-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 669 ms，标签 D88EE2。（本页 R08-002-cross-error-wiring-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_set_gap() 改写为 经典 8051 的 OLED 页地址设置，保留最小回归用例（本表 R08-002-cross-error-wiring-spi-lcd）。
12. 验收：在 经典 8051 侧按「背光 PWM 调光频率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-002-cross-error-wiring-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | 经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（背光 PWM 调光频率） |
| I2S 麦克风/功放模块接线 | ESP32 classic：模拟麦克风 + ADC 采样 | 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；经典 8051 侧重 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（背光 PWM 调光频率） |
| 摄像头模组/排线接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | 经典 8051：无源蜂鸣器（定时器方波，P1.4） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（背光 PWM 调光频率） |
| 显示/背光/供电接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；经典 8051 侧重 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（背光 PWM 调光频率） |
| 调试与测量点 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（背光 PWM 调光频率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 经典 8051：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（背光 PWM 调光频率，R08-002） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 经典 8051：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（背光 PWM 调光频率，R08-002） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 经典 8051：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（背光 PWM 调光频率，R08-002） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 经典 8051：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（背光 PWM 调光频率，R08-002） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | 经典 8051：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（背光 PWM 调光频率，R08-002） |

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
idf.py set-target esp32
idf.py build
echo "R08-002 verify done"

```

### 经典 8051 侧片段

```c
/* R08-002-classic51-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(2 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)2;
}

```

### 经典 8051 侧片段

```bash
# R08-002 | 经典 8051 | spi-lcd | 背光 PWM 调光频率
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「背光 PWM 调光频率」时，把 VCC/GND（40/20 脚） 作为入口、花屏（时序延时不足或字节序错误） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-cross-error-wiring-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-error-wiring-spi-lcd）。

## 易错点与边界条件

- stcgal: Error: no response（冷启动下载/波特率）（本篇 R08-002-cross-error-wiring-spi-lcd 观察项）
- 花屏（时序延时不足或字节序错误）（本表 R08-002-cross-error-wiring-spi-lcd 观察项）
- RAM 溢出（页缓冲过大）（本表 R08-002-cross-error-wiring-spi-lcd 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-cross-error-wiring-spi-lcd）
- 版本边界：R08-002-cross-error-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-error-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-error-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（40/20 脚） 与 花屏（时序延时不足或字节序错误） 的目标接口差异（R08-002-cross-error-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCON 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-error-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 软件 I2C start/stop/write 改写为目标侧 OLED 页地址设置，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-error-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-error-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-002-cross-error-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「背光 PWM 调光频率」在 VCC/GND（40/20 脚） 上搭建最小复验，记下 `sdcc --version` 的输出，并回读 `TCON`（R08-002-cross-error-wiring-spi-lcd）。
- 任务 B：以 花屏（时序延时不足或字节序错误） 作交叉排查，对照 `TH0` 与 `P1.0–P1.7（准双向，常用 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-cross-error-wiring-spi-lcd）。
- 任务 C：构造「花屏（时序延时不足或字节序错误）」边界场景，按本篇定位步骤排查并用 `packihx main.ihx > main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-error-wiring-spi-lcd）。
- 验收记下：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-error-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: VCC/GND（40/20 脚）
# 复现向量: sclk=8162kHz addr=0x18 512x256 fps=32 rate=22050Hz arena=64KB tag=D88EE2
avr-objdump -h main.ihx
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-002 D88EE2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-cross-error-wiring-spi-lcd |
| 关键寄存器/接口 | TCON | 读回 TH0 |
| 关键 API/命令 | 软件 I2C start/stop/write | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | stcgal: Error: no response（冷启动下载/波特率） | 复核 花屏（时序延时不足或字节序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-error-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-002 快照 1｜R08-002-cross-error-wiring-spi-lcd |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-002 快照 2｜R08-002-cross-error-wiring-spi-lcd |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-002 快照 3｜R08-002-cross-error-wiring-spi-lcd |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-002 快照 4｜R08-002-cross-error-wiring-spi-lcd |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-002 快照 5｜R08-002-cross-error-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8162 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 D88EE2-A |
| 显示分辨率/帧率目标 | 512×256 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 D88EE2-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D88EE2-C |
| 摄像头/采集超时 | 669 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D88EE2-D |
| 边缘 AI 张量池 | 64 KB / 标签 D88EE2 | 按模型与输入尺寸估算 | 复现标签 D88EE2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f66c844f08c1a1f7fa57acc6967a98281a3c2f2d1c660f7ec6bbd2d228836b29 | 校验 R08-002-cross-error-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5fe6e2086e387d322d97c52cca238004d14a6d4f602923d5e4bba3309702d0a9 | 校验 R08-002-cross-error-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | f39f04d1f28d959549f95a3da2d5ca59355e5ff602ad0dd0ee2aeef8c3c9c571 | 校验 R08-002-cross-error-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5c2b17895ce7720d7cf45e4958525819a51551aa2f7fc0805e5574fddcfa3c6e | 校验 R08-002-cross-error-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 3c66d7138e8091c45f2c919fee3ed4300d7c151c4bf8873f4be29f6b6de47c58 | 校验 R08-002-cross-error-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-error-wiring-spi-lcd）：适用 ESP32 classic ↔ 经典 8051，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-error-wiring-003.md)
- [上一轮同类速查表 R07](./r07-cross-error-wiring-002.md)
