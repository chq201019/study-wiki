---
title: "RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——AI 加速器调用（树莓派 5 → RK3588/RK3588S · R08-008）"
description: "RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——AI 加速器调用；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——AI 加速器调用（树莓派 5 → RK3588/RK3588S · R08-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rockchip-porting-edge-ai

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-008-rockchip-porting-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-008-rockchip-porting-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-rockchip-porting-edge-ai）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-rockchip-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：AI 加速器调用（本页 R08-008-rockchip-porting-edge-ai）
- 源平台口径：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接（本页 R08-008-rockchip-porting-edge-ai）
- 目标平台口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-008-rockchip-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-008-rockchip-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-rockchip-porting-edge-ai）
- 本页编号：R08-008-rockchip-porting-edge-ai

## 12 个核心要点

1. 迁移「AI 加速器调用」从 树莓派 5 到 RK3588/RK3588S：本表聚焦 边缘 AI 推理与加速，首先读源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接，再对照目标侧 驱动与内核版本需匹配，列出差异清单（本表 R08-008-rockchip-porting-edge-ai）。
2. 型号与版本基线：RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 RK3588/RK3588S（本表 R08-008-rockchip-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-008-rockchip-porting-edge-ai）。
4. 音频迁移：源侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；目标侧 RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-008-rockchip-porting-edge-ai） 复现向量：SPI 时钟 16790 kHz，I2C 地址 0x40。（本页 R08-008-rockchip-porting-edge-ai）。
5. 摄像头迁移：源侧 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；目标侧 RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；改写接口时序、I2C 设定与帧缓冲（本篇 R08-008-rockchip-porting-edge-ai）。
6. 显示迁移：源侧 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-008-rockchip-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；重做模型转换、量化与张量池估算（本篇 R08-008-rockchip-porting-edge-ai） 复现向量：分辨率 128×64，帧率目标 35 fps。（本页 R08-008-rockchip-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本篇 R08-008-rockchip-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-008-rockchip-porting-edge-ai）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-008-rockchip-porting-edge-ai）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 RK3588/RK3588S 上复现并记下修复前后日志（本表 R08-008-rockchip-porting-edge-ai） 复现向量：张量池 64 KB，超时 1280 ms，标签 AB50B1。（本页 R08-008-rockchip-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 物理 2/4：5V，目标侧复核 PWM 引脚（pwmXmY 复用）；核实上拉、电平转换与供电去耦（本表 R08-008-rockchip-porting-edge-ai）。
12. 验收：在 RK3588/RK3588S 上按「AI 加速器调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本篇 R08-008-rockchip-porting-edge-ai）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 2/4：5V | RK3588/RK3588S：PWM 引脚（pwmXmY 复用） | 按「AI 加速器调用」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：/dev/nvidia0（按平台） | RK3588/RK3588S：/dev/nvidia0（按平台） | 按「AI 加速器调用」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：tflite_runtime.interpreter.Interpreter | RK3588/RK3588S：tflite_runtime.interpreter.Interpreter | 按「AI 加速器调用」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | 树莓派 5：设备权限不足（加速设备节点权限） | RK3588/RK3588S：设备权限不足（加速设备节点权限） | 按「AI 加速器调用」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：cat /proc/device-tree/model | RK3588/RK3588S：cat /proc/meminfo | 按「AI 加速器调用」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-008 | 树莓派 5 | AI 加速器调用
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-008 verify done"

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R08-008 | RK3588/RK3588S | AI 加速器调用
set -eu
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo "R08-008 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「AI 加速器调用」前，优先读清 UART 引脚（uartX_TX/RX 复用） 与 设备权限不足（加速设备节点权限） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-008-rockchip-porting-edge-ai）。 本表给出从 树莓派 5 平台迁到 RK3588/RK3588S 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-rockchip-porting-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-008-rockchip-porting-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-008-rockchip-porting-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-008-rockchip-porting-edge-ai 观察项）
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3588/RK3588S：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 UART 引脚（uartX_TX/RX 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-008-rockchip-porting-edge-ai）
- 版本边界：R08-008-rockchip-porting-edge-ai 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-rockchip-porting-edge-ai）

## 从 树莓派 5 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UART 引脚（uartX_TX/RX 复用） 与 设备权限不足（加速设备节点权限） 的目标接口差异（R08-008-rockchip-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/nvidia0（按平台） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-rockchip-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite_runtime.interpreter.Interpreter 改写为目标侧 rknn_init()/rknn_run()，重写屏/音频/摄像头初始化与错误恢复（R08-008-rockchip-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/meminfo` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-rockchip-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R08-008-rockchip-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「AI 加速器调用」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小测试，记下 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-008-rockchip-porting-edge-ai）。
- 任务 B：以 设备权限不足（加速设备节点权限） 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `GPIO0_A0–GPIO0_D7（bank0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-rockchip-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本篇定位步骤排查并用 `ls /dev/rknpu*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rockchip-porting-edge-ai）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rockchip-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: AI 加速器调用 | 域: 边缘 AI 推理与加速 | 焦点: UART 引脚（uartX_TX/RX 复用）
# 复现向量: sclk=16790kHz addr=0x40 128x64 fps=35 rate=22050Hz arena=64KB tag=AB50B1
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo 'verify R08-008 AB50B1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：AI 加速器调用 | 页编号 R08-008-rockchip-porting-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-008-rockchip-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rockchip-porting-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-rockchip-porting-edge-ai |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-rockchip-porting-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-rockchip-porting-edge-ai |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-rockchip-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16790 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 AB50B1-A |
| 显示分辨率/帧率目标 | 128×64 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 AB50B1-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AB50B1-C |
| 摄像头/采集超时 | 1280 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AB50B1-D |
| 边缘 AI 张量池 | 64 KB / 标签 AB50B1 | 按模型与输入尺寸估算 | 复现标签 AB50B1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6754900effe7e15b1791186dd9f86e76b8b174e89dbb67abef27e1408354e62f | 校验 R08-008-rockchip-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 188fad44808fc0d1b9a513d388910b40416bd3faea84a9711ba7e30c37fddab1 | 校验 R08-008-rockchip-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | a126b66b2e8c92c1994d20d6ae803a0b5263600e1901bef92944558be1df734d | 校验 R08-008-rockchip-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 10df941bb580e97732e0324957e5e6cfb57625da3bfff41b9dfb11729b1394ee | 校验 R08-008-rockchip-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | a0183cbd66e9782f355092feda03168a211ab01b5cb0830aa02e4f74eb5662b8 | 校验 R08-008-rockchip-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-rockchip-porting-edge-ai）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「AI 加速器调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rockchip-porting-009.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-008.md)
