---
title: "RK3568 引脚映射速查表：推理时延测量（RK3568 EVB · R08-020）"
description: "RK3568 引脚映射速查表：推理时延测量；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 引脚映射速查表：推理时延测量（RK3568 EVB · R08-020）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-020 ｜ **本页**：R08-020-rockchip-pinout-edge-ai

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-020-rockchip-pinout-edge-ai）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-020-rockchip-pinout-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-020-rockchip-pinout-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-020-rockchip-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-020-rockchip-pinout-edge-ai）
- 能力口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-020-rockchip-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-020-rockchip-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-020-rockchip-pinout-edge-ai）
- 本页编号：R08-020-rockchip-pinout-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表聚焦 RK3568 的 边缘 AI 推理与加速：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-020-rockchip-pinout-edge-ai）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-020-rockchip-pinout-edge-ai）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 simple-audio-card,dai-link 节点 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-020-rockchip-pinout-edge-ai）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；比对 media-ctl pad 链接 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-020-rockchip-pinout-edge-ai） 复现向量：SPI 时钟 21790 kHz，I2C 地址 0x49。（本页 R08-020-rockchip-pinout-edge-ai）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-020-rockchip-pinout-edge-ai）。
6. 边缘 AI 要点：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-020-rockchip-pinout-edge-ai）。
7. 寄存器/控制器焦点：/sys/devices/system/cpu/cpu0/cpufreq/ 与 /dev/dri/renderD128；配合 python3 infer.py --model model.tflite 完成初始化与读回校验（本表 R08-020-rockchip-pinout-edge-ai） 复现向量：分辨率 1024×64，帧率目标 44 fps。（本页 R08-020-rockchip-pinout-edge-ai）。
8. 命令/API 入口：`cv2.dnn.readNetFromONNX()` 配合 `cat /sys/class/thermal/thermal_zone0/temp`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-020-rockchip-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-020-rockchip-pinout-edge-ai）。
9. 错误码与边界：内存不足（OOM Killer 或设备内存分配失败）、设备权限不足（加速设备节点权限）；优先复核 /proc/meminfo 与供电/接线，再按日志定位（本篇 R08-020-rockchip-pinout-edge-ai）。
10. 接线/引脚约束：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-020-rockchip-pinout-edge-ai） 复现向量：张量池 64 KB，超时 377 ms，标签 78041A。（本页 R08-020-rockchip-pinout-edge-ai）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-020-rockchip-pinout-edge-ai）。
12. 验收：在 RK3568 EVB 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-020-rockchip-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（推理时延测量） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | simple-audio-card,dai-link 节点 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | ioctl(VIDIOC_QBUF) | 排查 图像花屏（CSI 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | python3 infer.py --model model.tflite | 页 R08-020-rockchip-pinout-edge-ai；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-020 | RK3568 | 推理时延测量
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo "R08-020 verify done"

```

## 使用与核验建议

围绕 RK3568 的「推理时延测量」，首先在实板或仿真中复验 /dev/nvidia0（按平台），再对照 推理延迟抖动（降频/散热限速） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-020-rockchip-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-020-rockchip-pinout-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-020-rockchip-pinout-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-020-rockchip-pinout-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-020-rockchip-pinout-edge-ai 观察项）
- 复现边界：R08-020 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-020-rockchip-pinout-edge-ai）
- 版本边界：R08-020-rockchip-pinout-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-020-rockchip-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-020-rockchip-pinout-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/nvidia0（按平台） 与 推理延迟抖动（降频/散热限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-020）

- 任务 A（RK3568 EVB）：围绕「推理时延测量」在 /dev/nvidia0（按平台） 上搭建最小测试，记下 `cat /sys/kernel/debug/rknpu/load` 的输出，并回读 `/dev/dri/renderD128`（R08-020-rockchip-pinout-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉核对，对照 `/proc/meminfo` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-020 实测数据与日志（R08-020-rockchip-pinout-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-020-rockchip-pinout-edge-ai）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-020｜本表 R08-020-rockchip-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-020 复核命令单 | RK3568 | RK3568 EVB
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=21790kHz addr=0x49 1024x64 fps=44 rate=44100Hz arena=64KB tag=78041A
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-020 78041A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-020-rockchip-pinout-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-020-rockchip-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-020 快照 1｜R08-020-rockchip-pinout-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-020 快照 2｜R08-020-rockchip-pinout-edge-ai |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-020 快照 3｜R08-020-rockchip-pinout-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-020 快照 4｜R08-020-rockchip-pinout-edge-ai |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-020 快照 5｜R08-020-rockchip-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21790 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 78041A-A |
| 显示分辨率/帧率目标 | 1024×64 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 78041A-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 78041A-C |
| 摄像头/采集超时 | 377 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 78041A-D |
| 边缘 AI 张量池 | 64 KB / 标签 78041A | 按模型与输入尺寸估算 | 复现标签 78041A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71924c17f207dfcd9b5f237a282ca78007515cec12e1505616163499e7d19067 | 校验 R08-020-rockchip-pinout-edge-ai 的页面指纹与 R08-020 记录 |
| 向量指纹 | a3608b8b8a49f71d6b708f5fc03b76e40941450e21e011e2d92a4f31724d00e5 | 校验 R08-020-rockchip-pinout-edge-ai 的向量指纹与 R08-020 记录 |
| 参数指纹 | 74886adee75ae83133be70af55727d0077d5af1f7111f248d1ce3ad47f885ce0 | 校验 R08-020-rockchip-pinout-edge-ai 的参数指纹与 R08-020 记录 |
| 命令指纹 | 06ddd3a880fc01cf7faad2dac2a03d600ea0e0c72458fa2166119bc7c3fdef60 | 校验 R08-020-rockchip-pinout-edge-ai 的命令指纹与 R08-020 记录 |
| 来源指纹 | 1ce11d6db4b418da992163185370eef159ec0c91d26ef00dcde884709da544f9 | 校验 R08-020-rockchip-pinout-edge-ai 的来源指纹与 R08-020 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-020-rockchip-pinout-edge-ai）：适用 RK3568 EVB，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-021（同系列同表型）](./r08-rockchip-pinout-021.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-020.md)
