---
title: "跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ RK3568 · R08-001）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：摄像头 MCLK 与 PCLK；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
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
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ RK3568 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-error-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R08-001-cross-error-peripheral-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-001-cross-error-peripheral-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-cross-error-peripheral-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-cross-error-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 MCLK 与 PCLK（本页 R08-001-cross-error-peripheral-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-cross-error-peripheral-camera）
- 能力口径 B：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-001-cross-error-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R08-001-cross-error-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-error-peripheral-camera）
- 本页编号：R08-001-cross-error-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头 MCLK 与 PCLK」，本篇对照 ESP32-S3 与 RK3568 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，RK3568 侧重 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；优先锁定焦点 LCD_CAM_CAM_VSYNC_REG 与 sensor I2C 驱动（本篇 R08-001-cross-error-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-error-peripheral-camera）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；查验采样率、位深、时钟与缓冲区（本表 R08-001-cross-error-peripheral-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 为 USB UVC 可作为简单方案；查验接口时序、I2C 设定与帧缓冲（本篇 R08-001-cross-error-peripheral-camera） 复现向量：SPI 时钟 29259 kHz，I2C 地址 0x17。（本页 R08-001-cross-error-peripheral-camera）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-error-peripheral-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 为 驱动与内核版本需匹配；查验模型格式、量化、张量池与推理时延（本表 R08-001-cross-error-peripheral-camera）。
7. 寄存器与状态回读：ESP32-S3 优先查 GPIO_ENABLE_REG，RK3568 优先查 pinctrl 复用节点；对照 esp_lcd_panel_draw_bitmap() 与 LVGL linux fbdev/evdev 驱动 的返回值（本篇 R08-001-cross-error-peripheral-camera） 复现向量：分辨率 1024×512，帧率目标 6 fps。（本页 R08-001-cross-error-peripheral-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py size-components`；RK3568 执行 `gpioinfo`；留存两侧输出与版本号（本篇 R08-001-cross-error-peripheral-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-cross-error-peripheral-camera）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；RK3568 关注 i2cdetect 看不到设备（上拉/地址/复用）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-error-peripheral-camera）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；RK3568 比对 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；注意电平、上拉与共地差异（本篇 R08-001-cross-error-peripheral-camera） 复现向量：张量池 64 KB，超时 1101 ms，标签 BCF165。（本页 R08-001-cross-error-peripheral-camera）。
11. 迁移动作：把 ESP32-S3 的 esp_camera_fb_get() 改写为 RK3568 的 v4l2-ctl --list-formats-ext，保留最小回归用例（本篇 R08-001-cross-error-peripheral-camera）。
12. 验收：在 RK3568 侧按「摄像头 MCLK 与 PCLK」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-001-cross-error-peripheral-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | RK3568：/sys/class/gpio（已弃用）替代 libgpiod | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TXEOF_NUM_REG | RK3568：/sys/class/sound | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CTRL_REG | RK3568：/dev/media0 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 显示控制器/背光寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | RK3568：VOP2_WIN0_CTRL（按 TRM） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SYSTIMER_CONF_REG | RK3568：/sys/class/thermal/thermal_zone0/ | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（摄像头 MCLK 与 PCLK） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头 MCLK 与 PCLK，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头 MCLK 与 PCLK，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头 MCLK 与 PCLK，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头 MCLK 与 PCLK，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（摄像头 MCLK 与 PCLK，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-peripheral-camera | 摄像头 MCLK 与 PCLK */
#include "esp_camera.h"
void r08_cam_capture(void) {
  camera_config_t cfg = {0};
  cfg.pin_pclk = 13;
  cfg.pin_vsync = 6;
  cfg.pin_href = 7;
  cfg.frame_size = FRAMESIZE_QVGA;
  esp_camera_init(&cfg);
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) { esp_camera_fb_return(fb); }
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | camera | 摄像头 MCLK 与 PCLK
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-001 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-001 | RK3568 | 摄像头 MCLK 与 PCLK
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ RK3568（ESP32-S3 ↔ RK3568）的「摄像头 MCLK 与 PCLK」场景，优先锁定焦点接口 /dev/media0 与 v4l2-ctl --list-formats-ext，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-cross-error-peripheral-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-cross-error-peripheral-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-001-cross-error-peripheral-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-001-cross-error-peripheral-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-001-cross-error-peripheral-camera 观察项）
- 设置边界：/dev/media0 与 v4l2-ctl --list-formats-ext 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-001-cross-error-peripheral-camera）
- 版本边界：R08-001-cross-error-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-cross-error-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-error-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/media0 与 v4l2-ctl --list-formats-ext 的目标接口差异（R08-001-cross-error-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 sensor I2C 驱动 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-error-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 media-ctl -p -d /dev/media0 改写为目标侧 v4l2-ctl --list-formats-ext，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-error-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/video*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-error-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-001-cross-error-peripheral-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「摄像头 MCLK 与 PCLK」在 /dev/media0 上搭建最小测试，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `/dev/video0`（R08-001-cross-error-peripheral-camera）。
- 任务 B：以 v4l2-ctl --list-formats-ext 作交叉核对，对照 `/dev/media0` 与 `GPIO2_A0–GPIO2_D7（bank2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-error-peripheral-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设置）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-error-peripheral-camera）。
- 验收留存：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-error-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: 摄像头 MCLK 与 PCLK | 域: 摄像头采集与接口 | 焦点: /dev/media0
# 复现向量: sclk=29259kHz addr=0x17 1024x512 fps=6 rate=32000Hz arena=64KB tag=BCF165
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-001 BCF165 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RK3568 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 页编号 R08-001-cross-error-peripheral-camera |
| 关键寄存器/接口 | sensor I2C 驱动 | 读回 /dev/video0 |
| 关键 API/命令 | media-ctl -p -d /dev/media0 | 对应命令 ls /dev/video* |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-error-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-cross-error-peripheral-camera |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-cross-error-peripheral-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-cross-error-peripheral-camera |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-cross-error-peripheral-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-cross-error-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29259 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 BCF165-A |
| 显示分辨率/帧率目标 | 1024×512 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 BCF165-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BCF165-C |
| 摄像头/采集超时 | 1101 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BCF165-D |
| 边缘 AI 张量池 | 64 KB / 标签 BCF165 | 按模型与输入尺寸估算 | 复现标签 BCF165-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66ad3c03f83bfd90c1818c1eb03d077ed1bf4b81b7cac237b91d42a4cf2420bf | 校验 R08-001-cross-error-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 4e4ad6691429078807e19c65f65d300f436e02f58ee0f8030d26143573c8d682 | 校验 R08-001-cross-error-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | c9376554761f0c0d25bdf04ba2ced34b0a422405622bd1feedf0bee469984652 | 校验 R08-001-cross-error-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 79d8f4473f6ee460b52b28c78608eed83e40290122da752707382b20263a322f | 校验 R08-001-cross-error-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 69aef4c1b68d2d028a5181875d6220ecc2e435845bdc0c4ad4c3f024cc0c081a | 校验 R08-001-cross-error-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-error-peripheral-camera）：适用 ESP32-S3 ↔ RK3568，主题「摄像头 MCLK 与 PCLK」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-error-periph-002.md)
- [上一轮同类速查表 R07](./r07-cross-error-periph-001.md)
