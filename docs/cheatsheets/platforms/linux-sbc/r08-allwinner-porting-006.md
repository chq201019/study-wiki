---
title: "全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——图像校验与坏帧（RK3568 → 全志 H6 · R08-006）"
description: "全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——图像校验与坏帧；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → 全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——图像校验与坏帧（RK3568 → 全志 H6 · R08-006）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-allwinner-porting-camera

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-006-allwinner-porting-camera）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-006-allwinner-porting-camera）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-allwinner-porting-camera）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-allwinner-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-allwinner-porting-camera）
- 源平台口径：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-006-allwinner-porting-camera）
- 目标平台口径：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-006-allwinner-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-006-allwinner-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-allwinner-porting-camera）
- 本页编号：R08-006-allwinner-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 RK3568 到 全志 H6：本表聚焦 摄像头采集与接口，首先读源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集，再对照目标侧 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放，列出差异清单（本表 R08-006-allwinner-porting-camera）。
2. 型号与版本基线：全志 H6（Allwinner H6（Orange Pi 3/One Plus））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 全志 H6（本表 R08-006-allwinner-porting-camera）。
3. SPI 屏/触摸迁移：源侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-006-allwinner-porting-camera）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-allwinner-porting-camera） 复现向量：SPI 时钟 19803 kHz，I2C 地址 0x33。（本页 R08-006-allwinner-porting-camera）。
5. 摄像头迁移：源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；目标侧 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；改写接口时序、I2C 设置与帧缓冲（本篇 R08-006-allwinner-porting-camera）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-allwinner-porting-camera）。
7. 边缘 AI 迁移：源侧 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；目标侧 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本表 R08-006-allwinner-porting-camera） 复现向量：分辨率 512×256，帧率目标 13 fps。（本页 R08-006-allwinner-porting-camera）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本篇 R08-006-allwinner-porting-camera） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-006-allwinner-porting-camera）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-006-allwinner-porting-camera）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 全志 H6 上复现并记下修复前后日志（本表 R08-006-allwinner-porting-camera） 复现向量：张量池 128 KB，超时 287 ms，标签 1B1F3D。（本页 R08-006-allwinner-porting-camera）。
11. 引脚/接线迁移：源侧查验 调试串口 UART2（通常 1500000 8N1），目标侧查验 全志 H6 3.3V/GND 电源与去耦；查明上拉、电平转换与供电去耦（本篇 R08-006-allwinner-porting-camera）。
12. 验收：在 全志 H6 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本表 R08-006-allwinner-porting-camera）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 全志 H6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：调试串口 UART2（通常 1500000 8N1） | 全志 H6：全志 H6 3.3V/GND 电源与去耦 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：V4L2_PIX_FMT_NV12 | 全志 H6：sensor I2C 地址 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：cv2.VideoCapture(0) | 全志 H6：fswebcam test.jpg | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | RK3568：dmesg 报 sensor probe failed（I2C/供电/reset） | 全志 H6：dmesg 报 sensor probe failed（I2C/供电/reset） | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：media-ctl -p -d /dev/media0 | 全志 H6：media-ctl -p -d /dev/media0 | 按「图像校验与坏帧」逐项改写并回归；先对照 RK3568 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-006 | RK3568 | 图像校验与坏帧
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-006 verify done"

```

### 全志 H6 侧片段

```bash
#!/bin/sh
# R08-006 | 全志 H6 | 图像校验与坏帧
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-006 verify done"

```

## 使用与核验建议

联调 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「图像校验与坏帧」前，优先读清 GPIO 扩展与电平转换引脚 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-006-allwinner-porting-camera）。 本表给出从 RK3568 平台迁到 全志 H6 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-allwinner-porting-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-006-allwinner-porting-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-006-allwinner-porting-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-006-allwinner-porting-camera 观察项）
- 设定边界：GPIO 扩展与电平转换引脚 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3568 TRM 对照复位值与保留位（本篇 R08-006-allwinner-porting-camera）
- 版本边界：R08-006-allwinner-porting-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-allwinner-porting-camera）

## 从 RK3568 平台迁到 全志 H6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 全志 H6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 扩展与电平转换引脚 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的目标接口差异（R08-006-allwinner-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 sensor I2C 地址 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-allwinner-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 fswebcam test.jpg 改写为目标侧 v4l2-ctl --list-devices，重写屏/音频/摄像头初始化与错误恢复（R08-006-allwinner-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `media-ctl -p -d /dev/media0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-allwinner-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H6 版本、实测数据与遗留差异（R08-006-allwinner-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「图像校验与坏帧」在 GPIO 扩展与电平转换引脚 上搭建最小复验，记下 `dmesg / grep -iE 'camera/sensor/csi'` 的输出，并回读 `pinctrl 摄像头/CCI 引脚`（R08-006-allwinner-porting-camera）。
- 任务 B：以 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 作交叉排查，对照 `设备树 camera 节点` 与 `ADC/麦克风输入引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-allwinner-porting-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-formats-ext -d /dev/video0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-allwinner-porting-camera）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-allwinner-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: GPIO 扩展与电平转换引脚
# 复现向量: sclk=19803kHz addr=0x33 512x256 fps=13 rate=44100Hz arena=128KB tag=1B1F3D
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo 'verify R08-006 1B1F3D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-allwinner-porting-camera |
| 关键寄存器/接口 | sensor I2C 地址 | 读回 pinctrl 摄像头/CCI 引脚 |
| 关键 API/命令 | fswebcam test.jpg | 对应命令 media-ctl -p -d /dev/media0 |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-006-allwinner-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-allwinner-porting-camera |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-allwinner-porting-camera |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-allwinner-porting-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-allwinner-porting-camera |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-allwinner-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19803 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 1B1F3D-A |
| 显示分辨率/帧率目标 | 512×256 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 1B1F3D-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1B1F3D-C |
| 摄像头/采集超时 | 287 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1B1F3D-D |
| 边缘 AI 张量池 | 128 KB / 标签 1B1F3D | 按模型与输入尺寸估算 | 复现标签 1B1F3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11198c4ac4ff4fc9788d296da724ecad61370cd9eef54024368184de1e066ad2 | 校验 R08-006-allwinner-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 0f574f2979c3dc0349cba09cab4e5c199925cd631e0fd3f3e4b9c11b40d076e0 | 校验 R08-006-allwinner-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | ec143313a7eeab83e565dc45636767cc1888ceab97a4b6f414114aab447b94a9 | 校验 R08-006-allwinner-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | ab9accec21effd0bb69a947b28329f8a9a59e621f8dfccbb25e58c722d037bc4 | 校验 R08-006-allwinner-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 6ca0a988a4bb24897c8f66628f792765d6e0456e116de424355c0387e1413929 | 校验 R08-006-allwinner-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-allwinner-porting-camera）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-allwinner-porting-007.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-006.md)
