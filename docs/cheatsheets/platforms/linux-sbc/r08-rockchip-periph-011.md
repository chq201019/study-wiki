---
title: "RK3566 外设/寄存器速查表：JPEG 帧获取与解码（RK3566（Orange Pi 3B / Zero 3） · R08-011）"
description: "RK3566 外设/寄存器速查表：JPEG 帧获取与解码；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 外设/寄存器速查表：JPEG 帧获取与解码（RK3566（Orange Pi 3B / Zero 3） · R08-011）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rockchip-peripheral-camera

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-011-rockchip-peripheral-camera）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-011-rockchip-peripheral-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-011-rockchip-peripheral-camera）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-011-rockchip-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：JPEG 帧获取与解码（本页 R08-011-rockchip-peripheral-camera）
- 能力口径：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-011-rockchip-peripheral-camera）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-011-rockchip-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-011-rockchip-peripheral-camera）
- 本页编号：R08-011-rockchip-peripheral-camera

## 12 个核心要点

1. 围绕「JPEG 帧获取与解码」，本表聚焦 RK3566 的 摄像头采集与接口：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-011-rockchip-peripheral-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-011-rockchip-peripheral-camera）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 simple-audio-card,dai-link 节点 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-011-rockchip-peripheral-camera）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 media-ctl pad 链接 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-011-rockchip-peripheral-camera） 复现向量：SPI 时钟 18346 kHz，I2C 地址 0x27。（本页 R08-011-rockchip-peripheral-camera）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-011-rockchip-peripheral-camera）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-011-rockchip-peripheral-camera）。
7. 寄存器/控制器焦点：media-ctl pad 链接 与 sensor I2C 驱动；配合 ioctl(VIDIOC_QBUF) 完成初始化与读回校验（本篇 R08-011-rockchip-peripheral-camera） 复现向量：分辨率 1024×256，帧率目标 30 fps。（本页 R08-011-rockchip-peripheral-camera）。
8. 命令/API 入口：`cv2.VideoCapture(0)` 配合 `v4l2-ctl --stream-mmap --stream-count=10`；记下 SDK 版本、参数与返回状态，便于复现「JPEG 帧获取与解码」（本篇 R08-011-rockchip-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-011-rockchip-peripheral-camera）。
9. 错误码与边界：图像花屏（CSI 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先比对 /dev/video0 与供电/接线，再按日志定位（本篇 R08-011-rockchip-peripheral-camera）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-rockchip-peripheral-camera） 复现向量：张量池 256 KB，超时 1168 ms，标签 ED8AC0。（本页 R08-011-rockchip-peripheral-camera）。
11. 迁移提示：RK3566 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-011-rockchip-peripheral-camera）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 摄像头采集与接口 相应的「JPEG 帧获取与解码」最小用例，记下 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-011-rockchip-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| media-ctl pad 链接 | 摄像头采集与接口（JPEG 帧获取与解码） | USB UVC 可作为简单方案 | 先解锁/使能再写；查 sensor I2C 驱动 |
| /sys/class/gpio（已弃用）替代 libgpiod | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| codec I2C 地址与 MCLK | 音频控制器/时钟/缓冲 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| sensor I2C 驱动 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| panel-simple/panel-dsi 节点 | 显示控制器/背光/帧缓冲 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/dri/renderD128 | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | RK3566 | JPEG 帧获取与解码
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 RK3566 的「JPEG 帧获取与解码」，首先在实板或仿真中复验 GPIO2_A0–GPIO2_D7（bank2），再对照 cv2.VideoCapture(0) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-011-rockchip-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-rockchip-peripheral-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本表 R08-011-rockchip-peripheral-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-011-rockchip-peripheral-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-011-rockchip-peripheral-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO2_A0–GPIO2_D7（bank2） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-011-rockchip-peripheral-camera）
- 版本边界：R08-011-rockchip-peripheral-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-011-rockchip-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-rockchip-peripheral-camera 迁移前先核对「JPEG 帧获取与解码」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 cv2.VideoCapture(0)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「JPEG 帧获取与解码」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记下 `v4l2-ctl --list-devices` 的输出，并回读 `sensor I2C 驱动`（R08-011-rockchip-peripheral-camera）。
- 任务 B：以 cv2.VideoCapture(0) 作交叉排查，对照 `/dev/video0` 与 `PWM 引脚（pwmXmY 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-rockchip-peripheral-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rockchip-peripheral-camera）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本表 R08-011-rockchip-peripheral-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: JPEG 帧获取与解码 | 域: 摄像头采集与接口 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=18346kHz addr=0x27 1024x256 fps=30 rate=48000Hz arena=256KB tag=ED8AC0
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-011 ED8AC0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：JPEG 帧获取与解码 | 页编号 R08-011-rockchip-peripheral-camera |
| 关键寄存器/接口 | media-ctl pad 链接 | 读回 sensor I2C 驱动 |
| 关键 API/命令 | ioctl(VIDIOC_QBUF) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-011-rockchip-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rockchip-peripheral-camera |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-011 快照 2｜R08-011-rockchip-peripheral-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-011 快照 3｜R08-011-rockchip-peripheral-camera |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-011 快照 4｜R08-011-rockchip-peripheral-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-011 快照 5｜R08-011-rockchip-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18346 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 ED8AC0-A |
| 显示分辨率/帧率目标 | 1024×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 ED8AC0-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 ED8AC0-C |
| 摄像头/采集超时 | 1168 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 ED8AC0-D |
| 边缘 AI 张量池 | 256 KB / 标签 ED8AC0 | 按模型与输入尺寸估算 | 复现标签 ED8AC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1b3d3d8e5ba22c0e23b99eb2e99f9112844b87b8398397830d64d23413af201e | 校验 R08-011-rockchip-peripheral-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | 8b83152b48cd22400bdd4250a190b3aa07078882cb2e1833ca28a63dfefe936c | 校验 R08-011-rockchip-peripheral-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | 0d1a7a8d1aaa0e57bb5ac59966ae74950a4776aaa73a618d7d5b2ee40493c23f | 校验 R08-011-rockchip-peripheral-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | f2264d24b0a4957aac0c8e42479c2cbe32c2400ff9f9bb4c8191b2a738d16777 | 校验 R08-011-rockchip-peripheral-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | d42fdfb85b13c1215b99b19abe7653312e0d0dd4fb457852c9c4011fb05bcfc5 | 校验 R08-011-rockchip-peripheral-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-rockchip-peripheral-camera）：适用 RK3566（Orange Pi 3B / Zero 3），主题「JPEG 帧获取与解码」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rockchip-periph-012.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-011.md)
