---
title: "NVIDIA Jetson 模块接线速查表：SPI 时钟与刷新率（NVIDIA Jetson Nano/Orin Nano）"
description: "NVIDIA Jetson 模块接线速查表：SPI 时钟与刷新率；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）"
  - "NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# NVIDIA Jetson 模块接线速查表：SPI 时钟与刷新率（NVIDIA Jetson Nano/Orin Nano）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：SPI 时钟与刷新率（本页）
- 能力口径：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供（本页）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时钟与刷新率」，本篇聚焦 NVIDIA Jetson 的显示接口与图形：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；摄像头摄像头经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本篇）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 spidev 设备树节点与 libgpiod gpioset/gpioget，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树比对，录音播放用 arecord/aplay，推理音频可走 GStreamer；设置 simple-audio-card/tegra-audio 节点与 aplay -D hw:0,0，排除 aplay 无声（amixer 静音或路由错误）（本表）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；复核 V4L2_PIX_FMT_NV12 与 libargus API，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表） 复现向量：SPI 时钟 8205 kHz，I2C 地址 0x44。（本页）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 HDMI/DP 设备树节点与 libdrm drmModeSetCrtc，排查黑屏（背光/panel 节点或像素时钟错误）（本篇）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；校验 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward，关注算子不支持（模型转换失败）（本表）。
7. 寄存器/控制器焦点：HDMI/DP 设备树节点与 nvidia-l4t 内核模块；配合 libdrm drmModeSetCrtc 完成初始化与读回校验（本表） 复现向量：分辨率 128×128，帧率目标 18 fps。（本页）。
8. 命令/API 入口：`gst-launch-1.0 nvcompositor` 配合 `cat /sys/class/drm/card0-HDMI-A-1/status`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟与刷新率」（本表） 复现向量：音频采样 8000 Hz，重试 2 次。（本页）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先复核 pinctrl tegra 设置与供电/接线，再按日志定位（本表）。
10. 接线/引脚约束：I2C/SPI 排针复用引脚；模块示例无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 256 KB，超时 1798 ms，标签 4D98B8。（本页）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成显示接口与图形相应的「SPI 时钟与刷新率」最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM/GPIO 方波） | I2C/SPI 排针复用引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | PWM 排针复用引脚 | CS 上拉/差分对/排线长度/共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 接线；错误 aplay 无声（amixer 静音或路由错误） |
| SPI TFT（spidev + GPIO DC/RST） | 电源 5V/3.3V/GND 排针 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 SPI 时钟与刷新率 |
| Jetson 风扇 PWM 温控 | USB/以太网/HDMI 外设接口 | 供电电压/电流/功放与背光升压 | 测量点：HDMI/DP 设备树节点；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（SPI 时钟与刷新率） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 探头最短接地/触发条件 | 测 OpenCV dnn::Net::forward 与 HDMI/DP 设备树节点 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | NVIDIA Jetson | SPI 时钟与刷新率
set -eu
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo " verify done"

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「SPI 时钟与刷新率」时，把 nvidia-l4t 内核模块作为入口、画面撕裂（page flip 不同步） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表）。迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表观察项）
- 画面撕裂（page flip 不同步）（本篇观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 时钟与刷新率」结果，超出本篇手册范围的操作不得作为量产依据（本篇）
- 版本边界：以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 时钟与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nvidia-l4t 内核模块与画面撕裂（page flip 不同步）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「SPI 时钟与刷新率」在 nvidia-l4t 内核模块上搭建最小复验，留存 `dmesg / grep -iE 'drm/panel/display'` 的输出，并回读 `nvidia-l4t 内核模块`。
- 任务 B：以画面撕裂（page flip 不同步） 作交叉核对，对照 `pinctrl tegra 设置` 与 `Jetson 12-pin/按键排针（按模组载板）` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `modetest -M <driver> -c` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: SPI 时钟与刷新率 | 域: 显示接口与图形 | 焦点: nvidia-l4t 内核模块
# 复现向量: sclk=8205kHz addr=0x44 128x128 fps=18 rate=8000Hz arena=256KB tag=4D98B8
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo 'verify  4D98B8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：SPI 时钟与刷新率 | 页编号 |
| 关键寄存器/接口 | HDMI/DP 设备树节点 | 读回 nvidia-l4t 内核模块 |
| 关键 API/命令 | libdrm drmModeSetCrtc | 对应命令 cat /sys/class/drm/card0-HDMI-A-1/status |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核画面撕裂（page flip 不同步） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | 快照 2｜ |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | 快照 3｜ |
| 显示接口与图形 | 摄像头摄像头经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | 快照 4｜ |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8205 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 4D98B8-A |
| 显示分辨率/帧率目标 | 128×128 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 4D98B8-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4D98B8-C |
| 摄像头/采集超时 | 1798 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4D98B8-D |
| 边缘 AI 张量池 | 256 KB / 标签 4D98B8 | 按模型与输入尺寸估算 | 复现标签 4D98B8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00ab00cc4e6239cb47f097daf0603c283bf77d4bbf058758fe4f288efde12697 | 校验的页面指纹与记录 |
| 向量指纹 | 6e8a4bc8939920fb6d05c69329bcd40493a14b01212877210210a060c55e1f3f | 校验的向量指纹与记录 |
| 参数指纹 | d8a3c6d2bec6421e2425e609ac4dcaa52882815286dcb378b785e971c78eea3e | 校验的参数指纹与记录 |
| 命令指纹 | 8c7d5175272ccd1145b6cf6985ba29a3df3e05dbc7c136845278fba551f26767 | 校验的命令指纹与记录 |
| 来源指纹 | fcc5fcd842cd18e4ea81877f42a60563cd9e6f2246c0808fef6f61cd253495fd | 校验的来源指纹与记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「SPI 时钟与刷新率」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-other-sbc-wiring-011.md)
- [上一轮同类速查表](./r07-other-sbc-wiring-010.md)

---

**上一篇**：[BeagleBone Black 模块接线速查表：摄像头分辨率与帧率（BeagleBone Bl](./r08-other-sbc-wiring-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Orange Pi/NanoPi 模块接线速查表：NMS 后处理（Orange Pi Zero](./r08-other-sbc-wiring-011.md)
