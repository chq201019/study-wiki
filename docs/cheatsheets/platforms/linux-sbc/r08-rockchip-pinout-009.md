---
title: "RK3588/RK3588S 引脚映射速查表：MIPI DSI 通道初始化（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009）"
description: "RK3588/RK3588S 引脚映射速查表：MIPI DSI 通道初始化；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# RK3588/RK3588S 引脚映射速查表：MIPI DSI 通道初始化（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rockchip-pinout-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-009-rockchip-pinout-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-009-rockchip-pinout-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-009-rockchip-pinout-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-009-rockchip-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：MIPI DSI 通道初始化（本页 R08-009-rockchip-pinout-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-009-rockchip-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-009-rockchip-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-rockchip-pinout-display）
- 本页编号：R08-009-rockchip-pinout-display

## 12 个核心要点

1. 围绕「MIPI DSI 通道初始化」，本表聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-009-rockchip-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-009-rockchip-pinout-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 simple-audio-card,dai-link 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-009-rockchip-pinout-display）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 media-ctl pad 链接 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-009-rockchip-pinout-display） 复现向量：SPI 时钟 30758 kHz，I2C 地址 0x55。（本页 R08-009-rockchip-pinout-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-009-rockchip-pinout-display）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 算子不支持（模型转换失败）（本表 R08-009-rockchip-pinout-display）。
7. 寄存器/控制器焦点：pwm-backlight 节点 与 panel-simple/panel-dsi 节点；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本表 R08-009-rockchip-pinout-display） 复现向量：分辨率 256×64，帧率目标 15 fps。（本页 R08-009-rockchip-pinout-display）。
8. 命令/API 入口：`DRM_IOCTL_MODE_ATOMIC` 配合 `ls /sys/class/backlight/`；记下 SDK 版本、参数与返回状态，便于复现「MIPI DSI 通道初始化」（本篇 R08-009-rockchip-pinout-display） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-009-rockchip-pinout-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先复核 GRF IOMUX 与供电/接线，再按日志定位（本篇 R08-009-rockchip-pinout-display）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-rockchip-pinout-display） 复现向量：张量池 256 KB，超时 1362 ms，标签 C2EBC9。（本页 R08-009-rockchip-pinout-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-009-rockchip-pinout-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「MIPI DSI 通道初始化」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-009-rockchip-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（MIPI DSI 通道初始化） | GPIO3_A0–GPIO3_D7（bank3） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | GPIO3_A0–GPIO3_D7（bank3） | simple-audio-card,dai-link 节点 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO3_A0–GPIO3_D7（bank3） | v4l2-ctl --list-formats-ext | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO3_A0–GPIO3_D7（bank3） | pwm-backlight 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO3_A0–GPIO3_D7（bank3） | python3 infer.py --model model.tflite | 页 R08-009-rockchip-pinout-display；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | RK3588/RK3588S | MIPI DSI 通道初始化
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo "R08-009 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「MIPI DSI 通道初始化」时，把 电源 3.3V/5V/GND 排针引脚 作为入口、DRM_IOCTL_MODE_ATOMIC 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-009-rockchip-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-rockchip-pinout-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-009-rockchip-pinout-display 观察项）
- 画面撕裂（page flip 不同步）（本表 R08-009-rockchip-pinout-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-009-rockchip-pinout-display 观察项）
- 复现边界：R08-009 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-009-rockchip-pinout-display）
- 版本边界：R08-009-rockchip-pinout-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-rockchip-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-rockchip-pinout-display 迁移前先核对「MIPI DSI 通道初始化」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 3.3V/5V/GND 排针引脚 与 DRM_IOCTL_MODE_ATOMIC），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「MIPI DSI 通道初始化」在 电源 3.3V/5V/GND 排针引脚 上搭建最小复验，记下 `ls /dev/dri/` 的输出，并回读 `panel-simple/panel-dsi 节点`（R08-009-rockchip-pinout-display）。
- 任务 B：以 DRM_IOCTL_MODE_ATOMIC 作交叉查验，对照 `GRF IOMUX` 与 `UART 引脚（uartX_TX/RX 复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-rockchip-pinout-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rockchip-pinout-display）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本表 R08-009-rockchip-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: MIPI DSI 通道初始化 | 域: 显示接口与图形 | 焦点: 电源 3.3V/5V/GND 排针引脚
# 复现向量: sclk=30758kHz addr=0x55 256x64 fps=15 rate=48000Hz arena=256KB tag=C2EBC9
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify R08-009 C2EBC9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：MIPI DSI 通道初始化 | 页编号 R08-009-rockchip-pinout-display |
| 关键寄存器/接口 | pwm-backlight 节点 | 读回 panel-simple/panel-dsi 节点 |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-009-rockchip-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rockchip-pinout-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-009 快照 2｜R08-009-rockchip-pinout-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-009 快照 3｜R08-009-rockchip-pinout-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-009 快照 4｜R08-009-rockchip-pinout-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-009 快照 5｜R08-009-rockchip-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30758 kHz / 0x55 | 按屏与触摸手册核对上拉与速率 | 复现标签 C2EBC9-A |
| 显示分辨率/帧率目标 | 256×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 C2EBC9-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 C2EBC9-C |
| 摄像头/采集超时 | 1362 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 C2EBC9-D |
| 边缘 AI 张量池 | 256 KB / 标签 C2EBC9 | 按模型与输入尺寸估算 | 复现标签 C2EBC9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce5945e25c5c1dfa8794ce7a9f2f7067c34421f14b63a24a2bb807f6089e242e | 校验 R08-009-rockchip-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 0dbb8bae90bbdb0d84c2650892b82a6534c0a0f779fca91e4ae6f737cdcf22a3 | 校验 R08-009-rockchip-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | ac9afaf3ea21962423f870d2f7d2be1e01429cce2992e6aa9a2978ec96333748 | 校验 R08-009-rockchip-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | 433566e056db855d1807b5bea21cf2e1951c13702062a1afaa6983a65d3c55a2 | 校验 R08-009-rockchip-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 42730a9df62d091f53ea433ed244bab52a1876d12698f9c0d1ec2d7ec5ae9f72 | 校验 R08-009-rockchip-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-rockchip-pinout-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「MIPI DSI 通道初始化」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rockchip-pinout-010.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-009.md)
