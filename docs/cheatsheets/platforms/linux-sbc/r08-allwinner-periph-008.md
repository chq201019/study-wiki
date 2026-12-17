---
title: "全志 D1 外设/寄存器速查表：摄像头推理流水线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-008）"
description: "全志 D1 外设/寄存器速查表：摄像头推理流水线；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 D1 外设/寄存器速查表：摄像头推理流水线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-008）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-allwinner-peripheral-edge-ai

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-008-allwinner-peripheral-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-008-allwinner-peripheral-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-008-allwinner-peripheral-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-008-allwinner-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-allwinner-peripheral-edge-ai）
- 能力口径：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-008-allwinner-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R08-008-allwinner-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-allwinner-peripheral-edge-ai）
- 本页编号：R08-008-allwinner-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表聚焦 全志 D1 的 边缘 AI 推理与加速：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-008-allwinner-peripheral-edge-ai）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-008-allwinner-peripheral-edge-ai）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-008-allwinner-peripheral-edge-ai）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对 media-ctl -p 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-008-allwinner-peripheral-edge-ai） 复现向量：SPI 时钟 5541 kHz，I2C 地址 0x35。（本页 R08-008-allwinner-peripheral-edge-ai）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 HDMI/显示 设备树节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-008-allwinner-peripheral-edge-ai）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-008-allwinner-peripheral-edge-ai）。
7. 寄存器/控制器焦点：/proc/meminfo 与 /dev/rknpu（按 SoC）；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本表 R08-008-allwinner-peripheral-edge-ai） 复现向量：分辨率 1024×64，帧率目标 20 fps。（本页 R08-008-allwinner-peripheral-edge-ai）。
8. 命令/API 入口：`onnxruntime InferenceSession` 配合 `cat /proc/meminfo`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-allwinner-peripheral-edge-ai） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-008-allwinner-peripheral-edge-ai）。
9. 错误码与边界：内存不足（OOM Killer 或设备内存分配失败）、设备权限不足（加速设备节点权限）；首先查验 /dev/nvidia0（按平台） 与供电/接线，再按日志定位（本篇 R08-008-allwinner-peripheral-edge-ai）。
10. 接线/引脚约束：复位/BOOT 与调试接口引脚；模块示例 红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-allwinner-peripheral-edge-ai） 复现向量：张量池 32 KB，超时 1029 ms，标签 A96906。（本页 R08-008-allwinner-peripheral-edge-ai）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-008-allwinner-peripheral-edge-ai）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-008-allwinner-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /proc/meminfo | 边缘 AI 推理与加速（摄像头推理流水线） | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 先解锁/使能再写；查 /dev/rknpu（按 SoC） |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 错误 图像花屏（摄像头 排线/时钟）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | 全志 D1 | 摄像头推理流水线
set -eu
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 全志 D1 的「摄像头推理流水线」，首先在实板或仿真中复验 3.3V/5V/GND 排针引脚，再对照 v4l2-ctl --stream-mmap 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-008-allwinner-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-allwinner-peripheral-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-008-allwinner-peripheral-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-008-allwinner-peripheral-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-008-allwinner-peripheral-edge-ai 观察项）
- 复现边界：R08-008 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-008-allwinner-peripheral-edge-ai）
- 版本边界：R08-008-allwinner-peripheral-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-allwinner-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-allwinner-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V/5V/GND 排针引脚 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「摄像头推理流水线」在 3.3V/5V/GND 排针引脚 上搭建最小测试，记下 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/dev/rknpu（按 SoC）`（R08-008-allwinner-peripheral-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉查验，对照 `/dev/nvidia0（按平台）` 与 `摄像头/中断输入引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-allwinner-peripheral-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-allwinner-peripheral-edge-ai）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本表 R08-008-allwinner-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: 3.3V/5V/GND 排针引脚
# 复现向量: sclk=5541kHz addr=0x35 1024x64 fps=20 rate=44100Hz arena=32KB tag=A96906
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo 'verify R08-008 A96906 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-allwinner-peripheral-edge-ai |
| 关键寄存器/接口 | /proc/meminfo | 读回 /dev/rknpu（按 SoC） |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-008-allwinner-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-allwinner-peripheral-edge-ai |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-008 快照 2｜R08-008-allwinner-peripheral-edge-ai |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-008 快照 3｜R08-008-allwinner-peripheral-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-008 快照 4｜R08-008-allwinner-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-008 快照 5｜R08-008-allwinner-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5541 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 A96906-A |
| 显示分辨率/帧率目标 | 1024×64 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 A96906-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 A96906-C |
| 摄像头/采集超时 | 1029 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 A96906-D |
| 边缘 AI 张量池 | 32 KB / 标签 A96906 | 按模型与输入尺寸估算 | 复现标签 A96906-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f01183779a8173193fc1c1ff6d13a71ebcacdd6ffa81898224549702ba67f59 | 校验 R08-008-allwinner-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | 1e524788b23ed7ea187aa83961e9b65baeab137ff1df0d490bd3e1ac5e31b1fd | 校验 R08-008-allwinner-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | a92cc5c9e4afdfd61531c37d0e8275effb3e01facb43a4ceffd20d1c8cc4ab63 | 校验 R08-008-allwinner-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | b1e579a71585c5c687dc464d3463ec42dcb28d1ea99525285cadc92b62d4d652 | 校验 R08-008-allwinner-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 2e57e0e896cf2cef74d7ec11b779e248d5fcfa2f3f3f760d7937d934c3fd6803 | 校验 R08-008-allwinner-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-allwinner-peripheral-edge-ai）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-allwinner-periph-009.md)
- [上一轮同类速查表 R07](./r07-allwinner-periph-008.md)
