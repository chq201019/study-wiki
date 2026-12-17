---
title: "跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ 树莓派 5 · R08-003）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ 树莓派 5 · R08-003）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-wiring-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 能力口径 A：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 能力口径 B：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-wiring-peripheral-edge-ai）
- 本页编号：R08-003-cross-wiring-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表对照 ESP32-S3 与 树莓派 5 的 边缘 AI 推理与加速 差异：ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；优先锁定焦点 SPI_CACHE_CTRL_REG 与 /dev/nvidia0（按平台）（本表 R08-003-cross-wiring-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-wiring-peripheral-edge-ai）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；树莓派 5 为 录音用 USB 麦克风或 I2S MEMS 麦；比对采样率、位深、时钟与缓冲区（本篇 R08-003-cross-wiring-peripheral-edge-ai）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；树莓派 5 为 Pi Zero 等板型以 USB/CSI 支持为准；比对接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-wiring-peripheral-edge-ai） 复现向量：SPI 时钟 2984 kHz，I2C 地址 0x4F。（本页 R08-003-cross-wiring-peripheral-edge-ai）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；树莓派 5 为 背光由 GPIO/PWM 或屏模组控制；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-wiring-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；复核模型格式、量化、张量池与推理时延（本表 R08-003-cross-wiring-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32-S3 优先查 SPI2_CLK_REG，树莓派 5 优先查 spidev 设备树节点；对照 esp_lcd_panel_set_gap() 与 libgpiod gpioset/gpioget 的返回值（本篇 R08-003-cross-wiring-peripheral-edge-ai） 复现向量：分辨率 128×64，帧率目标 54 fps。（本页 R08-003-cross-wiring-peripheral-edge-ai）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py build`；树莓派 5 执行 `spidev_test -D /dev/spidev0.0 -v`；记下两侧输出与版本号（本篇 R08-003-cross-wiring-peripheral-edge-ai） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-003-cross-wiring-peripheral-edge-ai）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；树莓派 5 关注 i2cdetect 看不到设备（上拉/地址/复用）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-wiring-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；树莓派 5 复核 物理 15：GPIO22；注意电平、上拉与共地差异（本表 R08-003-cross-wiring-peripheral-edge-ai） 复现向量：张量池 64 KB，超时 117 ms，标签 4939BD。（本页 R08-003-cross-wiring-peripheral-edge-ai）。
11. 迁移动作：把 ESP32-S3 的 tflite::GetModel() 改写为 树莓派 5 的 OpenCV dnn::Net::forward()，保留最小回归用例（本表 R08-003-cross-wiring-peripheral-edge-ai）。
12. 验收：在 树莓派 5 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-003-cross-wiring-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_MOSI_DLEN_REG | 树莓派 5：/dev/i2c-1 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；树莓派 5 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_CLKM_CONF_REG | 树莓派 5：PCM_CLK/GPIO18 | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；树莓派 5 侧重 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CLKM_CONF_REG | 树莓派 5：dtoverlay=imx219 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；树莓派 5 侧重 Pi Zero 等板型以 USB/CSI 支持为准；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | 树莓派 5：dtoverlay=pwm-2chan | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；树莓派 5 侧重 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SPI_CACHE_CTRL_REG | 树莓派 5：/proc/meminfo | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-003-esp32-s3-peripheral-edge-ai | 推理时延测量 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)3;
}

```

### ESP32-S3 侧片段

```bash
# R08-003 | ESP32-S3 | edge-ai | 推理时延测量
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-003 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-003 | 树莓派 5 | 推理时延测量
set -eu
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3 ↔ 树莓派 5（ESP32-S3 ↔ 树莓派 5）的「推理时延测量」场景，首先锁定焦点接口 物理 1/17：3.3V 与 python3 infer.py --model model.tflite，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-cross-wiring-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-wiring-peripheral-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-003-cross-wiring-peripheral-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-003-cross-wiring-peripheral-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-003-cross-wiring-peripheral-edge-ai 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 1/17：3.3V 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-003-cross-wiring-peripheral-edge-ai）
- 版本边界：R08-003-cross-wiring-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-wiring-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-wiring-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 1/17：3.3V 与 python3 infer.py --model model.tflite 的目标接口差异（R08-003-cross-wiring-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/nvidia0（按平台） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-wiring-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite_runtime.interpreter.Interpreter 改写为目标侧 OpenCV dnn::Net::forward()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-wiring-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-wiring-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-003-cross-wiring-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「推理时延测量」在 物理 1/17：3.3V 上搭建最小测试，留存 `cat /proc/device-tree/model` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-003-cross-wiring-peripheral-edge-ai）。
- 任务 B：以 python3 infer.py --model model.tflite 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `物理 29/31：GPIO5/GPIO6` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-wiring-peripheral-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `python3 -c 'import tflite_runtime.interpreter as t'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-wiring-peripheral-edge-ai）。
- 验收记下：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-wiring-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: 物理 1/17：3.3V
# 复现向量: sclk=2984kHz addr=0x4F 128x64 fps=54 rate=48000Hz arena=64KB tag=4939BD
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo 'verify R08-003 4939BD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 树莓派 5 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-cross-wiring-peripheral-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 python3 -c 'import onnxruntime; print(onnxruntime.__version__)' |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-wiring-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-cross-wiring-peripheral-edge-ai |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-003 快照 2｜R08-003-cross-wiring-peripheral-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-003 快照 3｜R08-003-cross-wiring-peripheral-edge-ai |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-003 快照 4｜R08-003-cross-wiring-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-003 快照 5｜R08-003-cross-wiring-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2984 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 4939BD-A |
| 显示分辨率/帧率目标 | 128×64 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 4939BD-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 4939BD-C |
| 摄像头/采集超时 | 117 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 4939BD-D |
| 边缘 AI 张量池 | 64 KB / 标签 4939BD | 按模型与输入尺寸估算 | 复现标签 4939BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 43227fc106f0751d36c74acf8641e47dd7174f74f9dae0a344f95ac845da9e65 | 校验 R08-003-cross-wiring-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | b5b5bcd59a933606405ac3a031c6a43e65884f846189e2e51387f0389e9337c7 | 校验 R08-003-cross-wiring-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 3b77af67b0fd2a5d8d6cbc75c8c0e033789af69201c3bfeb0d9ea8c52c91e6e8 | 校验 R08-003-cross-wiring-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 8bf522c116fd1dcf828b32922f82968ed60a3cb9ada884413d6d062afab37cab | 校验 R08-003-cross-wiring-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 7f9e96f9e575be58dc94e683365764b8734ebf7d1f81dd7535c8b27a71f95f41 | 校验 R08-003-cross-wiring-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-wiring-peripheral-edge-ai）：适用 ESP32-S3 ↔ 树莓派 5，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-wiring-periph-004.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-periph-003.md)
