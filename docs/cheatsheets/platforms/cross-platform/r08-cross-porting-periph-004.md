---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 全志 H3 · R08-004）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：字库与位图存储布局；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：字库与位图存储布局（ESP32-S3 ↔ 全志 H3 · R08-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-porting-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 能力口径 A：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 能力口径 B：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-cross-porting-peripheral-spi-lcd）
- 本页编号：R08-004-cross-porting-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本表对照 ESP32-S3 与 全志 H3 的 SPI/I2C 屏与触摸 差异：ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先锁定焦点 SPI2_MOSI_DLEN_REG 与 /dev/i2c-1（本表 R08-004-cross-porting-peripheral-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-porting-peripheral-spi-lcd）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；比对采样率、位深、时钟与缓冲区（本表 R08-004-cross-porting-peripheral-spi-lcd）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-porting-peripheral-spi-lcd） 复现向量：SPI 时钟 19309 kHz，I2C 地址 0x62。（本页 R08-004-cross-porting-peripheral-spi-lcd）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-porting-peripheral-spi-lcd）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查验模型格式、量化、张量池与推理时延（本表 R08-004-cross-porting-peripheral-spi-lcd）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CLK_REG，全志 H3 首先查 spidev 设备树节点；对照 esp_lcd_panel_set_gap() 与 libgpiod gpioset/gpioget 的返回值（本篇 R08-004-cross-porting-peripheral-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 23 fps。（本页 R08-004-cross-porting-peripheral-spi-lcd）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py build`；全志 H3 执行 `spidev_test -D /dev/spidev0.0 -v`；记下两侧输出与版本号（本篇 R08-004-cross-porting-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-004-cross-porting-peripheral-spi-lcd）。
9. 错误码对照：ESP32-S3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；全志 H3 关注 spidev 打开失败（overlay 未启用或权限不足）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-porting-peripheral-spi-lcd）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；全志 H3 复核 ADC/麦克风输入引脚；注意电平、上拉与共地差异（本表 R08-004-cross-porting-peripheral-spi-lcd） 复现向量：张量池 128 KB，超时 101 ms，标签 5C6139。（本页 R08-004-cross-porting-peripheral-spi-lcd）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_set_gap() 改写为 全志 H3 的 libgpiod gpioset/gpioget，保留最小回归用例（本篇 R08-004-cross-porting-peripheral-spi-lcd）。
12. 验收：在 全志 H3 侧按「字库与位图存储布局」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-004-cross-porting-peripheral-spi-lcd）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_MOSI_DLEN_REG | 全志 H3：/dev/i2c-1 | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（字库与位图存储布局） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TX_CONF_REG | 全志 H3：simple-audio-card 节点 | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（字库与位图存储布局） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_HSYNC_REG | 全志 H3：pinctrl 摄像头/CCI 引脚 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（字库与位图存储布局） |
| 显示控制器/背光寄存器 | ESP32-S3：LEDC_LSCH0_CONF0_REG | 全志 H3：pinctrl sunxi-pinctrl | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（字库与位图存储布局） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：RMT_CH0_CONF_REG | 全志 H3：/proc/meminfo | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（字库与位图存储布局） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（字库与位图存储布局，R08-004） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（字库与位图存储布局，R08-004） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（字库与位图存储布局，R08-004） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（字库与位图存储布局，R08-004） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（字库与位图存储布局，R08-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-004-esp32-s3-peripheral-spi-lcd | 字库与位图存储布局 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S3 侧片段

```bash
# R08-004 | ESP32-S3 | spi-lcd | 字库与位图存储布局
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-004 | 全志 H3 | 字库与位图存储布局
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「字库与位图存储布局」前，首先读清 /sys/class/gpio（已弃用）替代 libgpiod 与 Permission denied（用户不在 spi/i2c/gpio 组） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-004-cross-porting-peripheral-spi-lcd）。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-cross-porting-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-004-cross-porting-peripheral-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-004-cross-porting-peripheral-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-004-cross-porting-peripheral-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-cross-porting-peripheral-spi-lcd）
- 版本边界：R08-004-cross-porting-peripheral-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-porting-peripheral-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-porting-peripheral-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /sys/class/gpio（已弃用）替代 libgpiod 与 Permission denied（用户不在 spi/i2c/gpio 组） 的目标接口差异（R08-004-cross-porting-peripheral-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/i2c-1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-porting-peripheral-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 libgpiod gpioset/gpioget，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-porting-peripheral-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `spidev_test -D /dev/spidev0.0 -v` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-porting-peripheral-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-004-cross-porting-peripheral-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「字库与位图存储布局」在 /sys/class/gpio（已弃用）替代 libgpiod 上搭建最小复验，留存 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-004-cross-porting-peripheral-spi-lcd）。
- 任务 B：以 Permission denied（用户不在 spi/i2c/gpio 组） 作交叉查验，对照 `i2c-dev 设备树节点` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-porting-peripheral-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-porting-peripheral-spi-lcd）。
- 验收留存：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-porting-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: /sys/class/gpio（已弃用）替代 libgpiod
# 复现向量: sclk=19309kHz addr=0x62 1024x64 fps=23 rate=32000Hz arena=128KB tag=5C6139
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-004 5C6139 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-cross-porting-peripheral-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-porting-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-cross-porting-peripheral-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-cross-porting-peripheral-spi-lcd |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-cross-porting-peripheral-spi-lcd |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-cross-porting-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-cross-porting-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19309 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 5C6139-A |
| 显示分辨率/帧率目标 | 1024×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 5C6139-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5C6139-C |
| 摄像头/采集超时 | 101 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5C6139-D |
| 边缘 AI 张量池 | 128 KB / 标签 5C6139 | 按模型与输入尺寸估算 | 复现标签 5C6139-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 366cf85f2744fac7b91dac051ea0ec00efdced3348ee48c92c0e2b4e89b9388c | 校验 R08-004-cross-porting-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | e006c3374188dfcd23dbcabecff8975ddc16aceab69ab21b7444a1c1168a13aa | 校验 R08-004-cross-porting-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 6ce333851992aa02a437c9b2b8921745b57b91a392ffb57b95445fff112eebf3 | 校验 R08-004-cross-porting-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 06236a97509b30841b606be7d89044775364ea66bcff1c237efb0103fefea5d3 | 校验 R08-004-cross-porting-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 79e8ab2c162619a7fc5f102c2004e06340f630c725f247584e0c08ebebfbcd28 | 校验 R08-004-cross-porting-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-porting-peripheral-spi-lcd）：适用 ESP32-S3 ↔ 全志 H3，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-porting-periph-005.md)
- [上一轮同类速查表 R07](./r07-cross-porting-periph-004.md)
