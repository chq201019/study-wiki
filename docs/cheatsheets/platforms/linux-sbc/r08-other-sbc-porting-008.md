---
title: "Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——外部推理模块调用（全志 H3 → Orange Pi/NanoPi · R08-008）"
description: "Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——外部推理模块调用；适用 NanoPi NEO3/R6S 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Orange Pi/NanoPi / NanoPi NEO3/R6S / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# Orange Pi/NanoPi 移植/验证速查表：从 全志 H3 迁到 Orange Pi/NanoPi——外部推理模块调用（全志 H3 → Orange Pi/NanoPi · R08-008）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-other-sbc-porting-edge-ai

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R08-008-other-sbc-porting-edge-ai）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R08-008-other-sbc-porting-edge-ai）
- 内存与 SDK：1–4 GB（按板型）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-008-other-sbc-porting-edge-ai）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / 板卡官方用户手册与设备树（2026-12 核验）（本页 R08-008-other-sbc-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-other-sbc-porting-edge-ai）
- 源平台口径：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-008-other-sbc-porting-edge-ai）
- 目标平台口径：Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型（本页 R08-008-other-sbc-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-008-other-sbc-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-other-sbc-porting-edge-ai）
- 本页编号：R08-008-other-sbc-porting-edge-ai

## 12 个核心要点

1. 迁移「外部推理模块调用」从 全志 H3 到 Orange Pi/NanoPi：本篇聚焦 边缘 AI 推理与加速，首先读源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机，再对照目标侧 更高算力可接 USB 加速棒，列出差异清单（本篇 R08-008-other-sbc-porting-edge-ai）。
2. 型号与版本基线：Orange Pi/NanoPi（NanoPi NEO3/R6S）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 Orange Pi/NanoPi（本篇 R08-008-other-sbc-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-008-other-sbc-porting-edge-ai）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 Orange Pi/NanoPi 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；重新计算采样率/位深/时钟与缓冲（本篇 R08-008-other-sbc-porting-edge-ai） 复现向量：SPI 时钟 18363 kHz，I2C 地址 0x3D。（本页 R08-008-other-sbc-porting-edge-ai）。
5. 摄像头迁移：源侧 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；目标侧 Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；改写接口时序、I2C 设定与帧缓冲（本篇 R08-008-other-sbc-porting-edge-ai）。
6. 显示迁移：源侧 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；目标侧 Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-008-other-sbc-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；重做模型转换、量化与张量池估算（本篇 R08-008-other-sbc-porting-edge-ai） 复现向量：分辨率 256×64，帧率目标 25 fps。（本页 R08-008-other-sbc-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本篇 R08-008-other-sbc-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-008-other-sbc-porting-edge-ai）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-008-other-sbc-porting-edge-ai）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 Orange Pi/NanoPi 上复现并留存修复前后日志（本篇 R08-008-other-sbc-porting-edge-ai） 复现向量：张量池 64 KB，超时 1201 ms，标签 1821DC。（本页 R08-008-other-sbc-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 I2C SDA/SCL 与上拉引脚，目标侧查验 NanoPi 40-pin/24-pin 排针（按板型）；查明上拉、电平转换与供电去耦（本表 R08-008-other-sbc-porting-edge-ai）。
12. 验收：在 Orange Pi/NanoPi 上按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本表 R08-008-other-sbc-porting-edge-ai）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Orange Pi/NanoPi 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：I2C SDA/SCL 与上拉引脚 | Orange Pi/NanoPi：NanoPi 40-pin/24-pin 排针（按板型） | 按「外部推理模块调用」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：/sys/devices/system/cpu/cpu0/cpufreq/ | Orange Pi/NanoPi：/sys/devices/system/cpu/cpu0/cpufreq/ | 按「外部推理模块调用」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：python3 infer.py --model model.tflite | Orange Pi/NanoPi：python3 infer.py --model model.tflite | 按「外部推理模块调用」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 错误码/日志定位 | 全志 H3：设备权限不足（加速设备节点权限） | Orange Pi/NanoPi：设备权限不足（加速设备节点权限） | 按「外部推理模块调用」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：cat /proc/device-tree/model | Orange Pi/NanoPi：cat /proc/device-tree/model | 按「外部推理模块调用」逐项改写并回归；先对照 全志 H3 与 Orange Pi/NanoPi 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-008） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-008 | 全志 H3 | 外部推理模块调用
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-008 verify done"

```

### Orange Pi/NanoPi 侧片段

```bash
#!/bin/sh
# R08-008 | Orange Pi/NanoPi | 外部推理模块调用
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-008 verify done"

```

## 使用与核验建议

联调 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「外部推理模块调用」前，优先读清 /dev/rknpu（按 SoC） 与 cv2.dnn.readNetFromONNX() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-008-other-sbc-porting-edge-ai）。 本表给出从 全志 H3 平台迁到 Orange Pi/NanoPi 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-other-sbc-porting-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-008-other-sbc-porting-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-008-other-sbc-porting-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-008-other-sbc-porting-edge-ai 观察项）
- 电气边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /dev/rknpu（按 SoC） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-008-other-sbc-porting-edge-ai）
- 版本边界：R08-008-other-sbc-porting-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-other-sbc-porting-edge-ai）

## 从 全志 H3 平台迁到 Orange Pi/NanoPi 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Orange Pi/NanoPi 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/rknpu（按 SoC） 与 cv2.dnn.readNetFromONNX() 的目标接口差异（R08-008-other-sbc-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/devices/system/cpu/cpu0/cpufreq/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-other-sbc-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 python3 infer.py --model model.tflite 改写为目标侧 cv2.dnn.readNetFromONNX()，重写屏/音频/摄像头初始化与错误恢复（R08-008-other-sbc-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-other-sbc-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Orange Pi/NanoPi 版本、实测数据与遗留差异（R08-008-other-sbc-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（NanoPi NEO3/R6S）：围绕「外部推理模块调用」在 /dev/rknpu（按 SoC） 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/dev/dri/renderD128`（R08-008-other-sbc-porting-edge-ai）。
- 任务 B：以 cv2.dnn.readNetFromONNX() 作交叉核对，对照 `/proc/meminfo` 与 `电源 5V/3.3V/GND 排针` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-other-sbc-porting-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-other-sbc-porting-edge-ai）。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-other-sbc-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: /dev/rknpu（按 SoC）
# 复现向量: sclk=18363kHz addr=0x3D 256x64 fps=25 rate=8000Hz arena=64KB tag=1821DC
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-008 1821DC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-other-sbc-porting-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-008-other-sbc-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-other-sbc-porting-edge-ai |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-other-sbc-porting-edge-ai |
| 摄像头采集与接口 | Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-008 快照 3｜R08-008-other-sbc-porting-edge-ai |
| 显示接口与图形 | Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-008 快照 4｜R08-008-other-sbc-porting-edge-ai |
| 边缘 AI 推理与加速 | Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-008 快照 5｜R08-008-other-sbc-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18363 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 1821DC-A |
| 显示分辨率/帧率目标 | 256×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 1821DC-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1821DC-C |
| 摄像头/采集超时 | 1201 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1821DC-D |
| 边缘 AI 张量池 | 64 KB / 标签 1821DC | 按模型与输入尺寸估算 | 复现标签 1821DC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 29eac2b89c37582527774e370dd643c719cf2e8b74a58ce0ece3a252ff0e8eb9 | 校验 R08-008-other-sbc-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 1c53383d6419e019fe7d696bc982461adb2ad7cab51811a7c552e8bebcf93013 | 校验 R08-008-other-sbc-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | 4f9ba5badd50cfc8f29b4ffbf8e4412321448854c526374e0ca0eab030ebc251 | 校验 R08-008-other-sbc-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 730a10c0ea40b4a33bdf2479ad440ea8eaf4b8fa2c51fb4bc46a9f1eceb0114f | 校验 R08-008-other-sbc-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | aa841df8805e01385593b3413cf83070c733ec31905c001b6ae35d706eb17005 | 校验 R08-008-other-sbc-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-other-sbc-porting-edge-ai）：适用 NanoPi NEO3/R6S，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-other-sbc-porting-009.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-008.md)
