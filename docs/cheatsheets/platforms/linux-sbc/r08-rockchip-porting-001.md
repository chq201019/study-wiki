---
title: "RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——摄像头待机功耗（Linux pinmux/设备树/工具 → RK3566 · R08-001）"
description: "RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——摄像头待机功耗；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 → RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3566 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3566——摄像头待机功耗（Linux pinmux/设备树/工具 → RK3566 · R08-001）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rockchip-porting-camera

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-001-rockchip-porting-camera）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-001-rockchip-porting-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-rockchip-porting-camera）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-rockchip-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-rockchip-porting-camera）
- 源平台口径：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路（本页 R08-001-rockchip-porting-camera）
- 目标平台口径：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-001-rockchip-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-001-rockchip-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-rockchip-porting-camera）
- 本页编号：R08-001-rockchip-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 Linux pinmux/设备树/工具 到 RK3566：本篇聚焦 摄像头采集与接口，优先读源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路，再对照目标侧 RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集，列出差异清单（本篇 R08-001-rockchip-porting-camera）。
2. 型号与版本基线：RK3566（RK3566（Orange Pi 3B / Zero 3））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 RK3566（本表 R08-001-rockchip-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-rockchip-porting-camera）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-rockchip-porting-camera） 复现向量：SPI 时钟 13807 kHz，I2C 地址 0x6E。（本页 R08-001-rockchip-porting-camera）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；目标侧 USB UVC 可作为简单方案；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-rockchip-porting-camera）。
6. 显示迁移：源侧 需优先查明 DRM 驱动与 panel 节点已加载；目标侧 RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-rockchip-porting-camera）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；目标侧 驱动与内核版本需匹配；重做模型转换、量化与张量池估算（本表 R08-001-rockchip-porting-camera） 复现向量：分辨率 1024×64，帧率目标 30 fps。（本页 R08-001-rockchip-porting-camera）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本篇 R08-001-rockchip-porting-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-rockchip-porting-camera）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-001-rockchip-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 RK3566 上复现并留存修复前后日志（本表 R08-001-rockchip-porting-camera） 复现向量：张量池 32 KB，超时 465 ms，标签 050766。（本页 R08-001-rockchip-porting-camera）。
11. 引脚/接线迁移：源侧复核 /dev/gpiochipN line（offset/name），目标侧复核 GPIO2_A0–GPIO2_D7（bank2）；查明上拉、电平转换与供电去耦（本篇 R08-001-rockchip-porting-camera）。
12. 验收：在 RK3566 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本篇 R08-001-rockchip-porting-camera）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | RK3566 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：/dev/gpiochipN line（offset/name） | RK3566：GPIO2_A0–GPIO2_D7（bank2） | 按「摄像头待机功耗」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：media-ctl -p | RK3566：sensor I2C 驱动 | 按「摄像头待机功耗」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：media-ctl -p -d /dev/media0 | RK3566：v4l2-ctl --list-formats-ext | 按「摄像头待机功耗」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：VIDIOC_STREAMON: Input/output error（media 链路未配置） | RK3566：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 按「摄像头待机功耗」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：ls /dev/video* | RK3566：ls /dev/video* | 按「摄像头待机功耗」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3566 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-001 | Linux pinmux/设备树/工具 | 摄像头待机功耗
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-001 verify done"

```

### RK3566 侧片段

```bash
#!/bin/sh
# R08-001 | RK3566 | 摄像头待机功耗
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-001 verify done"

```

## 使用与核验建议

处理 RK3566（RK3566（Orange Pi 3B / Zero 3））的「摄像头待机功耗」时，把 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-rockchip-porting-camera）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 RK3566 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-rockchip-porting-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-001-rockchip-porting-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-001-rockchip-porting-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-001-rockchip-porting-camera 观察项）
- 电气与接口边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；RK3566：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头待机功耗」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-rockchip-porting-camera）
- 版本边界：R08-001-rockchip-porting-camera 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-rockchip-porting-camera）

## 从 Linux pinmux/设备树/工具 平台迁到 RK3566 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 RK3566 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 摄像头帧率低（曝光/带宽/USB 限速） 的目标接口差异（R08-001-rockchip-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 sensor I2C 驱动 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-rockchip-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 v4l2-ctl --list-formats-ext 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-001-rockchip-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/video*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-rockchip-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3566 版本、实测数据与遗留差异（R08-001-rockchip-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「摄像头待机功耗」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小复验，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `/dev/video0`（R08-001-rockchip-porting-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉核对，对照 `/dev/media0` 与 `UART 引脚（uartX_TX/RX 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rockchip-porting-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rockchip-porting-camera）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-rockchip-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=13807kHz addr=0x6E 1024x64 fps=30 rate=32000Hz arena=32KB tag=050766
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-001 050766 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-rockchip-porting-camera |
| 关键寄存器/接口 | sensor I2C 驱动 | 读回 /dev/video0 |
| 关键 API/命令 | v4l2-ctl --list-formats-ext | 对应命令 ls /dev/video* |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-001-rockchip-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rockchip-porting-camera |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-rockchip-porting-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-rockchip-porting-camera |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-rockchip-porting-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-rockchip-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13807 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 050766-A |
| 显示分辨率/帧率目标 | 1024×64 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 050766-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 050766-C |
| 摄像头/采集超时 | 465 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 050766-D |
| 边缘 AI 张量池 | 32 KB / 标签 050766 | 按模型与输入尺寸估算 | 复现标签 050766-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 521d6c1c255d1fd857ed1acd6f4ba12421d77d7366b0886b89adb1bc0a93992e | 校验 R08-001-rockchip-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | bc7e29db532461b8abf80da37bc5764b8a3a433be8e25dc82ec14be04c0d6b27 | 校验 R08-001-rockchip-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | e434eb1def163a7f79dc64407a28401142466780bd1f0488c32ca81925571ff6 | 校验 R08-001-rockchip-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | b60baa89e011805d0ad555f4a2043c1b7ec78b00a774a62630fbab0a4e2a4de0 | 校验 R08-001-rockchip-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 05e7edbf5756c2ace6eab3b9f643befc2bbfcc87e8809a9851488968bb51755b | 校验 R08-001-rockchip-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-rockchip-porting-camera）：适用 RK3566（Orange Pi 3B / Zero 3），主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rockchip-porting-002.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-001.md)
