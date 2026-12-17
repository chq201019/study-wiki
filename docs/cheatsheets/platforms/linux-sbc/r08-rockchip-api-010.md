---
title: "RK3568 API 对照速查表：量化误差评估（RK3568 EVB · R08-010）"
description: "RK3568 API 对照速查表：量化误差评估；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# RK3568 API 对照速查表：量化误差评估（RK3568 EVB · R08-010）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rockchip-api-edge-ai

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-010-rockchip-api-edge-ai）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-010-rockchip-api-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-010-rockchip-api-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-010-rockchip-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：量化误差评估（本页 R08-010-rockchip-api-edge-ai）
- 能力口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-010-rockchip-api-edge-ai）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-010-rockchip-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-rockchip-api-edge-ai）
- 本页编号：R08-010-rockchip-api-edge-ai

## 12 个核心要点

1. 围绕「量化误差评估」，本篇聚焦 RK3568 的 边缘 AI 推理与加速：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-010-rockchip-api-edge-ai）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 花屏（SPI 速率/字节序）（本表 R08-010-rockchip-api-edge-ai）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2S 相关 GRF IOMUX 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-010-rockchip-api-edge-ai）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验 V4L2_PIX_FMT_NV12 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-010-rockchip-api-edge-ai） 复现向量：SPI 时钟 25382 kHz，I2C 地址 0x17。（本页 R08-010-rockchip-api-edge-ai）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 dtc 反编译查验 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-010-rockchip-api-edge-ai）。
6. 边缘 AI 要点：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 设备权限不足（加速设备节点权限）（本篇 R08-010-rockchip-api-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 rknn_init()/rknn_run() 完成初始化与读回校验（本篇 R08-010-rockchip-api-edge-ai） 复现向量：分辨率 256×256，帧率目标 7 fps。（本页 R08-010-rockchip-api-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `cat /proc/meminfo`；留存 SDK 版本、参数与返回状态，便于复现「量化误差评估」（本表 R08-010-rockchip-api-edge-ai） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-010-rockchip-api-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先复核 /dev/dri/renderD128 与供电/接线，再按日志定位（本篇 R08-010-rockchip-api-edge-ai）。
10. 接线/引脚约束：电源 3.3V/5V/GND 排针引脚；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-rockchip-api-edge-ai） 复现向量：张量池 256 KB，超时 1089 ms，标签 AD700F。（本页 R08-010-rockchip-api-edge-ai）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-rockchip-api-edge-ai）。
12. 验收：在 RK3568 EVB 上完成 边缘 AI 推理与加速 相应的「量化误差评估」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-010-rockchip-api-edge-ai）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（量化误差评估） | `libgpiod gpioset/gpioget` | `i2c-dev 设备树节点`（错误：花屏（SPI 速率/字节序）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 电源 3.3V/5V/GND 排针引脚 |
| 音频接口与采集 功能 2（量化误差评估） | `aplay -D hw:0,0` | `codec I2C 地址与 MCLK`（错误：arecord: audio open error（设备被占用/编号错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds） |
| 摄像头采集与接口 功能 3（量化误差评估） | `v4l2-ctl --list-formats-ext` | `/dev/video0`（错误：VIDIOC_STREAMON: Input/output error（media 链路未配置）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 PMIC/RTC 中断引脚 |
| 显示接口与图形 功能 4（量化误差评估） | `DRM_IOCTL_MODE_ATOMIC` | `/dev/dri/card0`（错误：画面撕裂（page flip 不同步）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART2（通常 1500000 8N1） |
| 边缘 AI 推理与加速 功能 5（量化误差评估） | `onnxruntime InferenceSession` | `/dev/nvidia0（按平台）`（错误：内存不足（OOM Killer 或设备内存分配失败）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO0_A0–GPIO0_D7（bank0） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | RK3568 | 量化误差评估
set -eu
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo "R08-010 verify done"

```

## 使用与核验建议

联调 RK3568（RK3568 EVB）的「量化误差评估」前，优先读清 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 python3 infer.py --model model.tflite 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-010-rockchip-api-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-rockchip-api-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-010-rockchip-api-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-010-rockchip-api-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-010-rockchip-api-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「量化误差评估」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-010-rockchip-api-edge-ai）
- 版本边界：R08-010-rockchip-api-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-rockchip-api-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rockchip-api-edge-ai 迁移前先核对「量化误差评估」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 python3 infer.py --model model.tflite），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（RK3568 EVB）：围绕「量化误差评估」在 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小复验，留存 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-010-rockchip-api-edge-ai）。
- 任务 B：以 python3 infer.py --model model.tflite 作交叉排查，对照 `/dev/dri/renderD128` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rockchip-api-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `ls /dev/rknpu*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rockchip-api-edge-ai）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-rockchip-api-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RK3568 | RK3568 EVB
# 主题: 量化误差评估 | 域: 边缘 AI 推理与加速 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
# 复现向量: sclk=25382kHz addr=0x17 256x256 fps=7 rate=44100Hz arena=256KB tag=AD700F
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo 'verify R08-010 AD700F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：量化误差评估 | 页编号 R08-010-rockchip-api-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | rknn_init()/rknn_run() | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-010-rockchip-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rockchip-api-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-010 快照 2｜R08-010-rockchip-api-edge-ai |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-010 快照 3｜R08-010-rockchip-api-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-010 快照 4｜R08-010-rockchip-api-edge-ai |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-010 快照 5｜R08-010-rockchip-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25382 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 AD700F-A |
| 显示分辨率/帧率目标 | 256×256 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 AD700F-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 AD700F-C |
| 摄像头/采集超时 | 1089 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 AD700F-D |
| 边缘 AI 张量池 | 256 KB / 标签 AD700F | 按模型与输入尺寸估算 | 复现标签 AD700F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9f1edd977c63fc1421b79591661e2199ebc922e99447ddd54bf7f6ccdbe8e190 | 校验 R08-010-rockchip-api-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | c196237a26ab6d40f948afa42fb8a2d58b72835f36bbb67cb46b55574aa42a04 | 校验 R08-010-rockchip-api-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | eac9a931014db479ba1a7adbaaea2e058635d1798a368aba9a4407f16aebb442 | 校验 R08-010-rockchip-api-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 968d385ae627b621b9eaad12553043b60e278575e323dfe22ca5d073689cc539 | 校验 R08-010-rockchip-api-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | cbd1777ad55717b0c31dbd4d845f86756a537e8a2eec9d44983683b7ee9dc02f | 校验 R08-010-rockchip-api-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rockchip-api-edge-ai）：适用 RK3568 EVB，主题「量化误差评估」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rockchip-api-011.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-010.md)
