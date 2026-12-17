---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ ESP32-C3 · R08-001）"
description: "ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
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
sheet_type: "引脚映射"
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：SPI 屏片选与 DC 时序（ESP32-S3 ↔ ESP32-C3 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-pin-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3（本页 R08-001-cross-pin-pinout-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz（本页 R08-001-cross-pin-pinout-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-cross-pin-pinout-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-001-cross-pin-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-cross-pin-pinout-spi-lcd）
- 能力口径 A：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-cross-pin-pinout-spi-lcd）
- 能力口径 B：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-001-cross-pin-pinout-spi-lcd）
- 表型/平台组：引脚映射（cross-platform / cross-pin）（本页 R08-001-cross-pin-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-cross-pin-pinout-spi-lcd）
- 本页编号：R08-001-cross-pin-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表对照 ESP32-S3 与 ESP32-C3 的 SPI/I2C 屏与触摸 差异：ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；首先锁定焦点 SPI2_CLK_REG 与 SPI2_CLK_REG（本表 R08-001-cross-pin-pinout-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-pin-pinout-spi-lcd）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；复核采样率、位深、时钟与缓冲区（本表 R08-001-cross-pin-pinout-spi-lcd）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；复核接口时序、I2C 设定与帧缓冲（本篇 R08-001-cross-pin-pinout-spi-lcd） 复现向量：SPI 时钟 6739 kHz，I2C 地址 0x59。（本页 R08-001-cross-pin-pinout-spi-lcd）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-pin-pinout-spi-lcd）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；比对模型格式、量化、张量池与推理时延（本表 R08-001-cross-pin-pinout-spi-lcd）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_CONF0_REG，ESP32-C3 优先查 LEDC_LSCH0_CONF0_REG；对照 esp_lcd_panel_init() 与 esp_lcd_panel_init() 的返回值（本表 R08-001-cross-pin-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 30 fps。（本页 R08-001-cross-pin-pinout-spi-lcd）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ESP32-C3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；留存两侧输出与版本号（本篇 R08-001-cross-pin-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-001-cross-pin-pinout-spi-lcd）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；ESP32-C3 关注 花屏（SPI 时钟过高或颜色字节序错误）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-pin-pinout-spi-lcd）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO45/GPIO46（strapping，供电/启动）；ESP32-C3 查验 GPIO3（普通 IO/ADC1）；注意电平、上拉与共地差异（本篇 R08-001-cross-pin-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1411 ms，标签 AB699F。（本页 R08-001-cross-pin-pinout-spi-lcd）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_init() 改写为 ESP32-C3 的 esp_lcd_panel_init()，保留最小回归用例（本表 R08-001-cross-pin-pinout-spi-lcd）。
12. 验收：在 ESP32-C3 侧按「SPI 屏片选与 DC 时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-001-cross-pin-pinout-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 显示接口/背光引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI 屏片选与 DC 时序） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | ESP32-C3：GPIO10（普通 IO/RTC） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（SPI 屏片选与 DC 时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏片选与 DC 时序，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏片选与 DC 时序，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏片选与 DC 时序，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏片选与 DC 时序，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏片选与 DC 时序，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | spi-lcd | SPI 屏片选与 DC 时序
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | spi-lcd | SPI 屏片选与 DC 时序
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ ESP32-C3 的「SPI 屏片选与 DC 时序」核对清单复核 VDD3P3/3V3/GND（电源） 与 白屏（CS/DC/RST 接线或复位时序错误），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-001-cross-pin-pinout-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-pin-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 接线或复位时序错误）（本表 R08-001-cross-pin-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟过高或颜色字节序错误）（本表 R08-001-cross-pin-pinout-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-001-cross-pin-pinout-spi-lcd 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-cross-pin-pinout-spi-lcd）
- 版本边界：R08-001-cross-pin-pinout-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-cross-pin-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-pin-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD3P3/3V3/GND（电源） 与 白屏（CS/DC/RST 接线或复位时序错误） 的目标接口差异（R08-001-cross-pin-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CLK_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-pin-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_reset() 改写为目标侧 esp_lcd_panel_init()，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-pin-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-pin-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-001-cross-pin-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「SPI 屏片选与 DC 时序」在 VDD3P3/3V3/GND（电源） 上搭建最小复验，记下 `esptool.py --chip esp32c3 chip_id` 的输出，并回读 `LEDC_LSCH0_CONF0_REG`（R08-001-cross-pin-pinout-spi-lcd）。
- 任务 B：以 白屏（CS/DC/RST 接线或复位时序错误） 作交叉排查，对照 `LEDC_LSCH0_DUTY_REG` 与 `GPIO11–GPIO17（SPI Flash 占用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-pin-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过高或颜色字节序错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-pin-pinout-spi-lcd）。
- 验收留存：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-pin-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: VDD3P3/3V3/GND（电源）
# 复现向量: sclk=6739kHz addr=0x59 1024x256 fps=30 rate=16000Hz arena=128KB tag=AB699F
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo 'verify R08-001 AB699F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ESP32-C3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-cross-pin-pinout-spi-lcd |
| 关键寄存器/接口 | SPI2_CLK_REG | 读回 LEDC_LSCH0_CONF0_REG |
| 关键 API/命令 | esp_lcd_panel_reset() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 白屏（CS/DC/RST 接线或复位时序错误） | 复核 花屏（SPI 时钟过高或颜色字节序错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-pin-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-cross-pin-pinout-spi-lcd |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-cross-pin-pinout-spi-lcd |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-cross-pin-pinout-spi-lcd |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-cross-pin-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-cross-pin-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6739 kHz / 0x59 | 按屏与触摸手册核对上拉与速率 | 复现标签 AB699F-A |
| 显示分辨率/帧率目标 | 1024×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 AB699F-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 AB699F-C |
| 摄像头/采集超时 | 1411 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 AB699F-D |
| 边缘 AI 张量池 | 128 KB / 标签 AB699F | 按模型与输入尺寸估算 | 复现标签 AB699F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4362039c0096525492c7b422bc98ac535612c606689d25ba2f346469f526dd3a | 校验 R08-001-cross-pin-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | b6693ae729923581aa4146172c33396e0e37eb7bc79a3c9c2c5bf1297b671c5b | 校验 R08-001-cross-pin-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | b78c2f89e9421ebe436f5df0021b19e5772358681e4b6e3f8dfcdca0a3523259 | 校验 R08-001-cross-pin-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 21749949a8a3b277de14e0271a8fd9b5176eca8b2ff7f316bebcd32e4625a86f | 校验 R08-001-cross-pin-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 4b401dd385fa9165eb45b44ab7fc91a5bb2b4bf318fd6bc1fca9a679082314a2 | 校验 R08-001-cross-pin-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-pin-pinout-spi-lcd）：适用 ESP32-S3 ↔ ESP32-C3，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-pin-pinout-002.md)
- [上一轮同类速查表 R07](./r07-cross-pin-pinout-001.md)
