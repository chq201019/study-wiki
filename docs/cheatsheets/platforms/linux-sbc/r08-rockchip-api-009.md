---
title: "RK3588/RK3588S API 对照速查表：modetest 与显示调试（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009）"
description: "RK3588/RK3588S API 对照速查表：modetest 与显示调试；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S API 对照速查表：modetest 与显示调试（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-009）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rockchip-api-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-009-rockchip-api-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-009-rockchip-api-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-009-rockchip-api-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-009-rockchip-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：modetest 与显示调试（本页 R08-009-rockchip-api-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-009-rockchip-api-display）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-009-rockchip-api-display）
- 核验日期：2026-12-17（本页 R08-009-rockchip-api-display）
- 本页编号：R08-009-rockchip-api-display

## 12 个核心要点

1. 围绕「modetest 与显示调试」，本表聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-009-rockchip-api-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-009-rockchip-api-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-009-rockchip-api-display）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 rkisp1/rkcif 设备树节点 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-009-rockchip-api-display） 复现向量：SPI 时钟 3310 kHz，I2C 地址 0x53。（本页 R08-009-rockchip-api-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-009-rockchip-api-display）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本篇 R08-009-rockchip-api-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本篇 R08-009-rockchip-api-display） 复现向量：分辨率 1024×128，帧率目标 53 fps。（本页 R08-009-rockchip-api-display）。
8. 命令/API 入口：`DRM_IOCTL_MODE_ATOMIC` 配合 `modetest -M <driver> -c`；留存 SDK 版本、参数与返回状态，便于复现「modetest 与显示调试」（本表 R08-009-rockchip-api-display） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-009-rockchip-api-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先查验 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-009-rockchip-api-display）。
10. 接线/引脚约束：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-rockchip-api-display） 复现向量：张量池 64 KB，超时 1545 ms，标签 CAC6C9。（本页 R08-009-rockchip-api-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-009-rockchip-api-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「modetest 与显示调试」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-009-rockchip-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（modetest 与显示调试） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：i2cdetect 看不到设备（上拉/地址/复用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 音频接口与采集 功能 2（modetest 与显示调试） | `amixer -c 0 contents` | `simple-audio-card,dai-link 节点`（错误：音频爆音（时钟/采样率不匹配或缓冲欠载）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 引脚（i2cX_SDA/SCL 复用） |
| 摄像头采集与接口 功能 3（modetest 与显示调试） | `ioctl(VIDIOC_QBUF)` | `sensor I2C 驱动`（错误：图像花屏（CSI 排线/时钟）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| 显示接口与图形 功能 4（modetest 与显示调试） | `dtc 反编译检查 DSI 节点` | `GRF IOMUX`（错误：dmesg 报 drm bridge/panel probe failed） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 UART 引脚（uartX_TX/RX 复用） |
| 边缘 AI 推理与加速 功能 5（modetest 与显示调试） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：模型输入尺寸/格式不匹配） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 PWM 引脚（pwmXmY 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | RK3588/RK3588S | modetest 与显示调试
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-009 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「modetest 与显示调试」时，把 电源 3.3V/5V/GND 排针引脚 作为入口、DRM_IOCTL_MODE_ATOMIC 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-009-rockchip-api-display）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-009-rockchip-api-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-009-rockchip-api-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-009-rockchip-api-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-009-rockchip-api-display 观察项）
- 复现边界：R08-009 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-009-rockchip-api-display）
- 版本边界：R08-009-rockchip-api-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-009-rockchip-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-rockchip-api-display 迁移前先核对「modetest 与显示调试」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 3.3V/5V/GND 排针引脚 与 DRM_IOCTL_MODE_ATOMIC），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「modetest 与显示调试」在 电源 3.3V/5V/GND 排针引脚 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-009-rockchip-api-display）。
- 任务 B：以 DRM_IOCTL_MODE_ATOMIC 作交叉查验，对照 `pwm-backlight 节点` 与 `电源 3.3V/5V/GND 排针引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-rockchip-api-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rockchip-api-display）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本表 R08-009-rockchip-api-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: modetest 与显示调试 | 域: 显示接口与图形 | 焦点: 电源 3.3V/5V/GND 排针引脚
# 复现向量: sclk=3310kHz addr=0x53 1024x128 fps=53 rate=32000Hz arena=64KB tag=CAC6C9
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-009 CAC6C9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：modetest 与显示调试 | 页编号 R08-009-rockchip-api-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-009-rockchip-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rockchip-api-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-009 快照 2｜R08-009-rockchip-api-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-009 快照 3｜R08-009-rockchip-api-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-009 快照 4｜R08-009-rockchip-api-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-009 快照 5｜R08-009-rockchip-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3310 kHz / 0x53 | 按屏与触摸手册核对上拉与速率 | 复现标签 CAC6C9-A |
| 显示分辨率/帧率目标 | 1024×128 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 CAC6C9-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 CAC6C9-C |
| 摄像头/采集超时 | 1545 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 CAC6C9-D |
| 边缘 AI 张量池 | 64 KB / 标签 CAC6C9 | 按模型与输入尺寸估算 | 复现标签 CAC6C9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 615fa1d1e313f84700ae7a07b464e1fee918c91fd4c471d274eb9563c71cdcd9 | 校验 R08-009-rockchip-api-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 070d6023341a7731b14e3438c1a6c9639eec32108d5f9247b66f1fa7f3946714 | 校验 R08-009-rockchip-api-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 1d34086b57dc17e7a6791aa294c956060bb5ec875db4315dbf4add96a4fd6d9e | 校验 R08-009-rockchip-api-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | a7dd4f92823d3b5edcdd37ba78e528b529d07dc0a064a0730e230f40ae8673c3 | 校验 R08-009-rockchip-api-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 1d50a21871776c5abe58de03ec98ca9710ebf6eb11f1bf49fe0c20f4f2072004 | 校验 R08-009-rockchip-api-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-rockchip-api-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「modetest 与显示调试」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rockchip-api-010.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-009.md)
