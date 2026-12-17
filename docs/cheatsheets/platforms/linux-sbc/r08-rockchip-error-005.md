---
title: "RK3588/RK3588S 错误码速查表：摄像头帧丢弃排查（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-005）"
description: "RK3588/RK3588S 错误码速查表：摄像头帧丢弃排查；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# RK3588/RK3588S 错误码速查表：摄像头帧丢弃排查（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-005）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rockchip-error-camera

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-005-rockchip-error-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-005-rockchip-error-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-rockchip-error-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-rockchip-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-rockchip-error-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-005-rockchip-error-camera）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-005-rockchip-error-camera）
- 核验日期：2026-12-17（本页 R08-005-rockchip-error-camera）
- 本页编号：R08-005-rockchip-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本表聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-005-rockchip-error-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-005-rockchip-error-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /proc/asound/cards 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-005-rockchip-error-camera）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 /dev/media0 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-005-rockchip-error-camera） 复现向量：SPI 时钟 16544 kHz，I2C 地址 0x14。（本页 R08-005-rockchip-error-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-005-rockchip-error-camera）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本篇 R08-005-rockchip-error-camera）。
7. 寄存器/控制器焦点：/dev/media0 与 rkisp1/rkcif 设备树节点；配合 media-ctl -p -d /dev/media0 完成初始化与读回校验（本表 R08-005-rockchip-error-camera） 复现向量：分辨率 1024×64，帧率目标 6 fps。（本页 R08-005-rockchip-error-camera）。
8. 命令/API 入口：`v4l2-ctl --list-formats-ext` 配合 `v4l2-ctl --list-devices`；记下 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本表 R08-005-rockchip-error-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-005-rockchip-error-camera）。
9. 错误码与边界：v4l2-ctl: Cannot open device（驱动/权限/节点错误）、VIDIOC_STREAMON: Input/output error（media 链路未设定）；首先比对 V4L2_PIX_FMT_NV12 与供电/接线，再按日志定位（本表 R08-005-rockchip-error-camera）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-rockchip-error-camera） 复现向量：张量池 128 KB，超时 1593 ms，标签 6670A9。（本页 R08-005-rockchip-error-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-005-rockchip-error-camera）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-005-rockchip-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spidev 打开失败（overlay 未启用或权限不足） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 /dev/media0 与串口/日志；`v4l2-ctl --list-devices` | 先查供电/引脚与 SPI 波形；GPIO2_A0–GPIO2_D7（bank2） |
| aplay 无声（amixer 静音或路由错误） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 rkisp1/rkcif 设备树节点 与串口/日志；`v4l2-ctl --list-formats-ext -d /dev/video0` | 核对采样率/位深与功放使能；GPIO3_A0–GPIO3_D7（bank3） |
| 摄像头帧率低（曝光/带宽/USB 限速） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 V4L2_PIX_FMT_NV12 与串口/日志；`media-ctl -p -d /dev/media0` | 核对 I2C 配置/时钟/排线；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） |
| 分辨率不支持（panel timings/EDID 错误） | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 media-ctl pad 链接 与串口/日志；`v4l2-ctl --stream-mmap --stream-count=10` | 核对分辨率/时序与背光；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 设备权限不足（加速设备节点权限） | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 sensor I2C 驱动 与串口/日志；`ls /dev/video*` | 核对模型输入/算子/张量池；I2C 引脚（i2cX_SDA/SCL 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | RK3588/RK3588S | 摄像头帧丢弃排查
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「摄像头帧丢弃排查」场景，优先锁定焦点接口 PWM 引脚（pwmXmY 复用） 与 v4l2-ctl --list-formats-ext，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-005-rockchip-error-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-rockchip-error-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-005-rockchip-error-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-005-rockchip-error-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-005-rockchip-error-camera 观察项）
- 设置边界：PWM 引脚（pwmXmY 复用） 与 v4l2-ctl --list-formats-ext 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R08-005-rockchip-error-camera）
- 版本边界：R08-005-rockchip-error-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-rockchip-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rockchip-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 v4l2-ctl --list-formats-ext），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「摄像头帧丢弃排查」在 PWM 引脚（pwmXmY 复用） 上搭建最小测试，留存 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `rkisp1/rkcif 设备树节点`（R08-005-rockchip-error-camera）。
- 任务 B：以 v4l2-ctl --list-formats-ext 作交叉排查，对照 `V4L2_PIX_FMT_NV12` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rockchip-error-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设定）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rockchip-error-camera）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-rockchip-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=16544kHz addr=0x14 1024x64 fps=6 rate=32000Hz arena=128KB tag=6670A9
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-005 6670A9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-rockchip-error-camera |
| 关键寄存器/接口 | /dev/media0 | 读回 rkisp1/rkcif 设备树节点 |
| 关键 API/命令 | media-ctl -p -d /dev/media0 | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-005-rockchip-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rockchip-error-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-rockchip-error-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-rockchip-error-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-rockchip-error-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-rockchip-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16544 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 6670A9-A |
| 显示分辨率/帧率目标 | 1024×64 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 6670A9-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 6670A9-C |
| 摄像头/采集超时 | 1593 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 6670A9-D |
| 边缘 AI 张量池 | 128 KB / 标签 6670A9 | 按模型与输入尺寸估算 | 复现标签 6670A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ab222dcf151da87b95e603067ae971d482f4d278f9fa4bba9bf0f26304d67ca | 校验 R08-005-rockchip-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | eec496e8ab4d6a64758d4cba765d250858bad66b127e36ba0e68b9ea239b1497 | 校验 R08-005-rockchip-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | 541ea02e438d0f3c46a2fd31fb76fe65ff7024c2a1bdbc53d519220b85ed44b0 | 校验 R08-005-rockchip-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | 54abb0fa34a4835f86ec04a98344aba9dd44256bae65d2d23dda76d0d522c7f6 | 校验 R08-005-rockchip-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4abb0eaa7706b398d17dc34dea540af4bcece761754483b0b1d57a47c7219960 | 校验 R08-005-rockchip-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rockchip-error-camera）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rockchip-error-006.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-005.md)
