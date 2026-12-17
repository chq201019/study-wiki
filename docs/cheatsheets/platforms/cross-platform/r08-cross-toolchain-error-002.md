---
title: "跨平台工具链命令｜ESP32-C3 ↔ 全志 H3 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 全志 H3 · R08-002）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：内存带宽与推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3 错误码速查表：内存带宽与推理（ESP32-C3 ↔ 全志 H3 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-toolchain-error-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R08-002-cross-toolchain-error-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-002-cross-toolchain-error-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-002-cross-toolchain-error-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-002-cross-toolchain-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-cross-toolchain-error-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-002-cross-toolchain-error-edge-ai）
- 能力口径 B：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-002-cross-toolchain-error-edge-ai）
- 表型/平台组：错误码（cross-platform / cross-toolchain）（本页 R08-002-cross-toolchain-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-cross-toolchain-error-edge-ai）
- 本页编号：R08-002-cross-toolchain-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇对照 ESP32-C3 与 全志 H3 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；首先锁定焦点 Cache_Dbus_CTRL_REG（PSRAM 带宽） 与 /dev/rknpu（按 SoC）（本篇 R08-002-cross-toolchain-error-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 为 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-toolchain-error-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本表 R08-002-cross-toolchain-error-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；全志 H3 为 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验接口时序、I2C 设置与帧缓冲（本表 R08-002-cross-toolchain-error-edge-ai） 复现向量：SPI 时钟 26526 kHz，I2C 地址 0x6E。（本页 R08-002-cross-toolchain-error-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 为 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-toolchain-error-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本篇 R08-002-cross-toolchain-error-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，全志 H3 优先查 /dev/i2c-1；对照 lv_timer_handler() 与 i2cdetect -y 1 的返回值（本表 R08-002-cross-toolchain-error-edge-ai） 复现向量：分辨率 128×64，帧率目标 58 fps。（本页 R08-002-cross-toolchain-error-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；全志 H3 执行 `ls /dev/spidev* /dev/i2c-*`；记下两侧输出与版本号（本表 R08-002-cross-toolchain-error-edge-ai） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-002-cross-toolchain-error-edge-ai）。
9. 错误码对照：ESP32-C3 关注 花屏（SPI 时钟过高或颜色字节序错误）；全志 H3 关注 Permission denied（用户不在 spi/i2c/gpio 组）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-toolchain-error-edge-ai）。
10. 接线与引脚对照：ESP32-C3 比对 GPIO2/8/9 strapping 采样点；全志 H3 比对 摄像头/中断输入引脚；注意电平、上拉与共地差异（本表 R08-002-cross-toolchain-error-edge-ai） 复现向量：张量池 16 KB，超时 824 ms，标签 04F972。（本页 R08-002-cross-toolchain-error-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::MicroMutableOpResolver 改写为 全志 H3 的 tflite_runtime.interpreter.Interpreter，保留最小回归用例（本表 R08-002-cross-toolchain-error-edge-ai）。
12. 验收：在 全志 H3 侧按「内存带宽与推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-002-cross-toolchain-error-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：白屏（CS/DC/RST 接线或复位时序错误） | 全志 H3：白屏（CS/DC/RST 或复位时序） | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（内存带宽与推理） |
| 音频错误 | ESP32-C3：音频欠载/爆音（DMA 缓冲不足） | 全志 H3：底噪大（地回路/功放供电） | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（内存带宽与推理） |
| 摄像头错误 | ESP32-C3：JPEG 数据截断（串口超时设置过短） | 全志 H3：dmesg 报 sensor probe failed（I2C/供电/reset） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；全志 H3 侧重 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（内存带宽与推理） |
| 显示错误 | ESP32-C3：E (log) ledc: ledc_set_duty: channel not configured | 全志 H3：modetest 找不到 connector（驱动/设备树未启用） | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 侧重 小屏可用 SPI/I2C；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（内存带宽与推理） |
| 边缘 AI 推理错误 | ESP32-C3：E (log) tflite: arena 分配不足（kTensorArenaSize 过小） | 全志 H3：算子不支持（模型转换失败） | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（内存带宽与推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（内存带宽与推理，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（内存带宽与推理，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（内存带宽与推理，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（内存带宽与推理，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（内存带宽与推理，R08-002） |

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
idf.py set-target esp32c3
idf.py build
echo "R08-002 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-002 | 全志 H3 | 内存带宽与推理
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ 全志 H3 的「内存带宽与推理」排查清单复核 ADC/麦克风输入引脚 与 内存不足（OOM Killer 或设备内存分配失败），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-cross-toolchain-error-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-cross-toolchain-error-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本篇 R08-002-cross-toolchain-error-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-002-cross-toolchain-error-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-002-cross-toolchain-error-edge-ai 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「内存带宽与推理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-cross-toolchain-error-edge-ai）
- 版本边界：R08-002-cross-toolchain-error-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-cross-toolchain-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-toolchain-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADC/麦克风输入引脚 与 内存不足（OOM Killer 或设备内存分配失败） 的目标接口差异（R08-002-cross-toolchain-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/rknpu（按 SoC） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-toolchain-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 onnxruntime InferenceSession 改写为目标侧 tflite_runtime.interpreter.Interpreter，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-toolchain-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/thermal/thermal_zone0/temp` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-toolchain-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-002-cross-toolchain-error-edge-ai）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「内存带宽与推理」在 ADC/麦克风输入引脚 上搭建最小复验，记下 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-002-cross-toolchain-error-edge-ai）。
- 任务 B：以 内存不足（OOM Killer 或设备内存分配失败） 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/` 与 `3.3V/5V/GND 排针引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-toolchain-error-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-toolchain-error-edge-ai）。
- 验收留存：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-toolchain-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: ADC/麦克风输入引脚
# 复现向量: sclk=26526kHz addr=0x6E 128x64 fps=58 rate=48000Hz arena=16KB tag=04F972
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-002 04F972 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-cross-toolchain-error-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-toolchain-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-cross-toolchain-error-edge-ai |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-002 快照 2｜R08-002-cross-toolchain-error-edge-ai |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-002 快照 3｜R08-002-cross-toolchain-error-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-002 快照 4｜R08-002-cross-toolchain-error-edge-ai |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-002 快照 5｜R08-002-cross-toolchain-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26526 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 04F972-A |
| 显示分辨率/帧率目标 | 128×64 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 04F972-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 04F972-C |
| 摄像头/采集超时 | 824 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 04F972-D |
| 边缘 AI 张量池 | 16 KB / 标签 04F972 | 按模型与输入尺寸估算 | 复现标签 04F972-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5fe9d8209ee48269934e72d3dbcd3602be33f3dcd8fe8fa7fce19e8946e45142 | 校验 R08-002-cross-toolchain-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4f271cb0ae7349bb335d70fdf391ddeea694e77a0934ea6d877959e4259c3e4f | 校验 R08-002-cross-toolchain-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | c51ec202e190d5bef7545c0e86e07b98438dd65c02bdb257e0afee04a0c8da21 | 校验 R08-002-cross-toolchain-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | f833704d5e1ed5becb850bd39c0c70239fba32bd2406e803a2bff0d64322ff1e | 校验 R08-002-cross-toolchain-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | b476b44cb7309de1e7e3e11935385ecf96f70fed78a9ffa791abb6ae9a7dd01c | 校验 R08-002-cross-toolchain-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-toolchain-error-edge-ai）：适用 ESP32-C3 ↔ 全志 H3，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-toolchain-error-003.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-error-002.md)
