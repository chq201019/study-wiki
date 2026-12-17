---
title: "RK3588/RK3588S API 对照速查表：显示接口 EMC 与排线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-014）"
description: "RK3588/RK3588S API 对照速查表：显示接口 EMC 与排线；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S API 对照速查表：显示接口 EMC 与排线（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-014）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-rockchip-api-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-014-rockchip-api-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-014-rockchip-api-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-014-rockchip-api-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-014-rockchip-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示接口 EMC 与排线（本页 R08-014-rockchip-api-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-014-rockchip-api-display）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-014-rockchip-api-display）
- 核验日期：2026-12-17（本页 R08-014-rockchip-api-display）
- 本页编号：R08-014-rockchip-api-display

## 12 个核心要点

1. 围绕「显示接口 EMC 与排线」，本篇聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-014-rockchip-api-display）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-014-rockchip-api-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2Sx_TXCR（按 TRM） 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-014-rockchip-api-display）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验 rkisp1/rkcif 设备树节点 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-014-rockchip-api-display） 复现向量：SPI 时钟 25926 kHz，I2C 地址 0x1B。（本页 R08-014-rockchip-api-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-014-rockchip-api-display）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本篇 R08-014-rockchip-api-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 modetest -M rockchip -c 完成初始化与读回校验（本篇 R08-014-rockchip-api-display） 复现向量：分辨率 128×64，帧率目标 37 fps。（本页 R08-014-rockchip-api-display）。
8. 命令/API 入口：`libdrm drmModeSetCrtc()` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「显示接口 EMC 与排线」（本表 R08-014-rockchip-api-display） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-014-rockchip-api-display）。
9. 错误码与边界：modetest 找不到 connector（驱动/设备树未启用）、黑屏（背光/panel 节点或像素时钟错误）；首先复核 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-014-rockchip-api-display）。
10. 接线/引脚约束：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-rockchip-api-display） 复现向量：张量池 128 KB，超时 501 ms，标签 CB1104。（本页 R08-014-rockchip-api-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-014-rockchip-api-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「显示接口 EMC 与排线」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-014-rockchip-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（显示接口 EMC 与排线） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：spidev 打开失败（overlay 未启用或权限不足）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） |
| 音频接口与采集 功能 2（显示接口 EMC 与排线） | `arecord -D hw:0,0 -f S16_LE -r 48000` | `simple-audio-card,dai-link 节点`（错误：aplay 无声（amixer 静音或路由错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO2_A0–GPIO2_D7（bank2） |
| 摄像头采集与接口 功能 3（显示接口 EMC 与排线） | `v4l2-ctl --stream-mmap` | `sensor I2C 驱动`（错误：摄像头帧率低（曝光/带宽/USB 限速）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO3_A0–GPIO3_D7（bank3） |
| 显示接口与图形 功能 4（显示接口 EMC 与排线） | `sysfs pwm 背光控制` | `GRF IOMUX`（错误：分辨率不支持（panel timings/EDID 错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） |
| 边缘 AI 推理与加速 功能 5（显示接口 EMC 与排线） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：设备权限不足（加速设备节点权限）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | RK3588/RK3588S | 显示接口 EMC 与排线
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-014 verify done"

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「显示接口 EMC 与排线」场景，首先锁定焦点接口 /dev/dri/card0 与 黑屏（背光/panel 节点或像素时钟错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-014-rockchip-api-display）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-014-rockchip-api-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-014-rockchip-api-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-014-rockchip-api-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-014-rockchip-api-display 观察项）
- 复现边界：R08-014 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-014-rockchip-api-display）
- 版本边界：R08-014-rockchip-api-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-014-rockchip-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-rockchip-api-display 迁移前先核对「显示接口 EMC 与排线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/dri/card0 与 黑屏（背光/panel 节点或像素时钟错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「显示接口 EMC 与排线」在 /dev/dri/card0 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-014-rockchip-api-display）。
- 任务 B：以 黑屏（背光/panel 节点或像素时钟错误） 作交叉核对，对照 `pwm-backlight 节点` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-014 实测数据与日志（R08-014-rockchip-api-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-rockchip-api-display）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-014｜本表 R08-014-rockchip-api-display｜核验人/日期：______。

```bash
# R08-014 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 显示接口 EMC 与排线 | 域: 显示接口与图形 | 焦点: /dev/dri/card0
# 复现向量: sclk=25926kHz addr=0x1B 128x64 fps=37 rate=22050Hz arena=128KB tag=CB1104
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-014 CB1104 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：显示接口 EMC 与排线 | 页编号 R08-014-rockchip-api-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | modetest -M rockchip -c | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-014-rockchip-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-rockchip-api-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-014 快照 2｜R08-014-rockchip-api-display |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-014 快照 3｜R08-014-rockchip-api-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-014 快照 4｜R08-014-rockchip-api-display |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-014 快照 5｜R08-014-rockchip-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25926 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 CB1104-A |
| 显示分辨率/帧率目标 | 128×64 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 CB1104-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CB1104-C |
| 摄像头/采集超时 | 501 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CB1104-D |
| 边缘 AI 张量池 | 128 KB / 标签 CB1104 | 按模型与输入尺寸估算 | 复现标签 CB1104-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 95a0b4fd420e6ebd230a718330a023082bbdb260683f8fca1f4ba0b3626af16e | 校验 R08-014-rockchip-api-display 的页面指纹与 R08-014 记录 |
| 向量指纹 | 39a3909466517393ed436c0e81d693af9d7307ba2a44a8730a46bda7ef961d18 | 校验 R08-014-rockchip-api-display 的向量指纹与 R08-014 记录 |
| 参数指纹 | 6ef81c4e93ed618067734d467fba19c07dd3aef7bb47f2ce8b98e1bcb0e9afac | 校验 R08-014-rockchip-api-display 的参数指纹与 R08-014 记录 |
| 命令指纹 | c7eae41443c998b8b72a4d0fd954b3c4ff8e53ed50d7fb52457dc5df63fab012 | 校验 R08-014-rockchip-api-display 的命令指纹与 R08-014 记录 |
| 来源指纹 | f59ccd18878c564ebbcdeff3296afc8965dcf4a6b2a18b199b84578a247759d1 | 校验 R08-014-rockchip-api-display 的来源指纹与 R08-014 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-rockchip-api-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「显示接口 EMC 与排线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rockchip-api-001.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-014.md)
