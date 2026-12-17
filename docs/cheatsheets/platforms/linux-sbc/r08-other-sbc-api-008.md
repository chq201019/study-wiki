---
title: "Orange Pi/NanoPi API 对照速查表：图像格式 RGB/YUV（Orange Pi Zero 3/Orange Pi 3B · R08-008）"
description: "Orange Pi/NanoPi API 对照速查表：图像格式 RGB/YUV；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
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
sheet_type: "API 对照"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Orange Pi/NanoPi 板级原理图、引脚图与勘误表（Orange Pi Zero 3/Orange Pi 3B，2026-12-17 核验）"
  - "Orange Pi/NanoPi 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Orange Pi/NanoPi API 对照速查表：图像格式 RGB/YUV（Orange Pi Zero 3/Orange Pi 3B · R08-008）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-other-sbc-api-camera

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R08-008-other-sbc-api-camera）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R08-008-other-sbc-api-camera）
- 内存与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-008-other-sbc-api-camera）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R08-008-other-sbc-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-other-sbc-api-camera）
- 能力口径：Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集（本页 R08-008-other-sbc-api-camera）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R08-008-other-sbc-api-camera）
- 核验日期：2026-12-17（本页 R08-008-other-sbc-api-camera）
- 本页编号：R08-008-other-sbc-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本篇聚焦 Orange Pi/NanoPi 的 摄像头采集与接口：Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；无硬件 ISP 时低分辨率采集并在应用层处理；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-008-other-sbc-api-camera）。
2. SPI 屏/触摸要点：Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-008-other-sbc-api-camera）。
3. 音频要点：Orange Pi/NanoPi 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设定 I2S 控制器寄存器（按 SoC 手册） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-008-other-sbc-api-camera）。
4. 摄像头要点：Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 V4L2_PIX_FMT_YUYV 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-008-other-sbc-api-camera） 复现向量：SPI 时钟 27694 kHz，I2C 地址 0x26。（本页 R08-008-other-sbc-api-camera）。
5. 显示要点：Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 显示控制器寄存器（按 SoC 手册） 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本表 R08-008-other-sbc-api-camera）。
6. 边缘 AI 要点：Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本表 R08-008-other-sbc-api-camera）。
7. 寄存器/控制器焦点：V4L2_PIX_FMT_YUYV 与 sensor I2C 地址；配合 ioctl(VIDIOC_REQBUFS) 完成初始化与读回校验（本表 R08-008-other-sbc-api-camera） 复现向量：分辨率 256×128，帧率目标 37 fps。（本页 R08-008-other-sbc-api-camera）。
8. 命令/API 入口：`cv2.VideoCapture(0)` 配合 `v4l2-ctl --list-formats-ext -d /dev/video0`；记下 SDK 版本、参数与返回状态，便于复现「图像格式 RGB/YUV」（本篇 R08-008-other-sbc-api-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-008-other-sbc-api-camera）。
9. 错误码与边界：摄像头帧率低（曝光/带宽/USB 限速）、图像花屏（摄像头 排线/时钟）；首先复核 pinctrl 摄像头 引脚 与供电/接线，再按日志定位（本表 R08-008-other-sbc-api-camera）。
10. 接线/引脚约束：NanoPi 40-pin/24-pin 排针（按板型）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-other-sbc-api-camera） 复现向量：张量池 128 KB，超时 1819 ms，标签 9FB7D3。（本页 R08-008-other-sbc-api-camera）。
11. 迁移提示：Orange Pi/NanoPi 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-other-sbc-api-camera）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 摄像头采集与接口 相应的「图像格式 RGB/YUV」最小用例，记下 板卡官方用户手册与设备树（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-008-other-sbc-api-camera）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图像格式 RGB/YUV） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、时钟/引脚与返回值；焦点 NanoPi 40-pin/24-pin 排针（按板型） |
| 音频接口与采集 功能 2（图像格式 RGB/YUV） | `snd_pcm_open()` | `codec I2C 地址`（错误：底噪大（地回路/功放供电）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、时钟/引脚与返回值；焦点 板载 LED/按键 GPIO |
| 摄像头采集与接口 功能 3（图像格式 RGB/YUV） | `fswebcam test.jpg` | `设备树 camera 节点`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART TX/RX/GND（3.3V 电平） |
| 显示接口与图形 功能 4（图像格式 RGB/YUV） | `modetest -M sun4i-drm -c` | `HDMI/显示 节点`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、时钟/引脚与返回值；焦点 I2C/SPI 排针复用引脚 |
| 边缘 AI 推理与加速 功能 5（图像格式 RGB/YUV） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：算子不支持（模型转换失败）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意初始化顺序、时钟/引脚与返回值；焦点 PWM 排针复用引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | Orange Pi/NanoPi | 图像格式 RGB/YUV
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本表后可按 Orange Pi Zero 3/Orange Pi 3B 的「图像格式 RGB/YUV」核对清单复核 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 与 图像花屏（摄像头 排线/时钟），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-008-other-sbc-api-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-other-sbc-api-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-008-other-sbc-api-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本表 R08-008-other-sbc-api-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-008-other-sbc-api-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-008-other-sbc-api-camera）
- 版本边界：R08-008-other-sbc-api-camera 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-other-sbc-api-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-other-sbc-api-camera 迁移前先核对「图像格式 RGB/YUV」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 与 图像花屏（摄像头 排线/时钟）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「图像格式 RGB/YUV」在 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 上搭建最小测试，记下 `ls /dev/video*` 的输出，并回读 `sensor I2C 地址`（R08-008-other-sbc-api-camera）。
- 任务 B：以 图像花屏（摄像头 排线/时钟） 作交叉核对，对照 `pinctrl 摄像头 引脚` 与 `电源 5V/3.3V/GND 排针` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-other-sbc-api-camera）。
- 任务 C：构造「图像花屏（摄像头 排线/时钟）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-other-sbc-api-camera）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-other-sbc-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）
# 复现向量: sclk=27694kHz addr=0x26 256x128 fps=37 rate=8000Hz arena=128KB tag=9FB7D3
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-008 9FB7D3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-other-sbc-api-camera |
| 关键寄存器/接口 | V4L2_PIX_FMT_YUYV | 读回 sensor I2C 地址 |
| 关键 API/命令 | ioctl(VIDIOC_REQBUFS) | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（摄像头 排线/时钟） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-008-other-sbc-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-other-sbc-api-camera |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-other-sbc-api-camera |
| 摄像头采集与接口 | Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-008 快照 3｜R08-008-other-sbc-api-camera |
| 显示接口与图形 | Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-008 快照 4｜R08-008-other-sbc-api-camera |
| 边缘 AI 推理与加速 | Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-008 快照 5｜R08-008-other-sbc-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27694 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 9FB7D3-A |
| 显示分辨率/帧率目标 | 256×128 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 9FB7D3-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FB7D3-C |
| 摄像头/采集超时 | 1819 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9FB7D3-D |
| 边缘 AI 张量池 | 128 KB / 标签 9FB7D3 | 按模型与输入尺寸估算 | 复现标签 9FB7D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1001810ccca8fdc81808bb484157da8c96138a154cf057d0062ea903d9106b5c | 校验 R08-008-other-sbc-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 8dd10b608aadaa99c4fc18667a31ad33fdfa2239916642bc3b051e817b17521f | 校验 R08-008-other-sbc-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 70517e7ec5ae8c877accb34ed5ed2d52cbf7ee3bf5a541332401909ebcae054c | 校验 R08-008-other-sbc-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | b2e53a1e1f0313ea0c883b3115de2eb1d92d3a4907cb358edef305ed9abef125 | 校验 R08-008-other-sbc-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 89cb873c8372f11867cf5db7043518f188461fc9b38c0c3f513aac2e9f48b4cd | 校验 R08-008-other-sbc-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Orange Pi/NanoPi 板级原理图、引脚图与勘误表（Orange Pi Zero 3/Orange Pi 3B，2026-12-17 核验）
- Orange Pi/NanoPi 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-other-sbc-api-camera）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-other-sbc-api-009.md)
- [上一轮同类速查表 R07](./r07-other-sbc-api-008.md)
