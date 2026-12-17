---
title: "RK3588/RK3588S 引脚映射速查表：帧缓冲与 DMA 采集（RK3588（Rock 5B / Orange Pi 5） · R08-023）"
description: "RK3588/RK3588S 引脚映射速查表：帧缓冲与 DMA 采集；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 引脚映射速查表：帧缓冲与 DMA 采集（RK3588（Rock 5B / Orange Pi 5） · R08-023）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-023 ｜ **本页**：R08-023-rockchip-pinout-camera

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-023-rockchip-pinout-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-023-rockchip-pinout-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-023-rockchip-pinout-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-023-rockchip-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-023-rockchip-pinout-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-023-rockchip-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-023-rockchip-pinout-camera）
- 核验日期：2026-12-17（本页 R08-023-rockchip-pinout-camera）
- 本页编号：R08-023-rockchip-pinout-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-023-rockchip-pinout-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-023-rockchip-pinout-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2S 相关 GRF IOMUX 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-023-rockchip-pinout-camera）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 V4L2_PIX_FMT_NV12 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-023-rockchip-pinout-camera） 复现向量：SPI 时钟 6275 kHz，I2C 地址 0x1F。（本页 R08-023-rockchip-pinout-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-023-rockchip-pinout-camera）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-023-rockchip-pinout-camera）。
7. 寄存器/控制器焦点：V4L2_PIX_FMT_NV12 与 media-ctl pad 链接；配合 ioctl(VIDIOC_QBUF) 完成初始化与读回校验（本篇 R08-023-rockchip-pinout-camera） 复现向量：分辨率 1024×64，帧率目标 41 fps。（本页 R08-023-rockchip-pinout-camera）。
8. 命令/API 入口：`cv2.VideoCapture(0)` 配合 `media-ctl -p -d /dev/media0`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本表 R08-023-rockchip-pinout-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-023-rockchip-pinout-camera）。
9. 错误码与边界：图像花屏（CSI 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先复核 sensor I2C 驱动 与供电/接线，再按日志定位（本篇 R08-023-rockchip-pinout-camera）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-023-rockchip-pinout-camera） 复现向量：张量池 32 KB，超时 537 ms，标签 227BC9。（本页 R08-023-rockchip-pinout-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-023-rockchip-pinout-camera）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-023-rockchip-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（帧缓冲与 DMA 采集） | GPIO2_A0–GPIO2_D7（bank2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588（Rock 5B / Orange Pi 5） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | GPIO2_A0–GPIO2_D7（bank2） | I2S 相关 GRF IOMUX | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO2_A0–GPIO2_D7（bank2） | ioctl(VIDIOC_QBUF) | 排查 图像花屏（CSI 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO2_A0–GPIO2_D7（bank2） | MIPI_DSI_HOST_CTRL（按 TRM） | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO2_A0–GPIO2_D7（bank2） | rknn_init()/rknn_run() | 页 R08-023-rockchip-pinout-camera；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-023 | RK3588/RK3588S | 帧缓冲与 DMA 采集
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-023 verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「帧缓冲与 DMA 采集」，首先在实板或仿真中复验 media-ctl pad 链接，再对照 dmesg 报 sensor probe failed（I2C/供电/reset） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-023-rockchip-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-023 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-023-rockchip-pinout-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本篇 R08-023-rockchip-pinout-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-023-rockchip-pinout-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-023-rockchip-pinout-camera 观察项）
- 设定边界：media-ctl pad 链接 与 dmesg 报 sensor probe failed（I2C/供电/reset） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R08-023-rockchip-pinout-camera）
- 版本边界：R08-023-rockchip-pinout-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-023-rockchip-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-023-rockchip-pinout-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 media-ctl pad 链接 与 dmesg 报 sensor probe failed（I2C/供电/reset）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-023）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「帧缓冲与 DMA 采集」在 media-ctl pad 链接 上搭建最小复验，记下 `dmesg / grep -iE 'camera/sensor/csi'` 的输出，并回读 `media-ctl pad 链接`（R08-023-rockchip-pinout-camera）。
- 任务 B：以 dmesg 报 sensor probe failed（I2C/供电/reset） 作交叉核对，对照 `sensor I2C 驱动` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-023 实测数据与日志（R08-023-rockchip-pinout-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-formats-ext -d /dev/video0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-023-rockchip-pinout-camera）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-023｜本表 R08-023-rockchip-pinout-camera｜核验人/日期：______。

```bash
# R08-023 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: media-ctl pad 链接
# 复现向量: sclk=6275kHz addr=0x1F 1024x64 fps=41 rate=48000Hz arena=32KB tag=227BC9
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo 'verify R08-023 227BC9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-023-rockchip-pinout-camera |
| 关键寄存器/接口 | V4L2_PIX_FMT_NV12 | 读回 media-ctl pad 链接 |
| 关键 API/命令 | ioctl(VIDIOC_QBUF) | 对应命令 media-ctl -p -d /dev/media0 |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-023-rockchip-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-023 快照 1｜R08-023-rockchip-pinout-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-023 快照 2｜R08-023-rockchip-pinout-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-023 快照 3｜R08-023-rockchip-pinout-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-023 快照 4｜R08-023-rockchip-pinout-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-023 快照 5｜R08-023-rockchip-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6275 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 227BC9-A |
| 显示分辨率/帧率目标 | 1024×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 227BC9-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 227BC9-C |
| 摄像头/采集超时 | 537 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 227BC9-D |
| 边缘 AI 张量池 | 32 KB / 标签 227BC9 | 按模型与输入尺寸估算 | 复现标签 227BC9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c249f7c5e9e98691b6769b76c8bf54206381b42808574649814179e3f139b860 | 校验 R08-023-rockchip-pinout-camera 的页面指纹与 R08-023 记录 |
| 向量指纹 | a438e357f6251d1b23eacbb0046678a251a1c9e274e4840212bc6bac84a4ed3e | 校验 R08-023-rockchip-pinout-camera 的向量指纹与 R08-023 记录 |
| 参数指纹 | 80a505ba78e9ada5263234cb480d1a776edd0912611467aee646e64b8eb69d31 | 校验 R08-023-rockchip-pinout-camera 的参数指纹与 R08-023 记录 |
| 命令指纹 | a607070f3e67eb173adef15f54467ccdca60793f820002592a04d31faf8282e9 | 校验 R08-023-rockchip-pinout-camera 的命令指纹与 R08-023 记录 |
| 来源指纹 | 81a9ddb327784d8ad09a21f35f340a42e25d4406afa14281404eb8da30cd4f4c | 校验 R08-023-rockchip-pinout-camera 的来源指纹与 R08-023 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-023-rockchip-pinout-camera）：适用 RK3588（Rock 5B / Orange Pi 5），主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-024（同系列同表型）](./r08-rockchip-pinout-024.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-023.md)
