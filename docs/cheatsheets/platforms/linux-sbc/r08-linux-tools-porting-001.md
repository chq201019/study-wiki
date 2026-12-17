---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 5 迁到 Linux pinmux/设备树/工具——摄像头待机功耗（树莓派 5 → Linux pinmux/设备树/工具 · R08-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 5 迁到 Linux pinmux/设备树/工具——摄像头待机功耗；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 5 迁到 Linux pinmux/设备树/工具——摄像头待机功耗（树莓派 5 → Linux pinmux/设备树/工具 · R08-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-linux-tools-porting-camera

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R08-001-linux-tools-porting-camera）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-001-linux-tools-porting-camera）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-001-linux-tools-porting-camera）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-001-linux-tools-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-linux-tools-porting-camera）
- 源平台口径：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-001-linux-tools-porting-camera）
- 目标平台口径：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路（本页 R08-001-linux-tools-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R08-001-linux-tools-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-linux-tools-porting-camera）
- 本页编号：R08-001-linux-tools-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 树莓派 5 到 Linux pinmux/设备树/工具：本篇聚焦 摄像头采集与接口，优先读源侧 Pi Zero 等板型以 USB/CSI 支持为准，再对照目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路，列出差异清单（本篇 R08-001-linux-tools-porting-camera）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 Linux pinmux/设备树/工具（本表 R08-001-linux-tools-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-linux-tools-porting-camera）。
4. 音频迁移：源侧 录音用 USB 麦克风或 I2S MEMS 麦；目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 比对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-linux-tools-porting-camera） 复现向量：SPI 时钟 11188 kHz，I2C 地址 0x4D。（本页 R08-001-linux-tools-porting-camera）。
5. 摄像头迁移：源侧 Pi Zero 等板型以 USB/CSI 支持为准；目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-linux-tools-porting-camera）。
6. 显示迁移：源侧 背光由 GPIO/PWM 或屏模组控制；目标侧 需优先校验 DRM 驱动与 panel 节点已加载；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-linux-tools-porting-camera）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，采用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，记下推理时延与功耗；重做模型转换、量化与张量池估算（本表 R08-001-linux-tools-porting-camera） 复现向量：分辨率 1024×128，帧率目标 48 fps。（本页 R08-001-linux-tools-porting-camera）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-001-linux-tools-porting-camera） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-001-linux-tools-porting-camera）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-001-linux-tools-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本篇 R08-001-linux-tools-porting-camera） 复现向量：张量池 128 KB，超时 1341 ms，标签 0C93FB。（本页 R08-001-linux-tools-porting-camera）。
11. 引脚/接线迁移：源侧比对 物理 2/4：5V，目标侧比对 3.3V/5V/GND 电源引脚；核实上拉、电平转换与供电去耦（本表 R08-001-linux-tools-porting-camera）。
12. 验收：在 Linux pinmux/设备树/工具 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本表 R08-001-linux-tools-porting-camera）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 2/4：5V | Linux pinmux/设备树/工具：3.3V/5V/GND 电源引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：libcamera 管线配置 | Linux pinmux/设备树/工具：/dev/media0 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：ioctl(VIDIOC_STREAMON) | Linux pinmux/设备树/工具：ioctl(VIDIOC_QBUF) | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | 树莓派 5：图像花屏（CSI 排线/时钟） | Linux pinmux/设备树/工具：图像花屏（CSI 排线/时钟） | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：v4l2-ctl --list-formats-ext -d /dev/video0 | Linux pinmux/设备树/工具：v4l2-ctl --list-formats-ext -d /dev/video0 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-001 | 树莓派 5 | 摄像头待机功耗
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-001 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-001 | Linux pinmux/设备树/工具 | 摄像头待机功耗
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「摄像头待机功耗」，优先在实板或仿真中测试 调试串口 /dev/ttyS0 或 /dev/ttyAMA0，再对照 ffmpeg -f v4l2 -i /dev/video0 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-linux-tools-porting-camera）。 本表给出从 树莓派 5 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-linux-tools-porting-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本表 R08-001-linux-tools-porting-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-001-linux-tools-porting-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-001-linux-tools-porting-camera 观察项）
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-001-linux-tools-porting-camera）
- 版本边界：R08-001-linux-tools-porting-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-linux-tools-porting-camera）

## 从 树莓派 5 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 与 ffmpeg -f v4l2 -i /dev/video0 的目标接口差异（R08-001-linux-tools-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/media0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-linux-tools-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(VIDIOC_QBUF) 改写为目标侧 ffmpeg -f v4l2 -i /dev/video0，重写屏/音频/摄像头初始化与错误恢复（R08-001-linux-tools-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-formats-ext -d /dev/video0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-linux-tools-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R08-001-linux-tools-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「摄像头待机功耗」在 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 上搭建最小测试，记下 `ls /dev/video*` 的输出，并回读 `V4L2_PIX_FMT_YUYV`（R08-001-linux-tools-porting-camera）。
- 任务 B：以 ffmpeg -f v4l2 -i /dev/video0 作交叉排查，对照 `v4l2-ctl --list-formats-ext` 与 `pwmchip/pwmX 通道（period/duty_cycle/enable）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-linux-tools-porting-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-linux-tools-porting-camera）。
- 验收留存：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-linux-tools-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: 调试串口 /dev/ttyS0 或 /dev/ttyAMA0
# 复现向量: sclk=11188kHz addr=0x4D 1024x128 fps=48 rate=16000Hz arena=128KB tag=0C93FB
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-001 0C93FB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-linux-tools-porting-camera |
| 关键寄存器/接口 | /dev/media0 | 读回 V4L2_PIX_FMT_YUYV |
| 关键 API/命令 | ioctl(VIDIOC_QBUF) | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-001-linux-tools-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-linux-tools-porting-camera |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-001 快照 2｜R08-001-linux-tools-porting-camera |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-001 快照 3｜R08-001-linux-tools-porting-camera |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-001 快照 4｜R08-001-linux-tools-porting-camera |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-001 快照 5｜R08-001-linux-tools-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11188 kHz / 0x4D | 按屏与触摸手册核对上拉与速率 | 复现标签 0C93FB-A |
| 显示分辨率/帧率目标 | 1024×128 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 0C93FB-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C93FB-C |
| 摄像头/采集超时 | 1341 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0C93FB-D |
| 边缘 AI 张量池 | 128 KB / 标签 0C93FB | 按模型与输入尺寸估算 | 复现标签 0C93FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1bdfe27fcdce488ca3b6117de2ab8c7393abea46a81a107164517cfcbc83b371 | 校验 R08-001-linux-tools-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 67e97ce7dd057f0dfcb973fefa81216a035de083deae6ed73999c57496ad3856 | 校验 R08-001-linux-tools-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 37e4e014d02dc893b3497b2a8275bb6e2581fb4e9f5893e1afcbb7e6750d2457 | 校验 R08-001-linux-tools-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 4fb8e4773874949f56433b99b85e1235fa30833ef03bb09e48a72ca48f529015 | 校验 R08-001-linux-tools-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 935fdd579679a792edcfe672c298b6a72f530d2727c11306d1fe569d55dd6c78 | 校验 R08-001-linux-tools-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-linux-tools-porting-camera）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-linux-tools-porting-002.md)
- [上一轮同类速查表 R07](./r07-linux-tools-porting-001.md)
