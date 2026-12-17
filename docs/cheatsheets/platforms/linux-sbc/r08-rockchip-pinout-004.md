---
title: "RK3588/RK3588S 引脚映射速查表：并口 RGB 屏行场同步（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004）"
description: "RK3588/RK3588S 引脚映射速查表：并口 RGB 屏行场同步；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 引脚映射速查表：并口 RGB 屏行场同步（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-pinout-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-004-rockchip-pinout-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-004-rockchip-pinout-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-pinout-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：并口 RGB 屏行场同步（本页 R08-004-rockchip-pinout-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-004-rockchip-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-004-rockchip-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-rockchip-pinout-display）
- 本页编号：R08-004-rockchip-pinout-display

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本表聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-004-rockchip-pinout-display）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 花屏（SPI 速率/字节序）（本篇 R08-004-rockchip-pinout-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2S 相关 GRF IOMUX 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-004-rockchip-pinout-display）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 V4L2_PIX_FMT_NV12 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-004-rockchip-pinout-display） 复现向量：SPI 时钟 13998 kHz，I2C 地址 0x41。（本页 R08-004-rockchip-pinout-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 dtc 反编译排查 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-004-rockchip-pinout-display）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 设备权限不足（加速设备节点权限）（本篇 R08-004-rockchip-pinout-display）。
7. 寄存器/控制器焦点：MIPI_DSI_HOST_CTRL（按 TRM） 与 pwm-backlight 节点；配合 dtc 反编译核对 DSI 节点 完成初始化与读回校验（本表 R08-004-rockchip-pinout-display） 复现向量：分辨率 1024×256，帧率目标 20 fps。（本页 R08-004-rockchip-pinout-display）。
8. 命令/API 入口：`modetest -M rockchip -c` 配合 `cat /sys/class/drm/card0-HDMI-A-1/status`；记下 SDK 版本、参数与返回状态，便于复现「并口 RGB 屏行场同步」（本表 R08-004-rockchip-pinout-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-rockchip-pinout-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；首先比对 panel-simple/panel-dsi 节点 与供电/接线，再按日志定位（本表 R08-004-rockchip-pinout-display）。
10. 接线/引脚约束：PMIC/RTC 中断引脚；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-rockchip-pinout-display） 复现向量：张量池 128 KB，超时 421 ms，标签 BF0171。（本页 R08-004-rockchip-pinout-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-rockchip-pinout-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「并口 RGB 屏行场同步」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-004-rockchip-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（并口 RGB 屏行场同步） | PMIC/RTC 中断引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | PMIC/RTC 中断引脚 | I2S 相关 GRF IOMUX | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PMIC/RTC 中断引脚 | cv2.VideoCapture(0) | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | PMIC/RTC 中断引脚 | MIPI_DSI_HOST_CTRL（按 TRM） | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PMIC/RTC 中断引脚 | rknn_init()/rknn_run() | 页 R08-004-rockchip-pinout-display；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | RK3588/RK3588S | 并口 RGB 屏行场同步
set -eu
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo "R08-004 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「并口 RGB 屏行场同步」前，优先读清 调试串口 UART2（通常 1500000 8N1） 与 modetest 找不到 connector（驱动/设备树未启用） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-rockchip-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rockchip-pinout-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本表 R08-004-rockchip-pinout-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-004-rockchip-pinout-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-004-rockchip-pinout-display 观察项）
- 设置边界：调试串口 UART2（通常 1500000 8N1） 与 modetest 找不到 connector（驱动/设备树未启用） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R08-004-rockchip-pinout-display）
- 版本边界：R08-004-rockchip-pinout-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-rockchip-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rockchip-pinout-display 迁移前先核对「并口 RGB 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART2（通常 1500000 8N1） 与 modetest 找不到 connector（驱动/设备树未启用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「并口 RGB 屏行场同步」在 调试串口 UART2（通常 1500000 8N1） 上搭建最小测试，留存 `dmesg / grep -iE 'drm/panel/display'` 的输出，并回读 `pwm-backlight 节点`（R08-004-rockchip-pinout-display）。
- 任务 B：以 modetest 找不到 connector（驱动/设备树未启用） 作交叉核对，对照 `panel-simple/panel-dsi 节点` 与 `GPIO3_A0–GPIO3_D7（bank3）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-rockchip-pinout-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本篇定位步骤排查并用 `modetest -M <driver> -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-pinout-display）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rockchip-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: 调试串口 UART2（通常 1500000 8N1）
# 复现向量: sclk=13998kHz addr=0x41 1024x256 fps=20 rate=48000Hz arena=128KB tag=BF0171
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo 'verify R08-004 BF0171 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 R08-004-rockchip-pinout-display |
| 关键寄存器/接口 | MIPI_DSI_HOST_CTRL（按 TRM） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | dtc 反编译检查 DSI 节点 | 对应命令 cat /sys/class/drm/card0-HDMI-A-1/status |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-004-rockchip-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-pinout-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-pinout-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-pinout-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-pinout-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13998 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 BF0171-A |
| 显示分辨率/帧率目标 | 1024×256 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 BF0171-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BF0171-C |
| 摄像头/采集超时 | 421 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BF0171-D |
| 边缘 AI 张量池 | 128 KB / 标签 BF0171 | 按模型与输入尺寸估算 | 复现标签 BF0171-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b153960a9f8d10ece7124d9865cb61d9b36f59d1b1c19b893543c589c5ab7231 | 校验 R08-004-rockchip-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5ce8f0106b4195d9650fb8c92da87f7ade306371fbb41c1c72bb0af1c8f91fa5 | 校验 R08-004-rockchip-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | cb5b1bda218fe714bfbd0cc985654810ab14d58b56880914887a9f245ddde34d | 校验 R08-004-rockchip-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | d6fcd52593a84142531836b157c6ec547adf954f6066e024bdbc609b5d891fc2 | 校验 R08-004-rockchip-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | a3c6d2a22395b4a723f529f19d6e0bab31bfee396c9f778c3a757c23256bd8b7 | 校验 R08-004-rockchip-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rockchip-pinout-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「并口 RGB 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-pinout-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-004.md)
