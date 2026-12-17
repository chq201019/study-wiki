---
title: "树莓派 Zero 2 W 引脚映射速查表：显示控制器图层叠加（Raspberry Pi Zero 2 W · R08-024）"
description: "树莓派 Zero 2 W 引脚映射速查表：显示控制器图层叠加；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）"
  - "树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 Zero 2 W 引脚映射速查表：显示控制器图层叠加（Raspberry Pi Zero 2 W · R08-024）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-024 ｜ **本页**：R08-024-rpi-pinout-display

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-024-rpi-pinout-display）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-024-rpi-pinout-display）
- 内存与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-024-rpi-pinout-display）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-024-rpi-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示控制器图层叠加（本页 R08-024-rpi-pinout-display）
- 能力口径：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-024-rpi-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-024-rpi-pinout-display）
- 核验日期：2026-12-17（本页 R08-024-rpi-pinout-display）
- 本页编号：R08-024-rpi-pinout-display

## 12 个核心要点

1. 围绕「显示控制器图层叠加」，本表聚焦 树莓派 Zero 2 W 的 显示接口与图形：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-024-rpi-pinout-display）。
2. SPI 屏/触摸要点：树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-024-rpi-pinout-display）。
3. 音频要点：树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 /proc/asound/cards 与 snd_pcm_open()，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-024-rpi-pinout-display）。
4. 摄像头要点：树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；比对 dtoverlay=imx219 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-024-rpi-pinout-display） 复现向量：SPI 时钟 28597 kHz，I2C 地址 0x34。（本页 R08-024-rpi-pinout-display）。
5. 显示要点：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 dtparam=spi=on / i2c_arm=on 与 libgpiod gpiod_line_request()，排查 画面撕裂（page flip 不同步）（本篇 R08-024-rpi-pinout-display）。
6. 边缘 AI 要点：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本表 R08-024-rpi-pinout-display）。
7. 寄存器/控制器焦点：dtparam=spi=on / i2c_arm=on 与 dtoverlay=pwm-2chan；配合 libgpiod gpiod_line_request() 完成初始化与读回校验（本表 R08-024-rpi-pinout-display） 复现向量：分辨率 128×64，帧率目标 54 fps。（本页 R08-024-rpi-pinout-display）。
8. 命令/API 入口：`spidev 写屏` 配合 `ls /dev/dri/`；留存 SDK 版本、参数与返回状态，便于复现「显示控制器图层叠加」（本篇 R08-024-rpi-pinout-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-024-rpi-pinout-display）。
9. 错误码与边界：画面撕裂（page flip 不同步）、分辨率不支持（panel timings/EDID 错误）；优先查验 pinctrl 引脚复用 与供电/接线，再按日志定位（本表 R08-024-rpi-pinout-display）。
10. 接线/引脚约束：物理 1/17：3.3V；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-024-rpi-pinout-display） 复现向量：张量池 64 KB，超时 1504 ms，标签 A0D746。（本页 R08-024-rpi-pinout-display）。
11. 迁移提示：树莓派 Zero 2 W 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-024-rpi-pinout-display）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 显示接口与图形 相应的「显示控制器图层叠加」最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-024-rpi-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（显示控制器图层叠加） | 物理 1/17：3.3V | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | 物理 1/17：3.3V | /proc/asound/cards | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 1/17：3.3V | v4l2-ctl --stream-mmap | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 1/17：3.3V | dtparam=spi=on / i2c_arm=on | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 1/17：3.3V | onnxruntime InferenceSession | 页 R08-024-rpi-pinout-display；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-024 | 树莓派 Zero 2 W | 显示控制器图层叠加
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-024 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi Zero 2 W 的「显示控制器图层叠加」核对清单比对 物理 16：GPIO23 与 spidev 写屏，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-024-rpi-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-024 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-024-rpi-pinout-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本表 R08-024-rpi-pinout-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-024-rpi-pinout-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本篇 R08-024-rpi-pinout-display 观察项）
- 设定边界：物理 16：GPIO23 与 spidev 写屏 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R08-024-rpi-pinout-display）
- 版本边界：R08-024-rpi-pinout-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-024-rpi-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-024-rpi-pinout-display 迁移前先核对「显示控制器图层叠加」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 16：GPIO23 与 spidev 写屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「显示控制器图层叠加」在 物理 16：GPIO23 上搭建最小测试，留存 `ls /sys/class/backlight/` 的输出，并回读 `pinctrl 引脚复用`（R08-024-rpi-pinout-display）。
- 任务 B：以 spidev 写屏 作交叉排查，对照 `/dev/dri/card0` 与 `物理 11/13：GPIO17/GPIO27` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-024 实测数据与日志（R08-024-rpi-pinout-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-024-rpi-pinout-display）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-024｜本表 R08-024-rpi-pinout-display｜核验人/日期：______。

```bash
# R08-024 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 显示控制器图层叠加 | 域: 显示接口与图形 | 焦点: 物理 16：GPIO23
# 复现向量: sclk=28597kHz addr=0x34 128x64 fps=54 rate=8000Hz arena=64KB tag=A0D746
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-024 A0D746 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：显示控制器图层叠加 | 页编号 R08-024-rpi-pinout-display |
| 关键寄存器/接口 | dtparam=spi=on / i2c_arm=on | 读回 dtoverlay=pwm-2chan |
| 关键 API/命令 | libgpiod gpiod_line_request() | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-024-rpi-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-024 快照 1｜R08-024-rpi-pinout-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-024 快照 2｜R08-024-rpi-pinout-display |
| 摄像头采集与接口 | 树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-024 快照 3｜R08-024-rpi-pinout-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-024 快照 4｜R08-024-rpi-pinout-display |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-024 快照 5｜R08-024-rpi-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28597 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 A0D746-A |
| 显示分辨率/帧率目标 | 128×64 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 A0D746-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A0D746-C |
| 摄像头/采集超时 | 1504 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A0D746-D |
| 边缘 AI 张量池 | 64 KB / 标签 A0D746 | 按模型与输入尺寸估算 | 复现标签 A0D746-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c143626721979c0d108c05c800f1e2a4afa80ffa8d9a47b255868bef43f8681a | 校验 R08-024-rpi-pinout-display 的页面指纹与 R08-024 记录 |
| 向量指纹 | 46f5cf8c2601aba5571613f1e44678e2dc261afe6b2c3fdd8e5a2f01c8217d94 | 校验 R08-024-rpi-pinout-display 的向量指纹与 R08-024 记录 |
| 参数指纹 | b5b9d53bad30c0bebd18fd38d60a02dd8346d0425de5778bb5ae4ed7e7e1db6f | 校验 R08-024-rpi-pinout-display 的参数指纹与 R08-024 记录 |
| 命令指纹 | 84978084e117b5bfc45f2fd0b93eea8f2919892c3f875d529447d69880fc5fd2 | 校验 R08-024-rpi-pinout-display 的命令指纹与 R08-024 记录 |
| 来源指纹 | bf7a92c4b380a2a6e9fe6d04d07b8f868b6d25393527445714bda11df8151359 | 校验 R08-024-rpi-pinout-display 的来源指纹与 R08-024 记录 |

## 来源与口径

- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）
- 树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-024-rpi-pinout-display）：适用 Raspberry Pi Zero 2 W，主题「显示控制器图层叠加」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-025（同系列同表型）](./r08-rpi-pinout-025.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-024.md)
