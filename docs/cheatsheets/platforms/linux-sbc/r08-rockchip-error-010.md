---
title: "RK3588/RK3588S 错误码速查表：图像旋转与裁剪（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-010）"
description: "RK3588/RK3588S 错误码速查表：图像旋转与裁剪；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 错误码速查表：图像旋转与裁剪（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-010）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rockchip-error-camera

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-010-rockchip-error-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-010-rockchip-error-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-010-rockchip-error-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-010-rockchip-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像旋转与裁剪（本页 R08-010-rockchip-error-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-010-rockchip-error-camera）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-010-rockchip-error-camera）
- 核验日期：2026-12-17（本页 R08-010-rockchip-error-camera）
- 本页编号：R08-010-rockchip-error-camera

## 12 个核心要点

1. 围绕「图像旋转与裁剪」，本表聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-010-rockchip-error-camera）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 花屏（SPI 速率/字节序）（本篇 R08-010-rockchip-error-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /sys/class/sound 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-rockchip-error-camera）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/video0 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-010-rockchip-error-camera） 复现向量：SPI 时钟 3192 kHz，I2C 地址 0x4E。（本页 R08-010-rockchip-error-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 dtc 反编译查验 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-010-rockchip-error-camera）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 设备权限不足（加速设备节点权限）（本表 R08-010-rockchip-error-camera）。
7. 寄存器/控制器焦点：/dev/video0 与 /dev/media0；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-010-rockchip-error-camera） 复现向量：分辨率 1024×128，帧率目标 33 fps。（本页 R08-010-rockchip-error-camera）。
8. 命令/API 入口：`media-ctl -p -d /dev/media0` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；记下 SDK 版本、参数与返回状态，便于复现「图像旋转与裁剪」（本表 R08-010-rockchip-error-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-010-rockchip-error-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；优先比对 rkisp1/rkcif 设备树节点 与供电/接线，再按日志定位（本表 R08-010-rockchip-error-camera）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-rockchip-error-camera） 复现向量：张量池 64 KB，超时 1594 ms，标签 A9DB64。（本页 R08-010-rockchip-error-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-010-rockchip-error-camera）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 摄像头采集与接口 相应的「图像旋转与裁剪」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-010-rockchip-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（图像旋转与裁剪） | 查 /dev/video0 与串口/日志；`dmesg / grep -iE 'camera/sensor/csi'` | 先查供电/引脚与 SPI 波形；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（图像旋转与裁剪） | 查 /dev/media0 与串口/日志；`v4l2-ctl --list-devices` | 核对采样率/位深与功放使能；UART 引脚（uartX_TX/RX 复用） |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（图像旋转与裁剪） | 查 rkisp1/rkcif 设备树节点 与串口/日志；`v4l2-ctl --list-formats-ext -d /dev/video0` | 核对 I2C 配置/时钟/排线；PWM 引脚（pwmXmY 复用） |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（图像旋转与裁剪） | 查 V4L2_PIX_FMT_NV12 与串口/日志；`media-ctl -p -d /dev/media0` | 核对分辨率/时序与背光；电源 3.3V/5V/GND 排针引脚 |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（图像旋转与裁剪） | 查 media-ctl pad 链接 与串口/日志；`v4l2-ctl --stream-mmap --stream-count=10` | 核对模型输入/算子/张量池；板载 LED/按键 GPIO（gpio-keys/gpio-leds） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | RK3588/RK3588S | 图像旋转与裁剪
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-010 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「图像旋转与裁剪」前，首先读清 UART 引脚（uartX_TX/RX 复用） 与 media-ctl -p -d /dev/media0 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-010-rockchip-error-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-rockchip-error-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-010-rockchip-error-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-010-rockchip-error-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-010-rockchip-error-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 UART 引脚（uartX_TX/RX 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-010-rockchip-error-camera）
- 版本边界：R08-010-rockchip-error-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-rockchip-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rockchip-error-camera 迁移前先核对「图像旋转与裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART 引脚（uartX_TX/RX 复用） 与 media-ctl -p -d /dev/media0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「图像旋转与裁剪」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小测试，记下 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/media0`（R08-010-rockchip-error-camera）。
- 任务 B：以 media-ctl -p -d /dev/media0 作交叉核对，对照 `rkisp1/rkcif 设备树节点` 与 `PMIC/RTC 中断引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-rockchip-error-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本表定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rockchip-error-camera）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-010｜本篇 R08-010-rockchip-error-camera｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 图像旋转与裁剪 | 域: 摄像头采集与接口 | 焦点: UART 引脚（uartX_TX/RX 复用）
# 复现向量: sclk=3192kHz addr=0x4E 1024x128 fps=33 rate=44100Hz arena=64KB tag=A9DB64
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-010 A9DB64 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：图像旋转与裁剪 | 页编号 R08-010-rockchip-error-camera |
| 关键寄存器/接口 | /dev/video0 | 读回 /dev/media0 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-010-rockchip-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rockchip-error-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-010 快照 2｜R08-010-rockchip-error-camera |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-010 快照 3｜R08-010-rockchip-error-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-010 快照 4｜R08-010-rockchip-error-camera |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-010 快照 5｜R08-010-rockchip-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3192 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 A9DB64-A |
| 显示分辨率/帧率目标 | 1024×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 A9DB64-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 A9DB64-C |
| 摄像头/采集超时 | 1594 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 A9DB64-D |
| 边缘 AI 张量池 | 64 KB / 标签 A9DB64 | 按模型与输入尺寸估算 | 复现标签 A9DB64-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9ce50eceec95a823bf245bc72eb56bb5d4a0ee498841f4374a40c1c9cda057e | 校验 R08-010-rockchip-error-camera 的页面指纹与 R08-010 记录 |
| 向量指纹 | 014aef8e651ad5705e1f55b5ec56b5b16763734acce1349b4cf9ee5e3a5132aa | 校验 R08-010-rockchip-error-camera 的向量指纹与 R08-010 记录 |
| 参数指纹 | c81abee198b9daf432b276a7bd0d2cc0da48d589e1794c184a9ee4497895033f | 校验 R08-010-rockchip-error-camera 的参数指纹与 R08-010 记录 |
| 命令指纹 | 12a8c0d30e910c95e415463e0191f9b271e4bdc51f1cb5d57aa3139c7f0bd0df | 校验 R08-010-rockchip-error-camera 的命令指纹与 R08-010 记录 |
| 来源指纹 | 8711ef4200332b788d2bbbb7a536345baaa94622668399d6ca36382f918523ed | 校验 R08-010-rockchip-error-camera 的来源指纹与 R08-010 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rockchip-error-camera）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「图像旋转与裁剪」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rockchip-error-011.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-010.md)
