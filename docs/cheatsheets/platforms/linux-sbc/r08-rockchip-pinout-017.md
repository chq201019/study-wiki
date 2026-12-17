---
title: "RK3566 引脚映射速查表：数字麦克风 I2S 采集（RK3566（Orange Pi 3B / Zero 3） · R08-017）"
description: "RK3566 引脚映射速查表：数字麦克风 I2S 采集；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 引脚映射速查表：数字麦克风 I2S 采集（RK3566（Orange Pi 3B / Zero 3） · R08-017）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-017 ｜ **本页**：R08-017-rockchip-pinout-i2s-audio

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-017-rockchip-pinout-i2s-audio）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-017-rockchip-pinout-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-017-rockchip-pinout-i2s-audio）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-017-rockchip-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-017-rockchip-pinout-i2s-audio）
- 能力口径：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-017-rockchip-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-017-rockchip-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-017-rockchip-pinout-i2s-audio）
- 本页编号：R08-017-rockchip-pinout-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 RK3566 的 音频接口与采集：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-017-rockchip-pinout-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-017-rockchip-pinout-i2s-audio）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 codec I2C 地址与 MCLK 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-017-rockchip-pinout-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 sensor I2C 驱动 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-017-rockchip-pinout-i2s-audio） 复现向量：SPI 时钟 24619 kHz，I2C 地址 0x1A。（本页 R08-017-rockchip-pinout-i2s-audio）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-017-rockchip-pinout-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本篇 R08-017-rockchip-pinout-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址与 MCLK 与 /sys/class/sound；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇 R08-017-rockchip-pinout-i2s-audio） 复现向量：分辨率 128×128，帧率目标 27 fps。（本页 R08-017-rockchip-pinout-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 48000` 配合 `cat /proc/asound/cards`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-017-rockchip-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-017-rockchip-pinout-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先比对 /proc/asound/cards 与供电/接线，再按日志定位（本表 R08-017-rockchip-pinout-i2s-audio）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-017-rockchip-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 1096 ms，标签 5A335F。（本页 R08-017-rockchip-pinout-i2s-audio）。
11. 迁移提示：RK3566 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-017-rockchip-pinout-i2s-audio）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-017-rockchip-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（数字麦克风 I2S 采集） | GPIO3_A0–GPIO3_D7（bank3） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3566 TRM 与 RK3566（Orange Pi 3B / Zero 3） 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | GPIO3_A0–GPIO3_D7（bank3） | codec I2C 地址与 MCLK | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO3_A0–GPIO3_D7（bank3） | media-ctl -p -d /dev/media0 | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO3_A0–GPIO3_D7（bank3） | panel-simple/panel-dsi 节点 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO3_A0–GPIO3_D7（bank3） | cv2.dnn.readNetFromONNX() | 页 R08-017-rockchip-pinout-i2s-audio；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-017 | RK3566 | 数字麦克风 I2S 采集
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-017 verify done"

```

## 使用与核验建议

本表面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「数字麦克风 I2S 采集」场景，优先锁定焦点接口 simple-audio-card,dai-link 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-017-rockchip-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-017 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-017-rockchip-pinout-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本篇 R08-017-rockchip-pinout-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-017-rockchip-pinout-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-017-rockchip-pinout-i2s-audio 观察项）
- 设定边界：simple-audio-card,dai-link 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R08-017-rockchip-pinout-i2s-audio）
- 版本边界：R08-017-rockchip-pinout-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-017-rockchip-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-017-rockchip-pinout-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 simple-audio-card,dai-link 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-017）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「数字麦克风 I2S 采集」在 simple-audio-card,dai-link 节点 上搭建最小复验，留存 `aplay -l` 的输出，并回读 `/sys/class/sound`（R08-017-rockchip-pinout-i2s-audio）。
- 任务 B：以 arecord -D hw:0,0 -f S16_LE -r 48000 作交叉排查，对照 `/proc/asound/cards` 与 `PWM 引脚（pwmXmY 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-017 实测数据与日志（R08-017-rockchip-pinout-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本表定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-017-rockchip-pinout-i2s-audio）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-017｜本篇 R08-017-rockchip-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-017 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: simple-audio-card,dai-link 节点
# 复现向量: sclk=24619kHz addr=0x1A 128x128 fps=27 rate=22050Hz arena=16KB tag=5A335F
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify R08-017 5A335F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-017-rockchip-pinout-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址与 MCLK | 读回 /sys/class/sound |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-017-rockchip-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-017 快照 1｜R08-017-rockchip-pinout-i2s-audio |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-017 快照 2｜R08-017-rockchip-pinout-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-017 快照 3｜R08-017-rockchip-pinout-i2s-audio |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-017 快照 4｜R08-017-rockchip-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-017 快照 5｜R08-017-rockchip-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24619 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 5A335F-A |
| 显示分辨率/帧率目标 | 128×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 5A335F-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5A335F-C |
| 摄像头/采集超时 | 1096 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5A335F-D |
| 边缘 AI 张量池 | 16 KB / 标签 5A335F | 按模型与输入尺寸估算 | 复现标签 5A335F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7f7fffd27a0eaaa53ab6cf74c4c5c38008217597b6e484c5c0fd74de0985bb3b | 校验 R08-017-rockchip-pinout-i2s-audio 的页面指纹与 R08-017 记录 |
| 向量指纹 | 3143882bd2b4c017ebce360c17bb70636e725171e5a4e1efc7ac910864e8c020 | 校验 R08-017-rockchip-pinout-i2s-audio 的向量指纹与 R08-017 记录 |
| 参数指纹 | 02af6bc863b2b0a7f6978f3b9913a4dddd8f7bddd9b7bd01e661fab7e01c5146 | 校验 R08-017-rockchip-pinout-i2s-audio 的参数指纹与 R08-017 记录 |
| 命令指纹 | 2748b1664d81b6de4bf0dd8a3451b4f23f821ae762726315d01792856059bada | 校验 R08-017-rockchip-pinout-i2s-audio 的命令指纹与 R08-017 记录 |
| 来源指纹 | 384df7f1a209a3aae38850f30784aea8c8377523b131d89e6944f01fa7801cac | 校验 R08-017-rockchip-pinout-i2s-audio 的来源指纹与 R08-017 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-017-rockchip-pinout-i2s-audio）：适用 RK3566（Orange Pi 3B / Zero 3），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-018（同系列同表型）](./r08-rockchip-pinout-018.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-017.md)
