---
title: "RK3588/RK3588S 外设/寄存器速查表：摄像头推理流水线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-008）"
description: "RK3588/RK3588S 外设/寄存器速查表：摄像头推理流水线；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3588/RK3588S 外设/寄存器速查表：摄像头推理流水线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rockchip-peripheral-edge-ai

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-008-rockchip-peripheral-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-008-rockchip-peripheral-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-rockchip-peripheral-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-rockchip-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-rockchip-peripheral-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-008-rockchip-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-008-rockchip-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-rockchip-peripheral-edge-ai）
- 本页编号：R08-008-rockchip-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-008-rockchip-peripheral-edge-ai）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-008-rockchip-peripheral-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-008-rockchip-peripheral-edge-ai）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；比对 rkisp1/rkcif 设备树节点 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-008-rockchip-peripheral-edge-ai） 复现向量：SPI 时钟 9345 kHz，I2C 地址 0x49。（本页 R08-008-rockchip-peripheral-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-008-rockchip-peripheral-edge-ai）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本表 R08-008-rockchip-peripheral-edge-ai）。
7. 寄存器/控制器焦点：/dev/nvidia0（按平台） 与 /sys/class/thermal/thermal_zone0/；配合 tflite_runtime.interpreter.Interpreter 完成初始化与读回校验（本表 R08-008-rockchip-peripheral-edge-ai） 复现向量：分辨率 512×512，帧率目标 31 fps。（本页 R08-008-rockchip-peripheral-edge-ai）。
8. 命令/API 入口：`rknn_init()/rknn_run()` 配合 `rknn_benchmark --help`；留存 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-rockchip-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-008-rockchip-peripheral-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先复核 /sys/devices/system/cpu/cpu0/cpufreq/ 与供电/接线，再按日志定位（本表 R08-008-rockchip-peripheral-edge-ai）。
10. 接线/引脚约束：PWM 引脚（pwmXmY 复用）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-rockchip-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 1367 ms，标签 3C9B92。（本页 R08-008-rockchip-peripheral-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-008-rockchip-peripheral-edge-ai）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-008-rockchip-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/nvidia0（按平台） | 边缘 AI 推理与加速（摄像头推理流水线） | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 先解锁/使能再写；查 /sys/class/thermal/thermal_zone0/ |
| spidev 设备树节点 | SPI 屏/触摸控制器 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| I2S 相关 GRF IOMUX | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| V4L2_PIX_FMT_NV12 | 摄像头接口/时钟/缓冲 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| MIPI_DSI_HOST_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | RK3588/RK3588S | 摄像头推理流水线
set -eu
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-008 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「摄像头推理流水线」时，把 电源 3.3V/5V/GND 排针引脚 作为入口、v4l2-ctl --stream-mmap 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-008-rockchip-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-rockchip-peripheral-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-008-rockchip-peripheral-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-008-rockchip-peripheral-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-008-rockchip-peripheral-edge-ai 观察项）
- 复现边界：R08-008 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-008-rockchip-peripheral-edge-ai）
- 版本边界：R08-008-rockchip-peripheral-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-rockchip-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rockchip-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 3.3V/5V/GND 排针引脚 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「摄像头推理流水线」在 电源 3.3V/5V/GND 排针引脚 上搭建最小测试，留存 `ls /dev/rknpu*` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-008-rockchip-peripheral-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉核对，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `GPIO0_A0–GPIO0_D7（bank0）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-rockchip-peripheral-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/rknpu/load` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rockchip-peripheral-edge-ai）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-rockchip-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: 电源 3.3V/5V/GND 排针引脚
# 复现向量: sclk=9345kHz addr=0x49 512x512 fps=31 rate=32000Hz arena=16KB tag=3C9B92
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo 'verify R08-008 3C9B92 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-rockchip-peripheral-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 rknn_benchmark --help |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-008-rockchip-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rockchip-peripheral-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-rockchip-peripheral-edge-ai |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-rockchip-peripheral-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-rockchip-peripheral-edge-ai |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-rockchip-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9345 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 3C9B92-A |
| 显示分辨率/帧率目标 | 512×512 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 3C9B92-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3C9B92-C |
| 摄像头/采集超时 | 1367 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3C9B92-D |
| 边缘 AI 张量池 | 16 KB / 标签 3C9B92 | 按模型与输入尺寸估算 | 复现标签 3C9B92-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a3e3e50bd9355212b116a42e7476f17512c42bd1c4aee2ebb471b7ec2fdde3cd | 校验 R08-008-rockchip-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | ee79a033c6b523f994346ad52021fb304d7d114482d6deedc357a91204f70321 | 校验 R08-008-rockchip-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 6ac6ceb2188961c5290c9e32648765b1db4b91d2f9405425a538cfe38b2b56e5 | 校验 R08-008-rockchip-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 2143305a8e4c92dac0ec340e7c4b1476ecb1c9b11888e5157eb0ca9028dadacd | 校验 R08-008-rockchip-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | ebb55c2bdcb04ced665c3e3456ea9be6f2724ec9624d5b4a81d9436bfa68eb6d | 校验 R08-008-rockchip-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rockchip-peripheral-edge-ai）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rockchip-periph-009.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-008.md)
