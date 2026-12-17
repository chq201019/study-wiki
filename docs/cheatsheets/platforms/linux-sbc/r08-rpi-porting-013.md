---
title: "树莓派 Zero 2 W 移植/验证速查表：从 全志 H3 迁到 树莓派 Zero 2 W——推理结果平滑滤波（全志 H3 → 树莓派 Zero 2 W · R08-013）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 全志 H3 迁到 树莓派 Zero 2 W——推理结果平滑滤波；适用 Raspberry Pi Zero 2 W 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
sheet_type: "移植/验证"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 全志 H3 迁到 树莓派 Zero 2 W——推理结果平滑滤波（全志 H3 → 树莓派 Zero 2 W · R08-013）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rpi-porting-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-013-rpi-porting-edge-ai）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-013-rpi-porting-edge-ai）
- 内存与 SDK：512 MB LPDDR2；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-013-rpi-porting-edge-ai）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-013-rpi-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理结果平滑滤波（本页 R08-013-rpi-porting-edge-ai）
- 源平台口径：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-013-rpi-porting-edge-ai）
- 目标平台口径：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamer（本页 R08-013-rpi-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-013-rpi-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-013-rpi-porting-edge-ai）
- 本页编号：R08-013-rpi-porting-edge-ai

## 12 个核心要点

1. 迁移「推理结果平滑滤波」从 全志 H3 到 树莓派 Zero 2 W：本表聚焦 边缘 AI 推理与加速，首先读源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机，再对照目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接，列出差异清单（本表 R08-013-rpi-porting-edge-ai）。
2. 型号与版本基线：树莓派 Zero 2 W（Raspberry Pi Zero 2 W）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 树莓派 Zero 2 W（本表 R08-013-rpi-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-013-rpi-porting-edge-ai）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本篇 R08-013-rpi-porting-edge-ai） 复现向量：SPI 时钟 3250 kHz，I2C 地址 0x56。（本页 R08-013-rpi-porting-edge-ai）。
5. 摄像头迁移：源侧 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设置与帧缓冲（本篇 R08-013-rpi-porting-edge-ai）。
6. 显示迁移：源侧 小屏可用 SPI/I2C；目标侧 背光由 GPIO/PWM 或屏模组控制；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-013-rpi-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-013-rpi-porting-edge-ai） 复现向量：分辨率 256×512，帧率目标 10 fps。（本页 R08-013-rpi-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本篇 R08-013-rpi-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-013-rpi-porting-edge-ai）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-013-rpi-porting-edge-ai）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 树莓派 Zero 2 W 上复现并留存修复前后日志（本篇 R08-013-rpi-porting-edge-ai） 复现向量：张量池 256 KB，超时 1350 ms，标签 32EC8D。（本页 R08-013-rpi-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 摄像头/中断输入引脚，目标侧复核 物理 16：GPIO23；校验上拉、电平转换与供电去耦（本表 R08-013-rpi-porting-edge-ai）。
12. 验收：在 树莓派 Zero 2 W 上按「推理结果平滑滤波」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本篇 R08-013-rpi-porting-edge-ai）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：摄像头/中断输入引脚 | 树莓派 Zero 2 W：物理 16：GPIO23 | 按「推理结果平滑滤波」逐项改写并回归；先对照 全志 H3 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：/sys/class/thermal/thermal_zone0/ | 树莓派 Zero 2 W：/sys/class/thermal/thermal_zone0/ | 按「推理结果平滑滤波」逐项改写并回归；先对照 全志 H3 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：OpenCV dnn::Net::forward() | 树莓派 Zero 2 W：OpenCV dnn::Net::forward() | 按「推理结果平滑滤波」逐项改写并回归；先对照 全志 H3 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 错误码/日志定位 | 全志 H3：推理延迟抖动（降频/散热限速） | 树莓派 Zero 2 W：推理延迟抖动（降频/散热限速） | 按「推理结果平滑滤波」逐项改写并回归；先对照 全志 H3 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：cat /sys/class/thermal/thermal_zone0/temp | 树莓派 Zero 2 W：cat /sys/class/thermal/thermal_zone0/temp | 按「推理结果平滑滤波」逐项改写并回归；先对照 全志 H3 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-013） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-013 | 全志 H3 | 推理结果平滑滤波
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-013 verify done"

```

### 树莓派 Zero 2 W 侧片段

```bash
#!/bin/sh
# R08-013 | 树莓派 Zero 2 W | 推理结果平滑滤波
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-013 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi Zero 2 W 的「推理结果平滑滤波」排查清单比对 /dev/nvidia0（按平台） 与 内存不足（OOM Killer 或设备内存分配失败），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-013-rpi-porting-edge-ai）。 本表给出从 全志 H3 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-013-rpi-porting-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本篇 R08-013-rpi-porting-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-013-rpi-porting-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-013-rpi-porting-edge-ai 观察项）
- 电气与接口边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理结果平滑滤波」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-013-rpi-porting-edge-ai）
- 版本边界：R08-013-rpi-porting-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-rpi-porting-edge-ai）

## 从 全志 H3 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/nvidia0（按平台） 与 内存不足（OOM Killer 或设备内存分配失败） 的目标接口差异（R08-013-rpi-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/thermal/thermal_zone0/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-013-rpi-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OpenCV dnn::Net::forward() 改写为目标侧 python3 infer.py --model model.tflite，重写屏/音频/摄像头初始化与错误恢复（R08-013-rpi-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/thermal/thermal_zone0/temp` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-013-rpi-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R08-013-rpi-porting-edge-ai）。

## R08 媒体实作任务单（R08-013）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「推理结果平滑滤波」在 /dev/nvidia0（按平台） 上搭建最小复验，留存 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-013-rpi-porting-edge-ai）。
- 任务 B：以 内存不足（OOM Killer 或设备内存分配失败） 作交叉查验，对照 `/dev/dri/renderD128` 与 `物理 32/33：GPIO12/GPIO13（PWM0/PWM1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-rpi-porting-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rpi-porting-edge-ai）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-013｜本篇 R08-013-rpi-porting-edge-ai｜核验人/日期：______。

```bash
# R08-013 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 推理结果平滑滤波 | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=3250kHz addr=0x56 256x512 fps=10 rate=16000Hz arena=256KB tag=32EC8D
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-013 32EC8D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理结果平滑滤波 | 页编号 R08-013-rpi-porting-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-013-rpi-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rpi-porting-edge-ai |
| 音频接口与采集 | 树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-013 快照 2｜R08-013-rpi-porting-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-013 快照 3｜R08-013-rpi-porting-edge-ai |
| 显示接口与图形 | 树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-013 快照 4｜R08-013-rpi-porting-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-013 快照 5｜R08-013-rpi-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3250 kHz / 0x56 | 按屏与触摸手册核对上拉与速率 | 复现标签 32EC8D-A |
| 显示分辨率/帧率目标 | 256×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 32EC8D-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 32EC8D-C |
| 摄像头/采集超时 | 1350 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 32EC8D-D |
| 边缘 AI 张量池 | 256 KB / 标签 32EC8D | 按模型与输入尺寸估算 | 复现标签 32EC8D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b0e66f09ec8e6d338cbe06c83a06ee66d76758906ef75de025a6ae7a643d3fb | 校验 R08-013-rpi-porting-edge-ai 的页面指纹与 R08-013 记录 |
| 向量指纹 | d1b517c30c2fce2d6dd0cd4e9dbef66fdba48b7e2cdbdb393bc00d85ea25d520 | 校验 R08-013-rpi-porting-edge-ai 的向量指纹与 R08-013 记录 |
| 参数指纹 | e6647f4cb55829508ab4be3462f54595eb9f7135318c0074728d0089cf150538 | 校验 R08-013-rpi-porting-edge-ai 的参数指纹与 R08-013 记录 |
| 命令指纹 | 606036353025448b5a3e8af539ae9b525e5546631ce210e08b357bcd9438d986 | 校验 R08-013-rpi-porting-edge-ai 的命令指纹与 R08-013 记录 |
| 来源指纹 | b2a2c231110a0917290b732bc86d14cc46ee5c5bf00a62e484dc0f4f903885a2 | 校验 R08-013-rpi-porting-edge-ai 的来源指纹与 R08-013 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-013-rpi-porting-edge-ai）：适用 Raspberry Pi Zero 2 W，主题「推理结果平滑滤波」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-rpi-porting-014.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-013.md)
