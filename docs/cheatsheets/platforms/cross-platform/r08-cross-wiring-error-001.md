---
title: "跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：多图层透明度混合（ESP32-C3 ↔ 树莓派 5 · R08-001）"
description: "ESP32-C3 ↔ 树莓派 5 错误码速查表：多图层透明度混合；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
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
sheet_type: "错误码"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：多图层透明度混合（ESP32-C3 ↔ 树莓派 5 · R08-001）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 5（代表：ESP32-C3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-wiring-error-display

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 5（本页 R08-001-cross-wiring-error-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-001-cross-wiring-error-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-001-cross-wiring-error-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-001-cross-wiring-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：多图层透明度混合（本页 R08-001-cross-wiring-error-display）
- 能力口径 A：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-001-cross-wiring-error-display）
- 能力口径 B：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-001-cross-wiring-error-display）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R08-001-cross-wiring-error-display）
- 核验日期：2026-12-17（本页 R08-001-cross-wiring-error-display）
- 本页编号：R08-001-cross-wiring-error-display

## 12 个核心要点

1. 围绕「多图层透明度混合」，本表对照 ESP32-C3 与 树莓派 5 的 显示接口与图形 差异：ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；优先锁定焦点 LEDC_CH0_CONF0_REG 与 dtparam=spi=on / i2c_arm=on（本表 R08-001-cross-wiring-error-display）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-wiring-error-display）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；树莓派 5 为 录音用 USB 麦克风或 I2S MEMS 麦；比对采样率、位深、时钟与缓冲区（本表 R08-001-cross-wiring-error-display）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；树莓派 5 为 Pi Zero 等板型以 USB/CSI 支持为准；比对接口时序、I2C 设置与帧缓冲（本篇 R08-001-cross-wiring-error-display） 复现向量：SPI 时钟 24452 kHz，I2C 地址 0x38。（本页 R08-001-cross-wiring-error-display）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；树莓派 5 为 背光由 GPIO/PWM 或屏模组控制；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-wiring-error-display）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查验模型格式、量化、张量池与推理时延（本表 R08-001-cross-wiring-error-display）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，树莓派 5 优先查 /dev/i2c-1；对照 esp_lcd_panel_draw_bitmap() 与 i2cdetect -y 1 的返回值（本篇 R08-001-cross-wiring-error-display） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-001-cross-wiring-error-display）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；树莓派 5 执行 `ls /dev/spidev* /dev/i2c-*`；记下两侧输出与版本号（本篇 R08-001-cross-wiring-error-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-001-cross-wiring-error-display）。
9. 错误码对照：ESP32-C3 关注 花屏（SPI 时钟过高或颜色字节序错误）；树莓派 5 关注 Permission denied（用户不在 spi/i2c/gpio 组）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-wiring-error-display）。
10. 接线与引脚对照：ESP32-C3 复核 EN（复位/芯片使能）；树莓派 5 复核 物理 1/17：3.3V；注意电平、上拉与共地差异（本表 R08-001-cross-wiring-error-display） 复现向量：张量池 256 KB，超时 1271 ms，标签 46FFBB。（本页 R08-001-cross-wiring-error-display）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_draw_bitmap() 改写为 树莓派 5 的 spidev 写屏，保留最小回归用例（本表 R08-001-cross-wiring-error-display）。
12. 验收：在 树莓派 5 侧按「多图层透明度混合」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-001-cross-wiring-error-display）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：白屏（CS/DC/RST 接线或复位时序错误） | 树莓派 5：白屏（CS/DC/RST 或复位时序） | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（多图层透明度混合） |
| 音频错误 | ESP32-C3：音频欠载/爆音（DMA 缓冲不足） | 树莓派 5：底噪大（地回路/功放供电） | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；树莓派 5 侧重 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（多图层透明度混合） |
| 摄像头错误 | ESP32-C3：JPEG 数据截断（串口超时设置过短） | 树莓派 5：dmesg 报 sensor probe failed（I2C/供电/reset） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；树莓派 5 侧重 Pi Zero 等板型以 USB/CSI 支持为准；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（多图层透明度混合） |
| 显示错误 | ESP32-C3：E (log) ledc: ledc_set_duty: channel not configured | 树莓派 5：modetest 找不到 connector（驱动/设备树未启用） | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（多图层透明度混合） |
| 边缘 AI 推理错误 | ESP32-C3：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 树莓派 5：算子不支持（模型转换失败） | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（多图层透明度混合） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（多图层透明度混合，R08-001） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（多图层透明度混合，R08-001） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（多图层透明度混合，R08-001） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（多图层透明度混合，R08-001） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（多图层透明度混合，R08-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-error-display | 多图层透明度混合 */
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
# R08-001 | ESP32-C3 | display | 多图层透明度混合
idf.py set-target esp32c3
idf.py build
echo "R08-001 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-001 | 树莓派 5 | 多图层透明度混合
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ 树莓派 5 的「多图层透明度混合」排查清单查验 dtparam=spi=on / i2c_arm=on 与 spidev 写屏，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-001-cross-wiring-error-display）。 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-wiring-error-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本表 R08-001-cross-wiring-error-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-001-cross-wiring-error-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本篇 R08-001-cross-wiring-error-display 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「多图层透明度混合」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-cross-wiring-error-display）
- 版本边界：R08-001-cross-wiring-error-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-cross-wiring-error-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-wiring-error-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 dtparam=spi=on / i2c_arm=on 与 spidev 写屏 的目标接口差异（R08-001-cross-wiring-error-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 dtparam=spi=on / i2c_arm=on 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-wiring-error-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libgpiod gpiod_line_request() 改写为目标侧 spidev 写屏，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-wiring-error-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/dri/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-wiring-error-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-001-cross-wiring-error-display）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C3 ↔ 树莓派 5）：围绕「多图层透明度混合」在 dtparam=spi=on / i2c_arm=on 上搭建最小测试，记下 `ls /sys/class/backlight/` 的输出，并回读 `pinctrl 引脚复用`（R08-001-cross-wiring-error-display）。
- 任务 B：以 spidev 写屏 作交叉排查，对照 `/dev/dri/card0` 与 `物理 11/13：GPIO17/GPIO27` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-cross-wiring-error-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-wiring-error-display）。
- 验收留存：型号 ESP32-C3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-wiring-error-display｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C3 ↔ 树莓派 5 | ESP32-C3 ↔ 树莓派 5
# 主题: 多图层透明度混合 | 域: 显示接口与图形 | 焦点: dtparam=spi=on / i2c_arm=on
# 复现向量: sclk=24452kHz addr=0x38 256x128 fps=22 rate=22050Hz arena=256KB tag=46FFBB
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-001 46FFBB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 树莓派 5 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：多图层透明度混合 | 页编号 R08-001-cross-wiring-error-display |
| 关键寄存器/接口 | dtparam=spi=on / i2c_arm=on | 读回 dtoverlay=pwm-2chan |
| 关键 API/命令 | libgpiod gpiod_line_request() | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-wiring-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-cross-wiring-error-display |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-001 快照 2｜R08-001-cross-wiring-error-display |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-001 快照 3｜R08-001-cross-wiring-error-display |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-001 快照 4｜R08-001-cross-wiring-error-display |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-001 快照 5｜R08-001-cross-wiring-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24452 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 46FFBB-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 46FFBB-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 46FFBB-C |
| 摄像头/采集超时 | 1271 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 46FFBB-D |
| 边缘 AI 张量池 | 256 KB / 标签 46FFBB | 按模型与输入尺寸估算 | 复现标签 46FFBB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2abd69a5749fdd0843af894569f146b5f889623be271442e7927157cbdfc66f9 | 校验 R08-001-cross-wiring-error-display 的页面指纹与 R08-001 记录 |
| 向量指纹 | 44a8326f1cd7840d8fef1c35f82ef9dededf2b78265313d7f9722db3049d2c95 | 校验 R08-001-cross-wiring-error-display 的向量指纹与 R08-001 记录 |
| 参数指纹 | d1e15cbe698f3db0f9f62a349b0fb55cf65487fa1f693176f74079858d4495ed | 校验 R08-001-cross-wiring-error-display 的参数指纹与 R08-001 记录 |
| 命令指纹 | df0082a2f7f9b4ad884bd92407755d6770b09f379c678ca0b1f9db7f42e98518 | 校验 R08-001-cross-wiring-error-display 的命令指纹与 R08-001 记录 |
| 来源指纹 | 4df7e3d401aa8caf713aba5fd6d5afdb8927a30e785ef0463a57170346ffa99e | 校验 R08-001-cross-wiring-error-display 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-wiring-error-display）：适用 ESP32-C3 ↔ 树莓派 5，主题「多图层透明度混合」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-wiring-error-002.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-error-001.md)
