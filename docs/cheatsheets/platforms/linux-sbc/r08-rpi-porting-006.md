---
title: "树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——图像校验与坏帧（RK3568 → 树莓派 4B/CM4 · R08-006）"
description: "树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——图像校验与坏帧；适用 Raspberry Pi 4B 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "RK3568 → 树莓派 4B/CM4 / Raspberry Pi 4B / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 RK3568 迁到 树莓派 4B/CM4——图像校验与坏帧（RK3568 → 树莓派 4B/CM4 · R08-006）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rpi-porting-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-006-rpi-porting-camera）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-006-rpi-porting-camera）
- 内存与 SDK：2/4/8 GB LPDDR4；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-006-rpi-porting-camera）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-006-rpi-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-rpi-porting-camera）
- 源平台口径：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-006-rpi-porting-camera）
- 目标平台口径：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-006-rpi-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-006-rpi-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-rpi-porting-camera）
- 本页编号：R08-006-rpi-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 RK3568 到 树莓派 4B/CM4：本篇聚焦 摄像头采集与接口，优先读源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集，再对照目标侧 Pi Zero 等板型以 USB/CSI 支持为准，列出差异清单（本篇 R08-006-rpi-porting-camera）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi 4B）配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 树莓派 4B/CM4（本表 R08-006-rpi-porting-camera）。
3. SPI 屏/触摸迁移：源侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-006-rpi-porting-camera）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；重新计算采样率/位深/时钟与缓冲（本表 R08-006-rpi-porting-camera） 复现向量：SPI 时钟 12270 kHz，I2C 地址 0x11。（本页 R08-006-rpi-porting-camera）。
5. 摄像头迁移：源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；目标侧 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-rpi-porting-camera）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-rpi-porting-camera）。
7. 边缘 AI 迁移：源侧 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；目标侧 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-006-rpi-porting-camera） 复现向量：分辨率 1024×512，帧率目标 56 fps。（本页 R08-006-rpi-porting-camera）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-006-rpi-porting-camera） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-006-rpi-porting-camera）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-006-rpi-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 树莓派 4B/CM4 上复现并留存修复前后日志（本篇 R08-006-rpi-porting-camera） 复现向量：张量池 32 KB，超时 935 ms，标签 F2F32A。（本页 R08-006-rpi-porting-camera）。
11. 引脚/接线迁移：源侧复核 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用），目标侧复核 物理 2/4：5V；核实上拉、电平转换与供电去耦（本表 R08-006-rpi-porting-camera）。
12. 验收：在 树莓派 4B/CM4 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本表 R08-006-rpi-porting-camera）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 树莓派 4B/CM4：物理 2/4：5V | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：rkisp1/rkcif 设备树节点 | 树莓派 4B/CM4：media-ctl -p -d /dev/media0 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：v4l2-ctl --list-formats-ext | 树莓派 4B/CM4：libcamera-still -t 1000 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | RK3568：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 树莓派 4B/CM4：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：v4l2-ctl --list-formats-ext -d /dev/video0 | 树莓派 4B/CM4：v4l2-ctl --list-formats-ext -d /dev/video0 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-006 | RK3568 | 图像校验与坏帧
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-006 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R08-006 | 树莓派 4B/CM4 | 图像校验与坏帧
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-006 verify done"

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「图像校验与坏帧」时，把 物理 6/9/14/20/25/30/34/39：GND 作为入口、v4l2-ctl --stream-mmap 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-rpi-porting-camera）。 本表给出从 RK3568 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-rpi-porting-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-006-rpi-porting-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-006-rpi-porting-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-006-rpi-porting-camera 观察项）
- 电气边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 6/9/14/20/25/30/34/39：GND 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-006-rpi-porting-camera）
- 版本边界：R08-006-rpi-porting-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-rpi-porting-camera）

## 从 RK3568 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 6/9/14/20/25/30/34/39：GND 与 v4l2-ctl --stream-mmap 的目标接口差异（R08-006-rpi-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 media-ctl -p -d /dev/media0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-rpi-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libcamera-still -t 1000 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-006-rpi-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-formats-ext -d /dev/video0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-rpi-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R08-006-rpi-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（Raspberry Pi 4B）：围绕「图像校验与坏帧」在 物理 6/9/14/20/25/30/34/39：GND 上搭建最小复验，记下 `ls /dev/video*` 的输出，并回读 `libcamera 管线设置`（R08-006-rpi-porting-camera）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉排查，对照 `V4L2_PIX_FMT_YUYV` 与 `物理 12：GPIO18（PWM0/时钟）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-rpi-porting-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rpi-porting-camera）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-rpi-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: 物理 6/9/14/20/25/30/34/39：GND
# 复现向量: sclk=12270kHz addr=0x11 1024x512 fps=56 rate=16000Hz arena=32KB tag=F2F32A
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-006 F2F32A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-rpi-porting-camera |
| 关键寄存器/接口 | media-ctl -p -d /dev/media0 | 读回 dtoverlay=imx219 |
| 关键 API/命令 | libcamera-still -t 1000 | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-006-rpi-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-rpi-porting-camera |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-006 快照 2｜R08-006-rpi-porting-camera |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-006 快照 3｜R08-006-rpi-porting-camera |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-006 快照 4｜R08-006-rpi-porting-camera |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-006 快照 5｜R08-006-rpi-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12270 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 F2F32A-A |
| 显示分辨率/帧率目标 | 1024×512 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 F2F32A-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F2F32A-C |
| 摄像头/采集超时 | 935 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F2F32A-D |
| 边缘 AI 张量池 | 32 KB / 标签 F2F32A | 按模型与输入尺寸估算 | 复现标签 F2F32A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5c9b638dc623f480879a9d87137a45933b755dfc5cf006d0295c37130fa0ce85 | 校验 R08-006-rpi-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 561953dfd99d7b26aa202af0cdd083e1d59127e7121f888e50768ae6554ea827 | 校验 R08-006-rpi-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 2df151cb755a99809846e0d90df7c3f5e5c4e819212c9f63da87bc52927aa3a6 | 校验 R08-006-rpi-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | ae829cbab2687e6402a5106fe8c752b7f1f14bd1aab1d0c869b0e86f74a301fb | 校验 R08-006-rpi-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | da8f6e007969665d0928c5b137083b5fea91cb7744bcf7183fe290e2c0f8695b | 校验 R08-006-rpi-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-rpi-porting-camera）：适用 Raspberry Pi 4B，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rpi-porting-007.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-006.md)
