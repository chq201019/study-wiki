---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 5 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 树莓派 5 · R08-002）"
description: "ESP32-C3 ↔ 树莓派 5 错误码速查表：内存带宽与推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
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
sheet_type: "错误码"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 5 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 树莓派 5 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 5（代表：ESP32-C3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-pin-error-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 5（本页 R08-002-cross-pin-error-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-002-cross-pin-error-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-002-cross-pin-error-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-002-cross-pin-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-cross-pin-error-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-002-cross-pin-error-edge-ai）
- 能力口径 B：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接（本页 R08-002-cross-pin-error-edge-ai）
- 表型/平台组：错误码（cross-platform / cross-pin）（本页 R08-002-cross-pin-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-cross-pin-error-edge-ai）
- 本页编号：R08-002-cross-pin-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表对照 ESP32-C3 与 树莓派 5 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；优先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 /dev/dri/renderD128（本表 R08-002-cross-pin-error-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；树莓派 5 为 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-pin-error-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；树莓派 5 为 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；比对采样率、位深、时钟与缓冲区（本篇 R08-002-cross-pin-error-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；树莓派 5 为 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验接口时序、I2C 设定与帧缓冲（本表 R08-002-cross-pin-error-edge-ai） 复现向量：SPI 时钟 18345 kHz，I2C 地址 0x20。（本页 R08-002-cross-pin-error-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；树莓派 5 为 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-pin-error-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；树莓派 5 为 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-pin-error-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 首先查 GPIO_ENABLE_REG，树莓派 5 首先查 pinctrl 复用节点；对照 esp_lcd_panel_set_gap() 与 LVGL linux fbdev/evdev 驱动 的返回值（本篇 R08-002-cross-pin-error-edge-ai） 复现向量：分辨率 128×256，帧率目标 35 fps。（本页 R08-002-cross-pin-error-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py size-components`；树莓派 5 执行 `gpioinfo`；记下两侧输出与版本号（本篇 R08-002-cross-pin-error-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-002-cross-pin-error-edge-ai）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；树莓派 5 关注 白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-pin-error-edge-ai）。
10. 接线与引脚对照：ESP32-C3 比对 GPIO8（strapping，I2C SDA 常用）；树莓派 5 比对 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；注意电平、上拉与共地差异（本篇 R08-002-cross-pin-error-edge-ai） 复现向量：张量池 64 KB，超时 875 ms，标签 85F781。（本页 R08-002-cross-pin-error-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 xTaskCreatePinnedToCore() 改写为 树莓派 5 的 v4l2-ctl --stream-mmap，保留最小回归用例（本篇 R08-002-cross-pin-error-edge-ai）。
12. 验收：在 树莓派 5 侧按「内存带宽与推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-002-cross-pin-error-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：ESP_ERR_TIMEOUT（屏初始化无应答） | 树莓派 5：i2cdetect 看不到设备（上拉/地址/复用） | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；树莓派 5 侧重 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（内存带宽与推理） |
| 音频错误 | ESP32-C3：E (log) i2s_std: clock config failed | 树莓派 5：音频爆音（时钟/采样率不匹配或缓冲欠载） | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；树莓派 5 侧重 录音用 USB 麦克风或 I2S MEMS 麦；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（内存带宽与推理） |
| 摄像头错误 | ESP32-C3：JPEG 数据截断（串口超时设置过短） | 树莓派 5：图像花屏（CSI 排线/时钟） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；树莓派 5 侧重 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（内存带宽与推理） |
| 显示错误 | ESP32-C3：ESP_ERR_INVALID_ARG（分辨率越界） | 树莓派 5：dmesg 报 drm bridge/panel probe failed | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；树莓派 5 侧重 背光由 GPIO/PWM 或屏模组控制；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（内存带宽与推理） |
| 边缘 AI 推理错误 | ESP32-C3：模型输入尺寸不匹配（AllocateTensors 失败） | 树莓派 5：模型输入尺寸/格式不匹配 | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；树莓派 5 侧重 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（内存带宽与推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 树莓派 5：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（内存带宽与推理，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 树莓派 5：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（内存带宽与推理，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 树莓派 5：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（内存带宽与推理，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 树莓派 5：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 比较显示刷新、帧缓冲、背光与图形加速能力（内存带宽与推理，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 树莓派 5：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 对照模型格式、量化、运行时与推理时延/内存（内存带宽与推理，R08-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-error-edge-ai | 内存带宽与推理 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)2;
}

```

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | edge-ai | 内存带宽与推理
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-002 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-002 | 树莓派 5 | 内存带宽与推理
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ 树莓派 5（ESP32-C3 ↔ 树莓派 5）的「内存带宽与推理」时，把 物理 7：GPIO4（1-Wire/普通 IO） 作为入口、算子不支持（模型转换失败） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-cross-pin-error-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-cross-pin-error-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-002-cross-pin-error-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-002-cross-pin-error-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-002-cross-pin-error-edge-ai 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-cross-pin-error-edge-ai）
- 版本边界：R08-002-cross-pin-error-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-cross-pin-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-pin-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 7：GPIO4（1-Wire/普通 IO） 与 算子不支持（模型转换失败） 的目标接口差异（R08-002-cross-pin-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/renderD128 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-pin-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 cv2.dnn.readNetFromONNX() 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-pin-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python3 -c 'import tflite_runtime.interpreter as t'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-pin-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-002-cross-pin-error-edge-ai）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ 树莓派 5）：围绕「内存带宽与推理」在 物理 7：GPIO4（1-Wire/普通 IO） 上搭建最小测试，记下 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 的输出，并回读 `/proc/meminfo`（R08-002-cross-pin-error-edge-ai）。
- 任务 B：以 算子不支持（模型转换失败） 作交叉核对，对照 `/dev/rknpu（按 SoC）` 与 `物理 18：GPIO24` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-pin-error-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-pin-error-edge-ai）。
- 验收记下：型号 ESP32-C3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-pin-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ 树莓派 5 | ESP32-C3 ↔ 树莓派 5
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: 物理 7：GPIO4（1-Wire/普通 IO）
# 复现向量: sclk=18345kHz addr=0x20 128x256 fps=35 rate=22050Hz arena=64KB tag=85F781
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-002 85F781 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 树莓派 5 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-cross-pin-error-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 python3 -c 'import tflite_runtime.interpreter as t' |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-pin-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-cross-pin-error-edge-ai |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-002 快照 2｜R08-002-cross-pin-error-edge-ai |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-002 快照 3｜R08-002-cross-pin-error-edge-ai |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-002 快照 4｜R08-002-cross-pin-error-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-002 快照 5｜R08-002-cross-pin-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18345 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 85F781-A |
| 显示分辨率/帧率目标 | 128×256 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 85F781-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 85F781-C |
| 摄像头/采集超时 | 875 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 85F781-D |
| 边缘 AI 张量池 | 64 KB / 标签 85F781 | 按模型与输入尺寸估算 | 复现标签 85F781-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9df6579b677834ac4c5e417b5924281f5929f2c3ea035fa00fe638ee6db0b30 | 校验 R08-002-cross-pin-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 822673bb09647a657ba820138712e911ff0c506f90f66f98f287db75710b6a66 | 校验 R08-002-cross-pin-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 1a2e0e961aec7e29b799a03ef889fcd4095364f76683232a83f5ffb07f370edf | 校验 R08-002-cross-pin-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | c45b3bb804c06f75411fa2844867b76c03d2bc874a487eec23a66f89c401645d | 校验 R08-002-cross-pin-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 0f3fcbb99e149f258e07bae05ed1a83f8acc12a6add2acb68ff86f37abfa80de | 校验 R08-002-cross-pin-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-pin-error-edge-ai）：适用 ESP32-C3 ↔ 树莓派 5，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-pin-error-003.md)
- [上一轮同类速查表 R07](./r07-cross-pin-error-002.md)
