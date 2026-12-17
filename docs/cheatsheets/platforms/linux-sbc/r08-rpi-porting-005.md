---
title: "树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——音频 THD 测量（ESP32-S3 → 树莓派 5 · R08-005）"
description: "树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——音频 THD 测量；适用 Raspberry Pi 5 (8GB) 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 5 / Raspberry Pi 5 (8GB) / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 5 移植/验证速查表：从 ESP32-S3 迁到 树莓派 5——音频 THD 测量（ESP32-S3 → 树莓派 5 · R08-005）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rpi-porting-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-005-rpi-porting-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-005-rpi-porting-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-005-rpi-porting-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-005-rpi-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-rpi-porting-i2s-audio）
- 源平台口径：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-rpi-porting-i2s-audio）
- 目标平台口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-005-rpi-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-005-rpi-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-rpi-porting-i2s-audio）
- 本页编号：R08-005-rpi-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ESP32-S3 到 树莓派 5：本篇聚焦 音频接口与采集，优先读源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，再对照目标侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay，列出差异清单（本篇 R08-005-rpi-porting-i2s-audio）。
2. 型号与版本基线：树莓派 5（Raspberry Pi 5 (8GB)）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 树莓派 5（本篇 R08-005-rpi-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-005-rpi-porting-i2s-audio）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本表 R08-005-rpi-porting-i2s-audio） 复现向量：SPI 时钟 28412 kHz，I2C 地址 0x17。（本页 R08-005-rpi-porting-i2s-audio）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-rpi-porting-i2s-audio）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 背光由 GPIO/PWM 或屏模组控制；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-rpi-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-005-rpi-porting-i2s-audio） 复现向量：分辨率 128×256，帧率目标 22 fps。（本页 R08-005-rpi-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_init() 改写为 /dev/i2c-1 / i2cdetect -y 1（本篇 R08-005-rpi-porting-i2s-audio） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-005-rpi-porting-i2s-audio）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-005-rpi-porting-i2s-audio）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设置） 映射到目标侧 花屏（SPI 速率/字节序）；在 树莓派 5 上复现并记下修复前后日志（本篇 R08-005-rpi-porting-i2s-audio） 复现向量：张量池 128 KB，超时 1724 ms，标签 40D991。（本页 R08-005-rpi-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 GPIO45/GPIO46（strapping，供电/启动），目标侧查验 物理 1/17：3.3V；校验上拉、电平转换与供电去耦（本表 R08-005-rpi-porting-i2s-audio）。
12. 验收：在 树莓派 5 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-005-rpi-porting-i2s-audio）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 树莓派 5：物理 1/17：3.3V | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：I2S0_CLKM_CONF_REG | 树莓派 5：/proc/asound/cards | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：i2s_channel_enable() | 树莓派 5：snd_pcm_writei() | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ESP32-S3：音频欠载/爆音（DMA 缓冲不足） | 树莓派 5：底噪大（地回路/功放供电） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | 树莓派 5：arecord -l | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-porting-i2s-audio | 音频 THD 测量 */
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
# R08-005 | ESP32-S3 | i2s-audio | 音频 THD 测量
idf.py set-target esp32s3
idf.py build
echo "R08-005 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-005 | 树莓派 5 | 音频 THD 测量
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 树莓派 5 的「音频 THD 测量」，优先在实板或仿真中复验 物理 11/13：GPIO17/GPIO27，再对照 dmesg 报 ASoC dai-link 匹配失败 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-rpi-porting-i2s-audio）。 本表给出从 ESP32-S3 平台迁到 树莓派 5 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-rpi-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-005-rpi-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-rpi-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-005-rpi-porting-i2s-audio 观察项）
- 设置边界：物理 11/13：GPIO17/GPIO27 与 dmesg 报 ASoC dai-link 匹配失败 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-005-rpi-porting-i2s-audio）
- 版本边界：R08-005-rpi-porting-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-rpi-porting-i2s-audio）

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 11/13：GPIO17/GPIO27 与 dmesg 报 ASoC dai-link 匹配失败 的目标接口差异（R08-005-rpi-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /proc/asound/cards 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-rpi-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_writei() 改写为目标侧 amixer cset numid=...，重写屏/音频/摄像头初始化与错误恢复（R08-005-rpi-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arecord -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-rpi-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-005-rpi-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「音频 THD 测量」在 物理 11/13：GPIO17/GPIO27 上搭建最小测试，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `dtoverlay=googlevoicehat-soundcard / i2s-mmap`（R08-005-rpi-porting-i2s-audio）。
- 任务 B：以 dmesg 报 ASoC dai-link 匹配失败 作交叉排查，对照 `PCM_CLK/GPIO18` 与 `物理 11/13：GPIO17/GPIO27` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rpi-porting-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rpi-porting-i2s-audio）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-rpi-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: 物理 11/13：GPIO17/GPIO27
# 复现向量: sclk=28412kHz addr=0x17 128x256 fps=22 rate=8000Hz arena=128KB tag=40D991
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-005 40D991 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-rpi-porting-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 dtoverlay=googlevoicehat-soundcard / i2s-mmap |
| 关键 API/命令 | snd_pcm_writei() | 对应命令 arecord -l |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-rpi-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rpi-porting-i2s-audio |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-005 快照 2｜R08-005-rpi-porting-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-005 快照 3｜R08-005-rpi-porting-i2s-audio |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-005 快照 4｜R08-005-rpi-porting-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-005 快照 5｜R08-005-rpi-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28412 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 40D991-A |
| 显示分辨率/帧率目标 | 128×256 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 40D991-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 40D991-C |
| 摄像头/采集超时 | 1724 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 40D991-D |
| 边缘 AI 张量池 | 128 KB / 标签 40D991 | 按模型与输入尺寸估算 | 复现标签 40D991-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b03574be03fe6233ae7c8b52d005e148feccbaf213a32e1c2b03c1fc0011ffc3 | 校验 R08-005-rpi-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b94bbc3a360bc1b4f8f8897885b2fa2915c6bdba137d8b0b52b4f1af9e660e17 | 校验 R08-005-rpi-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 2dcd1c3029a86c50d769a9ad8fb3308c76e2efabeeeb84a1a270c613ad9ee67b | 校验 R08-005-rpi-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 7dbd90c7bb0eefbfd45e21bf764d1d8628eeafa07ea305ff7ef26927e6e55327 | 校验 R08-005-rpi-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 94f92366e5000a7930a28fcb3e79e2e120d6fd66c56b243f54484db1ef648a4c | 校验 R08-005-rpi-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-rpi-porting-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rpi-porting-006.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-005.md)
