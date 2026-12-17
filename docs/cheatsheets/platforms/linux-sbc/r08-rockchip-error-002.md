---
title: "RK3568 错误码速查表：内存带宽与推理（RK3568（Rock 3A / 泰山派） · R08-002）"
description: "RK3568 错误码速查表：内存带宽与推理；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# RK3568 错误码速查表：内存带宽与推理（RK3568（Rock 3A / 泰山派） · R08-002）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rockchip-error-edge-ai

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-002-rockchip-error-edge-ai）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-002-rockchip-error-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-rockchip-error-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-rockchip-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-rockchip-error-edge-ai）
- 能力口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-002-rockchip-error-edge-ai）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-002-rockchip-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-rockchip-error-edge-ai）
- 本页编号：R08-002-rockchip-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表聚焦 RK3568 的 边缘 AI 推理与加速：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-002-rockchip-error-edge-ai）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-002-rockchip-error-edge-ai）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 simple-audio-card,dai-link 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-002-rockchip-error-edge-ai）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；复核 media-ctl pad 链接 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-002-rockchip-error-edge-ai） 复现向量：SPI 时钟 31369 kHz，I2C 地址 0x1E。（本页 R08-002-rockchip-error-edge-ai）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-002-rockchip-error-edge-ai）。
6. 边缘 AI 要点：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 算子不支持（模型转换失败）（本表 R08-002-rockchip-error-edge-ai）。
7. 寄存器/控制器焦点：/sys/devices/system/cpu/cpu0/cpufreq/ 与 /dev/dri/renderD128；配合 python3 infer.py --model model.tflite 完成初始化与读回校验（本篇 R08-002-rockchip-error-edge-ai） 复现向量：分辨率 512×256，帧率目标 58 fps。（本页 R08-002-rockchip-error-edge-ai）。
8. 命令/API 入口：`cv2.dnn.readNetFromONNX()` 配合 `rknn_benchmark --help`；留存 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-rockchip-error-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-002-rockchip-error-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先复核 /proc/meminfo 与供电/接线，再按日志定位（本表 R08-002-rockchip-error-edge-ai）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-rockchip-error-edge-ai） 复现向量：张量池 64 KB，超时 286 ms，标签 026037。（本页 R08-002-rockchip-error-edge-ai）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-rockchip-error-edge-ai）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-002-rockchip-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| i2cdetect 看不到设备（上拉/地址/复用） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 /sys/devices/system/cpu/cpu0/cpufreq/ 与串口/日志；`rknn_benchmark --help` | 先查供电/引脚与 SPI 波形；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| 音频爆音（时钟/采样率不匹配或缓冲欠载） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 /dev/dri/renderD128 与串口/日志；`cat /sys/kernel/debug/rknpu/load` | 核对采样率/位深与功放使能；UART 引脚（uartX_TX/RX 复用） |
| 图像花屏（CSI 排线/时钟） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 /proc/meminfo 与串口/日志；`cat /sys/class/thermal/thermal_zone0/temp` | 核对 I2C 配置/时钟/排线；PWM 引脚（pwmXmY 复用） |
| dmesg 报 drm bridge/panel probe failed | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 /dev/rknpu（按 SoC） 与串口/日志；`cat /proc/meminfo` | 核对分辨率/时序与背光；电源 3.3V/5V/GND 排针引脚 |
| 模型输入尺寸/格式不匹配 | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 /dev/nvidia0（按平台） 与串口/日志；`ls /dev/rknpu*` | 核对模型输入/算子/张量池；板载 LED/按键 GPIO（gpio-keys/gpio-leds） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | RK3568 | 内存带宽与推理
set -eu
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-002 verify done"

```

## 使用与核验建议

处理 RK3568（RK3568（Rock 3A / 泰山派））的「内存带宽与推理」时，把 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 作为入口、模型输入尺寸/格式不匹配 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-002-rockchip-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-rockchip-error-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本篇 R08-002-rockchip-error-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-002-rockchip-error-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-002-rockchip-error-edge-ai 观察项）
- 复现边界：R08-002 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-002-rockchip-error-edge-ai）
- 版本边界：R08-002-rockchip-error-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-rockchip-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rockchip-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 模型输入尺寸/格式不匹配），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「内存带宽与推理」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小测试，留存 `ls /dev/rknpu*` 的输出，并回读 `/dev/dri/renderD128`（R08-002-rockchip-error-edge-ai）。
- 任务 B：以 模型输入尺寸/格式不匹配 作交叉核对，对照 `/proc/meminfo` 与 `PMIC/RTC 中断引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-rockchip-error-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/rknpu/load` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rockchip-error-edge-ai）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rockchip-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=31369kHz addr=0x1E 512x256 fps=58 rate=44100Hz arena=64KB tag=026037
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo 'verify R08-002 026037 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-rockchip-error-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 rknn_benchmark --help |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-002-rockchip-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rockchip-error-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-rockchip-error-edge-ai |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-rockchip-error-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-rockchip-error-edge-ai |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-rockchip-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31369 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 026037-A |
| 显示分辨率/帧率目标 | 512×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 026037-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 026037-C |
| 摄像头/采集超时 | 286 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 026037-D |
| 边缘 AI 张量池 | 64 KB / 标签 026037 | 按模型与输入尺寸估算 | 复现标签 026037-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 94d1e11bd8f3b63e7b3e0660e52c9f1cecea3a7e5a94c180219f5571c705de23 | 校验 R08-002-rockchip-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4786fd92d2f6735fc6817264f13adef295453fcd4c7a31dcd4545188884f926c | 校验 R08-002-rockchip-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 8c8e8e19e9fc221b16071fd27184dbe8e7a46baab585987cbc9060e7a368d18f | 校验 R08-002-rockchip-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 3044019c22ecd0fb14d338ed1681747618b701eed96dadc27b28c4153dbf29fd | 校验 R08-002-rockchip-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | e384b3daf95401ff84fd106276381f2b1f615802507c4c56191d0821571e5296 | 校验 R08-002-rockchip-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rockchip-error-edge-ai）：适用 RK3568（Rock 3A / 泰山派），主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rockchip-error-003.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-002.md)
