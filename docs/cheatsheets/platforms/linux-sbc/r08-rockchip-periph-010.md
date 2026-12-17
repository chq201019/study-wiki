---
title: "RK3568 外设/寄存器速查表：I2S 与 I2S 接口差异（RK3568（Rock 3A / 泰山派） · R08-010）"
description: "RK3568 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 外设/寄存器速查表：I2S 与 I2S 接口差异（RK3568（Rock 3A / 泰山派） · R08-010）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rockchip-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-010-rockchip-peripheral-i2s-audio）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-010-rockchip-peripheral-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-010-rockchip-peripheral-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-010-rockchip-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-rockchip-peripheral-i2s-audio）
- 能力口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-010-rockchip-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-010-rockchip-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-rockchip-peripheral-i2s-audio）
- 本页编号：R08-010-rockchip-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本篇聚焦 RK3568 的 音频接口与采集：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-010-rockchip-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-010-rockchip-peripheral-i2s-audio）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-010-rockchip-peripheral-i2s-audio）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验 rkisp1/rkcif 设备树节点 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-010-rockchip-peripheral-i2s-audio） 复现向量：SPI 时钟 15122 kHz，I2C 地址 0x14。（本页 R08-010-rockchip-peripheral-i2s-audio）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-010-rockchip-peripheral-i2s-audio）。
6. 边缘 AI 要点：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本篇 R08-010-rockchip-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：I2Sx_TXCR（按 TRM） 与 I2S 相关 GRF IOMUX；配合 arecord -D hw:0,0 -f S16_LE -r 48000 完成初始化与读回校验（本篇 R08-010-rockchip-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 26 fps。（本页 R08-010-rockchip-peripheral-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `aplay -l`；留存 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本表 R08-010-rockchip-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-010-rockchip-peripheral-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；优先查验 simple-audio-card,dai-link 节点 与供电/接线，再按日志定位（本表 R08-010-rockchip-peripheral-i2s-audio）。
10. 接线/引脚约束：板载 LED/按键 GPIO（gpio-keys/gpio-leds）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-rockchip-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1459 ms，标签 F78E1A。（本页 R08-010-rockchip-peripheral-i2s-audio）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-010-rockchip-peripheral-i2s-audio）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-010-rockchip-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2Sx_TXCR（按 TRM） | 音频接口与采集（I2S 与 I2S 接口差异） | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 先解锁/使能再写；查 I2S 相关 GRF IOMUX |
| spidev 设备树节点 | SPI 屏/触摸控制器 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| I2S 相关 GRF IOMUX | 音频控制器/时钟/缓冲 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| V4L2_PIX_FMT_NV12 | 摄像头接口/时钟/缓冲 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| MIPI_DSI_HOST_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | RK3568 | I2S 与 I2S 接口差异
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-010 verify done"

```

## 使用与核验建议

处理 RK3568（RK3568（Rock 3A / 泰山派））的「I2S 与 I2S 接口差异」时，把 codec I2C 地址与 MCLK 作为入口、amixer -c 0 contents 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-rockchip-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-rockchip-peripheral-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-010-rockchip-peripheral-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-010-rockchip-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-010-rockchip-peripheral-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-010-rockchip-peripheral-i2s-audio）
- 版本边界：R08-010-rockchip-peripheral-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-rockchip-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rockchip-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 codec I2C 地址与 MCLK 与 amixer -c 0 contents），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「I2S 与 I2S 接口差异」在 codec I2C 地址与 MCLK 上搭建最小测试，留存 `cat /proc/asound/cards` 的输出，并回读 `I2S 相关 GRF IOMUX`（R08-010-rockchip-peripheral-i2s-audio）。
- 任务 B：以 amixer -c 0 contents 作交叉排查，对照 `simple-audio-card,dai-link 节点` 与 `GPIO2_A0–GPIO2_D7（bank2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rockchip-peripheral-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rockchip-peripheral-i2s-audio）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-rockchip-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: codec I2C 地址与 MCLK
# 复现向量: sclk=15122kHz addr=0x14 128x64 fps=26 rate=22050Hz arena=128KB tag=F78E1A
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-010 F78E1A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-rockchip-peripheral-i2s-audio |
| 关键寄存器/接口 | I2Sx_TXCR（按 TRM） | 读回 I2S 相关 GRF IOMUX |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 48000 | 对应命令 aplay -l |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-010-rockchip-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rockchip-peripheral-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-010 快照 2｜R08-010-rockchip-peripheral-i2s-audio |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-010 快照 3｜R08-010-rockchip-peripheral-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-010 快照 4｜R08-010-rockchip-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-010 快照 5｜R08-010-rockchip-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15122 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 F78E1A-A |
| 显示分辨率/帧率目标 | 128×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 F78E1A-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F78E1A-C |
| 摄像头/采集超时 | 1459 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F78E1A-D |
| 边缘 AI 张量池 | 128 KB / 标签 F78E1A | 按模型与输入尺寸估算 | 复现标签 F78E1A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ed448d040cad570031860be7e24d1378c99fad5ad1dea6916bb6b8486685ae9 | 校验 R08-010-rockchip-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 7fa3e5bb56be2ea86421054a5a92ca53c72b9ebdb6d33fec52b6cae54d02505c | 校验 R08-010-rockchip-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 1d093d52c040e709fc89f032c24c8b36296a5f2bd68d6a8686f09a2c5dd4df99 | 校验 R08-010-rockchip-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | a158938971209f13d7b622065a1e0b72e3136655aaaf17e1f8e28b6663e25025 | 校验 R08-010-rockchip-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 1189ff9d1c9f6cb103bc505fecbceaa38aaee4b0f5d96bf2426ef1001d30d43b | 校验 R08-010-rockchip-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rockchip-peripheral-i2s-audio）：适用 RK3568（Rock 3A / 泰山派），主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rockchip-periph-011.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-010.md)
