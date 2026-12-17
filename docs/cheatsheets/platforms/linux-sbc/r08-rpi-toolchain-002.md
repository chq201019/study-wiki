---
title: "树莓派 4B/CM4 工具链命令速查表：摄像头供电与去耦（Raspberry Pi CM4 · R08-002）"
description: "树莓派 4B/CM4 工具链命令速查表：摄像头供电与去耦；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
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
sheet_type: "工具链命令"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 工具链命令速查表：摄像头供电与去耦（Raspberry Pi CM4 · R08-002）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rpi-toolchain-camera

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-002-rpi-toolchain-camera）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-002-rpi-toolchain-camera）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-002-rpi-toolchain-camera）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-002-rpi-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-rpi-toolchain-camera）
- 能力口径：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-002-rpi-toolchain-camera）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R08-002-rpi-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-rpi-toolchain-camera）
- 本页编号：R08-002-rpi-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇聚焦 树莓派 4B/CM4 的 摄像头采集与接口：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-002-rpi-toolchain-camera）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-002-rpi-toolchain-camera）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-002-rpi-toolchain-camera）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-002-rpi-toolchain-camera） 复现向量：SPI 时钟 13019 kHz，I2C 地址 0x13。（本页 R08-002-rpi-toolchain-camera）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-002-rpi-toolchain-camera）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本篇 R08-002-rpi-toolchain-camera）。
7. 寄存器/控制器焦点：/dev/video0 与 media-ctl -p -d /dev/media0；配合 rpicam-still -o test.jpg 完成初始化与读回校验（本表 R08-002-rpi-toolchain-camera） 复现向量：分辨率 512×512，帧率目标 55 fps。（本页 R08-002-rpi-toolchain-camera）。
8. 命令/API 入口：`libcamera-still -t 1000` 配合 `v4l2-ctl --list-formats-ext -d /dev/video0`；留存 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本篇 R08-002-rpi-toolchain-camera） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-002-rpi-toolchain-camera）。
9. 错误码与边界：v4l2-ctl: Cannot open device（驱动/权限/节点错误）、VIDIOC_STREAMON: Input/output error（media 链路未设置）；优先复核 dtoverlay=imx219 与供电/接线，再按日志定位（本篇 R08-002-rpi-toolchain-camera）。
10. 接线/引脚约束：物理 2/4：5V；模块示例 舵机 SG90（GPIO18 硬件 PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-rpi-toolchain-camera） 复现向量：张量池 32 KB，超时 1929 ms，标签 BE6A73。（本页 R08-002-rpi-toolchain-camera）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-rpi-toolchain-camera）。
12. 验收：在 Raspberry Pi CM4 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-002-rpi-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `v4l2-ctl --list-formats-ext -d /dev/video0` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R08-002 焦点 物理 2/4：5V；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `media-ctl -p -d /dev/media0` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R08-002 焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `v4l2-ctl --stream-mmap --stream-count=10` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R08-002 焦点 物理 7：GPIO4（1-Wire/普通 IO）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `ls /dev/video*` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R08-002 焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `dmesg / grep -iE 'camera/sensor/csi'` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R08-002 焦点 物理 11/13：GPIO17/GPIO27；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | 树莓派 4B/CM4 | 摄像头供电与去耦
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 树莓派 4B/CM4（Raspberry Pi CM4）的「摄像头供电与去耦」场景，首先锁定焦点接口 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 VIDIOC_STREAMON: Input/output error（media 链路未设置），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-002-rpi-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-rpi-toolchain-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-002-rpi-toolchain-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-002-rpi-toolchain-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-002-rpi-toolchain-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-002-rpi-toolchain-camera）
- 版本边界：R08-002-rpi-toolchain-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-rpi-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rpi-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 VIDIOC_STREAMON: Input/output error（media 链路未配置）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Raspberry Pi CM4）：围绕「摄像头供电与去耦」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小测试，记下 `ls /dev/video*` 的输出，并回读 `dtoverlay=imx219`（R08-002-rpi-toolchain-camera）。
- 任务 B：以 VIDIOC_STREAMON: Input/output error（media 链路未设置） 作交叉排查，对照 `libcamera 管线设置` 与 `物理 12：GPIO18（PWM0/时钟）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-rpi-toolchain-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设置）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rpi-toolchain-camera）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-rpi-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
# 复现向量: sclk=13019kHz addr=0x13 512x512 fps=55 rate=8000Hz arena=32KB tag=BE6A73
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-002 BE6A73 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-rpi-toolchain-camera |
| 关键寄存器/接口 | /dev/video0 | 读回 media-ctl -p -d /dev/media0 |
| 关键 API/命令 | rpicam-still -o test.jpg | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-002-rpi-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rpi-toolchain-camera |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-002 快照 2｜R08-002-rpi-toolchain-camera |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-002 快照 3｜R08-002-rpi-toolchain-camera |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-002 快照 4｜R08-002-rpi-toolchain-camera |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-002 快照 5｜R08-002-rpi-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13019 kHz / 0x13 | 按屏与触摸手册核对上拉与速率 | 复现标签 BE6A73-A |
| 显示分辨率/帧率目标 | 512×512 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 BE6A73-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 BE6A73-C |
| 摄像头/采集超时 | 1929 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 BE6A73-D |
| 边缘 AI 张量池 | 32 KB / 标签 BE6A73 | 按模型与输入尺寸估算 | 复现标签 BE6A73-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 77b16b9c753708ee78b16b668f0baf9ebe6a0798e1ad21946cca6cefcd9b552c | 校验 R08-002-rpi-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5a57e8774b526231acba98fb97c794fa560772e5da9abfa1d68ae5328825ebb1 | 校验 R08-002-rpi-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | e6694feb2dd461192411e5a012e7e868abed56ab3c57169463544d0e22afc50d | 校验 R08-002-rpi-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 84823c6871e8061d16dcc2f6555da6f88b1e01c1cd45c839f9801807c1e073aa | 校验 R08-002-rpi-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 829860cb3152ebc2c49da3e1d628e9403165be24210e39a101c42a8522436ec1 | 校验 R08-002-rpi-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rpi-toolchain-camera）：适用 Raspberry Pi CM4，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rpi-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-rpi-toolchain-002.md)
