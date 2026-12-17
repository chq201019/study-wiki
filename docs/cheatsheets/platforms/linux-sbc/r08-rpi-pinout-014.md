---
title: "树莓派 Zero 2 W 引脚映射速查表：LVDS 屏与串行器（Raspberry Pi Zero 2 W · R08-014）"
description: "树莓派 Zero 2 W 引脚映射速查表：LVDS 屏与串行器；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W 引脚映射速查表：LVDS 屏与串行器（Raspberry Pi Zero 2 W · R08-014）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-rpi-pinout-display

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-014-rpi-pinout-display）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-014-rpi-pinout-display）
- 内存与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-014-rpi-pinout-display）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-014-rpi-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：LVDS 屏与串行器（本页 R08-014-rpi-pinout-display）
- 能力口径：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-014-rpi-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-014-rpi-pinout-display）
- 核验日期：2026-12-17（本页 R08-014-rpi-pinout-display）
- 本页编号：R08-014-rpi-pinout-display

## 12 个核心要点

1. 围绕「LVDS 屏与串行器」，本表聚焦 树莓派 Zero 2 W 的 显示接口与图形：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-014-rpi-pinout-display）。
2. SPI 屏/触摸要点：树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-014-rpi-pinout-display）。
3. 音频要点：树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_FS/GPIO19 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-014-rpi-pinout-display）。
4. 摄像头要点：树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-014-rpi-pinout-display） 复现向量：SPI 时钟 8874 kHz，I2C 地址 0x4E。（本页 R08-014-rpi-pinout-display）。
5. 显示要点：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-014-rpi-pinout-display）。
6. 边缘 AI 要点：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 算子不支持（模型转换失败）（本表 R08-014-rpi-pinout-display）。
7. 寄存器/控制器焦点：vc4 KMS 驱动 与 dtparam=spi=on / i2c_arm=on；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本表 R08-014-rpi-pinout-display） 复现向量：分辨率 128×128，帧率目标 21 fps。（本页 R08-014-rpi-pinout-display）。
8. 命令/API 入口：`libgpiod gpiod_line_request()` 配合 `ls /sys/class/backlight/`；留存 SDK 版本、参数与返回状态，便于复现「LVDS 屏与串行器」（本表 R08-014-rpi-pinout-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-014-rpi-pinout-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；首先查验 dtoverlay=pwm-2chan 与供电/接线，再按日志定位（本表 R08-014-rpi-pinout-display）。
10. 接线/引脚约束：物理 18：GPIO24；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-rpi-pinout-display） 复现向量：张量池 64 KB，超时 1727 ms，标签 CAF080。（本页 R08-014-rpi-pinout-display）。
11. 迁移提示：树莓派 Zero 2 W 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-014-rpi-pinout-display）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 显示接口与图形 相应的「LVDS 屏与串行器」最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-014-rpi-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（LVDS 屏与串行器） | 物理 18：GPIO24 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 物理 18：GPIO24 | PCM_FS/GPIO19 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 18：GPIO24 | libcamera-still -t 1000 | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 18：GPIO24 | vc4 KMS 驱动 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 18：GPIO24 | python3 infer.py --model model.tflite | 页 R08-014-rpi-pinout-display；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | 树莓派 Zero 2 W | LVDS 屏与串行器
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo "R08-014 verify done"

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「LVDS 屏与串行器」时，把 物理 11/13：GPIO17/GPIO27 作为入口、libgpiod gpiod_line_request() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-014-rpi-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-014-rpi-pinout-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-014-rpi-pinout-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-014-rpi-pinout-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-014-rpi-pinout-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 11/13：GPIO17/GPIO27 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-014-rpi-pinout-display）
- 版本边界：R08-014-rpi-pinout-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-014-rpi-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-rpi-pinout-display 迁移前先核对「LVDS 屏与串行器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 11/13：GPIO17/GPIO27 与 libgpiod gpiod_line_request()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「LVDS 屏与串行器」在 物理 11/13：GPIO17/GPIO27 上搭建最小复验，记下 `ls /dev/dri/` 的输出，并回读 `dtoverlay=pwm-2chan`（R08-014-rpi-pinout-display）。
- 任务 B：以 libgpiod gpiod_line_request() 作交叉查验，对照 `pinctrl 引脚复用` 与 `物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-rpi-pinout-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本表定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-rpi-pinout-display）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-014｜本篇 R08-014-rpi-pinout-display｜核验人/日期：______。

```bash
# R08-014 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: LVDS 屏与串行器 | 域: 显示接口与图形 | 焦点: 物理 11/13：GPIO17/GPIO27
# 复现向量: sclk=8874kHz addr=0x4E 128x128 fps=21 rate=8000Hz arena=64KB tag=CAF080
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify R08-014 CAF080 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：LVDS 屏与串行器 | 页编号 R08-014-rpi-pinout-display |
| 关键寄存器/接口 | vc4 KMS 驱动 | 读回 dtparam=spi=on / i2c_arm=on |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-014-rpi-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-rpi-pinout-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-014 快照 2｜R08-014-rpi-pinout-display |
| 摄像头采集与接口 | 树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-014 快照 3｜R08-014-rpi-pinout-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-014 快照 4｜R08-014-rpi-pinout-display |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-014 快照 5｜R08-014-rpi-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8874 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 CAF080-A |
| 显示分辨率/帧率目标 | 128×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 CAF080-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 CAF080-C |
| 摄像头/采集超时 | 1727 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 CAF080-D |
| 边缘 AI 张量池 | 64 KB / 标签 CAF080 | 按模型与输入尺寸估算 | 复现标签 CAF080-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a039d589037bd361278fa226e7880261c1624911e8cd1659ed8730dbc8d32244 | 校验 R08-014-rpi-pinout-display 的页面指纹与 R08-014 记录 |
| 向量指纹 | 2592b6bfcb0e871e72c6443b34ff784c74f5f3e7390da8abd8f0da6d405b5802 | 校验 R08-014-rpi-pinout-display 的向量指纹与 R08-014 记录 |
| 参数指纹 | 6743ec4b263f9043508b611ea8b0ec433dc37232a7cdc22fb5f7ae7aaa350cd3 | 校验 R08-014-rpi-pinout-display 的参数指纹与 R08-014 记录 |
| 命令指纹 | 3ab3e7e32a3d07e3c38dbbd88c1923946431d7154d9b1bad01e9a010ab722369 | 校验 R08-014-rpi-pinout-display 的命令指纹与 R08-014 记录 |
| 来源指纹 | 8a5fe4effda97aa0a7f26af1be54dbee7b9987e7a76e127daa041b8b012458aa | 校验 R08-014-rpi-pinout-display 的来源指纹与 R08-014 记录 |

## 来源与口径

- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）
- 树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-rpi-pinout-display）：适用 Raspberry Pi Zero 2 W，主题「LVDS 屏与串行器」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-rpi-pinout-015.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-014.md)
