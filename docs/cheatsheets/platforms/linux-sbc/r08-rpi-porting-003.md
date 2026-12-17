---
title: "树莓派 Zero 2 W 移植/验证速查表：从 RK3568 迁到 树莓派 Zero 2 W——边缘模型存储与加载（RK3568 → 树莓派 Zero 2 W · R08-003）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 RK3568 迁到 树莓派 Zero 2 W——边缘模型存储与加载；适用 Raspberry Pi Zero 2 W 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "RK3568 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 RK3568 迁到 树莓派 Zero 2 W——边缘模型存储与加载（RK3568 → 树莓派 Zero 2 W · R08-003）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rpi-porting-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-003-rpi-porting-edge-ai）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-003-rpi-porting-edge-ai）
- 内存与 SDK：512 MB LPDDR2；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-003-rpi-porting-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-003-rpi-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-rpi-porting-edge-ai）
- 源平台口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-003-rpi-porting-edge-ai）
- 目标平台口径：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamer（本页 R08-003-rpi-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-003-rpi-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-rpi-porting-edge-ai）
- 本页编号：R08-003-rpi-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 RK3568 到 树莓派 Zero 2 W：本表聚焦 边缘 AI 推理与加速，优先读源侧 驱动与内核版本需匹配，再对照目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接，列出差异清单（本表 R08-003-rpi-porting-edge-ai）。
2. 型号与版本基线：树莓派 Zero 2 W（Raspberry Pi Zero 2 W）配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 树莓派 Zero 2 W（本表 R08-003-rpi-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-rpi-porting-edge-ai）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-rpi-porting-edge-ai） 复现向量：SPI 时钟 27798 kHz，I2C 地址 0x40。（本页 R08-003-rpi-porting-edge-ai）。
5. 摄像头迁移：源侧 USB UVC 可作为简单方案；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设置与帧缓冲（本表 R08-003-rpi-porting-edge-ai）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 背光由 GPIO/PWM 或屏模组控制；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-rpi-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 驱动与内核版本需匹配；目标侧 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-003-rpi-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 38 fps。（本页 R08-003-rpi-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本篇 R08-003-rpi-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-003-rpi-porting-edge-ai）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-rpi-porting-edge-ai）。
10. 错误码迁移：源侧 i2cdetect 看不到设备（上拉/地址/复用） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 树莓派 Zero 2 W 上复现并记下修复前后日志（本表 R08-003-rpi-porting-edge-ai） 复现向量：张量池 256 KB，超时 564 ms，标签 4564BF。（本页 R08-003-rpi-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 I2C 引脚（i2cX_SDA/SCL 复用），目标侧查验 物理 15：GPIO22；查明上拉、电平转换与供电去耦（本篇 R08-003-rpi-porting-edge-ai）。
12. 验收：在 树莓派 Zero 2 W 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本篇 R08-003-rpi-porting-edge-ai）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：I2C 引脚（i2cX_SDA/SCL 复用） | 树莓派 Zero 2 W：物理 15：GPIO22 | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：/dev/nvidia0（按平台） | 树莓派 Zero 2 W：/dev/nvidia0（按平台） | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：tflite_runtime.interpreter.Interpreter | 树莓派 Zero 2 W：tflite_runtime.interpreter.Interpreter | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | RK3568：模型输入尺寸/格式不匹配 | 树莓派 Zero 2 W：模型输入尺寸/格式不匹配 | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：ls /dev/rknpu* | 树莓派 Zero 2 W：python3 -c 'import onnxruntime; print(onnxruntime.__version__)' | 按「边缘模型存储与加载」逐项改写并回归；先对照 RK3568 与 树莓派 Zero 2 W 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-003 | RK3568 | 边缘模型存储与加载
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-003 verify done"

```

### 树莓派 Zero 2 W 侧片段

```bash
#!/bin/sh
# R08-003 | 树莓派 Zero 2 W | 边缘模型存储与加载
set -eu
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「边缘模型存储与加载」场景，优先锁定焦点接口 物理 29/31：GPIO5/GPIO6 与 tflite_runtime.interpreter.Interpreter，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-rpi-porting-edge-ai）。 本表给出从 RK3568 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-rpi-porting-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本篇 R08-003-rpi-porting-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-003-rpi-porting-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-003-rpi-porting-edge-ai 观察项）
- 电气边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 29/31：GPIO5/GPIO6 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-003-rpi-porting-edge-ai）
- 版本边界：R08-003-rpi-porting-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-rpi-porting-edge-ai）

## 从 RK3568 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 29/31：GPIO5/GPIO6 与 tflite_runtime.interpreter.Interpreter 的目标接口差异（R08-003-rpi-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/nvidia0（按平台） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-rpi-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite_runtime.interpreter.Interpreter 改写为目标侧 OpenCV dnn::Net::forward()，重写屏/音频/摄像头初始化与错误恢复（R08-003-rpi-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-rpi-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R08-003-rpi-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「边缘模型存储与加载」在 物理 29/31：GPIO5/GPIO6 上搭建最小测试，留存 `cat /proc/device-tree/model` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-003-rpi-porting-edge-ai）。
- 任务 B：以 tflite_runtime.interpreter.Interpreter 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `物理 29/31：GPIO5/GPIO6` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-rpi-porting-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `python3 -c 'import tflite_runtime.interpreter as t'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rpi-porting-edge-ai）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-rpi-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: 物理 29/31：GPIO5/GPIO6
# 复现向量: sclk=27798kHz addr=0x40 256x128 fps=38 rate=22050Hz arena=256KB tag=4564BF
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo 'verify R08-003 4564BF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-rpi-porting-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 python3 -c 'import onnxruntime; print(onnxruntime.__version__)' |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-003-rpi-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-rpi-porting-edge-ai |
| 音频接口与采集 | 树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-003 快照 2｜R08-003-rpi-porting-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-003 快照 3｜R08-003-rpi-porting-edge-ai |
| 显示接口与图形 | 树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-003 快照 4｜R08-003-rpi-porting-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-003 快照 5｜R08-003-rpi-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27798 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 4564BF-A |
| 显示分辨率/帧率目标 | 256×128 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 4564BF-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4564BF-C |
| 摄像头/采集超时 | 564 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4564BF-D |
| 边缘 AI 张量池 | 256 KB / 标签 4564BF | 按模型与输入尺寸估算 | 复现标签 4564BF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87e898dcf1cdda33604ec8076b7fec73ee290f579d7d8777b45d0d10abeeeafa | 校验 R08-003-rpi-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | e3176e43ff66b3848debe8034cc2c043cdc1beb34560eee73ce288ce308ff936 | 校验 R08-003-rpi-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 9c182b8a1cc1c63adc623d776dfb5fed0fc95aea83f25666c70ee7db94bf764a | 校验 R08-003-rpi-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 64c7b0d654f271ed63c9f612afbdec8550427c6f9f16aa55643787876bf57726 | 校验 R08-003-rpi-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | dbbbd1e8058c0f469e19e7525576568df0999d5d9a42bdffc9bb6077eb3c1289 | 校验 R08-003-rpi-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-rpi-porting-edge-ai）：适用 Raspberry Pi Zero 2 W，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rpi-porting-004.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-003.md)
