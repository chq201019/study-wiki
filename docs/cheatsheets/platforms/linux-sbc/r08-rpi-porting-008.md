---
title: "树莓派 Zero 2 W 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 Zero 2 W——外部推理模块调用（Linux pinmux/设备树/工具 → 树莓派 Zero 2 W · R08-008）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 Zero 2 W——外部推理模块调用；适用 Raspberry Pi Zero 2 W 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 Zero 2 W——外部推理模块调用（Linux pinmux/设备树/工具 → 树莓派 Zero 2 W · R08-008）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rpi-porting-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-008-rpi-porting-edge-ai）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-008-rpi-porting-edge-ai）
- 内存与 SDK：512 MB LPDDR2；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-008-rpi-porting-edge-ai）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-008-rpi-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-rpi-porting-edge-ai）
- 源平台口径：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗（本页 R08-008-rpi-porting-edge-ai）
- 目标平台口径：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamer（本页 R08-008-rpi-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-008-rpi-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-rpi-porting-edge-ai）
- 本页编号：R08-008-rpi-porting-edge-ai

## 12 个核心要点

1. 迁移「外部推理模块调用」从 Linux pinmux/设备树/工具 到 树莓派 Zero 2 W：本篇聚焦 边缘 AI 推理与加速，优先读源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗，再对照目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接，列出差异清单（本篇 R08-008-rpi-porting-edge-ai）。
2. 型号与版本基线：树莓派 Zero 2 W（Raspberry Pi Zero 2 W）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 树莓派 Zero 2 W（本篇 R08-008-rpi-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-008-rpi-porting-edge-ai）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；重新计算采样率/位深/时钟与缓冲（本篇 R08-008-rpi-porting-edge-ai） 复现向量：SPI 时钟 8458 kHz，I2C 地址 0x24。（本页 R08-008-rpi-porting-edge-ai）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；目标侧 树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；改写接口时序、I2C 设定与帧缓冲（本表 R08-008-rpi-porting-edge-ai）。
6. 显示迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 复验输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；目标侧 树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-008-rpi-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本表 R08-008-rpi-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 30 fps。（本页 R08-008-rpi-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本表 R08-008-rpi-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-008-rpi-porting-edge-ai）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-008-rpi-porting-edge-ai）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 树莓派 Zero 2 W 上复现并留存修复前后日志（本表 R08-008-rpi-porting-edge-ai） 复现向量：张量池 64 KB，超时 434 ms，标签 4AA4DF。（本页 R08-008-rpi-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 GPIO 输出/输入/上下拉（libgpiod settings），目标侧查验 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；查明上拉、电平转换与供电去耦（本篇 R08-008-rpi-porting-edge-ai）。
12. 验收：在 树莓派 Zero 2 W 上按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本表 R08-008-rpi-porting-edge-ai）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：GPIO 输出/输入/上下拉（libgpiod settings） | 树莓派 Zero 2 W：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 按「外部推理模块调用」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：/dev/dri/renderD128 | 树莓派 Zero 2 W：/dev/dri/renderD128 | 按「外部推理模块调用」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：cv2.dnn.readNetFromONNX() | 树莓派 Zero 2 W：cv2.dnn.readNetFromONNX() | 按「外部推理模块调用」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：算子不支持（模型转换失败） | 树莓派 Zero 2 W：算子不支持（模型转换失败） | 按「外部推理模块调用」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：python3 -c 'import tflite_runtime.interpreter as t' | 树莓派 Zero 2 W：python3 -c 'import tflite_runtime.interpreter as t' | 按「外部推理模块调用」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-008 | Linux pinmux/设备树/工具 | 外部推理模块调用
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-008 verify done"

```

### 树莓派 Zero 2 W 侧片段

```bash
#!/bin/sh
# R08-008 | 树莓派 Zero 2 W | 外部推理模块调用
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-008 verify done"

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「外部推理模块调用」时，把 物理 36/37/40：GPIO16/GPIO26/GPIO21 作为入口、模型输入尺寸/格式不匹配 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-008-rpi-porting-edge-ai）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-rpi-porting-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本篇 R08-008-rpi-porting-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-008-rpi-porting-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-008-rpi-porting-edge-ai 观察项）
- 电气与接口边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「外部推理模块调用」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-rpi-porting-edge-ai）
- 版本边界：R08-008-rpi-porting-edge-ai 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-rpi-porting-edge-ai）

## 从 Linux pinmux/设备树/工具 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 模型输入尺寸/格式不匹配 的目标接口差异（R08-008-rpi-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/renderD128 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-rpi-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 cv2.dnn.readNetFromONNX() 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-008-rpi-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python3 -c 'import tflite_runtime.interpreter as t'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-rpi-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R08-008-rpi-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「外部推理模块调用」在 物理 36/37/40：GPIO16/GPIO26/GPIO21 上搭建最小复验，记下 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 的输出，并回读 `/proc/meminfo`（R08-008-rpi-porting-edge-ai）。
- 任务 B：以 模型输入尺寸/格式不匹配 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-rpi-porting-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rpi-porting-edge-ai）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-rpi-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: 物理 36/37/40：GPIO16/GPIO26/GPIO21
# 复现向量: sclk=8458kHz addr=0x24 128x256 fps=30 rate=44100Hz arena=64KB tag=4AA4DF
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-008 4AA4DF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-rpi-porting-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 python3 -c 'import tflite_runtime.interpreter as t' |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-008-rpi-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 Zero 2 W 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rpi-porting-edge-ai |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-rpi-porting-edge-ai |
| 摄像头采集与接口 | 树莓派 Zero 2 W 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-008 快照 3｜R08-008-rpi-porting-edge-ai |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-008 快照 4｜R08-008-rpi-porting-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-008 快照 5｜R08-008-rpi-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8458 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 4AA4DF-A |
| 显示分辨率/帧率目标 | 128×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 4AA4DF-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 4AA4DF-C |
| 摄像头/采集超时 | 434 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 4AA4DF-D |
| 边缘 AI 张量池 | 64 KB / 标签 4AA4DF | 按模型与输入尺寸估算 | 复现标签 4AA4DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 163b293be01ef55e216c111e329609a1a794b8184b44589da0a522353b5c8285 | 校验 R08-008-rpi-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | b689940e70cebbd5f97580e93b7464fc60c06a90b2c0c96dec534f5575ba9810 | 校验 R08-008-rpi-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | d08534d434a4f522e6ff49939177ac4c021b2d377a89377583cf44195f646b8b | 校验 R08-008-rpi-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 59c1083d3fe45b86ffadbb0624591a107659ac9269f83390be0714865bbd736c | 校验 R08-008-rpi-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | b41e992ce92992af116c2e26d08f60bbc87a00c2c21778c0fffff4023f58282d | 校验 R08-008-rpi-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-rpi-porting-edge-ai）：适用 Raspberry Pi Zero 2 W，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rpi-porting-009.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-008.md)
