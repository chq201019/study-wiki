---
title: "树莓派 3B+ API 对照速查表：低照度与补光（Raspberry Pi 3B+）"
description: "树莓派 3B+ API 对照速查表：低照度与补光；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "camera"
  - "topic/camera"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）"
  - "树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 3B+ API 对照速查表：低照度与补光（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦摄像头采集与接口：低照度与补光（本页）
- 能力口径：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「低照度与补光」，本篇聚焦树莓派 3B+ 的摄像头采集与接口：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 i2c-dev 设备树节点与 ioctl(SPI_IOC_MESSAGE)，首先查花屏（SPI 速率/字节序）（本篇）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_FS/GPIO19 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本篇）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表） 复现向量：SPI 时钟 6807 kHz，I2C 地址 0x59。（本页）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 pinctrl 引脚复用与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本篇）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注设备权限不足（加速设备节点权限）（本篇）。
7. 寄存器/控制器焦点：V4L2_PIX_FMT_YUYV 与 /dev/video0；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本篇） 复现向量：分辨率 1024×64，帧率目标 18 fps。（本页）。
8. 命令/API 入口：`rpicam-still -o test.jpg` 配合 `v4l2-ctl --stream-mmap --stream-count=10`；记下 SDK 版本、参数与返回状态，便于复现「低照度与补光」（本篇） 复现向量：音频采样 22050 Hz，重试 4 次。（本页）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；优先查验 media-ctl -p -d /dev/media0 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：物理 18：GPIO24；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 32 KB，超时 1644 ms，标签 AC188C。（本页）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇）。
12. 验收：在 Raspberry Pi 3B+ 上完成摄像头采集与接口相应的「低照度与补光」最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸功能 1（低照度与补光） | `ioctl(SPI_IOC_MESSAGE)` | `/sys/class/gpio（已弃用）替代 libgpiod`（错误：花屏（SPI 速率/字节序）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点物理 18：GPIO24 |
| 音频接口与采集功能 2（低照度与补光） | `arecord -D hw:1,0 -f S16_LE -r 48000` | `PCM_DOUT/GPIO21`（错误：arecord: audio open error（设备被占用/编号错误）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| 摄像头采集与接口功能 3（低照度与补光） | `libcamera-still -t 1000` | `dtoverlay=imx219`（错误：VIDIOC_STREAMON: Input/output error（media 链路未配置）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点物理 22：GPIO25 |
| 显示接口与图形功能 4（低照度与补光） | `libgpiod gpiod_line_request()` | `dtoverlay=pwm-2chan`（错误：画面撕裂（page flip 不同步）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点物理 29/31：GPIO5/GPIO6 |
| 边缘 AI 推理与加速功能 5（低照度与补光） | `tflite_runtime.interpreter.Interpreter` | `/sys/class/thermal/thermal_zone0/`（错误：内存不足（OOM Killer 或设备内存分配失败）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点物理 32/33：GPIO12/GPIO13（PWM0/PWM1） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 树莓派 3B+ | 低照度与补光
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo " verify done"

```

## 使用与核验建议

联调树莓派 3B+（Raspberry Pi 3B+）的「低照度与补光」前，首先读清物理 1/17：3.3V 与 rpicam-still -o test.jpg 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表）。迁移到同系列相邻型号或其他平台前，首先查验树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表观察项）
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「低照度与补光」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点物理 1/17：3.3V 与 rpicam-still -o test.jpg），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Raspberry Pi 3B+）：围绕「低照度与补光」在物理 1/17：3.3V 上搭建最小测试，留存 `v4l2-ctl --list-devices` 的输出，并回读 `media-ctl -p -d /dev/media0`。
- 任务 B：以 rpicam-still -o test.jpg 作交叉查验，对照 `dtoverlay=imx219` 与 `物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本篇定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 低照度与补光 | 域: 摄像头采集与接口 | 焦点: 物理 1/17：3.3V
# 复现向量: sclk=6807kHz addr=0x59 1024x64 fps=18 rate=22050Hz arena=32KB tag=AC188C
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify  AC188C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：低照度与补光 | 页编号 |
| 关键寄存器/接口 | V4L2_PIX_FMT_YUYV | 读回 /dev/video0 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 快照 2｜ |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | 快照 3｜ |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 快照 4｜ |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6807 kHz / 0x59 | 按屏与触摸手册核对上拉与速率 | 复现标签 AC188C-A |
| 显示分辨率/帧率目标 | 1024×64 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 AC188C-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 AC188C-C |
| 摄像头/采集超时 | 1644 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 AC188C-D |
| 边缘 AI 张量池 | 32 KB / 标签 AC188C | 按模型与输入尺寸估算 | 复现标签 AC188C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 898c9f470589bc154edf4d7b001f7e41a50b0f3aac4ad78bf49a44643c4e81b3 | 校验的页面指纹与记录 |
| 向量指纹 | c5213f65aa3568517021fd37db3bd47d4ca34c5742616416e2adbfcd562b1049 | 校验的向量指纹与记录 |
| 参数指纹 | 3a65a992eb268a5cc783724212229c69a64d78e8042465287ddd2d4333d9d735 | 校验的参数指纹与记录 |
| 命令指纹 | 4c0e399906aa4c8a003aea5360be1574db8cb196aa28161bccc845f6f531e027 | 校验的命令指纹与记录 |
| 来源指纹 | ef2826effb3aac771b8c45215f143b1a377fd0bb386f31ffe132743f42142f99 | 校验的来源指纹与记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Raspberry Pi 3B+，主题「低照度与补光」，域摄像头采集与接口与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-rpi-api-014.md)
- [上一轮同类速查表](./r07-rpi-api-013.md)

---

**上一篇**：[树莓派 4B/CM4 API 对照速查表：扬声器功率与阻抗匹配（Raspberry Pi 4B](./r08-rpi-api-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 Zero 2 W API 对照速查表：显示接口 EMC 与排线（Raspberry Pi](./r08-rpi-api-014.md)
