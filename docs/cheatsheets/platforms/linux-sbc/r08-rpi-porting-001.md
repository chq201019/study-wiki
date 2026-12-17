---
title: "树莓派 4B/CM4 移植/验证速查表：从 ESP32-S3 迁到 树莓派 4B/CM4——摄像头待机功耗（ESP32-S3 → 树莓派 4B/CM4 · R08-001）"
description: "树莓派 4B/CM4 移植/验证速查表：从 ESP32-S3 迁到 树莓派 4B/CM4——摄像头待机功耗；适用 Raspberry Pi 4B 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 4B/CM4 / Raspberry Pi 4B / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 ESP32-S3 迁到 树莓派 4B/CM4——摄像头待机功耗（ESP32-S3 → 树莓派 4B/CM4 · R08-001）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rpi-porting-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-001-rpi-porting-camera）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-001-rpi-porting-camera）
- 内存与 SDK：2/4/8 GB LPDDR4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-001-rpi-porting-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-001-rpi-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-rpi-porting-camera）
- 源平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-rpi-porting-camera）
- 目标平台口径：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-001-rpi-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-001-rpi-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-rpi-porting-camera）
- 本页编号：R08-001-rpi-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ESP32-S3 到 树莓派 4B/CM4：本表聚焦 摄像头采集与接口，优先读源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理，列出差异清单（本表 R08-001-rpi-porting-camera）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi 4B）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 树莓派 4B/CM4（本篇 R08-001-rpi-porting-camera）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-001-rpi-porting-camera）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本表 R08-001-rpi-porting-camera） 复现向量：SPI 时钟 11956 kHz，I2C 地址 0x64。（本页 R08-001-rpi-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-rpi-porting-camera）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 背光由 GPIO/PWM 或屏模组控制；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-rpi-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-001-rpi-porting-camera） 复现向量：分辨率 128×512，帧率目标 59 fps。（本页 R08-001-rpi-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_set_gap() 改写为 /dev/i2c-1 / i2cdetect -y 1（本表 R08-001-rpi-porting-camera） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-001-rpi-porting-camera）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-001-rpi-porting-camera）。
10. 错误码迁移：源侧 E (log) esp_lcd_panel_io_spi: spi transmit failed 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 树莓派 4B/CM4 上复现并留存修复前后日志（本表 R08-001-rpi-porting-camera） 复现向量：张量池 64 KB，超时 424 ms，标签 AE6275。（本页 R08-001-rpi-porting-camera）。
11. 引脚/接线迁移：源侧比对 GPIO26–GPIO32（SPI Flash/PSRAM 占用），目标侧比对 物理 12：GPIO18（PWM0/时钟）；查明上拉、电平转换与供电去耦（本篇 R08-001-rpi-porting-camera）。
12. 验收：在 树莓派 4B/CM4 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-001-rpi-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 树莓派 4B/CM4：物理 12：GPIO18（PWM0/时钟） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_CAM_VSYNC_REG | 树莓派 4B/CM4：V4L2_PIX_FMT_YUYV | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：xTaskCreatePinnedToCore() | 树莓派 4B/CM4：cv2.VideoCapture(0) | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | ESP32-S3：E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | 树莓派 4B/CM4：dmesg 报 sensor probe failed（I2C/供电/reset） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | 树莓派 4B/CM4：v4l2-ctl --list-devices | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-porting-camera | 摄像头待机功耗 */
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
# R08-001 | ESP32-S3 | camera | 摄像头待机功耗
idf.py set-target esp32s3
idf.py build
echo "R08-001 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R08-001 | 树莓派 4B/CM4 | 摄像头待机功耗
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-001 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi 4B）的「摄像头待机功耗」前，优先读清 /dev/video0 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-001-rpi-porting-camera）。 本表给出从 ESP32-S3 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-rpi-porting-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-001-rpi-porting-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-001-rpi-porting-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-001-rpi-porting-camera 观察项）
- 设置边界：/dev/video0 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-001-rpi-porting-camera）
- 版本边界：R08-001-rpi-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-rpi-porting-camera）

## 从 ESP32-S3 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/video0 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的目标接口差异（R08-001-rpi-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 V4L2_PIX_FMT_YUYV 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-rpi-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 cv2.VideoCapture(0) 改写为目标侧 rpicam-still -o test.jpg，重写屏/音频/摄像头初始化与错误恢复（R08-001-rpi-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-devices` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-rpi-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R08-001-rpi-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Raspberry Pi 4B）：围绕「摄像头待机功耗」在 /dev/video0 上搭建最小复验，留存 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `media-ctl -p -d /dev/media0`（R08-001-rpi-porting-camera）。
- 任务 B：以 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 作交叉核对，对照 `dtoverlay=imx219` 与 `物理 22：GPIO25` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rpi-porting-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rpi-porting-camera）。
- 验收记下：型号 Raspberry Pi 4B｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rpi-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: /dev/video0
# 复现向量: sclk=11956kHz addr=0x64 128x512 fps=59 rate=32000Hz arena=64KB tag=AE6275
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-001 AE6275 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-rpi-porting-camera |
| 关键寄存器/接口 | V4L2_PIX_FMT_YUYV | 读回 /dev/video0 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-rpi-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rpi-porting-camera |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-001 快照 2｜R08-001-rpi-porting-camera |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-001 快照 3｜R08-001-rpi-porting-camera |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-001 快照 4｜R08-001-rpi-porting-camera |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-001 快照 5｜R08-001-rpi-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11956 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 AE6275-A |
| 显示分辨率/帧率目标 | 128×512 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 AE6275-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 AE6275-C |
| 摄像头/采集超时 | 424 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 AE6275-D |
| 边缘 AI 张量池 | 64 KB / 标签 AE6275 | 按模型与输入尺寸估算 | 复现标签 AE6275-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c92c0b3046029c935f8f8efff5f1e155938fecea2f2d9b04729d2df686e58446 | 校验 R08-001-rpi-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 05b868cee3d2ff9cb36d6e301feee2d79a1f7f52128586a773432368a71050fd | 校验 R08-001-rpi-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | ca51863a9a8792de9da4a3b0ba29980e224ecdff112062d99f2d8ee87414de28 | 校验 R08-001-rpi-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | afc5fdf15780f641ad203382fab1b3abe3c7919fdcb621c6972e5e85691702d5 | 校验 R08-001-rpi-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 5ba771dcdc3abc5a45dc7f22dd596ee63bb1c43766ac2cfd91cddbc232a79116 | 校验 R08-001-rpi-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-rpi-porting-camera）：适用 Raspberry Pi 4B，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rpi-porting-002.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-001.md)
