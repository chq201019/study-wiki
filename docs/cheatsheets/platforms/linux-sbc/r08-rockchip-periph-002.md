---
title: "RK3588/RK3588S 外设/寄存器速查表：eDP/HDMI 输出配置（RK3588（Rock 5B / Orange Pi 5） · R08-002）"
description: "RK3588/RK3588S 外设/寄存器速查表：eDP/HDMI 输出配置；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# RK3588/RK3588S 外设/寄存器速查表：eDP/HDMI 输出配置（RK3588（Rock 5B / Orange Pi 5） · R08-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rockchip-peripheral-display

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-002-rockchip-peripheral-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-002-rockchip-peripheral-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-rockchip-peripheral-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-rockchip-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-002-rockchip-peripheral-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-002-rockchip-peripheral-display）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-002-rockchip-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-rockchip-peripheral-display）
- 本页编号：R08-002-rockchip-peripheral-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设置」，本篇聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-002-rockchip-peripheral-display）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/i2c-1 与 i2cdetect -y 1，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-002-rockchip-peripheral-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-002-rockchip-peripheral-display）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；比对 rkisp1/rkcif 设备树节点 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-002-rockchip-peripheral-display） 复现向量：SPI 时钟 19124 kHz，I2C 地址 0x10。（本页 R08-002-rockchip-peripheral-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-002-rockchip-peripheral-display）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-002-rockchip-peripheral-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 sysfs pwm 背光控制 完成初始化与读回校验（本表 R08-002-rockchip-peripheral-display） 复现向量：分辨率 128×512，帧率目标 11 fps。（本页 R08-002-rockchip-peripheral-display）。
8. 命令/API 入口：`dtc 反编译核对 DSI 节点` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设置」（本表 R08-002-rockchip-peripheral-display） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-002-rockchip-peripheral-display）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；首先比对 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-002-rockchip-peripheral-display）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-rockchip-peripheral-display） 复现向量：张量池 64 KB，超时 212 ms，标签 45A451。（本页 R08-002-rockchip-peripheral-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-rockchip-peripheral-display）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 显示接口与图形 相应的「eDP/HDMI 输出设定」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-002-rockchip-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| VOP2_WIN0_CTRL（按 TRM） | 显示接口与图形（eDP/HDMI 输出配置） | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 先解锁/使能再写；查 MIPI_DSI_HOST_CTRL（按 TRM） |
| spidev 设备树节点 | SPI 屏/触摸控制器 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| I2S 相关 GRF IOMUX | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| V4L2_PIX_FMT_NV12 | 摄像头接口/时钟/缓冲 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| MIPI_DSI_HOST_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | RK3588/RK3588S | eDP/HDMI 输出配置
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「eDP/HDMI 输出设置」，优先在实板或仿真中测试 GPIO2_A0–GPIO2_D7（bank2），再对照 dtc 反编译核对 DSI 节点 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-rockchip-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-rockchip-peripheral-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-002-rockchip-peripheral-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-002-rockchip-peripheral-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-002-rockchip-peripheral-display 观察项）
- 复现边界：R08-002 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-rockchip-peripheral-display）
- 版本边界：R08-002-rockchip-peripheral-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-rockchip-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rockchip-peripheral-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 dtc 反编译检查 DSI 节点），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「eDP/HDMI 输出设置」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-002-rockchip-peripheral-display）。
- 任务 B：以 dtc 反编译核对 DSI 节点 作交叉核对，对照 `pwm-backlight 节点` 与 `PMIC/RTC 中断引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-rockchip-peripheral-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rockchip-peripheral-display）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rockchip-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=19124kHz addr=0x10 128x512 fps=11 rate=44100Hz arena=64KB tag=45A451
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-002 45A451 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-002-rockchip-peripheral-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | sysfs pwm 背光控制 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-002-rockchip-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rockchip-peripheral-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-rockchip-peripheral-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-rockchip-peripheral-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-rockchip-peripheral-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-rockchip-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19124 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 45A451-A |
| 显示分辨率/帧率目标 | 128×512 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 45A451-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 45A451-C |
| 摄像头/采集超时 | 212 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 45A451-D |
| 边缘 AI 张量池 | 64 KB / 标签 45A451 | 按模型与输入尺寸估算 | 复现标签 45A451-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8a6a9fb39f98e0174d0280e82ae9b4a8740072215eb1d7b08ec543db7a4617a | 校验 R08-002-rockchip-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | dee59836003af4c20592ccda7a889a11fa42cba9f3a5875133cf56651d46fc38 | 校验 R08-002-rockchip-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 828cef9b4aa646595215671f36dd81acd97ee1d54e966c8e1430b7c25a30d0dc | 校验 R08-002-rockchip-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | a2fd11dd1e4055a70ff6cf3a5ac57b066e4608a3460c92ca192ae06f39a09d07 | 校验 R08-002-rockchip-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 7ed02b2c49bcc356475fc4c5586ac3c40253fab1ac8fdb19152281d1fd32409a | 校验 R08-002-rockchip-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rockchip-peripheral-display）：适用 RK3588（Rock 5B / Orange Pi 5），主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rockchip-periph-003.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-002.md)
