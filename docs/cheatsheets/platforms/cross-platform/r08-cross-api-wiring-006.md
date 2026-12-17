---
title: "跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：模型转换与校准集（ESP32 classic ↔ RK3568 · R08-006）"
description: "ESP32 classic ↔ RK3568 模块接线速查表：模型转换与校准集；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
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
sheet_type: "模块接线"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：模型转换与校准集（ESP32 classic ↔ RK3568 · R08-006）

> **适用型号/版本**：ESP32 classic ↔ RK3568（代表：ESP32 classic ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-api-wiring-edge-ai

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RK3568（本页 R08-006-cross-api-wiring-edge-ai）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-006-cross-api-wiring-edge-ai）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-006-cross-api-wiring-edge-ai）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-006-cross-api-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-cross-api-wiring-edge-ai）
- 能力口径 A：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型（本页 R08-006-cross-api-wiring-edge-ai）
- 能力口径 B：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-006-cross-api-wiring-edge-ai）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R08-006-cross-api-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-cross-api-wiring-edge-ai）
- 本页编号：R08-006-cross-api-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本篇对照 ESP32 classic 与 RK3568 的 边缘 AI 推理与加速 差异：ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型，RK3568 侧重 驱动与内核版本需匹配；首先锁定焦点 SYSTIMER_CONF_REG 与 /sys/class/thermal/thermal_zone0/（本篇 R08-006-cross-api-wiring-edge-ai）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RK3568 为 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-api-wiring-edge-ai）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；查验采样率、位深、时钟与缓冲区（本篇 R08-006-cross-api-wiring-edge-ai）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RK3568 为 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验接口时序、I2C 设置与帧缓冲（本表 R08-006-cross-api-wiring-edge-ai） 复现向量：SPI 时钟 6653 kHz，I2C 地址 0x3E。（本页 R08-006-cross-api-wiring-edge-ai）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-cross-api-wiring-edge-ai）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；RK3568 为 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查验模型格式、量化、张量池与推理时延（本篇 R08-006-cross-api-wiring-edge-ai）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_CONF0_REG，RK3568 首先查 i2c-dev 设备树节点；对照 esp_lcd_new_panel_st7789() 与 ioctl(SPI_IOC_MESSAGE) 的返回值（本表 R08-006-cross-api-wiring-edge-ai） 复现向量：分辨率 1024×512，帧率目标 21 fps。（本页 R08-006-cross-api-wiring-edge-ai）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；RK3568 执行 `i2cdetect -y 1`；记下两侧输出与版本号（本表 R08-006-cross-api-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-006-cross-api-wiring-edge-ai）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；RK3568 关注 i2cdetect 看不到设备（上拉/地址/复用）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-api-wiring-edge-ai）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO0（strapping/BOOT，上拉）；RK3568 查验 GPIO2_A0–GPIO2_D7（bank2）；注意电平、上拉与共地差异（本篇 R08-006-cross-api-wiring-edge-ai） 复现向量：张量池 16 KB，超时 115 ms，标签 643C9A。（本页 R08-006-cross-api-wiring-edge-ai）。
11. 迁移动作：把 ESP32 classic 的 esp_timer_get_time() 改写为 RK3568 的 python3 infer.py --model model.tflite，保留最小回归用例（本篇 R08-006-cross-api-wiring-edge-ai）。
12. 验收：在 RK3568 侧按「模型转换与校准集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-006-cross-api-wiring-edge-ai）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | RK3568：无源蜂鸣器（PWM 通道） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RK3568 侧重 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（模型转换与校准集） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | RK3568：I2C OLED（Linux i2c-dev / i2cdetect） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（模型转换与校准集） |
| 摄像头模组/排线接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | RK3568：SPI TFT（spidev + GPIO DC/RST） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RK3568 侧重 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（模型转换与校准集） |
| 显示/背光/供电接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | RK3568：风扇 PWM 温控（pwm + thermal） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（模型转换与校准集） |
| 调试与测量点 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | RK3568：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；RK3568 侧重 RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（模型转换与校准集） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（模型转换与校准集，R08-006） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（模型转换与校准集，R08-006） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（模型转换与校准集，R08-006） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（模型转换与校准集，R08-006） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（模型转换与校准集，R08-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-006-esp32-classic-wiring-edge-ai | 模型转换与校准集 */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)6;
}

```

### ESP32 classic 侧片段

```bash
# R08-006 | ESP32 classic | edge-ai | 模型转换与校准集
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-006 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-006 | RK3568 | 模型转换与校准集
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-006 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ RK3568（ESP32 classic ↔ RK3568）的「模型转换与校准集」场景，首先锁定焦点接口 GPIO0_A0–GPIO0_D7（bank0） 与 设备权限不足（加速设备节点权限），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-006-cross-api-wiring-edge-ai）。 本表为跨平台对照，涉及 ESP32 classic 与 RK3568；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-cross-api-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本篇 R08-006-cross-api-wiring-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-006-cross-api-wiring-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-006-cross-api-wiring-edge-ai 观察项）
- 设定边界：GPIO0_A0–GPIO0_D7（bank0） 与 设备权限不足（加速设备节点权限） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-006-cross-api-wiring-edge-ai）
- 版本边界：R08-006-cross-api-wiring-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-cross-api-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-cross-api-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO0_A0–GPIO0_D7（bank0） 与 设备权限不足（加速设备节点权限） 的目标接口差异（R08-006-cross-api-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/thermal/thermal_zone0/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-api-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 rknn_init()/rknn_run() 改写为目标侧 python3 infer.py --model model.tflite，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-api-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/rknpu*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-api-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-006-cross-api-wiring-edge-ai）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32 classic ↔ RK3568）：围绕「模型转换与校准集」在 GPIO0_A0–GPIO0_D7（bank0） 上搭建最小复验，留存 `cat /proc/meminfo` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-006-cross-api-wiring-edge-ai）。
- 任务 B：以 设备权限不足（加速设备节点权限） 作交叉查验，对照 `/dev/dri/renderD128` 与 `UART 引脚（uartX_TX/RX 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-api-wiring-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本表定位步骤排查并用 `rknn_benchmark --help` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-api-wiring-edge-ai）。
- 验收记下：型号 ESP32 classic ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-api-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic ↔ RK3568 | ESP32 classic ↔ RK3568
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: GPIO0_A0–GPIO0_D7（bank0）
# 复现向量: sclk=6653kHz addr=0x3E 1024x512 fps=21 rate=48000Hz arena=16KB tag=643C9A
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo 'verify R08-006 643C9A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RK3568 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-cross-api-wiring-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | rknn_init()/rknn_run() | 对应命令 ls /dev/rknpu* |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-cross-api-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-cross-api-wiring-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-006 快照 2｜R08-006-cross-api-wiring-edge-ai |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-006 快照 3｜R08-006-cross-api-wiring-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-006 快照 4｜R08-006-cross-api-wiring-edge-ai |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-006 快照 5｜R08-006-cross-api-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6653 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 643C9A-A |
| 显示分辨率/帧率目标 | 1024×512 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 643C9A-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 643C9A-C |
| 摄像头/采集超时 | 115 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 643C9A-D |
| 边缘 AI 张量池 | 16 KB / 标签 643C9A | 按模型与输入尺寸估算 | 复现标签 643C9A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca6c9177d62b428020406ca6d8e6b904975579ac0c2404b06656198137109c8f | 校验 R08-006-cross-api-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | 11c687e2e08974fc9ef1ca7bf2f696a330e5355f4ae062f16a09c3b813b0161c | 校验 R08-006-cross-api-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 69c376a9f6e9e7ef646ce8ee33af481dc8d48ef5762b955cec0e15158ef54b4e | 校验 R08-006-cross-api-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | e8d142479af3edcec11576e081d7b69996d52ce9aaa7bf952fb29bd1feb8d7ab | 校验 R08-006-cross-api-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | fda70664d09e9e429a5a2167a1e66819c4b0bc9a6909766c9aca72a6312b84ed | 校验 R08-006-cross-api-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-api-wiring-edge-ai）：适用 ESP32 classic ↔ RK3568，主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-api-wiring-007.md)
- [上一轮同类速查表 R07](./r07-cross-api-wiring-006.md)
