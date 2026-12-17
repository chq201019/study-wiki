---
title: "全志 D1 移植/验证速查表：从 RK3568 迁到 全志 D1——外部推理模块调用（RK3568 → 全志 D1 · R08-008）"
description: "全志 D1 移植/验证速查表：从 RK3568 迁到 全志 D1——外部推理模块调用；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "RK3568 → 全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 D1 移植/验证速查表：从 RK3568 迁到 全志 D1——外部推理模块调用（RK3568 → 全志 D1 · R08-008）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-allwinner-porting-edge-ai

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-008-allwinner-porting-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-008-allwinner-porting-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-008-allwinner-porting-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-008-allwinner-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-allwinner-porting-edge-ai）
- 源平台口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-008-allwinner-porting-edge-ai）
- 目标平台口径：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-008-allwinner-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-008-allwinner-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-allwinner-porting-edge-ai）
- 本页编号：R08-008-allwinner-porting-edge-ai

## 12 个核心要点

1. 迁移「外部推理模块调用」从 RK3568 到 全志 D1：本篇聚焦 边缘 AI 推理与加速，首先读源侧 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理，再对照目标侧 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机，列出差异清单（本篇 R08-008-allwinner-porting-edge-ai）。
2. 型号与版本基线：全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 全志 D1（本篇 R08-008-allwinner-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-008-allwinner-porting-edge-ai）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本表 R08-008-allwinner-porting-edge-ai） 复现向量：SPI 时钟 3897 kHz，I2C 地址 0x1D。（本页 R08-008-allwinner-porting-edge-ai）。
5. 摄像头迁移：源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；目标侧 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；改写接口时序、I2C 设定与帧缓冲（本表 R08-008-allwinner-porting-edge-ai）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-008-allwinner-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；目标侧 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本篇 R08-008-allwinner-porting-edge-ai） 复现向量：分辨率 1024×256，帧率目标 55 fps。（本页 R08-008-allwinner-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本表 R08-008-allwinner-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-008-allwinner-porting-edge-ai）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-008-allwinner-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 全志 D1 上复现并留存修复前后日志（本表 R08-008-allwinner-porting-edge-ai） 复现向量：张量池 256 KB，超时 496 ms，标签 171CB7。（本页 R08-008-allwinner-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），目标侧比对 复位/BOOT 与调试接口引脚；校验上拉、电平转换与供电去耦（本表 R08-008-allwinner-porting-edge-ai）。
12. 验收：在 全志 D1 上按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本篇 R08-008-allwinner-porting-edge-ai）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 全志 D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 全志 D1：复位/BOOT 与调试接口引脚 | 按「外部推理模块调用」逐项改写并回归；先对照 RK3568 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：/sys/class/thermal/thermal_zone0/ | 全志 D1：/sys/class/thermal/thermal_zone0/ | 按「外部推理模块调用」逐项改写并回归；先对照 RK3568 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：rknn_init()/rknn_run() | 全志 D1：OpenCV dnn::Net::forward() | 按「外部推理模块调用」逐项改写并回归；先对照 RK3568 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | RK3568：内存不足（OOM Killer 或设备内存分配失败） | 全志 D1：内存不足（OOM Killer 或设备内存分配失败） | 按「外部推理模块调用」逐项改写并回归；先对照 RK3568 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：cat /sys/class/thermal/thermal_zone0/temp | 全志 D1：cat /proc/meminfo | 按「外部推理模块调用」逐项改写并回归；先对照 RK3568 与 全志 D1 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-008 | RK3568 | 外部推理模块调用
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo "R08-008 verify done"

```

### 全志 D1 侧片段

```bash
#!/bin/sh
# R08-008 | 全志 D1 | 外部推理模块调用
set -eu
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 全志 D1 的「外部推理模块调用」，首先在实板或仿真中测试 /dev/dri/renderD128，再对照 tflite_runtime.interpreter.Interpreter 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-008-allwinner-porting-edge-ai）。 本表给出从 RK3568 平台迁到 全志 D1 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-allwinner-porting-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-008-allwinner-porting-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-008-allwinner-porting-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-008-allwinner-porting-edge-ai 观察项）
- 电气与接口边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「外部推理模块调用」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-allwinner-porting-edge-ai）
- 版本边界：R08-008-allwinner-porting-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-allwinner-porting-edge-ai）

## 从 RK3568 平台迁到 全志 D1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 全志 D1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/dri/renderD128 与 tflite_runtime.interpreter.Interpreter 的目标接口差异（R08-008-allwinner-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/thermal/thermal_zone0/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-allwinner-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OpenCV dnn::Net::forward() 改写为目标侧 python3 infer.py --model model.tflite，重写屏/音频/摄像头初始化与错误恢复（R08-008-allwinner-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/meminfo` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-allwinner-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 D1 版本、实测数据与遗留差异（R08-008-allwinner-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「外部推理模块调用」在 /dev/dri/renderD128 上搭建最小复验，记下 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-008-allwinner-porting-edge-ai）。
- 任务 B：以 tflite_runtime.interpreter.Interpreter 作交叉查验，对照 `/dev/dri/renderD128` 与 `摄像头/中断输入引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-allwinner-porting-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-allwinner-porting-edge-ai）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-allwinner-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: /dev/dri/renderD128
# 复现向量: sclk=3897kHz addr=0x1D 1024x256 fps=55 rate=44100Hz arena=256KB tag=171CB7
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo 'verify R08-008 171CB7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-allwinner-porting-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-008-allwinner-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-allwinner-porting-edge-ai |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-008 快照 2｜R08-008-allwinner-porting-edge-ai |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-008 快照 3｜R08-008-allwinner-porting-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-008 快照 4｜R08-008-allwinner-porting-edge-ai |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-008 快照 5｜R08-008-allwinner-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3897 kHz / 0x1D | 按屏与触摸手册核对上拉与速率 | 复现标签 171CB7-A |
| 显示分辨率/帧率目标 | 1024×256 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 171CB7-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 171CB7-C |
| 摄像头/采集超时 | 496 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 171CB7-D |
| 边缘 AI 张量池 | 256 KB / 标签 171CB7 | 按模型与输入尺寸估算 | 复现标签 171CB7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fc27425990604a89dccf09df685a09bbaf691cb5351f8514ff3c4fd25aedbdd0 | 校验 R08-008-allwinner-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 5bd7d8e90cfe4c55ab6d5e5a18a2b11eaaa6c6059a88d793d32017e7acca0ba6 | 校验 R08-008-allwinner-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 30135b924ad4b5aa898fd726662bb12c03ae18da3938615297c86910bf8d0614 | 校验 R08-008-allwinner-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 88593b237e17d7c5a19b82175dba5ef90333a3c356e47df7303f2fefbf4d60c0 | 校验 R08-008-allwinner-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | c6a41a79ab4c83f163015966ab70ab374eaee7dca394d492d43eaf09abd30bdd | 校验 R08-008-allwinner-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-allwinner-porting-edge-ai）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-allwinner-porting-009.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-008.md)
