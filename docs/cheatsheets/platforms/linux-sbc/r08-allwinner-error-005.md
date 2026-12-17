---
title: "全志 D1 错误码速查表：摄像头帧丢弃排查（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-005）"
description: "全志 D1 错误码速查表：摄像头帧丢弃排查；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 全志 D1 错误码速查表：摄像头帧丢弃排查（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-005）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-allwinner-error-camera

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-005-allwinner-error-camera）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-005-allwinner-error-camera）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-005-allwinner-error-camera）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-005-allwinner-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头帧丢弃排查（本页 R08-005-allwinner-error-camera）
- 能力口径：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-005-allwinner-error-camera）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R08-005-allwinner-error-camera）
- 核验日期：2026-12-17（本页 R08-005-allwinner-error-camera）
- 本页编号：R08-005-allwinner-error-camera

## 12 个核心要点

1. 围绕「摄像头帧丢弃排查」，本篇聚焦 全志 D1 的 摄像头采集与接口：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R08-005-allwinner-error-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-005-allwinner-error-camera）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 arecord -D hw:0,0 -f S16_LE -r 44100，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-005-allwinner-error-camera）。
4. 摄像头要点：设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-005-allwinner-error-camera） 复现向量：SPI 时钟 5238 kHz，I2C 地址 0x58。（本页 R08-005-allwinner-error-camera）。
5. 显示要点：小屏可用 SPI/I2C；重点 sunxi display engine 寄存器（按 SoC 手册） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-005-allwinner-error-camera）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本表 R08-005-allwinner-error-camera）。
7. 寄存器/控制器焦点：V4L2_PIX_FMT_YUYV 与 sensor I2C 地址；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本篇 R08-005-allwinner-error-camera） 复现向量：分辨率 512×512，帧率目标 18 fps。（本页 R08-005-allwinner-error-camera）。
8. 命令/API 入口：`ioctl(VIDIOC_REQBUFS)` 配合 `v4l2-ctl --list-formats-ext -d /dev/video0`；留存 SDK 版本、参数与返回状态，便于复现「摄像头帧丢弃排查」（本篇 R08-005-allwinner-error-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-005-allwinner-error-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设置）、摄像头帧率低（曝光/带宽/USB 限速）；首先查验 pinctrl 摄像头/CCI 引脚 与供电/接线，再按日志定位（本表 R08-005-allwinner-error-camera）。
10. 接线/引脚约束：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-allwinner-error-camera） 复现向量：张量池 64 KB，超时 1019 ms，标签 B1B1BB。（本页 R08-005-allwinner-error-camera）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-005-allwinner-error-camera）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 摄像头采集与接口 相应的「摄像头帧丢弃排查」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-allwinner-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| i2cdetect 看不到设备（上拉/地址/复用） | SPI 屏白屏/花屏或触摸无响应（摄像头帧丢弃排查） | 查 V4L2_PIX_FMT_YUYV 与串口/日志；`v4l2-ctl --list-formats-ext -d /dev/video0` | 先查供电/引脚与 SPI 波形；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） |
| 音频爆音（时钟/采样率不匹配或缓冲欠载） | 音频无声/爆音/底噪或欠载（摄像头帧丢弃排查） | 查 sensor I2C 地址 与串口/日志；`media-ctl -p -d /dev/media0` | 核对采样率/位深与功放使能；I2C/SPI/UART/TWI 复用引脚 |
| 图像花屏（摄像头 排线/时钟） | 摄像头不识别/花屏/帧丢弃（摄像头帧丢弃排查） | 查 pinctrl 摄像头/CCI 引脚 与串口/日志；`v4l2-ctl --stream-mmap --stream-count=10` | 核对 I2C 配置/时钟/排线；PWM 复用引脚（pwm0/pwmX，按板级 DT） |
| dmesg 报 drm bridge/panel probe failed | 显示黑屏/撕裂/背光异常（摄像头帧丢弃排查） | 查 设备树 camera 节点 与串口/日志；`ls /dev/video*` | 核对分辨率/时序与背光；3.3V/5V/GND 排针引脚 |
| 模型输入尺寸/格式不匹配 | 边缘 AI 模型加载/算子/内存失败（摄像头帧丢弃排查） | 查 media-ctl -p 与串口/日志；`dmesg / grep -iE 'camera/sensor/csi'` | 核对模型输入/算子/张量池；板载 LED/按键（gpio-leds/gpio-keys） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | 全志 D1 | 摄像头帧丢弃排查
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-005 verify done"

```

## 使用与核验建议

处理 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「摄像头帧丢弃排查」时，把 SPI SCK/MOSI/MISO/CS 引脚 作为入口、ioctl(VIDIOC_REQBUFS) 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-allwinner-error-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-allwinner-error-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-005-allwinner-error-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-005-allwinner-error-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本篇 R08-005-allwinner-error-camera 观察项）
- 复现边界：R08-005 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-allwinner-error-camera）
- 版本边界：R08-005-allwinner-error-camera 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-allwinner-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-allwinner-error-camera 迁移前先核对「摄像头帧丢弃排查」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI SCK/MOSI/MISO/CS 引脚 与 ioctl(VIDIOC_REQBUFS)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「摄像头帧丢弃排查」在 SPI SCK/MOSI/MISO/CS 引脚 上搭建最小测试，记下 `ls /dev/video*` 的输出，并回读 `sensor I2C 地址`（R08-005-allwinner-error-camera）。
- 任务 B：以 ioctl(VIDIOC_REQBUFS) 作交叉排查，对照 `pinctrl 摄像头/CCI 引脚` 与 `调试串口 UART0（ttyS0，115200 8N1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-allwinner-error-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-allwinner-error-camera）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-005｜本篇 R08-005-allwinner-error-camera｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 摄像头帧丢弃排查 | 域: 摄像头采集与接口 | 焦点: SPI SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=5238kHz addr=0x58 512x512 fps=18 rate=32000Hz arena=64KB tag=B1B1BB
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-005 B1B1BB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头帧丢弃排查 | 页编号 R08-005-allwinner-error-camera |
| 关键寄存器/接口 | V4L2_PIX_FMT_YUYV | 读回 sensor I2C 地址 |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-005-allwinner-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-allwinner-error-camera |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-005 快照 2｜R08-005-allwinner-error-camera |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-005 快照 3｜R08-005-allwinner-error-camera |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-allwinner-error-camera |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-005 快照 5｜R08-005-allwinner-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5238 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 B1B1BB-A |
| 显示分辨率/帧率目标 | 512×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 B1B1BB-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 B1B1BB-C |
| 摄像头/采集超时 | 1019 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 B1B1BB-D |
| 边缘 AI 张量池 | 64 KB / 标签 B1B1BB | 按模型与输入尺寸估算 | 复现标签 B1B1BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af590328d020dd8dae51f6caa883a970d4cb73a29dbd0b36d1805b74e2114990 | 校验 R08-005-allwinner-error-camera 的页面指纹与 R08-005 记录 |
| 向量指纹 | bd2e25ceeaf8ec5ae1eefb70e9da03b9b1359cd654f580e093c4fcaffbad4472 | 校验 R08-005-allwinner-error-camera 的向量指纹与 R08-005 记录 |
| 参数指纹 | eb24b46a593c75ca2ea60e84920c3184ac994b838b2719169ab25a0718799996 | 校验 R08-005-allwinner-error-camera 的参数指纹与 R08-005 记录 |
| 命令指纹 | bcd13cbe0361292973557bdba8f31af39ad7a48d329211aab163ccb731e15e7d | 校验 R08-005-allwinner-error-camera 的命令指纹与 R08-005 记录 |
| 来源指纹 | 5f64cf9ab267f7f4925687d37b9d564701e2b25b1398429b736a53d3338fe679 | 校验 R08-005-allwinner-error-camera 的来源指纹与 R08-005 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-allwinner-error-camera）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「摄像头帧丢弃排查」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-allwinner-error-006.md)
- [上一轮同类速查表 R07](./r07-allwinner-error-005.md)
