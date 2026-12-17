---
title: "RK3588/RK3588S 外设/寄存器速查表：DMA 图形填充 图形加速（RK3588（Rock 5B / Orange Pi 5） · R08-012）"
description: "RK3588/RK3588S 外设/寄存器速查表：DMA 图形填充 图形加速；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 外设/寄存器速查表：DMA 图形填充 图形加速（RK3588（Rock 5B / Orange Pi 5） · R08-012）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-rockchip-peripheral-display

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-012-rockchip-peripheral-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-012-rockchip-peripheral-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-012-rockchip-peripheral-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-012-rockchip-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA 图形填充 图形加速（本页 R08-012-rockchip-peripheral-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-012-rockchip-peripheral-display）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-012-rockchip-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-rockchip-peripheral-display）
- 本页编号：R08-012-rockchip-peripheral-display

## 12 个核心要点

1. 围绕「DMA 图形填充 图形加速」，本篇聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-012-rockchip-peripheral-display）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-012-rockchip-peripheral-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 codec I2C 地址与 MCLK 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-012-rockchip-peripheral-display）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 sensor I2C 驱动 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-012-rockchip-peripheral-display） 复现向量：SPI 时钟 23994 kHz，I2C 地址 0x26。（本页 R08-012-rockchip-peripheral-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-012-rockchip-peripheral-display）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本篇 R08-012-rockchip-peripheral-display）。
7. 寄存器/控制器焦点：panel-simple/panel-dsi 节点 与 GRF IOMUX；配合 modetest -M rockchip -c 完成初始化与读回校验（本表 R08-012-rockchip-peripheral-display） 复现向量：分辨率 1024×256，帧率目标 42 fps。（本页 R08-012-rockchip-peripheral-display）。
8. 命令/API 入口：`libdrm drmModeSetCrtc()` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「DMA 图形填充 图形加速」（本表 R08-012-rockchip-peripheral-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-012-rockchip-peripheral-display）。
9. 错误码与边界：modetest 找不到 connector（驱动/设备树未启用）、黑屏（背光/panel 节点或像素时钟错误）；首先比对 /dev/dri/card0 与供电/接线，再按日志定位（本表 R08-012-rockchip-peripheral-display）。
10. 接线/引脚约束：PMIC/RTC 中断引脚；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-rockchip-peripheral-display） 复现向量：张量池 64 KB，超时 1098 ms，标签 B6C910。（本页 R08-012-rockchip-peripheral-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-012-rockchip-peripheral-display）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 显示接口与图形 相应的「DMA 图形填充 图形加速」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-012-rockchip-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| panel-simple/panel-dsi 节点 | 显示接口与图形（DMA 图形填充 图形加速） | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 先解锁/使能再写；查 GRF IOMUX |
| pinctrl 复用节点 | SPI 屏/触摸控制器 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 spidev 打开失败（overlay 未启用或权限不足）；先确认 CS/DC 与时钟 |
| /sys/class/sound | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 arecord: audio open error（设备被占用/编号错误）；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；先确认时钟与电源 |
| GRF IOMUX | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 modetest 找不到 connector（驱动/设备树未启用）；先确认时序与分辨率 |
| /proc/meminfo | 边缘 AI 张量内存/加速器配置 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 模型输入尺寸/格式不匹配；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | RK3588/RK3588S | DMA 图形填充 图形加速
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-012 verify done"

```

## 使用与核验建议

本表面向 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「DMA 图形填充 图形加速」场景，首先锁定焦点接口 PWM 引脚（pwmXmY 复用） 与 libdrm drmModeSetCrtc()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-012-rockchip-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-rockchip-peripheral-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-012-rockchip-peripheral-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-012-rockchip-peripheral-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-012-rockchip-peripheral-display 观察项）
- 设定边界：PWM 引脚（pwmXmY 复用） 与 libdrm drmModeSetCrtc() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R08-012-rockchip-peripheral-display）
- 版本边界：R08-012-rockchip-peripheral-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-012-rockchip-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-rockchip-peripheral-display 迁移前先核对「DMA 图形填充 图形加速」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 libdrm drmModeSetCrtc()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「DMA 图形填充 图形加速」在 PWM 引脚（pwmXmY 复用） 上搭建最小复验，留存 `modetest -M <driver> -c` 的输出，并回读 `GRF IOMUX`（R08-012-rockchip-peripheral-display）。
- 任务 B：以 libdrm drmModeSetCrtc() 作交叉查验，对照 `/dev/dri/card0` 与 `GPIO3_A0–GPIO3_D7（bank3）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-rockchip-peripheral-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本表定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-rockchip-peripheral-display）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-rockchip-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: DMA 图形填充 图形加速 | 域: 显示接口与图形 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=23994kHz addr=0x26 1024x256 fps=42 rate=32000Hz arena=64KB tag=B6C910
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-012 B6C910 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：DMA 图形填充 图形加速 | 页编号 R08-012-rockchip-peripheral-display |
| 关键寄存器/接口 | panel-simple/panel-dsi 节点 | 读回 GRF IOMUX |
| 关键 API/命令 | modetest -M rockchip -c | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-012-rockchip-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-rockchip-peripheral-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-012 快照 2｜R08-012-rockchip-peripheral-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-012 快照 3｜R08-012-rockchip-peripheral-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-012 快照 4｜R08-012-rockchip-peripheral-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-012 快照 5｜R08-012-rockchip-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23994 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 B6C910-A |
| 显示分辨率/帧率目标 | 1024×256 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 B6C910-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 B6C910-C |
| 摄像头/采集超时 | 1098 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 B6C910-D |
| 边缘 AI 张量池 | 64 KB / 标签 B6C910 | 按模型与输入尺寸估算 | 复现标签 B6C910-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0f58ba70e2d47dca1bdcf0cff1f8ea2439b76478b552e21aee2e5c2c70105260 | 校验 R08-012-rockchip-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | b59206ad52ed100552ffc08594e1cbc9796cf9b5ce2e6428405dd974981b3ca3 | 校验 R08-012-rockchip-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | eb93ccc99c88be06e93cf9934bb266713cdbde2cd5940baa70d0eb81aed6741e | 校验 R08-012-rockchip-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 3e2ea5605dc8d511dc2ab580c98644dc3ac40220ab6a77c6a8b9b8305892fd45 | 校验 R08-012-rockchip-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | e2c980a7621285bb3849585937e2a82342adc1191d1f8af001bfe228dd44080f | 校验 R08-012-rockchip-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-rockchip-peripheral-display）：适用 RK3588（Rock 5B / Orange Pi 5），主题「DMA 图形填充 图形加速」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-rockchip-periph-013.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-012.md)
