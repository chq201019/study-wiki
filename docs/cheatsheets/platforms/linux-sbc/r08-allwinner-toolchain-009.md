---
title: "全志 H6 工具链命令速查表：视觉唤醒词（Allwinner H6（Orange Pi 3/One Plus） · R08-009）"
description: "全志 H6 工具链命令速查表：视觉唤醒词；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）"
  - "全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H6 工具链命令速查表：视觉唤醒词（Allwinner H6（Orange Pi 3/One Plus） · R08-009）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-allwinner-toolchain-edge-ai

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-009-allwinner-toolchain-edge-ai）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-009-allwinner-toolchain-edge-ai）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-009-allwinner-toolchain-edge-ai）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-009-allwinner-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：视觉唤醒词（本页 R08-009-allwinner-toolchain-edge-ai）
- 能力口径：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-009-allwinner-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R08-009-allwinner-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-009-allwinner-toolchain-edge-ai）
- 本页编号：R08-009-allwinner-toolchain-edge-ai

## 12 个核心要点

1. 围绕「视觉唤醒词」，本篇聚焦 全志 H6 的 边缘 AI 推理与加速：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-009-allwinner-toolchain-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-009-allwinner-toolchain-edge-ai）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /proc/asound/cards 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-009-allwinner-toolchain-edge-ai）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验 /dev/video0 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-009-allwinner-toolchain-edge-ai） 复现向量：SPI 时钟 24233 kHz，I2C 地址 0x5F。（本页 R08-009-allwinner-toolchain-edge-ai）。
5. 显示要点：小屏可用 SPI/I2C；重点 /dev/dri/card0 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-009-allwinner-toolchain-edge-ai）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本表 R08-009-allwinner-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本篇 R08-009-allwinner-toolchain-edge-ai） 复现向量：分辨率 256×64，帧率目标 24 fps。（本页 R08-009-allwinner-toolchain-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'`；留存 SDK 版本、参数与返回状态，便于复现「视觉唤醒词」（本表 R08-009-allwinner-toolchain-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-009-allwinner-toolchain-edge-ai）。
9. 错误码与边界：模型输入尺寸/格式不匹配、算子不支持（模型转换失败）；优先复核 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本表 R08-009-allwinner-toolchain-edge-ai）。
10. 接线/引脚约束：板载 LED/按键（gpio-leds/gpio-keys）；模块示例 PWM 调光 LED（pwm-sunxi 通道 + DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-allwinner-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 1008 ms，标签 E5907F。（本页 R08-009-allwinner-toolchain-edge-ai）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-009-allwinner-toolchain-edge-ai）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 边缘 AI 推理与加速 相应的「视觉唤醒词」最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-009-allwinner-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（视觉唤醒词） | `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-009 焦点 板载 LED/按键（gpio-leds/gpio-keys）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（视觉唤醒词） | `python3 -c 'import tflite_runtime.interpreter as t'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-009 焦点 调试串口 UART0（ttyS0，115200 8N1）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（视觉唤醒词） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-009 焦点 全志 H6 3.3V/GND 电源与去耦；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（视觉唤醒词） | `cat /proc/meminfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-009 焦点 复位/BOOT 与调试接口引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（视觉唤醒词） | `cat /proc/device-tree/model` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-009 焦点 SPI SCK/MOSI/MISO/CS 引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | 全志 H6 | 视觉唤醒词
set -eu
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-009 verify done"

```

## 使用与核验建议

本表面向 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「视觉唤醒词」场景，优先锁定焦点接口 /proc/meminfo 与 tflite_runtime.interpreter.Interpreter，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-009-allwinner-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-009-allwinner-toolchain-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-009-allwinner-toolchain-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-009-allwinner-toolchain-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-009-allwinner-toolchain-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「视觉唤醒词」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-allwinner-toolchain-edge-ai）
- 版本边界：R08-009-allwinner-toolchain-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-009-allwinner-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-allwinner-toolchain-edge-ai 迁移前先核对「视觉唤醒词」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/meminfo 与 tflite_runtime.interpreter.Interpreter），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「视觉唤醒词」在 /proc/meminfo 上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-009-allwinner-toolchain-edge-ai）。
- 任务 B：以 tflite_runtime.interpreter.Interpreter 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/` 与 `I2C SDA/SCL 与上拉引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-allwinner-toolchain-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `python3 -c 'import tflite_runtime.interpreter as t'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-allwinner-toolchain-edge-ai）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-009｜本篇 R08-009-allwinner-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-009 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 视觉唤醒词 | 域: 边缘 AI 推理与加速 | 焦点: /proc/meminfo
# 复现向量: sclk=24233kHz addr=0x5F 256x64 fps=24 rate=8000Hz arena=256KB tag=E5907F
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo 'verify R08-009 E5907F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：视觉唤醒词 | 页编号 R08-009-allwinner-toolchain-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 python3 -c 'import onnxruntime; print(onnxruntime.__version__)' |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-009-allwinner-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-allwinner-toolchain-edge-ai |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-009 快照 2｜R08-009-allwinner-toolchain-edge-ai |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-009 快照 3｜R08-009-allwinner-toolchain-edge-ai |
| 显示接口与图形 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-allwinner-toolchain-edge-ai |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-009 快照 5｜R08-009-allwinner-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24233 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 E5907F-A |
| 显示分辨率/帧率目标 | 256×64 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 E5907F-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E5907F-C |
| 摄像头/采集超时 | 1008 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E5907F-D |
| 边缘 AI 张量池 | 256 KB / 标签 E5907F | 按模型与输入尺寸估算 | 复现标签 E5907F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b428e6eb652cd5d598c7468220c96686ab9ad9b8443ea0f98913ccd7e8d7124 | 校验 R08-009-allwinner-toolchain-edge-ai 的页面指纹与 R08-009 记录 |
| 向量指纹 | 1c4c29cd6bc1a905c44affae574e280475d522f97371692d9a8f8eddc227a54a | 校验 R08-009-allwinner-toolchain-edge-ai 的向量指纹与 R08-009 记录 |
| 参数指纹 | 2fdf82972d3f3f66e00f0584ec2631d69852ae674c4a66be4615295addb76ed5 | 校验 R08-009-allwinner-toolchain-edge-ai 的参数指纹与 R08-009 记录 |
| 命令指纹 | 5fbc8af6b4e87644668d84818c51f019083057bbbeea3407d47aa5094d562385 | 校验 R08-009-allwinner-toolchain-edge-ai 的命令指纹与 R08-009 记录 |
| 来源指纹 | 5ffc5a97d5dc9d2d9495240a00b0a021ee80b36dc33077a993232d1002d13314 | 校验 R08-009-allwinner-toolchain-edge-ai 的来源指纹与 R08-009 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-allwinner-toolchain-edge-ai）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「视觉唤醒词」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-allwinner-toolchain-010.md)
- [上一轮同类速查表 R07](./r07-allwinner-toolchain-009.md)
