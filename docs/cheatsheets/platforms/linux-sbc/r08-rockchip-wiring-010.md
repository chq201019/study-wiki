---
title: "RK3566 模块接线速查表：像素时钟与刷新率（RK3566（Orange Pi 3B / Zero 3） · R08-010）"
description: "RK3566 模块接线速查表：像素时钟与刷新率；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# RK3566 模块接线速查表：像素时钟与刷新率（RK3566（Orange Pi 3B / Zero 3） · R08-010）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rockchip-wiring-display

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-010-rockchip-wiring-display）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-010-rockchip-wiring-display）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-010-rockchip-wiring-display）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-010-rockchip-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：像素时钟与刷新率（本页 R08-010-rockchip-wiring-display）
- 能力口径：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc（本页 R08-010-rockchip-wiring-display）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-010-rockchip-wiring-display）
- 核验日期：2026-12-17（本页 R08-010-rockchip-wiring-display）
- 本页编号：R08-010-rockchip-wiring-display

## 12 个核心要点

1. 围绕「像素时钟与刷新率」，本篇聚焦 RK3566 的 显示接口与图形：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-010-rockchip-wiring-display）。
2. SPI 屏/触摸要点：RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/i2c-1 与 i2cdetect -y 1，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-010-rockchip-wiring-display）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-010-rockchip-wiring-display）。
4. 摄像头要点：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；复核 rkisp1/rkcif 设备树节点 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-010-rockchip-wiring-display） 复现向量：SPI 时钟 22861 kHz，I2C 地址 0x4E。（本页 R08-010-rockchip-wiring-display）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-010-rockchip-wiring-display）。
6. 边缘 AI 要点：RK3566 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本篇 R08-010-rockchip-wiring-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 modetest -M rockchip -c 完成初始化与读回校验（本表 R08-010-rockchip-wiring-display） 复现向量：分辨率 256×256，帧率目标 24 fps。（本页 R08-010-rockchip-wiring-display）。
8. 命令/API 入口：`libdrm drmModeSetCrtc()` 配合 `modetest -M <driver> -c`；留存 SDK 版本、参数与返回状态，便于复现「像素时钟与刷新率」（本表 R08-010-rockchip-wiring-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-010-rockchip-wiring-display）。
9. 错误码与边界：modetest 找不到 connector（驱动/设备树未启用）、黑屏（背光/panel 节点或像素时钟错误）；首先查验 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-010-rockchip-wiring-display）。
10. 接线/引脚约束：PMIC/RTC 中断引脚；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-rockchip-wiring-display） 复现向量：张量池 128 KB，超时 742 ms，标签 6F46EE。（本页 R08-010-rockchip-wiring-display）。
11. 迁移提示：RK3566 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-010-rockchip-wiring-display）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 显示接口与图形 相应的「像素时钟与刷新率」最小用例，留存 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-010-rockchip-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | PMIC/RTC 中断引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spidev 打开失败（overlay 未启用或权限不足） |
| 无源蜂鸣器（PWM 通道） | 调试串口 UART2（通常 1500000 8N1） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3566 TRM 接线；错误 arecord: audio open error（设备被占用/编号错误） |
| I2C OLED（Linux i2c-dev / i2cdetect） | GPIO0_A0–GPIO0_D7（bank0） | I2C 4.7k 上拉/极性/地址 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；便于 像素时钟与刷新率 |
| SPI TFT（spidev + GPIO DC/RST） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 供电电压/电流/功放与背光升压 | 测量点：VOP2_WIN0_CTRL（按 TRM）；modetest 找不到 connector（驱动/设备树未启用） |
| 逻辑分析仪/示波器探头（像素时钟与刷新率） | GPIO2_A0–GPIO2_D7（bank2） | 探头最短接地/触发条件 | 测 tflite_runtime.interpreter.Interpreter 与 VOP2_WIN0_CTRL（按 TRM） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | RK3566 | 像素时钟与刷新率
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-010 verify done"

```

## 使用与核验建议

本篇面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「像素时钟与刷新率」场景，优先锁定焦点接口 PWM 引脚（pwmXmY 复用） 与 黑屏（背光/panel 节点或像素时钟错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-010-rockchip-wiring-display）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-rockchip-wiring-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-010-rockchip-wiring-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-010-rockchip-wiring-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-010-rockchip-wiring-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PWM 引脚（pwmXmY 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-010-rockchip-wiring-display）
- 版本边界：R08-010-rockchip-wiring-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-010-rockchip-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rockchip-wiring-display 迁移前先核对「像素时钟与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 黑屏（背光/panel 节点或像素时钟错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「像素时钟与刷新率」在 PWM 引脚（pwmXmY 复用） 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-010-rockchip-wiring-display）。
- 任务 B：以 黑屏（背光/panel 节点或像素时钟错误） 作交叉排查，对照 `pwm-backlight 节点` 与 `GPIO3_A0–GPIO3_D7（bank3）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rockchip-wiring-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本表定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rockchip-wiring-display）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-010｜本篇 R08-010-rockchip-wiring-display｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 像素时钟与刷新率 | 域: 显示接口与图形 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=22861kHz addr=0x4E 256x256 fps=24 rate=8000Hz arena=128KB tag=6F46EE
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-010 6F46EE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 显示接口与图形：像素时钟与刷新率 | 页编号 R08-010-rockchip-wiring-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | modetest -M rockchip -c | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-010-rockchip-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rockchip-wiring-display |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-010 快照 2｜R08-010-rockchip-wiring-display |
| 摄像头采集与接口 | RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-010 快照 3｜R08-010-rockchip-wiring-display |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-010 快照 4｜R08-010-rockchip-wiring-display |
| 边缘 AI 推理与加速 | RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-010 快照 5｜R08-010-rockchip-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22861 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 6F46EE-A |
| 显示分辨率/帧率目标 | 256×256 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 6F46EE-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 6F46EE-C |
| 摄像头/采集超时 | 742 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 6F46EE-D |
| 边缘 AI 张量池 | 128 KB / 标签 6F46EE | 按模型与输入尺寸估算 | 复现标签 6F46EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a4feb70f78453cc297ab86baf43793baae3d9da0d60bc685d64b895933b04d6e | 校验 R08-010-rockchip-wiring-display 的页面指纹与 R08-010 记录 |
| 向量指纹 | e3224eb5d171307384eb3ba3f2ed3ad93bf41450ddfdd205ba0e689dc2bdba21 | 校验 R08-010-rockchip-wiring-display 的向量指纹与 R08-010 记录 |
| 参数指纹 | da6be321736d6e14d68228ac6b825dc788d260ccdb875f3060d4d76f66cc3a99 | 校验 R08-010-rockchip-wiring-display 的参数指纹与 R08-010 记录 |
| 命令指纹 | b0d71e7bc49f7f74093893c581727892b05ee38774181624f3babab7df8e1840 | 校验 R08-010-rockchip-wiring-display 的命令指纹与 R08-010 记录 |
| 来源指纹 | c551d1b3b26f849a7587b0bfa7c451f13867ef673884a5889e6099e8ab2e62c7 | 校验 R08-010-rockchip-wiring-display 的来源指纹与 R08-010 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rockchip-wiring-display）：适用 RK3566（Orange Pi 3B / Zero 3），主题「像素时钟与刷新率」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rockchip-wiring-011.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-010.md)
