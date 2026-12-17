---
title: "RK3588/RK3588S 移植/验证速查表：从 BeagleBone Black 迁到 RK3588/RK3588S——边缘模型存储与加载（BeagleBone Black → RK3588/RK3588S · R08-003）"
description: "RK3588/RK3588S 移植/验证速查表：从 BeagleBone Black 迁到 RK3588/RK3588S——边缘模型存储与加载；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "BeagleBone Black → RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3588/RK3588S 移植/验证速查表：从 BeagleBone Black 迁到 RK3588/RK3588S——边缘模型存储与加载（BeagleBone Black → RK3588/RK3588S · R08-003）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rockchip-porting-edge-ai

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-003-rockchip-porting-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-003-rockchip-porting-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-003-rockchip-porting-edge-ai）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-003-rockchip-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-rockchip-porting-edge-ai）
- 源平台口径：BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型（本页 R08-003-rockchip-porting-edge-ai）
- 目标平台口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-003-rockchip-porting-edge-ai）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-003-rockchip-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-rockchip-porting-edge-ai）
- 本页编号：R08-003-rockchip-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 BeagleBone Black 到 RK3588/RK3588S：本篇聚焦 边缘 AI 推理与加速，首先读源侧 可通过 USB 加速棒或外接推理模块扩展，再对照目标侧 RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理，列出差异清单（本篇 R08-003-rockchip-porting-edge-ai）。
2. 型号与版本基线：RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的接口、时钟与驱动需逐项映射到 RK3588/RK3588S（本表 R08-003-rockchip-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-rockchip-porting-edge-ai）。
4. 音频迁移：源侧 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；目标侧 RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本表 R08-003-rockchip-porting-edge-ai） 复现向量：SPI 时钟 22499 kHz，I2C 地址 0x56。（本页 R08-003-rockchip-porting-edge-ai）。
5. 摄像头迁移：源侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；目标侧 USB UVC 可作为简单方案；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-rockchip-porting-edge-ai）。
6. 显示迁移：源侧 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-rockchip-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 可通过 USB 加速棒或外接推理模块扩展；目标侧 驱动与内核版本需匹配；重做模型转换、量化与张量池估算（本表 R08-003-rockchip-porting-edge-ai） 复现向量：分辨率 256×64，帧率目标 46 fps。（本页 R08-003-rockchip-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本篇 R08-003-rockchip-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-003-rockchip-porting-edge-ai）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-rockchip-porting-edge-ai）。
10. 错误码迁移：源侧 i2cdetect 看不到设备（上拉/地址/复用） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 RK3588/RK3588S 上复现并留存修复前后日志（本表 R08-003-rockchip-porting-edge-ai） 复现向量：张量池 64 KB，超时 1435 ms，标签 032949。（本页 R08-003-rockchip-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 PWM 排针复用引脚，目标侧比对 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；校验上拉、电平转换与供电去耦（本篇 R08-003-rockchip-porting-edge-ai）。
12. 验收：在 RK3588/RK3588S 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 BeagleBone Black 的帧率/采样/时延并留存证据（本篇 R08-003-rockchip-porting-edge-ai）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：PWM 排针复用引脚 | RK3588/RK3588S：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按「边缘模型存储与加载」逐项改写并回归；先对照 BeagleBone Black 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | BeagleBone Black：/sys/devices/system/cpu/cpu0/cpufreq/ | RK3588/RK3588S：/sys/devices/system/cpu/cpu0/cpufreq/ | 按「边缘模型存储与加载」逐项改写并回归；先对照 BeagleBone Black 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | BeagleBone Black：python3 infer.py --model model.tflite | RK3588/RK3588S：python3 infer.py --model model.tflite | 按「边缘模型存储与加载」逐项改写并回归；先对照 BeagleBone Black 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | BeagleBone Black：模型输入尺寸/格式不匹配 | RK3588/RK3588S：模型输入尺寸/格式不匹配 | 按「边缘模型存储与加载」逐项改写并回归；先对照 BeagleBone Black 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | BeagleBone Black：python3 -c 'import onnxruntime; print(onnxruntime.__version__)' | RK3588/RK3588S：ls /dev/rknpu* | 按「边缘模型存储与加载」逐项改写并回归；先对照 BeagleBone Black 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-003 | BeagleBone Black | 边缘模型存储与加载
set -eu
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-003 verify done"

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R08-003 | RK3588/RK3588S | 边缘模型存储与加载
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「边缘模型存储与加载」场景，优先锁定焦点接口 /dev/rknpu（按 SoC） 与 推理延迟抖动（降频/散热限速），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-rockchip-porting-edge-ai）。 本表给出从 BeagleBone Black 平台迁到 RK3588/RK3588S 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-rockchip-porting-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-003-rockchip-porting-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-003-rockchip-porting-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-003-rockchip-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-rockchip-porting-edge-ai）
- 版本边界：R08-003-rockchip-porting-edge-ai 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-rockchip-porting-edge-ai）

## 从 BeagleBone Black 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/rknpu（按 SoC） 与 推理延迟抖动（降频/散热限速） 的目标接口差异（R08-003-rockchip-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/devices/system/cpu/cpu0/cpufreq/ 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-rockchip-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 python3 infer.py --model model.tflite 改写为目标侧 cv2.dnn.readNetFromONNX()，重写屏/音频/摄像头初始化与错误恢复（R08-003-rockchip-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/rknpu*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-rockchip-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R08-003-rockchip-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「边缘模型存储与加载」在 /dev/rknpu（按 SoC） 上搭建最小测试，留存 `cat /proc/meminfo` 的输出，并回读 `/dev/dri/renderD128`（R08-003-rockchip-porting-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉排查，对照 `/proc/meminfo` 与 `PMIC/RTC 中断引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-rockchip-porting-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本表定位步骤排查并用 `rknn_benchmark --help` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rockchip-porting-edge-ai）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-rockchip-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: /dev/rknpu（按 SoC）
# 复现向量: sclk=22499kHz addr=0x56 256x64 fps=46 rate=16000Hz arena=64KB tag=032949
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo 'verify R08-003 032949 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-rockchip-porting-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 ls /dev/rknpu* |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-003-rockchip-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-rockchip-porting-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-003 快照 2｜R08-003-rockchip-porting-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-003 快照 3｜R08-003-rockchip-porting-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-003 快照 4｜R08-003-rockchip-porting-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-003 快照 5｜R08-003-rockchip-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22499 kHz / 0x56 | 按屏与触摸手册核对上拉与速率 | 复现标签 032949-A |
| 显示分辨率/帧率目标 | 256×64 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 032949-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 032949-C |
| 摄像头/采集超时 | 1435 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 032949-D |
| 边缘 AI 张量池 | 64 KB / 标签 032949 | 按模型与输入尺寸估算 | 复现标签 032949-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 47f8a9a4794b9fdadc33c1544ab29037e4afd6290dbe8597ed2fb0c48b746b4b | 校验 R08-003-rockchip-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 92af197d335326cc2f28c0e70e44b488eeb599ae06c8d591e30707481a7ad1fe | 校验 R08-003-rockchip-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 81962b4bbcf65138cfe45d7d89f22d0e0ea8392d91d70bb823b4a37824cee219 | 校验 R08-003-rockchip-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | dc5a1c4a404b4ffb53939c719849e669c55e98e65d563a12bac35a9fe2418db5 | 校验 R08-003-rockchip-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | b0d3d4ea2b218750b412b23c8b9dde7f5f34f639fdbf61d635e90afe718749d2 | 校验 R08-003-rockchip-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-rockchip-porting-edge-ai）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rockchip-porting-004.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-003.md)
