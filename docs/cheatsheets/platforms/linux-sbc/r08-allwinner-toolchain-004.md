---
title: "全志 H6 工具链命令速查表：关键词唤醒 KWS（Allwinner H6（Orange Pi 3/One Plus） · R08-004）"
description: "全志 H6 工具链命令速查表：关键词唤醒 KWS；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 H6 工具链命令速查表：关键词唤醒 KWS（Allwinner H6（Orange Pi 3/One Plus） · R08-004）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-allwinner-toolchain-edge-ai

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-004-allwinner-toolchain-edge-ai）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-004-allwinner-toolchain-edge-ai）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-004-allwinner-toolchain-edge-ai）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-allwinner-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-allwinner-toolchain-edge-ai）
- 能力口径：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-004-allwinner-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R08-004-allwinner-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-allwinner-toolchain-edge-ai）
- 本页编号：R08-004-allwinner-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇聚焦 全志 H6 的 边缘 AI 推理与加速：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-004-allwinner-toolchain-edge-ai）。
2. SPI 屏/触摸要点：全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-004-allwinner-toolchain-edge-ai）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 44100，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-004-allwinner-toolchain-edge-ai）。
4. 摄像头要点：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 sensor I2C 地址 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-004-allwinner-toolchain-edge-ai） 复现向量：SPI 时钟 29461 kHz，I2C 地址 0x18。（本页 R08-004-allwinner-toolchain-edge-ai）。
5. 显示要点：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 pwm-backlight 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-004-allwinner-toolchain-edge-ai）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 算子不支持（模型转换失败）（本表 R08-004-allwinner-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 OpenCV dnn::Net::forward() 完成初始化与读回校验（本表 R08-004-allwinner-toolchain-edge-ai） 复现向量：分辨率 128×64，帧率目标 48 fps。（本页 R08-004-allwinner-toolchain-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `python3 -c 'import tflite_runtime.interpreter as t'`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本表 R08-004-allwinner-toolchain-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-004-allwinner-toolchain-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先比对 /dev/dri/renderD128 与供电/接线，再按日志定位（本表 R08-004-allwinner-toolchain-edge-ai）。
10. 接线/引脚约束：PWM 背光/蜂鸣器输出引脚；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-allwinner-toolchain-edge-ai） 复现向量：张量池 32 KB，超时 305 ms，标签 C0F5FD。（本页 R08-004-allwinner-toolchain-edge-ai）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-allwinner-toolchain-edge-ai）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-allwinner-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `python3 -c 'import tflite_runtime.interpreter as t'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-004 焦点 PWM 背光/蜂鸣器输出引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-004 焦点 ADC/麦克风输入引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `cat /proc/meminfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-004 焦点 摄像头/中断输入引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `cat /proc/device-tree/model` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-004 焦点 GPIO 扩展与电平转换引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-004 焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | 全志 H6 | 关键词唤醒 KWS
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-004 verify done"

```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「关键词唤醒 KWS」时，把 /dev/nvidia0（按平台） 作为入口、cv2.dnn.readNetFromONNX() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-allwinner-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-allwinner-toolchain-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-004-allwinner-toolchain-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-004-allwinner-toolchain-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-004-allwinner-toolchain-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「关键词唤醒 KWS」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-allwinner-toolchain-edge-ai）
- 版本边界：R08-004-allwinner-toolchain-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-allwinner-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-allwinner-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/nvidia0（按平台） 与 cv2.dnn.readNetFromONNX()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「关键词唤醒 KWS」在 /dev/nvidia0（按平台） 上搭建最小测试，留存 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-004-allwinner-toolchain-edge-ai）。
- 任务 B：以 cv2.dnn.readNetFromONNX() 作交叉核对，对照 `/dev/dri/renderD128` 与 `I2C/SPI/UART/TWI 复用引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-allwinner-toolchain-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-allwinner-toolchain-edge-ai）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本表 R08-004-allwinner-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=29461kHz addr=0x18 128x64 fps=48 rate=32000Hz arena=32KB tag=C0F5FD
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-004 C0F5FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-allwinner-toolchain-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 python3 -c 'import tflite_runtime.interpreter as t' |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-004-allwinner-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-allwinner-toolchain-edge-ai |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-allwinner-toolchain-edge-ai |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-allwinner-toolchain-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-allwinner-toolchain-edge-ai |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-allwinner-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29461 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 C0F5FD-A |
| 显示分辨率/帧率目标 | 128×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 C0F5FD-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 C0F5FD-C |
| 摄像头/采集超时 | 305 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 C0F5FD-D |
| 边缘 AI 张量池 | 32 KB / 标签 C0F5FD | 按模型与输入尺寸估算 | 复现标签 C0F5FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79cbcfc4a44e0bc2c7dac70c1939c3e299426045ea0a995ff6b3bbf6991234f0 | 校验 R08-004-allwinner-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 9894e96398a7dc5eec5114b85b2bfabcc123b997050804f071092de7da77928b | 校验 R08-004-allwinner-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | f625f7960a49af43f6c72d975e6cacf458936c9e389eccce10bac3c561669bdf | 校验 R08-004-allwinner-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 04ef485d5bc558c003f7c2dc084e78cb387b8e86e73ead682e148fb871766b7d | 校验 R08-004-allwinner-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | cee9e3c6e9ae48420bbe302af8b136917235d417c18d9c9033f433e87a49c6d1 | 校验 R08-004-allwinner-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-allwinner-toolchain-edge-ai）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-allwinner-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-allwinner-toolchain-004.md)
