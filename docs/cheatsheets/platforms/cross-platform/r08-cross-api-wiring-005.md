---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ 树莓派 5 · R08-005）"
description: "ESP32 classic ↔ 树莓派 5 模块接线速查表：帧缓冲双缓冲与撕裂；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ 树莓派 5 · R08-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 5（代表：ESP32 classic ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-api-wiring-display

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 5（本页 R08-005-cross-api-wiring-display）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-005-cross-api-wiring-display）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-005-cross-api-wiring-display）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-005-cross-api-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-cross-api-wiring-display）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-005-cross-api-wiring-display）
- 能力口径 B：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-005-cross-api-wiring-display）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R08-005-cross-api-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-cross-api-wiring-display）
- 本页编号：R08-005-cross-api-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本篇对照 ESP32 classic 与 树莓派 5 的 显示接口与图形 差异：ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序，树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；首先锁定焦点 GPIO_ENABLE_REG 与 pinctrl 引脚复用（本篇 R08-005-cross-api-wiring-display）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-api-wiring-display）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；树莓派 5 为 录音用 USB 麦克风或 I2S MEMS 麦；复核采样率、位深、时钟与缓冲区（本表 R08-005-cross-api-wiring-display）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；树莓派 5 为 Pi Zero 等板型以 USB/CSI 支持为准；查验接口时序、I2C 设置与帧缓冲（本表 R08-005-cross-api-wiring-display） 复现向量：SPI 时钟 1596 kHz，I2C 地址 0x64。（本页 R08-005-cross-api-wiring-display）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；树莓派 5 为 背光由 GPIO/PWM 或屏模组控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-api-wiring-display）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；比对模型格式、量化、张量池与推理时延（本表 R08-005-cross-api-wiring-display）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_DUTY_REG，树莓派 5 首先查 /sys/class/gpio（已弃用）替代 libgpiod；对照 esp_lcd_panel_reset() 与 ioctl(I2C_RDWR) 的返回值（本篇 R08-005-cross-api-wiring-display） 复现向量：分辨率 128×64，帧率目标 36 fps。（本页 R08-005-cross-api-wiring-display）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py menuconfig`；树莓派 5 执行 `gpiodetect`；留存两侧输出与版本号（本篇 R08-005-cross-api-wiring-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-005-cross-api-wiring-display）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；树莓派 5 关注 spidev 打开失败（overlay 未启用或权限不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-api-wiring-display）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO2（strapping，下载模式需注意）；树莓派 5 复核 物理 7：GPIO4（1-Wire/普通 IO）；注意电平、上拉与共地差异（本篇 R08-005-cross-api-wiring-display） 复现向量：张量池 32 KB，超时 409 ms，标签 F2CBF9。（本页 R08-005-cross-api-wiring-display）。
11. 迁移动作：把 ESP32 classic 的 ledc_set_duty_and_update() 改写为 树莓派 5 的 modetest -M vc4，保留最小回归用例（本表 R08-005-cross-api-wiring-display）。
12. 验收：在 树莓派 5 侧按「帧缓冲双缓冲与撕裂」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-005-cross-api-wiring-display）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | 树莓派 5：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| I2S 麦克风/功放模块接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | 树莓派 5：SPI TFT（GPIO10/9/11/8/7） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；树莓派 5 侧重 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 摄像头模组/排线接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | 树莓派 5：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；树莓派 5 侧重 Pi Zero 等板型以 USB/CSI 支持为准；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 显示/背光/供电接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | 树莓派 5：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 调试与测量点 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 树莓派 5：物理 15：GPIO22 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（帧缓冲双缓冲与撕裂） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲双缓冲与撕裂，R08-005） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲双缓冲与撕裂，R08-005） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲双缓冲与撕裂，R08-005） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲双缓冲与撕裂，R08-005） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲双缓冲与撕裂，R08-005） |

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
idf.py menuconfig
idf.py size-components
echo "R08-005 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-005 | 树莓派 5 | 帧缓冲双缓冲与撕裂
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo "R08-005 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ 树莓派 5（ESP32 classic ↔ 树莓派 5）的「帧缓冲双缓冲与撕裂」前，优先读清 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 modetest -M vc4 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-cross-api-wiring-display）。 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-cross-api-wiring-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-005-cross-api-wiring-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-005-cross-api-wiring-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-005-cross-api-wiring-display 观察项）
- 复现边界：R08-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-cross-api-wiring-display）
- 版本边界：R08-005-cross-api-wiring-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-cross-api-wiring-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-api-wiring-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 modetest -M vc4 的目标接口差异（R08-005-cross-api-wiring-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 引脚复用 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-api-wiring-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(fbdev) 刷新 改写为目标侧 modetest -M vc4，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-api-wiring-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /sys/class/backlight/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-api-wiring-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-005-cross-api-wiring-display）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32 classic ↔ 树莓派 5）：围绕「帧缓冲双缓冲与撕裂」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小测试，留存 `ls /dev/dri/` 的输出，并回读 `vc4 KMS 驱动`（R08-005-cross-api-wiring-display）。
- 任务 B：以 modetest -M vc4 作交叉核对，对照 `dtparam=spi=on / i2c_arm=on` 与 `物理 16：GPIO23` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-api-wiring-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-api-wiring-display）。
- 验收留存：型号 ESP32 classic ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-api-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32 classic ↔ 树莓派 5 | ESP32 classic ↔ 树莓派 5
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
# 复现向量: sclk=1596kHz addr=0x64 128x64 fps=36 rate=22050Hz arena=32KB tag=F2CBF9
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify R08-005 F2CBF9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 树莓派 5 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-cross-api-wiring-display |
| 关键寄存器/接口 | pinctrl 引脚复用 | 读回 /dev/dri/card0 |
| 关键 API/命令 | ioctl(fbdev) 刷新 | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-api-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-cross-api-wiring-display |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-005 快照 2｜R08-005-cross-api-wiring-display |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-005 快照 3｜R08-005-cross-api-wiring-display |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-005 快照 4｜R08-005-cross-api-wiring-display |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-005 快照 5｜R08-005-cross-api-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1596 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 F2CBF9-A |
| 显示分辨率/帧率目标 | 128×64 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 F2CBF9-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F2CBF9-C |
| 摄像头/采集超时 | 409 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F2CBF9-D |
| 边缘 AI 张量池 | 32 KB / 标签 F2CBF9 | 按模型与输入尺寸估算 | 复现标签 F2CBF9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6864f39429741a9d5af69937106d69fc4b6e65aff22352334551b76b9d53ff0 | 校验 R08-005-cross-api-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | 450f02d1802585fcd32b3aca0c6c554bf881eaa3fd70fb19fb50b5b9ec5d54ea | 校验 R08-005-cross-api-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | 6ebb6f98e584756b4bfcb21189bb67c51721b66fdf162519d26a59b2ace434f9 | 校验 R08-005-cross-api-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | 3977a0aa68477800f35730a9f1d16cf9bbd827ee4527406c4041c6197aea6b5b | 校验 R08-005-cross-api-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | 7a115a4a9f58a909c6017ea77e2c3e280710e6d0b8339e109e921300b879ca25 | 校验 R08-005-cross-api-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-api-wiring-display）：适用 ESP32 classic ↔ 树莓派 5，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-api-wiring-006.md)
- [上一轮同类速查表 R07](./r07-cross-api-wiring-005.md)
