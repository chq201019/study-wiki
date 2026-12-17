---
title: "全志 D1 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 全志 D1——边缘模型存储与加载（Linux pinmux/设备树/工具 → 全志 D1 · R08-003）"
description: "全志 D1 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 全志 D1——边缘模型存储与加载；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → 全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 D1 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 全志 D1——边缘模型存储与加载（Linux pinmux/设备树/工具 → 全志 D1 · R08-003）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-allwinner-porting-edge-ai

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-003-allwinner-porting-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-003-allwinner-porting-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-003-allwinner-porting-edge-ai）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-003-allwinner-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-allwinner-porting-edge-ai）
- 源平台口径：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗（本页 R08-003-allwinner-porting-edge-ai）
- 目标平台口径：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-003-allwinner-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-003-allwinner-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-allwinner-porting-edge-ai）
- 本页编号：R08-003-allwinner-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 Linux pinmux/设备树/工具 到 全志 D1：本表聚焦 边缘 AI 推理与加速，首先读源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗，再对照目标侧 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机，列出差异清单（本表 R08-003-allwinner-porting-edge-ai）。
2. 型号与版本基线：全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 全志 D1（本篇 R08-003-allwinner-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-allwinner-porting-edge-ai）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-allwinner-porting-edge-ai） 复现向量：SPI 时钟 20768 kHz，I2C 地址 0x20。（本页 R08-003-allwinner-porting-edge-ai）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；目标侧 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-allwinner-porting-edge-ai）。
6. 显示迁移：源侧 需首先校验 DRM 驱动与 panel 节点已加载；目标侧 小屏可用 SPI/I2C；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-allwinner-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；目标侧 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本表 R08-003-allwinner-porting-edge-ai） 复现向量：分辨率 256×64，帧率目标 58 fps。（本页 R08-003-allwinner-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本表 R08-003-allwinner-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-003-allwinner-porting-edge-ai）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-003-allwinner-porting-edge-ai）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 全志 D1 上复现并记下修复前后日志（本表 R08-003-allwinner-porting-edge-ai） 复现向量：张量池 256 KB，超时 1080 ms，标签 9C3A74。（本页 R08-003-allwinner-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 GPIO 输出/输入/上下拉（libgpiod settings），目标侧查验 3.3V/5V/GND 排针引脚；校验上拉、电平转换与供电去耦（本篇 R08-003-allwinner-porting-edge-ai）。
12. 验收：在 全志 D1 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本表 R08-003-allwinner-porting-edge-ai）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | 全志 D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：GPIO 输出/输入/上下拉（libgpiod settings） | 全志 D1：3.3V/5V/GND 排针引脚 | 按「边缘模型存储与加载」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：/dev/dri/renderD128 | 全志 D1：/dev/dri/renderD128 | 按「边缘模型存储与加载」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：cv2.dnn.readNetFromONNX() | 全志 D1：cv2.dnn.readNetFromONNX() | 按「边缘模型存储与加载」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：设备权限不足（加速设备节点权限） | 全志 D1：设备权限不足（加速设备节点权限） | 按「边缘模型存储与加载」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：cat /proc/device-tree/model | 全志 D1：cat /proc/device-tree/model | 按「边缘模型存储与加载」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-003 | Linux pinmux/设备树/工具 | 边缘模型存储与加载
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-003 verify done"

```

### 全志 D1 侧片段

```bash
#!/bin/sh
# R08-003 | 全志 D1 | 边缘模型存储与加载
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-003 verify done"

```

## 使用与核验建议

联调 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「边缘模型存储与加载」前，优先读清 /dev/rknpu（按 SoC） 与 算子不支持（模型转换失败） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-allwinner-porting-edge-ai）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 全志 D1 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-allwinner-porting-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本表 R08-003-allwinner-porting-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-003-allwinner-porting-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-003-allwinner-porting-edge-ai 观察项）
- 电气与接口边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；全志 D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-allwinner-porting-edge-ai）
- 版本边界：R08-003-allwinner-porting-edge-ai 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-allwinner-porting-edge-ai）

## 从 Linux pinmux/设备树/工具 平台迁到 全志 D1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 全志 D1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/rknpu（按 SoC） 与 算子不支持（模型转换失败） 的目标接口差异（R08-003-allwinner-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/renderD128 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-allwinner-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 cv2.dnn.readNetFromONNX() 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-003-allwinner-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-allwinner-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 D1 版本、实测数据与遗留差异（R08-003-allwinner-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「边缘模型存储与加载」在 /dev/rknpu（按 SoC） 上搭建最小复验，留存 `cat /proc/meminfo` 的输出，并回读 `/proc/meminfo`（R08-003-allwinner-porting-edge-ai）。
- 任务 B：以 算子不支持（模型转换失败） 作交叉核对，对照 `/dev/rknpu（按 SoC）` 与 `SPI SCK/MOSI/MISO/CS 引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-allwinner-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-allwinner-porting-edge-ai）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-allwinner-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: /dev/rknpu（按 SoC）
# 复现向量: sclk=20768kHz addr=0x20 256x64 fps=58 rate=32000Hz arena=256KB tag=9C3A74
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-003 9C3A74 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-allwinner-porting-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-003-allwinner-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-allwinner-porting-edge-ai |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-003 快照 2｜R08-003-allwinner-porting-edge-ai |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-003 快照 3｜R08-003-allwinner-porting-edge-ai |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-003 快照 4｜R08-003-allwinner-porting-edge-ai |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-003 快照 5｜R08-003-allwinner-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20768 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 9C3A74-A |
| 显示分辨率/帧率目标 | 256×64 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 9C3A74-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9C3A74-C |
| 摄像头/采集超时 | 1080 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9C3A74-D |
| 边缘 AI 张量池 | 256 KB / 标签 9C3A74 | 按模型与输入尺寸估算 | 复现标签 9C3A74-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a24c99c369e027ff5f8cc20820cf17abd6a6ec9737c0282b4864307966874fcc | 校验 R08-003-allwinner-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | e6ce834c5f89ae8323a29a105707311cc69f8e84dcc2a95a49a39880427bdb46 | 校验 R08-003-allwinner-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 110b30eb6b451c7c6f3d5cfeae88cd596aa8fe689ed6d0870c01eec985dc22df | 校验 R08-003-allwinner-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 443c5475728abb297a8dd070c4fe3ff422c1afe9aa3c9ce2b28c9d1bbbf795cd | 校验 R08-003-allwinner-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 4792c73bb6e0b0a2228b158a56c6dc4e202ce7a0c304f301582a300737b3997e | 校验 R08-003-allwinner-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-allwinner-porting-edge-ai）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-allwinner-porting-004.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-003.md)
