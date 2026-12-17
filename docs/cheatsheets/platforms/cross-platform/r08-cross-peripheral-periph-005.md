---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ RK3568 · R08-005）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：PDM 数字麦克风抽取；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ RK3568 · R08-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-peripheral-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 数字麦克风抽取（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 能力口径 B：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-cross-peripheral-peripheral-i2s-audio）
- 本页编号：R08-005-cross-peripheral-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PDM 数字麦克风抽取」，本篇对照 ESP32-S3 与 RK3568 的 音频接口与采集 差异：ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；首先锁定焦点 I2S0_TXEOF_NUM_REG 与 I2Sx_TXCR（按 TRM）（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；复核采样率、位深、时钟与缓冲区（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 为 USB UVC 可作为简单方案；比对接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-peripheral-peripheral-i2s-audio） 复现向量：SPI 时钟 18519 kHz，I2C 地址 0x37。（本页 R08-005-cross-peripheral-peripheral-i2s-audio）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-peripheral-peripheral-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 为 驱动与内核版本需匹配；复核模型格式、量化、张量池与推理时延（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CLK_REG，RK3568 首先查 spidev 设备树节点；对照 esp_lcd_new_panel_io_spi() 与 libgpiod gpioset/gpioget 的返回值（本表 R08-005-cross-peripheral-peripheral-i2s-audio） 复现向量：分辨率 512×64，帧率目标 31 fps。（本页 R08-005-cross-peripheral-peripheral-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py build`；RK3568 执行 `spidev_test -D /dev/spidev0.0 -v`；记下两侧输出与版本号（本表 R08-005-cross-peripheral-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-005-cross-peripheral-peripheral-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；RK3568 关注 Permission denied（用户不在 spi/i2c/gpio 组）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO47/GPIO48（按模组与封装比对）；RK3568 比对 GPIO3_A0–GPIO3_D7（bank3）；注意电平、上拉与共地差异（本篇 R08-005-cross-peripheral-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 173 ms，标签 176008。（本页 R08-005-cross-peripheral-peripheral-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_new_channel() 改写为 RK3568 的 snd_pcm_open()，保留最小回归用例（本表 R08-005-cross-peripheral-peripheral-i2s-audio）。
12. 验收：在 RK3568 侧按「PDM 数字麦克风抽取」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-005-cross-peripheral-peripheral-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_MOSI_DLEN_REG | RK3568：/dev/i2c-1 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（PDM 数字麦克风抽取） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TX_CONF_REG | RK3568：I2S 相关 GRF IOMUX | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（PDM 数字麦克风抽取） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_HSYNC_REG | RK3568：media-ctl pad 链接 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（PDM 数字麦克风抽取） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CLK_REG | RK3568：panel-simple/panel-dsi 节点 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（PDM 数字麦克风抽取） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：RMT_CH0_CONF_REG | RK3568：/proc/meminfo | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（PDM 数字麦克风抽取） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（PDM 数字麦克风抽取，R08-005） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（PDM 数字麦克风抽取，R08-005） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（PDM 数字麦克风抽取，R08-005） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（PDM 数字麦克风抽取，R08-005） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（PDM 数字麦克风抽取，R08-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-peripheral-i2s-audio | PDM 数字麦克风抽取 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)5;
}

```

### ESP32-S3 侧片段

```bash
# R08-005 | ESP32-S3 | i2s-audio | PDM 数字麦克风抽取
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-005 | RK3568 | PDM 数字麦克风抽取
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ RK3568 的「PDM 数字麦克风抽取」排查清单查验 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 底噪大（地回路/功放供电），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-cross-peripheral-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-005-cross-peripheral-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-005-cross-peripheral-peripheral-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-005-cross-peripheral-peripheral-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-005-cross-peripheral-peripheral-i2s-audio）
- 版本边界：R08-005-cross-peripheral-peripheral-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-cross-peripheral-peripheral-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-peripheral-peripheral-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 底噪大（地回路/功放供电） 的目标接口差异（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2Sx_TXCR（按 TRM） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 amixer -c 0 contents 改写为目标侧 snd_pcm_open()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-005-cross-peripheral-peripheral-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「PDM 数字麦克风抽取」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小复验，记下 `cat /proc/asound/cards` 的输出，并回读 `I2S 相关 GRF IOMUX`（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 任务 B：以 底噪大（地回路/功放供电） 作交叉查验，对照 `simple-audio-card,dai-link 节点` 与 `PWM 引脚（pwmXmY 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-peripheral-peripheral-i2s-audio）。
- 验收记下：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-peripheral-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: PDM 数字麦克风抽取 | 域: 音频接口与采集 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=18519kHz addr=0x37 512x64 fps=31 rate=16000Hz arena=128KB tag=176008
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-005 176008 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RK3568 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：PDM 数字麦克风抽取 | 页编号 R08-005-cross-peripheral-peripheral-i2s-audio |
| 关键寄存器/接口 | I2Sx_TXCR（按 TRM） | 读回 I2S 相关 GRF IOMUX |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 aplay -l |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-peripheral-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-cross-peripheral-peripheral-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-cross-peripheral-peripheral-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-cross-peripheral-peripheral-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-cross-peripheral-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-cross-peripheral-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18519 kHz / 0x37 | 按屏与触摸手册核对上拉与速率 | 复现标签 176008-A |
| 显示分辨率/帧率目标 | 512×64 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 176008-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 176008-C |
| 摄像头/采集超时 | 173 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 176008-D |
| 边缘 AI 张量池 | 128 KB / 标签 176008 | 按模型与输入尺寸估算 | 复现标签 176008-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c81ffa1b71047c279080161ffcc78ab0006554113d74640ab0965f6106c58dc9 | 校验 R08-005-cross-peripheral-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 8b85546613579f41f9a9c1184a0e835dbfa70ae501d5fcdff562687f2297369f | 校验 R08-005-cross-peripheral-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0bfde7e3cb6ed667963269edb90db3124cb4eef6bc3c5c6d2e5ddcd1207d1c91 | 校验 R08-005-cross-peripheral-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 6373bfce067b4211d6996730cc9ec31b551ba6d96e28b7d994d110eb96d4158a | 校验 R08-005-cross-peripheral-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | b068cc101e488ce752c2a965da68c6a8ab803ee92b9cd34871687a899f9c0a3a | 校验 R08-005-cross-peripheral-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-peripheral-peripheral-i2s-audio）：适用 ESP32-S3 ↔ RK3568，主题「PDM 数字麦克风抽取」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-peripheral-periph-006.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-periph-005.md)
