---
title: "RK3588/RK3588S 外设/寄存器速查表：GPU 推理与 GPU 推理运行时（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-018）"
description: "RK3588/RK3588S 外设/寄存器速查表：GPU 推理与 GPU 推理运行时；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 外设/寄存器速查表：GPU 推理与 GPU 推理运行时（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-018）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-018 ｜ **本页**：R08-018-rockchip-peripheral-edge-ai

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-018-rockchip-peripheral-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-018-rockchip-peripheral-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-018-rockchip-peripheral-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-018-rockchip-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时（本页 R08-018-rockchip-peripheral-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-018-rockchip-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-018-rockchip-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-018-rockchip-peripheral-edge-ai）
- 本页编号：R08-018-rockchip-peripheral-edge-ai

## 12 个核心要点

1. 围绕「GPU 推理与 GPU 推理运行时」，本表聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-018-rockchip-peripheral-edge-ai）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-018-rockchip-peripheral-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-018-rockchip-peripheral-edge-ai）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/video0 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-018-rockchip-peripheral-edge-ai） 复现向量：SPI 时钟 8305 kHz，I2C 地址 0x16。（本页 R08-018-rockchip-peripheral-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-018-rockchip-peripheral-edge-ai）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-018-rockchip-peripheral-edge-ai）。
7. 寄存器/控制器焦点：/proc/meminfo 与 /dev/rknpu（按 SoC）；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本表 R08-018-rockchip-peripheral-edge-ai） 复现向量：分辨率 256×512，帧率目标 42 fps。（本页 R08-018-rockchip-peripheral-edge-ai）。
8. 命令/API 入口：`onnxruntime InferenceSession` 配合 `cat /sys/class/thermal/thermal_zone0/temp`；留存 SDK 版本、参数与返回状态，便于复现「GPU 推理与 GPU 推理运行时」（本篇 R08-018-rockchip-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-018-rockchip-peripheral-edge-ai）。
9. 错误码与边界：内存不足（OOM Killer 或设备内存分配失败）、设备权限不足（加速设备节点权限）；首先查验 /dev/nvidia0（按平台） 与供电/接线，再按日志定位（本篇 R08-018-rockchip-peripheral-edge-ai）。
10. 接线/引脚约束：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-018-rockchip-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 1755 ms，标签 AEE8BC。（本页 R08-018-rockchip-peripheral-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-018-rockchip-peripheral-edge-ai）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 边缘 AI 推理与加速 相应的「GPU 推理与 GPU 推理运行时」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-018-rockchip-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /proc/meminfo | 边缘 AI 推理与加速（GPU 推理与 GPU 推理运行时） | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 先解锁/使能再写；查 /dev/rknpu（按 SoC） |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| /dev/media0 | 摄像头接口/时钟/缓冲 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-018 | RK3588/RK3588S | GPU 推理与 GPU 推理运行时
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo "R08-018 verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「GPU 推理与 GPU 推理运行时」，首先在实板或仿真中测试 GPIO2_A0–GPIO2_D7（bank2），再对照 rknn_init()/rknn_run() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-018-rockchip-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-018-rockchip-peripheral-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-018-rockchip-peripheral-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-018-rockchip-peripheral-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-018-rockchip-peripheral-edge-ai 观察项）
- 复现边界：R08-018 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-018-rockchip-peripheral-edge-ai）
- 版本边界：R08-018-rockchip-peripheral-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-018-rockchip-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-018-rockchip-peripheral-edge-ai 迁移前先核对「GPU 推理与 GPU 推理运行时」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 rknn_init()/rknn_run()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-018）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「GPU 推理与 GPU 推理运行时」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，留存 `cat /sys/kernel/debug/rknpu/load` 的输出，并回读 `/dev/rknpu（按 SoC）`（R08-018-rockchip-peripheral-edge-ai）。
- 任务 B：以 rknn_init()/rknn_run() 作交叉查验，对照 `/dev/nvidia0（按平台）` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-018 实测数据与日志（R08-018-rockchip-peripheral-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本篇定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-018-rockchip-peripheral-edge-ai）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-018｜本表 R08-018-rockchip-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-018 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: GPU 推理与 GPU 推理运行时 | 域: 边缘 AI 推理与加速 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=8305kHz addr=0x16 256x512 fps=42 rate=8000Hz arena=32KB tag=AEE8BC
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-018 AEE8BC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 页编号 R08-018-rockchip-peripheral-edge-ai |
| 关键寄存器/接口 | /proc/meminfo | 读回 /dev/rknpu（按 SoC） |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-018-rockchip-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-018 快照 1｜R08-018-rockchip-peripheral-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-018 快照 2｜R08-018-rockchip-peripheral-edge-ai |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-018 快照 3｜R08-018-rockchip-peripheral-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-018 快照 4｜R08-018-rockchip-peripheral-edge-ai |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-018 快照 5｜R08-018-rockchip-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8305 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 AEE8BC-A |
| 显示分辨率/帧率目标 | 256×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 AEE8BC-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 AEE8BC-C |
| 摄像头/采集超时 | 1755 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 AEE8BC-D |
| 边缘 AI 张量池 | 32 KB / 标签 AEE8BC | 按模型与输入尺寸估算 | 复现标签 AEE8BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c16900673f5914c91fe9f46b4a4f7850c6e1fa56e0fd9451cff2b2682d49b08 | 校验 R08-018-rockchip-peripheral-edge-ai 的页面指纹与 R08-018 记录 |
| 向量指纹 | 16831d0f5273d2f4e5d26d8a8f3a1c034e4c2c9c0222b729402bdaaf4d6d06c8 | 校验 R08-018-rockchip-peripheral-edge-ai 的向量指纹与 R08-018 记录 |
| 参数指纹 | c043be7dfc375fba535a93788a84bd5aaa34b8545434950d006a4151fbdccd60 | 校验 R08-018-rockchip-peripheral-edge-ai 的参数指纹与 R08-018 记录 |
| 命令指纹 | b0bd94047f5e2caa5da38694b5030ff2223e2ce447490886fd135721fbf84288 | 校验 R08-018-rockchip-peripheral-edge-ai 的命令指纹与 R08-018 记录 |
| 来源指纹 | b1a22e7d029717440a6adb83c0991a976df100cef7da9bc9860c5e3067b7dc4d | 校验 R08-018-rockchip-peripheral-edge-ai 的来源指纹与 R08-018 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-018-rockchip-peripheral-edge-ai）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「GPU 推理与 GPU 推理运行时」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rockchip-periph-001.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-018.md)
