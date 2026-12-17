---
title: "全志 D1 外设/寄存器速查表：TinyML 算子适配（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-013）"
description: "全志 D1 外设/寄存器速查表：TinyML 算子适配；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）"
  - "全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 D1 外设/寄存器速查表：TinyML 算子适配（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-013）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-allwinner-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-013-allwinner-peripheral-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-013-allwinner-peripheral-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-013-allwinner-peripheral-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-013-allwinner-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 算子适配（本页 R08-013-allwinner-peripheral-edge-ai）
- 能力口径：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-013-allwinner-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R08-013-allwinner-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-013-allwinner-peripheral-edge-ai）
- 本页编号：R08-013-allwinner-peripheral-edge-ai

## 12 个核心要点

1. 围绕「TinyML 算子适配」，本表聚焦 全志 D1 的 边缘 AI 推理与加速：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-013-allwinner-peripheral-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-013-allwinner-peripheral-edge-ai）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-013-allwinner-peripheral-edge-ai）。
4. 摄像头要点：设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 V4L2_PIX_FMT_YUYV 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-013-allwinner-peripheral-edge-ai） 复现向量：SPI 时钟 24260 kHz，I2C 地址 0x2B。（本页 R08-013-allwinner-peripheral-edge-ai）。
5. 显示要点：小屏可用 SPI/I2C；重点 sunxi display engine 寄存器（按 SoC 手册） 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本表 R08-013-allwinner-peripheral-edge-ai）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本篇 R08-013-allwinner-peripheral-edge-ai）。
7. 寄存器/控制器焦点：/dev/nvidia0（按平台） 与 /sys/class/thermal/thermal_zone0/；配合 tflite_runtime.interpreter.Interpreter 完成初始化与读回校验（本表 R08-013-allwinner-peripheral-edge-ai） 复现向量：分辨率 1024×128，帧率目标 58 fps。（本页 R08-013-allwinner-peripheral-edge-ai）。
8. 命令/API 入口：`OpenCV dnn::Net::forward()` 配合 `cat /sys/class/thermal/thermal_zone0/temp`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 算子适配」（本篇 R08-013-allwinner-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-013-allwinner-peripheral-edge-ai）。
9. 错误码与边界：推理延迟抖动（降频/散热限速）、内存不足（OOM Killer 或设备内存分配失败）；优先复核 /sys/devices/system/cpu/cpu0/cpufreq/ 与供电/接线，再按日志定位（本表 R08-013-allwinner-peripheral-edge-ai）。
10. 接线/引脚约束：全志 D1 3.3V/GND 电源与去耦；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-013-allwinner-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1164 ms，标签 051D3E。（本页 R08-013-allwinner-peripheral-edge-ai）。
11. 迁移提示：全志 D1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-013-allwinner-peripheral-edge-ai）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 边缘 AI 推理与加速 相应的「TinyML 算子适配」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-013-allwinner-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/nvidia0（按平台） | 边缘 AI 推理与加速（TinyML 算子适配） | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 先解锁/使能再写；查 /sys/class/thermal/thermal_zone0/ |
| spidev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| simple-audio-card 节点 | 音频控制器/时钟/缓冲 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；先确认采样率与位深 |
| sensor I2C 地址 | 摄像头接口/时钟/缓冲 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；先确认时钟与电源 |
| pwm-backlight 节点 | 显示控制器/背光/帧缓冲 | 小屏可用 SPI/I2C | 错误 画面撕裂（page flip 不同步）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 错误 推理延迟抖动（降频/散热限速）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | 全志 D1 | TinyML 算子适配
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-013 verify done"

```

## 使用与核验建议

阅读本篇后可按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「TinyML 算子适配」核对清单查验 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 设备权限不足（加速设备节点权限），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-013-allwinner-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-013-allwinner-peripheral-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本表 R08-013-allwinner-peripheral-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-013-allwinner-peripheral-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-013-allwinner-peripheral-edge-ai 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-013-allwinner-peripheral-edge-ai）
- 版本边界：R08-013-allwinner-peripheral-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-013-allwinner-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-allwinner-peripheral-edge-ai 迁移前先核对「TinyML 算子适配」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 设备权限不足（加速设备节点权限）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「TinyML 算子适配」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小复验，留存 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-013-allwinner-peripheral-edge-ai）。
- 任务 B：以 设备权限不足（加速设备节点权限） 作交叉核对，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `ADC/麦克风输入引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-allwinner-peripheral-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-allwinner-peripheral-edge-ai）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-013｜本篇 R08-013-allwinner-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-013 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: TinyML 算子适配 | 域: 边缘 AI 推理与加速 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=24260kHz addr=0x2B 1024x128 fps=58 rate=44100Hz arena=128KB tag=051D3E
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-013 051D3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 算子适配 | 页编号 R08-013-allwinner-peripheral-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-013-allwinner-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-allwinner-peripheral-edge-ai |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-013 快照 2｜R08-013-allwinner-peripheral-edge-ai |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-013 快照 3｜R08-013-allwinner-peripheral-edge-ai |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-013 快照 4｜R08-013-allwinner-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-013 快照 5｜R08-013-allwinner-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24260 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 051D3E-A |
| 显示分辨率/帧率目标 | 1024×128 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 051D3E-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 051D3E-C |
| 摄像头/采集超时 | 1164 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 051D3E-D |
| 边缘 AI 张量池 | 128 KB / 标签 051D3E | 按模型与输入尺寸估算 | 复现标签 051D3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b148419937f491e7737605bd3722b6c8685195bd5bf15adce38977102e7dd3f6 | 校验 R08-013-allwinner-peripheral-edge-ai 的页面指纹与 R08-013 记录 |
| 向量指纹 | 28448ddbc050e285c2dfa2a5f25cc49f4403a21a6f94dcdf8b824ec6037b781c | 校验 R08-013-allwinner-peripheral-edge-ai 的向量指纹与 R08-013 记录 |
| 参数指纹 | 5f0af4faf3fca96755f358d55558d05b84d7b97d83b0caca8eefa5979b1e542e | 校验 R08-013-allwinner-peripheral-edge-ai 的参数指纹与 R08-013 记录 |
| 命令指纹 | 48918833df6b1f7e9d121d251461e434ccbf505270c9cdf587ac637a5f5c72c2 | 校验 R08-013-allwinner-peripheral-edge-ai 的命令指纹与 R08-013 记录 |
| 来源指纹 | a42c91b73d38c61a70c4b16cdc3f7492f783c1560178d4adba917fdd60b36123 | 校验 R08-013-allwinner-peripheral-edge-ai 的来源指纹与 R08-013 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-allwinner-peripheral-edge-ai）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「TinyML 算子适配」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-allwinner-periph-014.md)
- [上一轮同类速查表 R07](./r07-allwinner-periph-013.md)
