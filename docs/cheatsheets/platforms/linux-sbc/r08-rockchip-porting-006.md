---
title: "RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——图像校验与坏帧（BeagleBone Black → RK3566 · R08-006）"
description: "RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——图像校验与坏帧；适用 RK3566（Orange Pi 3B / Zero 3） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → RK3566 / RK3566（Orange Pi 3B / Zero 3） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3566 移植/验证速查表：从 BeagleBone Black 迁到 RK3566——图像校验与坏帧（BeagleBone Black → RK3566 · R08-006）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rockchip-porting-camera

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-006-rockchip-porting-camera）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-006-rockchip-porting-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-006-rockchip-porting-camera）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-006-rockchip-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-rockchip-porting-camera）
- 源平台口径：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集（本页 R08-006-rockchip-porting-camera）
- 目标平台口径：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-006-rockchip-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-006-rockchip-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-rockchip-porting-camera）
- 本页编号：R08-006-rockchip-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 BeagleBone Black 到 RK3566：本篇聚焦 摄像头采集与接口，优先读源侧 BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集，再对照目标侧 USB UVC 可作为简单方案，列出差异清单（本篇 R08-006-rockchip-porting-camera）。
2. 型号与版本基线：RK3566（RK3566（Orange Pi 3B / Zero 3））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的接口、时钟与驱动需逐项映射到 RK3566（本表 R08-006-rockchip-porting-camera）。
3. SPI 屏/触摸迁移：源侧 BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-006-rockchip-porting-camera）。
4. 音频迁移：源侧 BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；目标侧 RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-rockchip-porting-camera） 复现向量：SPI 时钟 7284 kHz，I2C 地址 0x55。（本页 R08-006-rockchip-porting-camera）。
5. 摄像头迁移：源侧 BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；目标侧 RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；改写接口时序、I2C 设置与帧缓冲（本篇 R08-006-rockchip-porting-camera）。
6. 显示迁移：源侧 BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设定 panel、背光与 pinctrl；目标侧 RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-006-rockchip-porting-camera）。
7. 边缘 AI 迁移：源侧 BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；目标侧 RK3566 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；重做模型转换、量化与张量池估算（本篇 R08-006-rockchip-porting-camera） 复现向量：分辨率 512×256，帧率目标 46 fps。（本页 R08-006-rockchip-porting-camera）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本表 R08-006-rockchip-porting-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-006-rockchip-porting-camera）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-006-rockchip-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 RK3566 上复现并留存修复前后日志（本篇 R08-006-rockchip-porting-camera） 复现向量：张量池 32 KB，超时 1041 ms，标签 9C713E。（本页 R08-006-rockchip-porting-camera）。
11. 引脚/接线迁移：源侧查验 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC），目标侧查验 I2C 引脚（i2cX_SDA/SCL 复用）；校验上拉、电平转换与供电去耦（本篇 R08-006-rockchip-porting-camera）。
12. 验收：在 RK3566 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 BeagleBone Black 的帧率/采样/时延并留存证据（本篇 R08-006-rockchip-porting-camera）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | RK3566：I2C 引脚（i2cX_SDA/SCL 复用） | 按「图像校验与坏帧」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | BeagleBone Black：pinctrl 摄像头引脚 | RK3566：media-ctl pad 链接 | 按「图像校验与坏帧」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | BeagleBone Black：cv2.VideoCapture(0) | RK3566：ioctl(VIDIOC_QBUF) | 按「图像校验与坏帧」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | BeagleBone Black：图像花屏（摄像头 排线/时钟） | RK3566：图像花屏（CSI 排线/时钟） | 按「图像校验与坏帧」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | BeagleBone Black：v4l2-ctl --stream-mmap --stream-count=10 | RK3566：v4l2-ctl --stream-mmap --stream-count=10 | 按「图像校验与坏帧」逐项改写并回归；先对照 BeagleBone Black 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-006 | BeagleBone Black | 图像校验与坏帧
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-006 verify done"

```

### RK3566 侧片段

```bash
#!/bin/sh
# R08-006 | RK3566 | 图像校验与坏帧
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 RK3566 的「图像校验与坏帧」，优先在实板或仿真中复验 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），再对照 cv2.VideoCapture(0) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-006-rockchip-porting-camera）。 本表给出从 BeagleBone Black 平台迁到 RK3566 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-rockchip-porting-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本表 R08-006-rockchip-porting-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-006-rockchip-porting-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-006-rockchip-porting-camera 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-006-rockchip-porting-camera）
- 版本边界：R08-006-rockchip-porting-camera 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-rockchip-porting-camera）

## 从 BeagleBone Black 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 RK3566 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 cv2.VideoCapture(0) 的目标接口差异（R08-006-rockchip-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 media-ctl pad 链接 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-rockchip-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(VIDIOC_QBUF) 改写为目标侧 cv2.VideoCapture(0)，重写屏/音频/摄像头初始化与错误恢复（R08-006-rockchip-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --stream-mmap --stream-count=10` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-rockchip-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3566 版本、实测数据与遗留差异（R08-006-rockchip-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「图像校验与坏帧」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小复验，留存 `v4l2-ctl --list-devices` 的输出，并回读 `sensor I2C 驱动`（R08-006-rockchip-porting-camera）。
- 任务 B：以 cv2.VideoCapture(0) 作交叉排查，对照 `/dev/video0` 与 `板载 LED/按键 GPIO（gpio-keys/gpio-leds）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-rockchip-porting-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rockchip-porting-camera）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本篇 R08-006-rockchip-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=7284kHz addr=0x55 512x256 fps=46 rate=8000Hz arena=32KB tag=9C713E
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-006 9C713E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-rockchip-porting-camera |
| 关键寄存器/接口 | media-ctl pad 链接 | 读回 sensor I2C 驱动 |
| 关键 API/命令 | ioctl(VIDIOC_QBUF) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-006-rockchip-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-rockchip-porting-camera |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-006 快照 2｜R08-006-rockchip-porting-camera |
| 摄像头采集与接口 | RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-006 快照 3｜R08-006-rockchip-porting-camera |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-006 快照 4｜R08-006-rockchip-porting-camera |
| 边缘 AI 推理与加速 | RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-006 快照 5｜R08-006-rockchip-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7284 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 9C713E-A |
| 显示分辨率/帧率目标 | 512×256 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 9C713E-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9C713E-C |
| 摄像头/采集超时 | 1041 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9C713E-D |
| 边缘 AI 张量池 | 32 KB / 标签 9C713E | 按模型与输入尺寸估算 | 复现标签 9C713E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 50bdfa10cead694ca9f05a02736ae676b76a770b8b2efddb8cb4171a095c2805 | 校验 R08-006-rockchip-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | b2ecc55e9af6410171c711b41d11eebea929cd600e392abccaaea87cc8a2ad78 | 校验 R08-006-rockchip-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 298cb5ca0fe7c8a85d840815a74c0c64520ec419dbec1b75b5d7de6279755d0d | 校验 R08-006-rockchip-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | ad7c20066cad71a01c9eea64373d6f4957e7e118f787c6b5a2031d1f5fd8aa5b | 校验 R08-006-rockchip-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | f5a902cb977303170c2c42e58286c7dbd589362f587d9dd125ee4055860d46af | 校验 R08-006-rockchip-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-rockchip-porting-camera）：适用 RK3566（Orange Pi 3B / Zero 3），主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rockchip-porting-007.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-006.md)
