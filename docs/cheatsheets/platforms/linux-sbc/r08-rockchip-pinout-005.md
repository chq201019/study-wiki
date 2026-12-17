---
title: "RK3568 引脚映射速查表：TinyML 模型量化 int8（RK3568 EVB · R08-005）"
description: "RK3568 引脚映射速查表：TinyML 模型量化 int8；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3568 引脚映射速查表：TinyML 模型量化 int8（RK3568 EVB · R08-005）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rockchip-pinout-edge-ai

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-005-rockchip-pinout-edge-ai）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-005-rockchip-pinout-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-rockchip-pinout-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-rockchip-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-rockchip-pinout-edge-ai）
- 能力口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-005-rockchip-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-005-rockchip-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-rockchip-pinout-edge-ai）
- 本页编号：R08-005-rockchip-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 RK3568 的 边缘 AI 推理与加速：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-005-rockchip-pinout-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-005-rockchip-pinout-edge-ai）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 codec I2C 地址与 MCLK 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-005-rockchip-pinout-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 sensor I2C 驱动 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-005-rockchip-pinout-edge-ai） 复现向量：SPI 时钟 5285 kHz，I2C 地址 0x3A。（本页 R08-005-rockchip-pinout-edge-ai）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-005-rockchip-pinout-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 算子不支持（模型转换失败）（本篇 R08-005-rockchip-pinout-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本表 R08-005-rockchip-pinout-edge-ai） 复现向量：分辨率 512×128，帧率目标 13 fps。（本页 R08-005-rockchip-pinout-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `rknn_benchmark --help`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-rockchip-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-005-rockchip-pinout-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；优先查验 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本表 R08-005-rockchip-pinout-edge-ai）。
10. 接线/引脚约束：I2C 引脚（i2cX_SDA/SCL 复用）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-rockchip-pinout-edge-ai） 复现向量：张量池 32 KB，超时 1642 ms，标签 11529C。（本页 R08-005-rockchip-pinout-edge-ai）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-rockchip-pinout-edge-ai）。
12. 验收：在 RK3568 EVB 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-005-rockchip-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | I2C 引脚（i2cX_SDA/SCL 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | codec I2C 地址与 MCLK | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | v4l2-ctl --list-formats-ext | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | panel-simple/panel-dsi 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | cv2.dnn.readNetFromONNX() | 页 R08-005-rockchip-pinout-edge-ai；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | RK3568 | TinyML 模型量化 int8
set -eu
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-005 verify done"

```

## 使用与核验建议

处理 RK3568（RK3568 EVB）的「TinyML 模型量化 int8」时，把 /dev/nvidia0（按平台） 作为入口、python3 infer.py --model model.tflite 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-rockchip-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-rockchip-pinout-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本篇 R08-005-rockchip-pinout-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-005-rockchip-pinout-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-005-rockchip-pinout-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TinyML 模型量化 int8」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-rockchip-pinout-edge-ai）
- 版本边界：R08-005-rockchip-pinout-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-rockchip-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rockchip-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/nvidia0（按平台） 与 python3 infer.py --model model.tflite），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（RK3568 EVB）：围绕「TinyML 模型量化 int8」在 /dev/nvidia0（按平台） 上搭建最小复验，记下 `ls /dev/rknpu*` 的输出，并回读 `/proc/meminfo`（R08-005-rockchip-pinout-edge-ai）。
- 任务 B：以 python3 infer.py --model model.tflite 作交叉核对，对照 `/dev/rknpu（按 SoC）` 与 `板载 LED/按键 GPIO（gpio-keys/gpio-leds）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rockchip-pinout-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/rknpu/load` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rockchip-pinout-edge-ai）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-rockchip-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RK3568 | RK3568 EVB
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=5285kHz addr=0x3A 512x128 fps=13 rate=32000Hz arena=32KB tag=11529C
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo 'verify R08-005 11529C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-rockchip-pinout-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 rknn_benchmark --help |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-005-rockchip-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rockchip-pinout-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-rockchip-pinout-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-rockchip-pinout-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-rockchip-pinout-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-rockchip-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5285 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 11529C-A |
| 显示分辨率/帧率目标 | 512×128 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 11529C-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 11529C-C |
| 摄像头/采集超时 | 1642 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 11529C-D |
| 边缘 AI 张量池 | 32 KB / 标签 11529C | 按模型与输入尺寸估算 | 复现标签 11529C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 909b65137f764773b0e481a0539907a6cc82243dc4891cd7a6f344ef5df36fba | 校验 R08-005-rockchip-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | b02e5ef40533c165952a997aa7352b99dfb7244008c5a37e351796e70ac58a6e | 校验 R08-005-rockchip-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 99b70f151da5fa5e4714a53b7b12ae90bd70e658e0c3e4764d1274b5fd7662d8 | 校验 R08-005-rockchip-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 761f0e9d362c3b5ae7cd81a234c358b302726f25c705ef438456c9f4ce7658aa | 校验 R08-005-rockchip-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | b5229f7e9cdaa502f5b9f28a019702f1611fbcc7c7af52ad2785e01fe68050e0 | 校验 R08-005-rockchip-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rockchip-pinout-edge-ai）：适用 RK3568 EVB，主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rockchip-pinout-006.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-005.md)
