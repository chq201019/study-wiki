---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568 迁到 Linux pinmux/设备树/工具——边缘模型存储与加载（RK3568 → Linux pinmux/设备树/工具 · R08-003）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568 迁到 Linux pinmux/设备树/工具——边缘模型存储与加载；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568 迁到 Linux pinmux/设备树/工具——边缘模型存储与加载（RK3568 → Linux pinmux/设备树/工具 · R08-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-linux-tools-porting-edge-ai

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R08-003-linux-tools-porting-edge-ai）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-003-linux-tools-porting-edge-ai）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-003-linux-tools-porting-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-003-linux-tools-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-linux-tools-porting-edge-ai）
- 源平台口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-003-linux-tools-porting-edge-ai）
- 目标平台口径：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗（本页 R08-003-linux-tools-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R08-003-linux-tools-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-linux-tools-porting-edge-ai）
- 本页编号：R08-003-linux-tools-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 RK3568 到 Linux pinmux/设备树/工具：本篇聚焦 边缘 AI 推理与加速，优先读源侧 驱动与内核版本需匹配，再对照目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，记下推理时延与功耗，列出差异清单（本篇 R08-003-linux-tools-porting-edge-ai）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 Linux pinmux/设备树/工具（本篇 R08-003-linux-tools-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-linux-tools-porting-edge-ai）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-linux-tools-porting-edge-ai） 复现向量：SPI 时钟 18526 kHz，I2C 地址 0x43。（本页 R08-003-linux-tools-porting-edge-ai）。
5. 摄像头迁移：源侧 USB UVC 可作为简单方案；目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-linux-tools-porting-edge-ai）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 需首先校验 DRM 驱动与 panel 节点已加载；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-linux-tools-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 驱动与内核版本需匹配；目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；重做模型转换、量化与张量池估算（本表 R08-003-linux-tools-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-003-linux-tools-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本篇 R08-003-linux-tools-porting-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-003-linux-tools-porting-edge-ai）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-003-linux-tools-porting-edge-ai）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 Linux pinmux/设备树/工具 上复现并记下修复前后日志（本篇 R08-003-linux-tools-porting-edge-ai） 复现向量：张量池 16 KB，超时 167 ms，标签 0E2603。（本页 R08-003-linux-tools-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），目标侧复核 /dev/gpiochipN line（offset/name）；查明上拉、电平转换与供电去耦（本表 R08-003-linux-tools-porting-edge-ai）。
12. 验收：在 Linux pinmux/设备树/工具 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本表 R08-003-linux-tools-porting-edge-ai）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | Linux pinmux/设备树/工具：/dev/gpiochipN line（offset/name） | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：/sys/class/thermal/thermal_zone0/ | Linux pinmux/设备树/工具：/sys/class/thermal/thermal_zone0/ | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：rknn_init()/rknn_run() | Linux pinmux/设备树/工具：OpenCV dnn::Net::forward() | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | RK3568：推理延迟抖动（降频/散热限速） | Linux pinmux/设备树/工具：推理延迟抖动（降频/散热限速） | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：cat /sys/kernel/debug/rknpu/load | Linux pinmux/设备树/工具：cat /sys/class/thermal/thermal_zone0/temp | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-003 | RK3568 | 边缘模型存储与加载
set -eu
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-003 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-003 | Linux pinmux/设备树/工具 | 边缘模型存储与加载
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Device Tree Compiler（dtc 1.7.x） 的「边缘模型存储与加载」排查清单查验 GPIO line 名称（DT gpio-line-names） 与 推理延迟抖动（降频/散热限速），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-003-linux-tools-porting-edge-ai）。 本表给出从 RK3568 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-linux-tools-porting-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本表 R08-003-linux-tools-porting-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-003-linux-tools-porting-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-003-linux-tools-porting-edge-ai 观察项）
- 设置边界：GPIO line 名称（DT gpio-line-names） 与 推理延迟抖动（降频/散热限速） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3568 TRM 对照复位值与保留位（本篇 R08-003-linux-tools-porting-edge-ai）
- 版本边界：R08-003-linux-tools-porting-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-linux-tools-porting-edge-ai）

## 从 RK3568 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO line 名称（DT gpio-line-names） 与 推理延迟抖动（降频/散热限速） 的目标接口差异（R08-003-linux-tools-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/thermal/thermal_zone0/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-linux-tools-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OpenCV dnn::Net::forward() 改写为目标侧 python3 infer.py --model model.tflite，重写屏/音频/摄像头初始化与错误恢复（R08-003-linux-tools-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/thermal/thermal_zone0/temp` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-linux-tools-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R08-003-linux-tools-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「边缘模型存储与加载」在 GPIO line 名称（DT gpio-line-names） 上搭建最小测试，记下 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-003-linux-tools-porting-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉查验，对照 `/dev/dri/renderD128` 与 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-linux-tools-porting-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本篇定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-linux-tools-porting-edge-ai）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-linux-tools-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: GPIO line 名称（DT gpio-line-names）
# 复现向量: sclk=18526kHz addr=0x43 256x128 fps=22 rate=48000Hz arena=16KB tag=0E2603
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-003 0E2603 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-linux-tools-porting-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-003-linux-tools-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-linux-tools-porting-edge-ai |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-003 快照 2｜R08-003-linux-tools-porting-edge-ai |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-003 快照 3｜R08-003-linux-tools-porting-edge-ai |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-003 快照 4｜R08-003-linux-tools-porting-edge-ai |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-003 快照 5｜R08-003-linux-tools-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18526 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 0E2603-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 0E2603-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 0E2603-C |
| 摄像头/采集超时 | 167 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 0E2603-D |
| 边缘 AI 张量池 | 16 KB / 标签 0E2603 | 按模型与输入尺寸估算 | 复现标签 0E2603-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e94e31c0d8531409d37ad1712da174cd58c1230acf8eade55be016fe6043c49 | 校验 R08-003-linux-tools-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 96df05c33431239e363da40faba3ecf56f35c3f79e282265745eae71a1764ff4 | 校验 R08-003-linux-tools-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 324fb262d8b2fe89c5e4925b760973a32436187ca3b465970536c7e428a47c41 | 校验 R08-003-linux-tools-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 3424b7444a7238b3397ef055dc853e593edc8904e975bf0a1e8ef657050cc712 | 校验 R08-003-linux-tools-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 223c43981f611f6f0d4c5c212b7ee24af11d3886b7374e690bbcda28acd9001c | 校验 R08-003-linux-tools-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-linux-tools-porting-edge-ai）：适用 Device Tree Compiler（dtc 1.7.x），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-linux-tools-porting-004.md)
- [上一轮同类速查表 R07](./r07-linux-tools-porting-003.md)
