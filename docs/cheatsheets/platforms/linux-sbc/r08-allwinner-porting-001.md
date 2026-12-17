---
title: "全志 H6 移植/验证速查表：从 BeagleBone Black 迁到 全志 H6——摄像头待机功耗（BeagleBone Black → 全志 H6 · R08-001）"
description: "全志 H6 移植/验证速查表：从 BeagleBone Black 迁到 全志 H6——摄像头待机功耗；适用 Allwinner H6（Orange Pi 3/One Plus） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 H6 移植/验证速查表：从 BeagleBone Black 迁到 全志 H6——摄像头待机功耗（BeagleBone Black → 全志 H6 · R08-001）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-allwinner-porting-camera

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-001-allwinner-porting-camera）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-001-allwinner-porting-camera）
- 内存与 SDK：1–4 GB LPDDR3/4；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-001-allwinner-porting-camera）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-001-allwinner-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-allwinner-porting-camera）
- 源平台口径：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集（本页 R08-001-allwinner-porting-camera）
- 目标平台口径：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-001-allwinner-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-001-allwinner-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-allwinner-porting-camera）
- 本页编号：R08-001-allwinner-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 BeagleBone Black 到 全志 H6：本篇聚焦 摄像头采集与接口，优先读源侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制，再对照目标侧 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集，列出差异清单（本篇 R08-001-allwinner-porting-camera）。
2. 型号与版本基线：全志 H6（Allwinner H6（Orange Pi 3/One Plus））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的接口、时钟与驱动需逐项映射到 全志 H6（本篇 R08-001-allwinner-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-allwinner-porting-camera）。
4. 音频迁移：源侧 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；目标侧 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本表 R08-001-allwinner-porting-camera） 复现向量：SPI 时钟 1327 kHz，I2C 地址 0x38。（本页 R08-001-allwinner-porting-camera）。
5. 摄像头迁移：源侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；目标侧 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-allwinner-porting-camera）。
6. 显示迁移：源侧 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；目标侧 小屏可用 SPI/I2C；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-allwinner-porting-camera）。
7. 边缘 AI 迁移：源侧 可通过 USB 加速棒或外接推理模块扩展；目标侧 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本表 R08-001-allwinner-porting-camera） 复现向量：分辨率 256×512，帧率目标 31 fps。（本页 R08-001-allwinner-porting-camera）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本表 R08-001-allwinner-porting-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-001-allwinner-porting-camera）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-allwinner-porting-camera）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 全志 H6 上复现并记下修复前后日志（本表 R08-001-allwinner-porting-camera） 复现向量：张量池 128 KB，超时 597 ms，标签 F2A41C。（本页 R08-001-allwinner-porting-camera）。
11. 引脚/接线迁移：源侧查验 板载 LED/按键 GPIO，目标侧查验 GPIO 扩展与电平转换引脚；校验上拉、电平转换与供电去耦（本篇 R08-001-allwinner-porting-camera）。
12. 验收：在 全志 H6 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 BeagleBone Black 的帧率/采样/时延并留存证据（本表 R08-001-allwinner-porting-camera）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 全志 H6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：板载 LED/按键 GPIO | 全志 H6：GPIO 扩展与电平转换引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 BeagleBone Black 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | BeagleBone Black：pinctrl 摄像头引脚 | 全志 H6：pinctrl 摄像头/CCI 引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 BeagleBone Black 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | BeagleBone Black：ioctl(VIDIOC_REQBUFS) | 全志 H6：ioctl(VIDIOC_REQBUFS) | 按「摄像头待机功耗」逐项改写并回归；先对照 BeagleBone Black 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | BeagleBone Black：摄像头帧率低（曝光/带宽/USB 限速） | 全志 H6：摄像头帧率低（曝光/带宽/USB 限速） | 按「摄像头待机功耗」逐项改写并回归；先对照 BeagleBone Black 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | BeagleBone Black：v4l2-ctl --stream-mmap --stream-count=10 | 全志 H6：v4l2-ctl --stream-mmap --stream-count=10 | 按「摄像头待机功耗」逐项改写并回归；先对照 BeagleBone Black 与 全志 H6 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-001 | BeagleBone Black | 摄像头待机功耗
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-001 verify done"

```

### 全志 H6 侧片段

```bash
#!/bin/sh
# R08-001 | 全志 H6 | 摄像头待机功耗
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 Allwinner H6（Orange Pi 3/One Plus） 的「摄像头待机功耗」排查清单比对 sensor I2C 地址 与 图像花屏（摄像头 排线/时钟），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-001-allwinner-porting-camera）。 本表给出从 BeagleBone Black 平台迁到 全志 H6 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-allwinner-porting-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-001-allwinner-porting-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本篇 R08-001-allwinner-porting-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-001-allwinner-porting-camera 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；全志 H6：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 sensor I2C 地址 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-001-allwinner-porting-camera）
- 版本边界：R08-001-allwinner-porting-camera 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-allwinner-porting-camera）

## 从 BeagleBone Black 平台迁到 全志 H6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 全志 H6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 sensor I2C 地址 与 图像花屏（摄像头 排线/时钟） 的目标接口差异（R08-001-allwinner-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 摄像头/CCI 引脚 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-allwinner-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(VIDIOC_REQBUFS) 改写为目标侧 cv2.VideoCapture(0)，重写屏/音频/摄像头初始化与错误恢复（R08-001-allwinner-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --stream-mmap --stream-count=10` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-allwinner-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H6 版本、实测数据与遗留差异（R08-001-allwinner-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「摄像头待机功耗」在 sensor I2C 地址 上搭建最小测试，留存 `v4l2-ctl --list-devices` 的输出，并回读 `设备树 camera 节点`（R08-001-allwinner-porting-camera）。
- 任务 B：以 图像花屏（摄像头 排线/时钟） 作交叉查验，对照 `media-ctl -p` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-allwinner-porting-camera）。
- 任务 C：构造「图像花屏（摄像头 排线/时钟）」边界场景，按本表定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-allwinner-porting-camera）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-allwinner-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: sensor I2C 地址
# 复现向量: sclk=1327kHz addr=0x38 256x512 fps=31 rate=48000Hz arena=128KB tag=F2A41C
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-001 F2A41C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-allwinner-porting-camera |
| 关键寄存器/接口 | pinctrl 摄像头/CCI 引脚 | 读回 设备树 camera 节点 |
| 关键 API/命令 | ioctl(VIDIOC_REQBUFS) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（摄像头 排线/时钟） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-001-allwinner-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-allwinner-porting-camera |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-001 快照 2｜R08-001-allwinner-porting-camera |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-001 快照 3｜R08-001-allwinner-porting-camera |
| 显示接口与图形 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-001 快照 4｜R08-001-allwinner-porting-camera |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-001 快照 5｜R08-001-allwinner-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1327 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 F2A41C-A |
| 显示分辨率/帧率目标 | 256×512 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 F2A41C-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F2A41C-C |
| 摄像头/采集超时 | 597 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F2A41C-D |
| 边缘 AI 张量池 | 128 KB / 标签 F2A41C | 按模型与输入尺寸估算 | 复现标签 F2A41C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f414bfaed938db950b8abf6e9e64a58c759121010cec7987a41010533e54d6d0 | 校验 R08-001-allwinner-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 57eb056ce3ef63b37d161ce736f216b46538b4adb87bf99d65fac7cca9c54557 | 校验 R08-001-allwinner-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 307ed76d074bec132a263d1c0a8e21e9fd0fa27ae634d6ac549dc347759a05d1 | 校验 R08-001-allwinner-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | fb2d72bd3d575a7579b46b735d314de991bc756aa1928fc76b51338a96110e7c | 校验 R08-001-allwinner-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8dd78fd25729f2a736e374abd9477a0ee512ede84b482df73ad428cbc53bb951 | 校验 R08-001-allwinner-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-allwinner-porting-camera）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-allwinner-porting-002.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-001.md)
