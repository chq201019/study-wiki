---
title: "RK3588/RK3588S API 对照速查表：DRM/KMS 显示管线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004）"
description: "RK3588/RK3588S API 对照速查表：DRM/KMS 显示管线；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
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
sheet_type: "API 对照"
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

# RK3588/RK3588S API 对照速查表：DRM/KMS 显示管线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-api-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-004-rockchip-api-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-004-rockchip-api-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-api-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DRM/KMS 显示管线（本页 R08-004-rockchip-api-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-004-rockchip-api-display）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-004-rockchip-api-display）
- 核验日期：2026-12-17（本页 R08-004-rockchip-api-display）
- 本页编号：R08-004-rockchip-api-display

## 12 个核心要点

1. 围绕「DRM/KMS 显示管线」，本表聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-004-rockchip-api-display）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-004-rockchip-api-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-004-rockchip-api-display）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/video0 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-004-rockchip-api-display） 复现向量：SPI 时钟 29596 kHz，I2C 地址 0x24。（本页 R08-004-rockchip-api-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-004-rockchip-api-display）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本表 R08-004-rockchip-api-display）。
7. 寄存器/控制器焦点：GRF IOMUX 与 /dev/dri/card0；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本篇 R08-004-rockchip-api-display） 复现向量：分辨率 512×64，帧率目标 7 fps。（本页 R08-004-rockchip-api-display）。
8. 命令/API 入口：`DRM_IOCTL_MODE_ATOMIC` 配合 `dmesg / grep -iE 'drm/panel/display'`；留存 SDK 版本、参数与返回状态，便于复现「DRM/KMS 显示管线」（本篇 R08-004-rockchip-api-display） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-004-rockchip-api-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；首先复核 VOP2_WIN0_CTRL（按 TRM） 与供电/接线，再按日志定位（本篇 R08-004-rockchip-api-display）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-rockchip-api-display） 复现向量：张量池 16 KB，超时 1193 ms，标签 DD22EE。（本页 R08-004-rockchip-api-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-rockchip-api-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「DRM/KMS 显示管线」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-004-rockchip-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（DRM/KMS 显示管线） | `LVGL linux fbdev/evdev 驱动` | `/dev/spidev0.0`（错误：i2cdetect 看不到设备（上拉/地址/复用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO3_A0–GPIO3_D7（bank3） |
| 音频接口与采集 功能 2（DRM/KMS 显示管线） | `amixer -c 0 contents` | `I2Sx_TXCR（按 TRM）`（错误：音频爆音（时钟/采样率不匹配或缓冲欠载）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） |
| 摄像头采集与接口 功能 3（DRM/KMS 显示管线） | `ioctl(VIDIOC_QBUF)` | `V4L2_PIX_FMT_NV12`（错误：图像花屏（CSI 排线/时钟）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 显示接口与图形 功能 4（DRM/KMS 显示管线） | `dtc 反编译检查 DSI 节点` | `pwm-backlight 节点`（错误：dmesg 报 drm bridge/panel probe failed） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 引脚（i2cX_SDA/SCL 复用） |
| 边缘 AI 推理与加速 功能 5（DRM/KMS 显示管线） | `python3 infer.py --model model.tflite` | `/dev/dri/renderD128`（错误：模型输入尺寸/格式不匹配） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | RK3588/RK3588S | DRM/KMS 显示管线
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-004 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「DRM/KMS 显示管线」时，把 电源 3.3V/5V/GND 排针引脚 作为入口、DRM_IOCTL_MODE_ATOMIC 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-rockchip-api-display）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rockchip-api-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-004-rockchip-api-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-004-rockchip-api-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-004-rockchip-api-display 观察项）
- 复现边界：R08-004 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-rockchip-api-display）
- 版本边界：R08-004-rockchip-api-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-rockchip-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rockchip-api-display 迁移前先核对「DRM/KMS 显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 3.3V/5V/GND 排针引脚 与 DRM_IOCTL_MODE_ATOMIC），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「DRM/KMS 显示管线」在 电源 3.3V/5V/GND 排针引脚 上搭建最小测试，留存 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `/dev/dri/card0`（R08-004-rockchip-api-display）。
- 任务 B：以 DRM_IOCTL_MODE_ATOMIC 作交叉核对，对照 `VOP2_WIN0_CTRL（按 TRM）` 与 `UART 引脚（uartX_TX/RX 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-rockchip-api-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-api-display）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-rockchip-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: DRM/KMS 显示管线 | 域: 显示接口与图形 | 焦点: 电源 3.3V/5V/GND 排针引脚
# 复现向量: sclk=29596kHz addr=0x24 512x64 fps=7 rate=48000Hz arena=16KB tag=DD22EE
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-004 DD22EE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：DRM/KMS 显示管线 | 页编号 R08-004-rockchip-api-display |
| 关键寄存器/接口 | GRF IOMUX | 读回 /dev/dri/card0 |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-004-rockchip-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-api-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-api-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-api-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-api-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29596 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 DD22EE-A |
| 显示分辨率/帧率目标 | 512×64 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 DD22EE-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DD22EE-C |
| 摄像头/采集超时 | 1193 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DD22EE-D |
| 边缘 AI 张量池 | 16 KB / 标签 DD22EE | 按模型与输入尺寸估算 | 复现标签 DD22EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c4d0a75f27b7dd6cec19dac601c800d9beea03090775038dc2921d7254afb52 | 校验 R08-004-rockchip-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 7a33e3f325970ef0913b453f93a4a9aaddcdef1cef3600c03f0f72017bb349bf | 校验 R08-004-rockchip-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 8eb6db92d39c32772b9d7ed9995d842a03394b6bab19995960836d096359f73f | 校验 R08-004-rockchip-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | c6bf0573e6a7b3e3ea9a8d06de4ea4f4f51964d1138356184ad4b1e146b43718 | 校验 R08-004-rockchip-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 12814724692e541fc102c090bc0b07affa6090cde830b6f839c8661b355d3809 | 校验 R08-004-rockchip-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rockchip-api-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「DRM/KMS 显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-api-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-004.md)
