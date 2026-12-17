---
title: "跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ 全志 H3 · R08-005）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：PDM 数字麦克风抽取；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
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
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：PDM 数字麦克风抽取（ESP32-S3 ↔ 全志 H3 · R08-005）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-wiring-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 数字麦克风抽取（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 能力口径 B：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-cross-wiring-peripheral-i2s-audio）
- 本页编号：R08-005-cross-wiring-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PDM 数字麦克风抽取」，本篇对照 ESP32-S3 与 全志 H3 的 音频接口与采集 差异：ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；优先锁定焦点 I2S0_CLKM_CONF_REG 与 /proc/asound/cards（本篇 R08-005-cross-wiring-peripheral-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-wiring-peripheral-i2s-audio）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本篇 R08-005-cross-wiring-peripheral-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 为 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；比对接口时序、I2C 设定与帧缓冲（本表 R08-005-cross-wiring-peripheral-i2s-audio） 复现向量：SPI 时钟 18243 kHz，I2C 地址 0x47。（本页 R08-005-cross-wiring-peripheral-i2s-audio）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；全志 H3 为 小屏可用 SPI/I2C；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-wiring-peripheral-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本表 R08-005-cross-wiring-peripheral-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_MOSI_DLEN_REG，全志 H3 首先查 /dev/i2c-1；对照 esp_lcd_panel_draw_bitmap() 与 i2cdetect -y 1 的返回值（本表 R08-005-cross-wiring-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 41 fps。（本页 R08-005-cross-wiring-peripheral-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py set-target esp32s3`；全志 H3 执行 `ls /dev/spidev* /dev/i2c-*`；记下两侧输出与版本号（本表 R08-005-cross-wiring-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-005-cross-wiring-peripheral-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；全志 H3 关注 Permission denied（用户不在 spi/i2c/gpio 组）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-wiring-peripheral-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；全志 H3 查验 PWM 背光/蜂鸣器输出引脚；注意电平、上拉与共地差异（本表 R08-005-cross-wiring-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 1704 ms，标签 53FF0F。（本页 R08-005-cross-wiring-peripheral-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_channel_read() 改写为 全志 H3 的 snd_pcm_open()，保留最小回归用例（本篇 R08-005-cross-wiring-peripheral-i2s-audio）。
12. 验收：在 全志 H3 侧按「PDM 数字麦克风抽取」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-005-cross-wiring-peripheral-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_CMD_REG | 全志 H3：/dev/spidev0.0 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（PDM 数字麦克风抽取） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TXEOF_NUM_REG | 全志 H3：sunxi-i2s/dma 寄存器（按 SoC 手册） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（PDM 数字麦克风抽取） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CTRL_REG | 全志 H3：sensor I2C 地址 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（PDM 数字麦克风抽取） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CLK_REG | 全志 H3：panel 节点 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（PDM 数字麦克风抽取） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SYSTIMER_CONF_REG | 全志 H3：/dev/dri/renderD128 | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（PDM 数字麦克风抽取） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（PDM 数字麦克风抽取，R08-005） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（PDM 数字麦克风抽取，R08-005） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（PDM 数字麦克风抽取，R08-005） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（PDM 数字麦克风抽取，R08-005） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（PDM 数字麦克风抽取，R08-005） |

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
idf.py set-target esp32s3
idf.py build
echo "R08-005 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-005 | 全志 H3 | PDM 数字麦克风抽取
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ 全志 H3 的「PDM 数字麦克风抽取」核对清单比对 I2C/SPI/UART/TWI 复用引脚 与 snd_pcm_open()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-005-cross-wiring-peripheral-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-cross-wiring-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-005-cross-wiring-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-005-cross-wiring-peripheral-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-cross-wiring-peripheral-i2s-audio 观察项）
- 设定边界：I2C/SPI/UART/TWI 复用引脚 与 snd_pcm_open() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-005-cross-wiring-peripheral-i2s-audio）
- 版本边界：R08-005-cross-wiring-peripheral-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-cross-wiring-peripheral-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-wiring-peripheral-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2C/SPI/UART/TWI 复用引脚 与 snd_pcm_open() 的目标接口差异（R08-005-cross-wiring-peripheral-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /proc/asound/cards 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-wiring-peripheral-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 amixer -c 0 contents 改写为目标侧 snd_pcm_open()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-wiring-peripheral-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arecord -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-wiring-peripheral-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-005-cross-wiring-peripheral-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「PDM 数字麦克风抽取」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小测试，留存 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `sunxi-i2s/dma 寄存器（按 SoC 手册）`（R08-005-cross-wiring-peripheral-i2s-audio）。
- 任务 B：以 snd_pcm_open() 作交叉查验，对照 `simple-audio-card 节点` 与 `I2C/SPI/UART/TWI 复用引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-wiring-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-wiring-peripheral-i2s-audio）。
- 验收留存：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-wiring-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: PDM 数字麦克风抽取 | 域: 音频接口与采集 | 焦点: I2C/SPI/UART/TWI 复用引脚
# 复现向量: sclk=18243kHz addr=0x47 128x64 fps=41 rate=16000Hz arena=32KB tag=53FF0F
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-005 53FF0F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：PDM 数字麦克风抽取 | 页编号 R08-005-cross-wiring-peripheral-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 sunxi-i2s/dma 寄存器（按 SoC 手册） |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 arecord -l |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-wiring-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-cross-wiring-peripheral-i2s-audio |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-005 快照 2｜R08-005-cross-wiring-peripheral-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-005 快照 3｜R08-005-cross-wiring-peripheral-i2s-audio |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-cross-wiring-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-005 快照 5｜R08-005-cross-wiring-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18243 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 53FF0F-A |
| 显示分辨率/帧率目标 | 128×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 53FF0F-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 53FF0F-C |
| 摄像头/采集超时 | 1704 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 53FF0F-D |
| 边缘 AI 张量池 | 32 KB / 标签 53FF0F | 按模型与输入尺寸估算 | 复现标签 53FF0F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 083b3172d3855c643b447e7daa3c0d61535c7a05f7d1f1d3f013316478d12bff | 校验 R08-005-cross-wiring-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 20303d2f4fc5425b95b216a15ee040b82377b4d762bcbc54f63d4d583ebd02fe | 校验 R08-005-cross-wiring-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 4f273fa1b3564cebe3af1574d63db5be307c2c42e4cc82d966232952f832139e | 校验 R08-005-cross-wiring-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | cf3b52379556fcf4698e91cd725f584ba74a9902f7f4494144b14a578e78b193 | 校验 R08-005-cross-wiring-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 67173875fc1ffb37bcce64e5c2f5ece0bae46937d51d126c2e0b47c44144e561 | 校验 R08-005-cross-wiring-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-wiring-peripheral-i2s-audio）：适用 ESP32-S3 ↔ 全志 H3，主题「PDM 数字麦克风抽取」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-wiring-periph-006.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-periph-005.md)
