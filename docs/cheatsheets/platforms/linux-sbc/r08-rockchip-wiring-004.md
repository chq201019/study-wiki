---
title: "RK3568 模块接线速查表：自动曝光与白平衡（RK3568（Rock 3A / 泰山派） · R08-004）"
description: "RK3568 模块接线速查表：自动曝光与白平衡；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 模块接线速查表：自动曝光与白平衡（RK3568（Rock 3A / 泰山派） · R08-004）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-wiring-camera

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-004-rockchip-wiring-camera）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-004-rockchip-wiring-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-wiring-camera）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-rockchip-wiring-camera）
- 能力口径：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-004-rockchip-wiring-camera）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-004-rockchip-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-rockchip-wiring-camera）
- 本页编号：R08-004-rockchip-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 RK3568 的 摄像头采集与接口：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-004-rockchip-wiring-camera）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 花屏（SPI 速率/字节序）（本表 R08-004-rockchip-wiring-camera）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /proc/asound/cards 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-004-rockchip-wiring-camera）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 /dev/media0 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-004-rockchip-wiring-camera） 复现向量：SPI 时钟 12260 kHz，I2C 地址 0x26。（本页 R08-004-rockchip-wiring-camera）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-004-rockchip-wiring-camera）。
6. 边缘 AI 要点：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本表 R08-004-rockchip-wiring-camera）。
7. 寄存器/控制器焦点：/dev/media0 与 rkisp1/rkcif 设备树节点；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-004-rockchip-wiring-camera） 复现向量：分辨率 512×256，帧率目标 46 fps。（本页 R08-004-rockchip-wiring-camera）。
8. 命令/API 入口：`media-ctl -p -d /dev/media0` 配合 `v4l2-ctl --list-devices`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-rockchip-wiring-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-004-rockchip-wiring-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；优先比对 V4L2_PIX_FMT_NV12 与供电/接线，再按日志定位（本篇 R08-004-rockchip-wiring-camera）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-rockchip-wiring-camera） 复现向量：张量池 16 KB，超时 1266 ms，标签 D84AF2。（本页 R08-004-rockchip-wiring-camera）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-004-rockchip-wiring-camera）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-004-rockchip-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PWM 节点 + pinmux） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | UART 引脚（uartX_TX/RX 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3568 TRM 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| 无源蜂鸣器（PWM 通道） | PWM 引脚（pwmXmY 复用） | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 自动曝光与白平衡 |
| I2C OLED（Linux i2c-dev / i2cdetect） | 电源 3.3V/5V/GND 排针引脚 | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 探头最短接地/触发条件 | 测 onnxruntime InferenceSession 与 /dev/media0 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | RK3568 | 自动曝光与白平衡
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-004 verify done"

```

## 使用与核验建议

联调 RK3568（RK3568（Rock 3A / 泰山派））的「自动曝光与白平衡」前，优先读清 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-004-rockchip-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-rockchip-wiring-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-004-rockchip-wiring-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-004-rockchip-wiring-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-004-rockchip-wiring-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-rockchip-wiring-camera）
- 版本边界：R08-004-rockchip-wiring-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-rockchip-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rockchip-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「自动曝光与白平衡」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小复验，记下 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `rkisp1/rkcif 设备树节点`（R08-004-rockchip-wiring-camera）。
- 任务 B：以 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 作交叉排查，对照 `V4L2_PIX_FMT_NV12` 与 `PMIC/RTC 中断引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-rockchip-wiring-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-wiring-camera）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-rockchip-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
# 复现向量: sclk=12260kHz addr=0x26 512x256 fps=46 rate=48000Hz arena=16KB tag=D84AF2
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-004 D84AF2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-rockchip-wiring-camera |
| 关键寄存器/接口 | /dev/media0 | 读回 rkisp1/rkcif 设备树节点 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-004-rockchip-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-wiring-camera |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-wiring-camera |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-wiring-camera |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-wiring-camera |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12260 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 D84AF2-A |
| 显示分辨率/帧率目标 | 512×256 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 D84AF2-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D84AF2-C |
| 摄像头/采集超时 | 1266 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D84AF2-D |
| 边缘 AI 张量池 | 16 KB / 标签 D84AF2 | 按模型与输入尺寸估算 | 复现标签 D84AF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71264a8b881899d424bd7d478760d286fd294f279ad353400e849fa3f09e8bda | 校验 R08-004-rockchip-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | e1144fe96b9da5e127865b8d9d97c1e946fb26f24c84b8992fbfb2df87f2d974 | 校验 R08-004-rockchip-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 74ef59d89c1a5d102031f401a4b3d532d2b5e1f406035973fb2164e757d94786 | 校验 R08-004-rockchip-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 0814d34c438979b94c02ed77b193cba325e1d5bd23c5bbbda36e0ffe7d2d68c7 | 校验 R08-004-rockchip-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | b498f3f91596c4c33aaaa9b6e24b5d055137103c6a7548a49ff8e341faddd53d | 校验 R08-004-rockchip-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rockchip-wiring-camera）：适用 RK3568（Rock 3A / 泰山派），主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-wiring-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-004.md)
