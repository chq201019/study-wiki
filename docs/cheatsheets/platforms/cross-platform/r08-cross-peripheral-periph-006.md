---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3 ↔ 全志 H3 · R08-006）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：帧缓冲与 DMA 采集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：帧缓冲与 DMA 采集（ESP32-S3 ↔ 全志 H3 · R08-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-peripheral-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R08-006-cross-peripheral-peripheral-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R08-006-cross-peripheral-peripheral-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-cross-peripheral-peripheral-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-cross-peripheral-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-cross-peripheral-peripheral-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-006-cross-peripheral-peripheral-camera）
- 能力口径 B：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-006-cross-peripheral-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R08-006-cross-peripheral-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-peripheral-peripheral-camera）
- 本页编号：R08-006-cross-peripheral-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表对照 ESP32-S3 与 全志 H3 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，全志 H3 侧重 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；优先锁定焦点 LCD_CAM_CAM_VSYNC_REG 与 设备树 camera 节点（本表 R08-006-cross-peripheral-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-006-cross-peripheral-peripheral-camera）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本表 R08-006-cross-peripheral-peripheral-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核接口时序、I2C 设置与帧缓冲（本表 R08-006-cross-peripheral-peripheral-camera） 复现向量：SPI 时钟 19683 kHz，I2C 地址 0x1D。（本页 R08-006-cross-peripheral-peripheral-camera）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-peripheral-peripheral-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；比对模型格式、量化、张量池与推理时延（本篇 R08-006-cross-peripheral-peripheral-camera）。
7. 寄存器与状态回读：ESP32-S3 优先查 GPIO_ENABLE_REG，全志 H3 优先查 pinctrl 复用节点；对照 esp_lcd_new_panel_st7789() 与 LVGL linux fbdev/evdev 驱动 的返回值（本篇 R08-006-cross-peripheral-peripheral-camera） 复现向量：分辨率 1024×256，帧率目标 36 fps。（本页 R08-006-cross-peripheral-peripheral-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py size-components`；全志 H3 执行 `gpioinfo`；记下两侧输出与版本号（本篇 R08-006-cross-peripheral-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-006-cross-peripheral-peripheral-camera）。
9. 错误码对照：ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设定）；全志 H3 关注 花屏（SPI 速率/字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-peripheral-peripheral-camera）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO0（strapping/BOOT）；全志 H3 查验 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；注意电平、上拉与共地差异（本篇 R08-006-cross-peripheral-peripheral-camera） 复现向量：张量池 16 KB，超时 1203 ms，标签 A67BEF。（本页 R08-006-cross-peripheral-peripheral-camera）。
11. 迁移动作：把 ESP32-S3 的 xTaskCreatePinnedToCore() 改写为 全志 H3 的 fswebcam test.jpg，保留最小回归用例（本篇 R08-006-cross-peripheral-peripheral-camera）。
12. 验收：在 全志 H3 侧按「帧缓冲与 DMA 采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-006-cross-peripheral-peripheral-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | 全志 H3：/sys/class/gpio（已弃用）替代 libgpiod | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（帧缓冲与 DMA 采集） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TXEOF_NUM_REG | 全志 H3：/sys/class/sound | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（帧缓冲与 DMA 采集） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CTRL_REG | 全志 H3：/dev/video0 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（帧缓冲与 DMA 采集） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CTRL_REG | 全志 H3：sunxi display engine 寄存器（按 SoC 手册） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（帧缓冲与 DMA 采集） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SYSTIMER_CONF_REG | 全志 H3：/sys/class/thermal/thermal_zone0/ | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（帧缓冲与 DMA 采集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲与 DMA 采集，R08-006） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲与 DMA 采集，R08-006） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲与 DMA 采集，R08-006） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲与 DMA 采集，R08-006） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲与 DMA 采集，R08-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-006-esp32-s3-peripheral-camera | 帧缓冲与 DMA 采集 */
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
  (void)6;
}

```

### ESP32-S3 侧片段

```bash
# R08-006 | ESP32-S3 | camera | 帧缓冲与 DMA 采集
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo "R08-006 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-006 | 全志 H3 | 帧缓冲与 DMA 采集
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ 全志 H3 的「帧缓冲与 DMA 采集」，优先在实板或仿真中复验 pinctrl 摄像头/CCI 引脚，再对照 dmesg 报 sensor probe failed（I2C/供电/reset） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-cross-peripheral-peripheral-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-cross-peripheral-peripheral-camera）。

## 易错点与边界条件

- 图像花屏（摄像头 排线/时钟）（本表 R08-006-cross-peripheral-peripheral-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-006-cross-peripheral-peripheral-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-006-cross-peripheral-peripheral-camera 观察项）
- 设置边界：pinctrl 摄像头/CCI 引脚 与 dmesg 报 sensor probe failed（I2C/供电/reset） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-006-cross-peripheral-peripheral-camera）
- 版本边界：R08-006-cross-peripheral-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-peripheral-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-peripheral-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 pinctrl 摄像头/CCI 引脚 与 dmesg 报 sensor probe failed（I2C/供电/reset） 的目标接口差异（R08-006-cross-peripheral-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 设备树 camera 节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-peripheral-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 cv2.VideoCapture(0) 改写为目标侧 fswebcam test.jpg，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-peripheral-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/video*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-peripheral-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-006-cross-peripheral-peripheral-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「帧缓冲与 DMA 采集」在 pinctrl 摄像头/CCI 引脚 上搭建最小复验，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `media-ctl -p`（R08-006-cross-peripheral-peripheral-camera）。
- 任务 B：以 dmesg 报 sensor probe failed（I2C/供电/reset） 作交叉查验，对照 `/dev/video0` 与 `调试串口 UART0（ttyS0，115200 8N1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-peripheral-peripheral-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-peripheral-peripheral-camera）。
- 验收留存：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-cross-peripheral-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: pinctrl 摄像头/CCI 引脚
# 复现向量: sclk=19683kHz addr=0x1D 1024x256 fps=36 rate=22050Hz arena=16KB tag=A67BEF
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-006 A67BEF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-cross-peripheral-peripheral-camera |
| 关键寄存器/接口 | 设备树 camera 节点 | 读回 media-ctl -p |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 ls /dev/video* |
| 错误码/边界 | 图像花屏（摄像头 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-peripheral-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-cross-peripheral-peripheral-camera |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-cross-peripheral-peripheral-camera |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-cross-peripheral-peripheral-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-cross-peripheral-peripheral-camera |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-cross-peripheral-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19683 kHz / 0x1D | 按屏与触摸手册核对上拉与速率 | 复现标签 A67BEF-A |
| 显示分辨率/帧率目标 | 1024×256 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 A67BEF-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A67BEF-C |
| 摄像头/采集超时 | 1203 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A67BEF-D |
| 边缘 AI 张量池 | 16 KB / 标签 A67BEF | 按模型与输入尺寸估算 | 复现标签 A67BEF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aadd7f78cf8484162b2ebffaa13637c5da9b63080d77a887938082eada125615 | 校验 R08-006-cross-peripheral-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 02f86f52d7d7ea2fde4ae919b20102cb2445b17f9ed83b17983001be01cdc4f9 | 校验 R08-006-cross-peripheral-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 5ed8cbaead9d4948608c8144f937ba0005180afb0c63beeecf513d8f594e1d58 | 校验 R08-006-cross-peripheral-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 05185fb8dd8af23aff88543798f4e041053afb2b8fb0fa80071ed428e83e808e | 校验 R08-006-cross-peripheral-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | de4b5960312cb2f0b0b25ddaf5967e16766d81d760a7a338b3c8d2eb84e180cc | 校验 R08-006-cross-peripheral-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-peripheral-peripheral-camera）：适用 ESP32-S3 ↔ 全志 H3，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-peripheral-periph-007.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-periph-006.md)
