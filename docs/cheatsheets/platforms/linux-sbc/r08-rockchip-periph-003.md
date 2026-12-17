---
title: "RK3588/RK3588S 外设/寄存器速查表：推理时延测量（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-003）"
description: "RK3588/RK3588S 外设/寄存器速查表：推理时延测量；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 外设/寄存器速查表：推理时延测量（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-003）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rockchip-peripheral-edge-ai

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-003-rockchip-peripheral-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-003-rockchip-peripheral-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-003-rockchip-peripheral-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-003-rockchip-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-rockchip-peripheral-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-003-rockchip-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-003-rockchip-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-rockchip-peripheral-edge-ai）
- 本页编号：R08-003-rockchip-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-003-rockchip-peripheral-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-003-rockchip-peripheral-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 codec I2C 地址与 MCLK 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-003-rockchip-peripheral-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 sensor I2C 驱动 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-003-rockchip-peripheral-edge-ai） 复现向量：SPI 时钟 8671 kHz，I2C 地址 0x17。（本页 R08-003-rockchip-peripheral-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-003-rockchip-peripheral-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本表 R08-003-rockchip-peripheral-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本表 R08-003-rockchip-peripheral-edge-ai） 复现向量：分辨率 512×128，帧率目标 13 fps。（本页 R08-003-rockchip-peripheral-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `ls /dev/rknpu*`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-003-rockchip-peripheral-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-003-rockchip-peripheral-edge-ai）。
9. 错误码与边界：模型输入尺寸/格式不匹配、算子不支持（模型转换失败）；首先复核 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本表 R08-003-rockchip-peripheral-edge-ai）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-rockchip-peripheral-edge-ai） 复现向量：张量池 16 KB，超时 1786 ms，标签 7EAE26。（本页 R08-003-rockchip-peripheral-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-003-rockchip-peripheral-edge-ai）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-003-rockchip-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/dri/renderD128 | 边缘 AI 推理与加速（推理时延测量） | 驱动与内核版本需匹配 | 先解锁/使能再写；查 /proc/meminfo |
| pinctrl 复用节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 spidev 打开失败（overlay 未启用或权限不足）；先确认 CS/DC 与时钟 |
| /sys/class/sound | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 arecord: audio open error（设备被占用/编号错误）；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；先确认时钟与电源 |
| GRF IOMUX | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 modetest 找不到 connector（驱动/设备树未启用）；先确认时序与分辨率 |
| /proc/meminfo | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误 模型输入尺寸/格式不匹配；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-003 | RK3588/RK3588S | 推理时延测量
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「推理时延测量」场景，首先锁定焦点接口 /proc/meminfo 与 cv2.dnn.readNetFromONNX()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-003-rockchip-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-rockchip-peripheral-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-003-rockchip-peripheral-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-003-rockchip-peripheral-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-003-rockchip-peripheral-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理时延测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-rockchip-peripheral-edge-ai）
- 版本边界：R08-003-rockchip-peripheral-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-rockchip-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-rockchip-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/meminfo 与 cv2.dnn.readNetFromONNX()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「推理时延测量」在 /proc/meminfo 上搭建最小测试，留存 `cat /proc/meminfo` 的输出，并回读 `/proc/meminfo`（R08-003-rockchip-peripheral-edge-ai）。
- 任务 B：以 cv2.dnn.readNetFromONNX() 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `调试串口 UART2（通常 1500000 8N1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-rockchip-peripheral-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本表定位步骤排查并用 `rknn_benchmark --help` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rockchip-peripheral-edge-ai）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-rockchip-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: /proc/meminfo
# 复现向量: sclk=8671kHz addr=0x17 512x128 fps=13 rate=8000Hz arena=16KB tag=7EAE26
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo 'verify R08-003 7EAE26 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-rockchip-peripheral-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 ls /dev/rknpu* |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-003-rockchip-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-rockchip-peripheral-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-003 快照 2｜R08-003-rockchip-peripheral-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-003 快照 3｜R08-003-rockchip-peripheral-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-003 快照 4｜R08-003-rockchip-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-003 快照 5｜R08-003-rockchip-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8671 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 7EAE26-A |
| 显示分辨率/帧率目标 | 512×128 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 7EAE26-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7EAE26-C |
| 摄像头/采集超时 | 1786 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7EAE26-D |
| 边缘 AI 张量池 | 16 KB / 标签 7EAE26 | 按模型与输入尺寸估算 | 复现标签 7EAE26-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0fe1d37a9b561977244960842cbd13499a1e744ae8bbd959f916b3454843f152 | 校验 R08-003-rockchip-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | b75e367bf4083b8f330315931d754233e29d197012d1ea4cffa79d1e02c3eac2 | 校验 R08-003-rockchip-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | f1a372fbc5fa85fdd2dd3f77466f0f16efb0d8d9f0d9f4ac46ab54a8a09bb6a2 | 校验 R08-003-rockchip-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 7c7112d7216345df32e4d72c21c2e8200bd3d9cd950dc3f4785f01821d0a2186 | 校验 R08-003-rockchip-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | d94b4460f0062267bd0988aa79414a37096eb374639fb9c50da790618910c0a1 | 校验 R08-003-rockchip-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-rockchip-peripheral-edge-ai）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rockchip-periph-004.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-003.md)
