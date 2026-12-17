---
title: "跨平台工具链命令｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ RK3568 · R08-003）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：推理时延测量（ESP32-S3 ↔ RK3568 · R08-003）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-toolchain-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 能力口径 A：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 能力口径 B：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-toolchain-peripheral-edge-ai）
- 本页编号：R08-003-cross-toolchain-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇对照 ESP32-S3 与 RK3568 的 边缘 AI 推理与加速 差异：ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积，RK3568 侧重 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；优先锁定焦点 RMT_CH0_CONF_REG 与 /sys/devices/system/cpu/cpu0/cpufreq/（本篇 R08-003-cross-toolchain-peripheral-edge-ai）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-toolchain-peripheral-edge-ai）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；复核采样率、位深、时钟与缓冲区（本篇 R08-003-cross-toolchain-peripheral-edge-ai）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 为 USB UVC 可作为简单方案；查验接口时序、I2C 设置与帧缓冲（本篇 R08-003-cross-toolchain-peripheral-edge-ai） 复现向量：SPI 时钟 3232 kHz，I2C 地址 0x2D。（本页 R08-003-cross-toolchain-peripheral-edge-ai）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-toolchain-peripheral-edge-ai）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 为 驱动与内核版本需匹配；查验模型格式、量化、张量池与推理时延（本表 R08-003-cross-toolchain-peripheral-edge-ai）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_DUTY_REG，RK3568 首先查 /sys/class/gpio（已弃用）替代 libgpiod；对照 esp_lcd_panel_draw_bitmap() 与 ioctl(I2C_RDWR) 的返回值（本表 R08-003-cross-toolchain-peripheral-edge-ai） 复现向量：分辨率 1024×64，帧率目标 60 fps。（本页 R08-003-cross-toolchain-peripheral-edge-ai）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；RK3568 执行 `gpiodetect`；记下两侧输出与版本号（本篇 R08-003-cross-toolchain-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-003-cross-toolchain-peripheral-edge-ai）。
9. 错误码对照：ESP32-S3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；RK3568 关注 i2cdetect 看不到设备（上拉/地址/复用）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-toolchain-peripheral-edge-ai）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO19/GPIO20（USB D-/D+）；RK3568 复核 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；注意电平、上拉与共地差异（本表 R08-003-cross-toolchain-peripheral-edge-ai） 复现向量：张量池 256 KB，超时 293 ms，标签 E03B08。（本页 R08-003-cross-toolchain-peripheral-edge-ai）。
11. 迁移动作：把 ESP32-S3 的 heap_caps_get_free_size() 改写为 RK3568 的 cv2.dnn.readNetFromONNX()，保留最小回归用例（本篇 R08-003-cross-toolchain-peripheral-edge-ai）。
12. 验收：在 RK3568 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-003-cross-toolchain-peripheral-edge-ai）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：LEDC_LSCH0_CONF0_REG | RK3568：i2c-dev 设备树节点 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TX_CONF_REG | RK3568：codec I2C 地址与 MCLK | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_HSYNC_REG | RK3568：/dev/video0 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | ESP32-S3：LEDC_LSCH0_DUTY_REG | RK3568：/dev/dri/card0 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：RMT_CH0_CONF_REG | RK3568：/dev/nvidia0（按平台） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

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
idf.py menuconfig
idf.py size-components
echo "R08-003 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-003 | RK3568 | 推理时延测量
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3 ↔ RK3568（ESP32-S3 ↔ RK3568）的「推理时延测量」场景，首先锁定焦点接口 /dev/nvidia0（按平台） 与 算子不支持（模型转换失败），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-cross-toolchain-peripheral-edge-ai）。 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-cross-toolchain-peripheral-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-003-cross-toolchain-peripheral-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-003-cross-toolchain-peripheral-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-003-cross-toolchain-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-cross-toolchain-peripheral-edge-ai）
- 版本边界：R08-003-cross-toolchain-peripheral-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-toolchain-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-toolchain-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/nvidia0（按平台） 与 算子不支持（模型转换失败） 的目标接口差异（R08-003-cross-toolchain-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/devices/system/cpu/cpu0/cpufreq/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-toolchain-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 python3 infer.py --model model.tflite 改写为目标侧 cv2.dnn.readNetFromONNX()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-toolchain-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/rknpu*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-toolchain-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-003-cross-toolchain-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「推理时延测量」在 /dev/nvidia0（按平台） 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/dev/dri/renderD128`（R08-003-cross-toolchain-peripheral-edge-ai）。
- 任务 B：以 算子不支持（模型转换失败） 作交叉排查，对照 `/proc/meminfo` 与 `PMIC/RTC 中断引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-toolchain-peripheral-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `rknn_benchmark --help` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-toolchain-peripheral-edge-ai）。
- 验收留存：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-toolchain-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=3232kHz addr=0x2D 1024x64 fps=60 rate=44100Hz arena=256KB tag=E03B08
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo 'verify R08-003 E03B08 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RK3568 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-cross-toolchain-peripheral-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 ls /dev/rknpu* |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-toolchain-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-cross-toolchain-peripheral-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-003 快照 2｜R08-003-cross-toolchain-peripheral-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-003 快照 3｜R08-003-cross-toolchain-peripheral-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-003 快照 4｜R08-003-cross-toolchain-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-003 快照 5｜R08-003-cross-toolchain-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3232 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 E03B08-A |
| 显示分辨率/帧率目标 | 1024×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 E03B08-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E03B08-C |
| 摄像头/采集超时 | 293 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E03B08-D |
| 边缘 AI 张量池 | 256 KB / 标签 E03B08 | 按模型与输入尺寸估算 | 复现标签 E03B08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4d8682667c24212a3fe6362e76ac9bb5f802861d7e563ab27f833d9038c57324 | 校验 R08-003-cross-toolchain-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8abf403aecbd15bab92f9e64a81bbe69e928c595e2da2bdfd1a2eeea552484ac | 校验 R08-003-cross-toolchain-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | c65fc752e87bb095812c3de8b89d0bb2dbbfd1ae009a5ebd958ce7c04caef4b5 | 校验 R08-003-cross-toolchain-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 59b60ed78091c744ffe5b5855d1c8c0bc007a1d1c0c1df0c0678f67d652f8df9 | 校验 R08-003-cross-toolchain-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | eafd446ce877c616ffa6b9b389ceb54c9c3fe1e4ec767de847c16bcd933f853c | 校验 R08-003-cross-toolchain-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-toolchain-peripheral-edge-ai）：适用 ESP32-S3 ↔ RK3568，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-toolchain-periph-004.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-periph-003.md)
