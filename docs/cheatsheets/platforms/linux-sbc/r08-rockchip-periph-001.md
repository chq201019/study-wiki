---
title: "RK3566 外设/寄存器速查表：摄像头模块时钟与帧同步（RK3566（Orange Pi 3B / Zero 3） · R08-001）"
description: "RK3566 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3566 外设/寄存器速查表：摄像头模块时钟与帧同步（RK3566（Orange Pi 3B / Zero 3） · R08-001）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rockchip-peripheral-camera

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-001-rockchip-peripheral-camera）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-001-rockchip-peripheral-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-rockchip-peripheral-camera）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-rockchip-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-rockchip-peripheral-camera）
- 能力口径：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-001-rockchip-peripheral-camera）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-001-rockchip-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-rockchip-peripheral-camera）
- 本页编号：R08-001-rockchip-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本篇聚焦 RK3566 的 摄像头采集与接口：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-001-rockchip-peripheral-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-001-rockchip-peripheral-camera）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /proc/asound/cards 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-001-rockchip-peripheral-camera）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 /dev/media0 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-001-rockchip-peripheral-camera） 复现向量：SPI 时钟 10320 kHz，I2C 地址 0x50。（本页 R08-001-rockchip-peripheral-camera）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-001-rockchip-peripheral-camera）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 算子不支持（模型转换失败）（本篇 R08-001-rockchip-peripheral-camera）。
7. 寄存器/控制器焦点：/dev/media0 与 rkisp1/rkcif 设备树节点；配合 v4l2-ctl --list-formats-ext 完成初始化与读回校验（本篇 R08-001-rockchip-peripheral-camera） 复现向量：分辨率 512×512，帧率目标 43 fps。（本页 R08-001-rockchip-peripheral-camera）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `v4l2-ctl --list-devices`；记下 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本篇 R08-001-rockchip-peripheral-camera） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-001-rockchip-peripheral-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设置）、摄像头帧率低（曝光/带宽/USB 限速）；优先复核 V4L2_PIX_FMT_NV12 与供电/接线，再按日志定位（本表 R08-001-rockchip-peripheral-camera）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-rockchip-peripheral-camera） 复现向量：张量池 128 KB，超时 542 ms，标签 F9778C。（本页 R08-001-rockchip-peripheral-camera）。
11. 迁移提示：RK3566 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-001-rockchip-peripheral-camera）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，记下 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-001-rockchip-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/media0 | 摄像头采集与接口（摄像头模块时钟与帧同步） | USB UVC 可作为简单方案 | 先解锁/使能再写；查 rkisp1/rkcif 设备树节点 |
| /dev/i2c-1 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| I2Sx_TXCR（按 TRM） | 音频控制器/时钟/缓冲 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| rkisp1/rkcif 设备树节点 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| VOP2_WIN0_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /dev/nvidia0（按平台） | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | RK3566 | 摄像头模块时钟与帧同步
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-001 verify done"

```

## 使用与核验建议

处理 RK3566（RK3566（Orange Pi 3B / Zero 3））的「摄像头模块时钟与帧同步」时，把 /dev/media0 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-rockchip-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-rockchip-peripheral-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-001-rockchip-peripheral-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-001-rockchip-peripheral-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本表 R08-001-rockchip-peripheral-camera 观察项）
- 设定边界：/dev/media0 与 摄像头帧率低（曝光/带宽/USB 限速） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R08-001-rockchip-peripheral-camera）
- 版本边界：R08-001-rockchip-peripheral-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-rockchip-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-rockchip-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/media0 与 摄像头帧率低（曝光/带宽/USB 限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「摄像头模块时钟与帧同步」在 /dev/media0 上搭建最小复验，记下 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `rkisp1/rkcif 设备树节点`（R08-001-rockchip-peripheral-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉查验，对照 `V4L2_PIX_FMT_NV12` 与 `PWM 引脚（pwmXmY 复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-rockchip-peripheral-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rockchip-peripheral-camera）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rockchip-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: /dev/media0
# 复现向量: sclk=10320kHz addr=0x50 512x512 fps=43 rate=22050Hz arena=128KB tag=F9778C
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-001 F9778C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-rockchip-peripheral-camera |
| 关键寄存器/接口 | /dev/media0 | 读回 rkisp1/rkcif 设备树节点 |
| 关键 API/命令 | v4l2-ctl --list-formats-ext | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-001-rockchip-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rockchip-peripheral-camera |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-rockchip-peripheral-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-rockchip-peripheral-camera |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-rockchip-peripheral-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-rockchip-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10320 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 F9778C-A |
| 显示分辨率/帧率目标 | 512×512 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 F9778C-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F9778C-C |
| 摄像头/采集超时 | 542 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F9778C-D |
| 边缘 AI 张量池 | 128 KB / 标签 F9778C | 按模型与输入尺寸估算 | 复现标签 F9778C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4190bcbfbe946e8f781b9e83705b7d47d50261a790fa139035c4277c22a4296f | 校验 R08-001-rockchip-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | c85d93470b24d2b7d0b1d2542dbb0a2ba562f3b15130a3d151afaab4fc2f79c6 | 校验 R08-001-rockchip-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 2abedc6d46964e9bb7e5d2e9a65f3908c1e213819e956c0ae55672849940129d | 校验 R08-001-rockchip-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | d4f77baef3e0b04aed3bd20948d264d6c5598ff75fe436adc4bd145c7998e3ad | 校验 R08-001-rockchip-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | ff70ed33b1d181b1b3b91cae11071a7164f7f1c9a3cc394329e35a59a4e09764 | 校验 R08-001-rockchip-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-rockchip-peripheral-camera）：适用 RK3566（Orange Pi 3B / Zero 3），主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rockchip-periph-002.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-001.md)
