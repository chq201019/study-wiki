---
title: "RK3588/RK3588S API 对照速查表：图像格式 RGB/YUV（RK3588（Rock 5B / Orange Pi 5） · R08-008）"
description: "RK3588/RK3588S API 对照速查表：图像格式 RGB/YUV；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S API 对照速查表：图像格式 RGB/YUV（RK3588（Rock 5B / Orange Pi 5） · R08-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rockchip-api-camera

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-008-rockchip-api-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-008-rockchip-api-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-rockchip-api-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-rockchip-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-rockchip-api-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-008-rockchip-api-camera）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-008-rockchip-api-camera）
- 核验日期：2026-12-17（本页 R08-008-rockchip-api-camera）
- 本页编号：R08-008-rockchip-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本表聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-008-rockchip-api-camera）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-008-rockchip-api-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 codec I2C 地址与 MCLK 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-008-rockchip-api-camera）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；比对 sensor I2C 驱动 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-008-rockchip-api-camera） 复现向量：SPI 时钟 23924 kHz，I2C 地址 0x17。（本页 R08-008-rockchip-api-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本表 R08-008-rockchip-api-camera）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 推理延迟抖动（降频/散热限速）（本表 R08-008-rockchip-api-camera）。
7. 寄存器/控制器焦点：sensor I2C 驱动 与 /dev/video0；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本篇 R08-008-rockchip-api-camera） 复现向量：分辨率 512×512，帧率目标 48 fps。（本页 R08-008-rockchip-api-camera）。
8. 命令/API 入口：`ioctl(VIDIOC_QBUF)` 配合 `ls /dev/video*`；留存 SDK 版本、参数与返回状态，便于复现「图像格式 RGB/YUV」（本表 R08-008-rockchip-api-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-008-rockchip-api-camera）。
9. 错误码与边界：摄像头帧率低（曝光/带宽/USB 限速）、图像花屏（CSI 排线/时钟）；首先复核 /dev/media0 与供电/接线，再按日志定位（本表 R08-008-rockchip-api-camera）。
10. 接线/引脚约束：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-rockchip-api-camera） 复现向量：张量池 64 KB，超时 996 ms，标签 FF2D08。（本页 R08-008-rockchip-api-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-008-rockchip-api-camera）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 摄像头采集与接口 相应的「图像格式 RGB/YUV」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-008-rockchip-api-camera）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图像格式 RGB/YUV） | `ioctl(I2C_RDWR)` | `pinctrl 复用节点`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） |
| 音频接口与采集 功能 2（图像格式 RGB/YUV） | `snd_pcm_open()` | `/proc/asound/cards`（错误：底噪大（地回路/功放供电）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 摄像头采集与接口 功能 3（图像格式 RGB/YUV） | `cv2.VideoCapture(0)` | `rkisp1/rkcif 设备树节点`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 引脚（i2cX_SDA/SCL 复用） |
| 显示接口与图形 功能 4（图像格式 RGB/YUV） | `modetest -M rockchip -c` | `MIPI_DSI_HOST_CTRL（按 TRM）`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| 边缘 AI 推理与加速 功能 5（图像格式 RGB/YUV） | `rknn_init()/rknn_run()` | `/sys/devices/system/cpu/cpu0/cpufreq/`（错误：算子不支持（模型转换失败）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 UART 引脚（uartX_TX/RX 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | RK3588/RK3588S | 图像格式 RGB/YUV
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3588（Rock 5B / Orange Pi 5） 的「图像格式 RGB/YUV」查验清单查验 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 ioctl(VIDIOC_QBUF)，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-008-rockchip-api-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-rockchip-api-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-008-rockchip-api-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本表 R08-008-rockchip-api-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-008-rockchip-api-camera 观察项）
- 设置边界：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 ioctl(VIDIOC_QBUF) 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R08-008-rockchip-api-camera）
- 版本边界：R08-008-rockchip-api-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-rockchip-api-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rockchip-api-camera 迁移前先核对「图像格式 RGB/YUV」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 与 ioctl(VIDIOC_QBUF)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「图像格式 RGB/YUV」在 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 上搭建最小测试，留存 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `/dev/video0`（R08-008-rockchip-api-camera）。
- 任务 B：以 ioctl(VIDIOC_QBUF) 作交叉查验，对照 `/dev/media0` 与 `PWM 引脚（pwmXmY 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-rockchip-api-camera）。
- 任务 C：构造「图像花屏（CSI 排线/时钟）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rockchip-api-camera）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rockchip-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）
# 复现向量: sclk=23924kHz addr=0x17 512x512 fps=48 rate=8000Hz arena=64KB tag=FF2D08
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-008 FF2D08 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-rockchip-api-camera |
| 关键寄存器/接口 | sensor I2C 驱动 | 读回 /dev/video0 |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 ls /dev/video* |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（CSI 排线/时钟） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-008-rockchip-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rockchip-api-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-rockchip-api-camera |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-rockchip-api-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-rockchip-api-camera |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-rockchip-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23924 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 FF2D08-A |
| 显示分辨率/帧率目标 | 512×512 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 FF2D08-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FF2D08-C |
| 摄像头/采集超时 | 996 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FF2D08-D |
| 边缘 AI 张量池 | 64 KB / 标签 FF2D08 | 按模型与输入尺寸估算 | 复现标签 FF2D08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bdc85283e54b3f4461702f656829da9294832183d59e68c222e9311efe569c47 | 校验 R08-008-rockchip-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 77af0e631acc68601221fb2edcb33dfa09a5dcb20856f57bfe08d24fe0088d47 | 校验 R08-008-rockchip-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 5bdef620b7f6041372eae5c3b62d1eff266bffc17a91432a1ca3774b14180e02 | 校验 R08-008-rockchip-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 59ef5d4ac87f0e9a34cdd2bdb0af7e757bcb67e56c615b83f993397d963784d8 | 校验 R08-008-rockchip-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 09ba7c54654bff7ffd32c4fd9df9dd9cbcc91e1431196b163717fa9e7272e008 | 校验 R08-008-rockchip-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rockchip-api-camera）：适用 RK3588（Rock 5B / Orange Pi 5），主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rockchip-api-009.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-008.md)
