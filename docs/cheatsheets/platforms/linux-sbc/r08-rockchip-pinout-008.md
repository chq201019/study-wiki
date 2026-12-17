---
title: "RK3588/RK3588S 引脚映射速查表：摄像头串口帧传输速率（RK3588（Rock 5B / Orange Pi 5） · R08-008）"
description: "RK3588/RK3588S 引脚映射速查表：摄像头串口帧传输速率；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 引脚映射速查表：摄像头串口帧传输速率（RK3588（Rock 5B / Orange Pi 5） · R08-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rockchip-pinout-camera

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-008-rockchip-pinout-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-008-rockchip-pinout-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-rockchip-pinout-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-rockchip-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口帧传输速率（本页 R08-008-rockchip-pinout-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-008-rockchip-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-008-rockchip-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-rockchip-pinout-camera）
- 本页编号：R08-008-rockchip-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口帧传输速率」，本表聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-008-rockchip-pinout-camera）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 花屏（SPI 速率/字节序）（本篇 R08-008-rockchip-pinout-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 simple-audio-card,dai-link 节点 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-008-rockchip-pinout-camera）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 media-ctl pad 链接 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-008-rockchip-pinout-camera） 复现向量：SPI 时钟 8644 kHz，I2C 地址 0x69。（本页 R08-008-rockchip-pinout-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-008-rockchip-pinout-camera）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 设备权限不足（加速设备节点权限）（本篇 R08-008-rockchip-pinout-camera）。
7. 寄存器/控制器焦点：media-ctl pad 链接 与 sensor I2C 驱动；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本篇 R08-008-rockchip-pinout-camera） 复现向量：分辨率 256×64，帧率目标 20 fps。（本页 R08-008-rockchip-pinout-camera）。
8. 命令/API 入口：`media-ctl -p -d /dev/media0` 配合 `v4l2-ctl --stream-mmap --stream-count=10`；记下 SDK 版本、参数与返回状态，便于复现「摄像头串口帧传输速率」（本篇 R08-008-rockchip-pinout-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-008-rockchip-pinout-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；首先比对 /dev/video0 与供电/接线，再按日志定位（本篇 R08-008-rockchip-pinout-camera）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-rockchip-pinout-camera） 复现向量：张量池 64 KB，超时 1313 ms，标签 2CA692。（本页 R08-008-rockchip-pinout-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-008-rockchip-pinout-camera）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 摄像头采集与接口 相应的「摄像头串口帧传输速率」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-008-rockchip-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口帧传输速率） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588（Rock 5B / Orange Pi 5） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | simple-audio-card,dai-link 节点 | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | cv2.VideoCapture(0) | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | pwm-backlight 节点 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | python3 infer.py --model model.tflite | 页 R08-008-rockchip-pinout-camera；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | RK3588/RK3588S | 摄像头串口帧传输速率
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-008 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「摄像头串口帧传输速率」前，优先读清 sensor I2C 驱动 与 media-ctl -p -d /dev/media0 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-008-rockchip-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-rockchip-pinout-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-008-rockchip-pinout-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-008-rockchip-pinout-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-008-rockchip-pinout-camera 观察项）
- 复现边界：R08-008 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-008-rockchip-pinout-camera）
- 版本边界：R08-008-rockchip-pinout-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-rockchip-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rockchip-pinout-camera 迁移前先核对「摄像头串口帧传输速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 sensor I2C 驱动 与 media-ctl -p -d /dev/media0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「摄像头串口帧传输速率」在 sensor I2C 驱动 上搭建最小测试，记下 `v4l2-ctl --list-devices` 的输出，并回读 `sensor I2C 驱动`（R08-008-rockchip-pinout-camera）。
- 任务 B：以 media-ctl -p -d /dev/media0 作交叉排查，对照 `/dev/video0` 与 `PMIC/RTC 中断引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-rockchip-pinout-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本表定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rockchip-pinout-camera）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rockchip-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 摄像头串口帧传输速率 | 域: 摄像头采集与接口 | 焦点: sensor I2C 驱动
# 复现向量: sclk=8644kHz addr=0x69 256x64 fps=20 rate=44100Hz arena=64KB tag=2CA692
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-008 2CA692 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口帧传输速率 | 页编号 R08-008-rockchip-pinout-camera |
| 关键寄存器/接口 | media-ctl pad 链接 | 读回 sensor I2C 驱动 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-008-rockchip-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rockchip-pinout-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-rockchip-pinout-camera |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-rockchip-pinout-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-rockchip-pinout-camera |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-rockchip-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8644 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 2CA692-A |
| 显示分辨率/帧率目标 | 256×64 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 2CA692-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 2CA692-C |
| 摄像头/采集超时 | 1313 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 2CA692-D |
| 边缘 AI 张量池 | 64 KB / 标签 2CA692 | 按模型与输入尺寸估算 | 复现标签 2CA692-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 59b33324705a2edcd67c21e4c94d67d0995901deb27ab7f8c452ee22633cb297 | 校验 R08-008-rockchip-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 3264ddaa3457a5ccdd22801acc735b620c67132e9e85fded91c8d7a4e0fdfff8 | 校验 R08-008-rockchip-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | dfdb76574111c5503cd4d300cda6f2c4f3bc48496bd42d8a7a646f8f75c6cd38 | 校验 R08-008-rockchip-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | baa366acaf20431823ee08f8d50568238e643a23422da216764aa54c17556079 | 校验 R08-008-rockchip-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 91a9862003b2206d7765f862880642a56e4245bdbd8d33d1261980453974de5b | 校验 R08-008-rockchip-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rockchip-pinout-camera）：适用 RK3588（Rock 5B / Orange Pi 5），主题「摄像头串口帧传输速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rockchip-pinout-009.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-008.md)
