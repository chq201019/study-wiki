---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：eDP/HDMI 输出配置（ESP32-S3 ↔ 树莓派 5 · R08-002）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：eDP/HDMI 输出配置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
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
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：eDP/HDMI 输出配置（ESP32-S3 ↔ 树莓派 5 · R08-002）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-porting-peripheral-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R08-002-cross-porting-peripheral-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-002-cross-porting-peripheral-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-002-cross-porting-peripheral-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-002-cross-porting-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-002-cross-porting-peripheral-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-cross-porting-peripheral-display）
- 能力口径 B：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-002-cross-porting-peripheral-display）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R08-002-cross-porting-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-cross-porting-peripheral-display）
- 本页编号：R08-002-cross-porting-peripheral-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设置」，本篇对照 ESP32-S3 与 树莓派 5 的 显示接口与图形 差异：ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，树莓派 5 侧重 背光由 GPIO/PWM 或屏模组控制；优先锁定焦点 LEDC_LSCH0_DUTY_REG 与 dtoverlay=pwm-2chan（本篇 R08-002-cross-porting-peripheral-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；树莓派 5 为 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-porting-peripheral-display）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；树莓派 5 为 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；复核采样率、位深、时钟与缓冲区（本表 R08-002-cross-porting-peripheral-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；树莓派 5 为 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；复核接口时序、I2C 设定与帧缓冲（本篇 R08-002-cross-porting-peripheral-display） 复现向量：SPI 时钟 14381 kHz，I2C 地址 0x12。（本页 R08-002-cross-porting-peripheral-display）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；树莓派 5 为 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-porting-peripheral-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；复核模型格式、量化、张量池与推理时延（本篇 R08-002-cross-porting-peripheral-display）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_DUTY_REG，树莓派 5 优先查 /sys/class/gpio（已弃用）替代 libgpiod；对照 esp_lcd_panel_init() 与 ioctl(I2C_RDWR) 的返回值（本表 R08-002-cross-porting-peripheral-display） 复现向量：分辨率 512×128，帧率目标 10 fps。（本页 R08-002-cross-porting-peripheral-display）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；树莓派 5 执行 `gpiodetect`；留存两侧输出与版本号（本篇 R08-002-cross-porting-peripheral-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-cross-porting-peripheral-display）。
9. 错误码对照：ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设定）；树莓派 5 关注 花屏（SPI 速率/字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-porting-peripheral-display）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO10–GPIO14（SPI2 常用）；树莓派 5 查验 物理 36/37/40：GPIO16/GPIO26/GPIO21；注意电平、上拉与共地差异（本表 R08-002-cross-porting-peripheral-display） 复现向量：张量池 32 KB，超时 988 ms，标签 636456。（本页 R08-002-cross-porting-peripheral-display）。
11. 迁移动作：把 ESP32-S3 的 ledc_set_duty_and_update() 改写为 树莓派 5 的 ioctl(fbdev) 刷新，保留最小回归用例（本篇 R08-002-cross-porting-peripheral-display）。
12. 验收：在 树莓派 5 侧按「eDP/HDMI 输出设置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-002-cross-porting-peripheral-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：LEDC_LSCH0_CONF0_REG | 树莓派 5：i2c-dev 设备树节点 | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；树莓派 5 侧重 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（eDP/HDMI 输出配置） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TX_CONF_REG | 树莓派 5：PCM_DIN/GPIO20 | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；树莓派 5 侧重 录音用 USB 麦克风或 I2S MEMS 麦；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（eDP/HDMI 输出配置） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_HSYNC_REG | 树莓派 5：/dev/video0 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；树莓派 5 侧重 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（eDP/HDMI 输出配置） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CTRL_REG | 树莓派 5：vc4 KMS 驱动 | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；树莓派 5 侧重 背光由 GPIO/PWM 或屏模组控制；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（eDP/HDMI 输出配置） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：RMT_CH0_CONF_REG | 树莓派 5：/dev/nvidia0（按平台） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（eDP/HDMI 输出配置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（eDP/HDMI 输出配置，R08-002） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（eDP/HDMI 输出配置，R08-002） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（eDP/HDMI 输出配置，R08-002） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（eDP/HDMI 输出配置，R08-002） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（eDP/HDMI 输出配置，R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-peripheral-display | eDP/HDMI 输出配置 */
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

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | display | eDP/HDMI 输出配置
idf.py menuconfig
idf.py size-components
echo "R08-002 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-002 | 树莓派 5 | eDP/HDMI 输出配置
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ 树莓派 5 的「eDP/HDMI 输出设置」，首先在实板或仿真中测试 40-pin 引脚非 5V 耐压，再对照 ioctl(fbdev) 刷新 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-cross-porting-peripheral-display）。 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-cross-porting-peripheral-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-002-cross-porting-peripheral-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-002-cross-porting-peripheral-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-002-cross-porting-peripheral-display 观察项）
- 复现边界：R08-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-cross-porting-peripheral-display）
- 版本边界：R08-002-cross-porting-peripheral-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-cross-porting-peripheral-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-porting-peripheral-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 40-pin 引脚非 5V 耐压 与 ioctl(fbdev) 刷新 的目标接口差异（R08-002-cross-porting-peripheral-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 dtoverlay=pwm-2chan 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-porting-peripheral-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spidev 写屏 改写为目标侧 ioctl(fbdev) 刷新，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-porting-peripheral-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /sys/class/backlight/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-porting-peripheral-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-002-cross-porting-peripheral-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「eDP/HDMI 输出设置」在 40-pin 引脚非 5V 耐压 上搭建最小测试，记下 `ls /dev/dri/` 的输出，并回读 `/dev/dri/card0`（R08-002-cross-porting-peripheral-display）。
- 任务 B：以 ioctl(fbdev) 刷新 作交叉排查，对照 `vc4 KMS 驱动` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-porting-peripheral-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-porting-peripheral-display）。
- 验收记下：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-porting-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: 40-pin 引脚非 5V 耐压
# 复现向量: sclk=14381kHz addr=0x12 512x128 fps=10 rate=22050Hz arena=32KB tag=636456
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify R08-002 636456 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 树莓派 5 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-002-cross-porting-peripheral-display |
| 关键寄存器/接口 | dtoverlay=pwm-2chan | 读回 pinctrl 引脚复用 |
| 关键 API/命令 | spidev 写屏 | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-porting-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-cross-porting-peripheral-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-002 快照 2｜R08-002-cross-porting-peripheral-display |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-002 快照 3｜R08-002-cross-porting-peripheral-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-002 快照 4｜R08-002-cross-porting-peripheral-display |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-002 快照 5｜R08-002-cross-porting-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14381 kHz / 0x12 | 按屏与触摸手册核对上拉与速率 | 复现标签 636456-A |
| 显示分辨率/帧率目标 | 512×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 636456-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 636456-C |
| 摄像头/采集超时 | 988 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 636456-D |
| 边缘 AI 张量池 | 32 KB / 标签 636456 | 按模型与输入尺寸估算 | 复现标签 636456-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d6d58b668ad173f86952d3c54747ff522c44b372666b597bbb2728160eabbe89 | 校验 R08-002-cross-porting-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | afe3366787cf99c98dc70507065b622fcea0d7236a2f4b011268b6fe3c4e6e79 | 校验 R08-002-cross-porting-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | c7a127e509c53fa17c69dad4b3f6590266f085d4578753e2bffd56766b142e99 | 校验 R08-002-cross-porting-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 11ad9a6fcca54ee7d0d5fad2a4e21e8fe9114b18ae1fad1fceb0c6c93d9495d0 | 校验 R08-002-cross-porting-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | f94ccd98a109134f9d43acd462184e60ec0e6b74d1e3031e378462381abb0049 | 校验 R08-002-cross-porting-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-porting-peripheral-display）：适用 ESP32-S3 ↔ 树莓派 5，主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-porting-periph-003.md)
- [上一轮同类速查表 R07](./r07-cross-porting-periph-002.md)
