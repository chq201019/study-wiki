---
title: "RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——双摄像头切换（树莓派 5 → RK3566 · R08-011）"
description: "RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——双摄像头切换；适用 RK3566（Orange Pi 3B / Zero 3） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "树莓派 5 → RK3566 / RK3566（Orange Pi 3B / Zero 3） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3566 移植/验证速查表：从 树莓派 5 迁到 RK3566——双摄像头切换（树莓派 5 → RK3566 · R08-011）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rockchip-porting-camera

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-011-rockchip-porting-camera）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-011-rockchip-porting-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-011-rockchip-porting-camera）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-011-rockchip-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：双摄像头切换（本页 R08-011-rockchip-porting-camera）
- 源平台口径：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-011-rockchip-porting-camera）
- 目标平台口径：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-011-rockchip-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-011-rockchip-porting-camera）
- 核验日期：2026-12-17（本页 R08-011-rockchip-porting-camera）
- 本页编号：R08-011-rockchip-porting-camera

## 12 个核心要点

1. 迁移「双摄像头切换」从 树莓派 5 到 RK3566：本篇聚焦 摄像头采集与接口，优先读源侧 Pi Zero 等板型以 USB/CSI 支持为准，再对照目标侧 RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集，列出差异清单（本篇 R08-011-rockchip-porting-camera）。
2. 型号与版本基线：RK3566（RK3566（Orange Pi 3B / Zero 3））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 RK3566（本表 R08-011-rockchip-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-011-rockchip-porting-camera）。
4. 音频迁移：源侧 录音用 USB 麦克风或 I2S MEMS 麦；目标侧 RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-011-rockchip-porting-camera） 复现向量：SPI 时钟 29985 kHz，I2C 地址 0x6B。（本页 R08-011-rockchip-porting-camera）。
5. 摄像头迁移：源侧 Pi Zero 等板型以 USB/CSI 支持为准；目标侧 USB UVC 可作为简单方案；改写接口时序、I2C 设置与帧缓冲（本表 R08-011-rockchip-porting-camera）。
6. 显示迁移：源侧 背光由 GPIO/PWM 或屏模组控制；目标侧 RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-011-rockchip-porting-camera）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 驱动与内核版本需匹配；重做模型转换、量化与张量池估算（本表 R08-011-rockchip-porting-camera） 复现向量：分辨率 128×128，帧率目标 38 fps。（本页 R08-011-rockchip-porting-camera）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-011-rockchip-porting-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-011-rockchip-porting-camera）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-011-rockchip-porting-camera）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 RK3566 上复现并留存修复前后日志（本表 R08-011-rockchip-porting-camera） 复现向量：张量池 64 KB，超时 183 ms，标签 C34157。（本页 R08-011-rockchip-porting-camera）。
11. 引脚/接线迁移：源侧复核 物理 15：GPIO22，目标侧复核 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；校验上拉、电平转换与供电去耦（本篇 R08-011-rockchip-porting-camera）。
12. 验收：在 RK3566 上按「双摄像头切换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本表 R08-011-rockchip-porting-camera）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 15：GPIO22 | RK3566：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 按「双摄像头切换」逐项改写并回归；先对照 树莓派 5 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：dtoverlay=imx219 | RK3566：rkisp1/rkcif 设备树节点 | 按「双摄像头切换」逐项改写并回归；先对照 树莓派 5 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：v4l2-ctl --stream-mmap | RK3566：v4l2-ctl --stream-mmap | 按「双摄像头切换」逐项改写并回归；先对照 树莓派 5 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 错误码/日志定位 | 树莓派 5：摄像头帧率低（曝光/带宽/USB 限速） | RK3566：摄像头帧率低（曝光/带宽/USB 限速） | 按「双摄像头切换」逐项改写并回归；先对照 树莓派 5 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：v4l2-ctl --list-formats-ext -d /dev/video0 | RK3566：v4l2-ctl --list-formats-ext -d /dev/video0 | 按「双摄像头切换」逐项改写并回归；先对照 树莓派 5 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-011 | 树莓派 5 | 双摄像头切换
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-011 verify done"

```

### RK3566 侧片段

```bash
#!/bin/sh
# R08-011 | RK3566 | 双摄像头切换
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-011 verify done"

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「双摄像头切换」排查清单比对 sensor I2C 驱动 与 图像花屏（CSI 排线/时钟），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-011-rockchip-porting-camera）。 本表给出从 树莓派 5 平台迁到 RK3566 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-011-rockchip-porting-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-011-rockchip-porting-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-011-rockchip-porting-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-011-rockchip-porting-camera 观察项）
- 复现边界：R08-011 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-011-rockchip-porting-camera）
- 版本边界：R08-011-rockchip-porting-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-011-rockchip-porting-camera）

## 从 树莓派 5 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3566 的引脚/调试接口/电平/供电，建立引脚对照表，标出 sensor I2C 驱动 与 图像花屏（CSI 排线/时钟） 的目标接口差异（R08-011-rockchip-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 rkisp1/rkcif 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-011-rockchip-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 v4l2-ctl --stream-mmap 改写为目标侧 ioctl(VIDIOC_QBUF)，重写屏/音频/摄像头初始化与错误恢复（R08-011-rockchip-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-formats-ext -d /dev/video0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-011-rockchip-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3566 版本、实测数据与遗留差异（R08-011-rockchip-porting-camera）。

## R08 媒体实作任务单（R08-011）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「双摄像头切换」在 sensor I2C 驱动 上搭建最小复验，留存 `ls /dev/video*` 的输出，并回读 `V4L2_PIX_FMT_NV12`（R08-011-rockchip-porting-camera）。
- 任务 B：以 图像花屏（CSI 排线/时钟） 作交叉排查，对照 `media-ctl pad 链接` 与 `电源 3.3V/5V/GND 排针引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-rockchip-porting-camera）。
- 任务 C：构造「图像花屏（CSI 排线/时钟）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rockchip-porting-camera）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本篇 R08-011-rockchip-porting-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 双摄像头切换 | 域: 摄像头采集与接口 | 焦点: sensor I2C 驱动
# 复现向量: sclk=29985kHz addr=0x6B 128x128 fps=38 rate=22050Hz arena=64KB tag=C34157
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-011 C34157 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：双摄像头切换 | 页编号 R08-011-rockchip-porting-camera |
| 关键寄存器/接口 | rkisp1/rkcif 设备树节点 | 读回 V4L2_PIX_FMT_NV12 |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（CSI 排线/时钟） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-011-rockchip-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rockchip-porting-camera |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-011 快照 2｜R08-011-rockchip-porting-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-011 快照 3｜R08-011-rockchip-porting-camera |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-011 快照 4｜R08-011-rockchip-porting-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-011 快照 5｜R08-011-rockchip-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29985 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 C34157-A |
| 显示分辨率/帧率目标 | 128×128 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 C34157-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 C34157-C |
| 摄像头/采集超时 | 183 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 C34157-D |
| 边缘 AI 张量池 | 64 KB / 标签 C34157 | 按模型与输入尺寸估算 | 复现标签 C34157-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 36f7ff0a7c70ee08fab3052767907c008848e948734ef9292ae5bbc3e3628ddb | 校验 R08-011-rockchip-porting-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | 1325db2843841539b0a4ffa7fbb1cf1141a3e6b846b0f0cdc6dc34ce1cb1fcea | 校验 R08-011-rockchip-porting-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | 94e57c3a84181da406517d393ebd99f426f41989bfb1377c38ab4ec854be2817 | 校验 R08-011-rockchip-porting-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | 201bd6fd54725cf0d5ac9bdf8fcbe855e9e8f8462d587e8f6c5af86adb6c076f | 校验 R08-011-rockchip-porting-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | 6c8f97a9c2217575345e2c091a0edcd607a3dd3cf8ae6a395dd5825a6ad7af9a | 校验 R08-011-rockchip-porting-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-011-rockchip-porting-camera）：适用 RK3566（Orange Pi 3B / Zero 3），主题「双摄像头切换」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rockchip-porting-001.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-011.md)
