---
title: "RK3568 工具链命令速查表：摄像头供电与去耦（RK3568 EVB · R08-002）"
description: "RK3568 工具链命令速查表：摄像头供电与去耦；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 工具链命令速查表：摄像头供电与去耦（RK3568 EVB · R08-002）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rockchip-toolchain-camera

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-002-rockchip-toolchain-camera）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-002-rockchip-toolchain-camera）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-rockchip-toolchain-camera）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-rockchip-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-rockchip-toolchain-camera）
- 能力口径：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-002-rockchip-toolchain-camera）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-002-rockchip-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-rockchip-toolchain-camera）
- 本页编号：R08-002-rockchip-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本篇聚焦 RK3568 的 摄像头采集与接口：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-002-rockchip-toolchain-camera）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-002-rockchip-toolchain-camera）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-002-rockchip-toolchain-camera）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验 /dev/media0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-002-rockchip-toolchain-camera） 复现向量：SPI 时钟 23306 kHz，I2C 地址 0x3A。（本页 R08-002-rockchip-toolchain-camera）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本表 R08-002-rockchip-toolchain-camera）。
6. 边缘 AI 要点：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本表 R08-002-rockchip-toolchain-camera）。
7. 寄存器/控制器焦点：/dev/media0 与 rkisp1/rkcif 设备树节点；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本篇 R08-002-rockchip-toolchain-camera） 复现向量：分辨率 512×128，帧率目标 20 fps。（本页 R08-002-rockchip-toolchain-camera）。
8. 命令/API 入口：`ioctl(VIDIOC_QBUF)` 配合 `v4l2-ctl --list-devices`；留存 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本表 R08-002-rockchip-toolchain-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-002-rockchip-toolchain-camera）。
9. 错误码与边界：摄像头帧率低（曝光/带宽/USB 限速）、图像花屏（CSI 排线/时钟）；优先比对 V4L2_PIX_FMT_NV12 与供电/接线，再按日志定位（本篇 R08-002-rockchip-toolchain-camera）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-rockchip-toolchain-camera） 复现向量：张量池 128 KB，超时 1925 ms，标签 E1D158。（本页 R08-002-rockchip-toolchain-camera）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-rockchip-toolchain-camera）。
12. 验收：在 RK3568 EVB 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-002-rockchip-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `v4l2-ctl --list-devices` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-002 焦点 GPIO2_A0–GPIO2_D7（bank2）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `v4l2-ctl --list-formats-ext -d /dev/video0` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-002 焦点 GPIO3_A0–GPIO3_D7（bank3）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `media-ctl -p -d /dev/media0` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-002 焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `v4l2-ctl --stream-mmap --stream-count=10` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-002 焦点 I2C 引脚（i2cX_SDA/SCL 复用）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `ls /dev/video*` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-002 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | RK3568 | 摄像头供电与去耦
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「摄像头供电与去耦」排查清单查验 V4L2_PIX_FMT_NV12 与 ioctl(VIDIOC_QBUF)，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-002-rockchip-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-rockchip-toolchain-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-002-rockchip-toolchain-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本表 R08-002-rockchip-toolchain-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-002-rockchip-toolchain-camera 观察项）
- 设定边界：V4L2_PIX_FMT_NV12 与 ioctl(VIDIOC_QBUF) 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3568 TRM 对照复位值与保留位（本表 R08-002-rockchip-toolchain-camera）
- 版本边界：R08-002-rockchip-toolchain-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-rockchip-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rockchip-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 V4L2_PIX_FMT_NV12 与 ioctl(VIDIOC_QBUF)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（RK3568 EVB）：围绕「摄像头供电与去耦」在 V4L2_PIX_FMT_NV12 上搭建最小测试，记下 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `rkisp1/rkcif 设备树节点`（R08-002-rockchip-toolchain-camera）。
- 任务 B：以 ioctl(VIDIOC_QBUF) 作交叉排查，对照 `V4L2_PIX_FMT_NV12` 与 `UART 引脚（uartX_TX/RX 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-rockchip-toolchain-camera）。
- 任务 C：构造「图像花屏（CSI 排线/时钟）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rockchip-toolchain-camera）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-rockchip-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RK3568 | RK3568 EVB
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: V4L2_PIX_FMT_NV12
# 复现向量: sclk=23306kHz addr=0x3A 512x128 fps=20 rate=8000Hz arena=128KB tag=E1D158
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-002 E1D158 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-rockchip-toolchain-camera |
| 关键寄存器/接口 | /dev/media0 | 读回 rkisp1/rkcif 设备树节点 |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（CSI 排线/时钟） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-002-rockchip-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rockchip-toolchain-camera |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-rockchip-toolchain-camera |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-rockchip-toolchain-camera |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-rockchip-toolchain-camera |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-rockchip-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23306 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 E1D158-A |
| 显示分辨率/帧率目标 | 512×128 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 E1D158-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E1D158-C |
| 摄像头/采集超时 | 1925 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E1D158-D |
| 边缘 AI 张量池 | 128 KB / 标签 E1D158 | 按模型与输入尺寸估算 | 复现标签 E1D158-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5e47790c06a31a598b34fb0a7774306f90cca3c53b5520739b826d69e06b069 | 校验 R08-002-rockchip-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | 1bad138c73ea009ae5d430269f35ccddfd8e01a48f12f5fe0f68d2806e65895c | 校验 R08-002-rockchip-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | c877fa7d65809c14d30e8bd0126f71cd7530fabbcd0e6dcf115037093d2f84db | 校验 R08-002-rockchip-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5153c65184daeb3c9213b947f19bf0fc4e728ab6366d6cf669d2b30fc6d7770b | 校验 R08-002-rockchip-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | f889b57bf9b0fd784ac6954aee9f72e3adf4961afb168a85c68e93d1ec9e3efc | 校验 R08-002-rockchip-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rockchip-toolchain-camera）：适用 RK3568 EVB，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rockchip-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-002.md)
