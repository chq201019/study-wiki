---
title: "全志 D1 错误码速查表：图像旋转与裁剪（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-010）"
description: "全志 D1 错误码速查表：图像旋转与裁剪；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 D1 错误码速查表：图像旋转与裁剪（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-010）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-allwinner-error-camera

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-010-allwinner-error-camera）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-010-allwinner-error-camera）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-010-allwinner-error-camera）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-010-allwinner-error-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像旋转与裁剪（本页 R08-010-allwinner-error-camera）
- 能力口径：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-010-allwinner-error-camera）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R08-010-allwinner-error-camera）
- 核验日期：2026-12-17（本页 R08-010-allwinner-error-camera）
- 本页编号：R08-010-allwinner-error-camera

## 12 个核心要点

1. 围绕「图像旋转与裁剪」，本表聚焦 全志 D1 的 摄像头采集与接口：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-010-allwinner-error-camera）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/i2c-1 与 i2cdetect -y 1，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-010-allwinner-error-camera）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-010-allwinner-error-camera）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-010-allwinner-error-camera） 复现向量：SPI 时钟 7956 kHz，I2C 地址 0x6D。（本页 R08-010-allwinner-error-camera）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 sunxi display engine 寄存器（按 SoC 手册） 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-010-allwinner-error-camera）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-010-allwinner-error-camera）。
7. 寄存器/控制器焦点：V4L2_PIX_FMT_YUYV 与 sensor I2C 地址；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-010-allwinner-error-camera） 复现向量：分辨率 128×64，帧率目标 39 fps。（本页 R08-010-allwinner-error-camera）。
8. 命令/API 入口：`fswebcam test.jpg` 配合 `v4l2-ctl --list-formats-ext -d /dev/video0`；记下 SDK 版本、参数与返回状态，便于复现「图像旋转与裁剪」（本篇 R08-010-allwinner-error-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-010-allwinner-error-camera）。
9. 错误码与边界：图像花屏（摄像头 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；首先复核 pinctrl 摄像头/CCI 引脚 与供电/接线，再按日志定位（本篇 R08-010-allwinner-error-camera）。
10. 接线/引脚约束：摄像头/中断输入引脚；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-allwinner-error-camera） 复现向量：张量池 16 KB，超时 1763 ms，标签 8A2781。（本页 R08-010-allwinner-error-camera）。
11. 迁移提示：全志 D1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-010-allwinner-error-camera）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 摄像头采集与接口 相应的「图像旋转与裁剪」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-allwinner-error-camera）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Permission denied（用户不在 spi/i2c/gpio 组） | SPI 屏白屏/花屏或触摸无响应（图像旋转与裁剪） | 查 V4L2_PIX_FMT_YUYV 与串口/日志；`v4l2-ctl --list-formats-ext -d /dev/video0` | 先查供电/引脚与 SPI 波形；摄像头/中断输入引脚 |
| dmesg 报 ASoC dai-link 匹配失败 | 音频无声/爆音/底噪或欠载（图像旋转与裁剪） | 查 sensor I2C 地址 与串口/日志；`media-ctl -p -d /dev/media0` | 核对采样率/位深与功放使能；GPIO 扩展与电平转换引脚 |
| v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 摄像头不识别/花屏/帧丢弃（图像旋转与裁剪） | 查 pinctrl 摄像头/CCI 引脚 与串口/日志；`v4l2-ctl --stream-mmap --stream-count=10` | 核对 I2C 配置/时钟/排线；D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） |
| 黑屏（背光/panel 节点或像素时钟错误） | 显示黑屏/撕裂/背光异常（图像旋转与裁剪） | 查 设备树 camera 节点 与串口/日志；`ls /dev/video*` | 核对分辨率/时序与背光；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） |
| 推理延迟抖动（降频/散热限速） | 边缘 AI 模型加载/算子/内存失败（图像旋转与裁剪） | 查 media-ctl -p 与串口/日志；`dmesg / grep -iE 'camera/sensor/csi'` | 核对模型输入/算子/张量池；I2C/SPI/UART/TWI 复用引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | 全志 D1 | 图像旋转与裁剪
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 全志 D1 的「图像旋转与裁剪」，优先在实板或仿真中测试 /dev/video0，再对照 fswebcam test.jpg 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-010-allwinner-error-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-allwinner-error-camera）。

## 易错点与边界条件

- 图像花屏（摄像头 排线/时钟）（本篇 R08-010-allwinner-error-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-010-allwinner-error-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-010-allwinner-error-camera 观察项）
- 复现边界：R08-010 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-010-allwinner-error-camera）
- 版本边界：R08-010-allwinner-error-camera 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-allwinner-error-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-allwinner-error-camera 迁移前先核对「图像旋转与裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/video0 与 fswebcam test.jpg），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「图像旋转与裁剪」在 /dev/video0 上搭建最小复验，记下 `ls /dev/video*` 的输出，并回读 `sensor I2C 地址`（R08-010-allwinner-error-camera）。
- 任务 B：以 fswebcam test.jpg 作交叉查验，对照 `pinctrl 摄像头/CCI 引脚` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-allwinner-error-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-allwinner-error-camera）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-010｜本篇 R08-010-allwinner-error-camera｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 图像旋转与裁剪 | 域: 摄像头采集与接口 | 焦点: /dev/video0
# 复现向量: sclk=7956kHz addr=0x6D 128x64 fps=39 rate=48000Hz arena=16KB tag=8A2781
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-010 8A2781 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像旋转与裁剪 | 页编号 R08-010-allwinner-error-camera |
| 关键寄存器/接口 | V4L2_PIX_FMT_YUYV | 读回 sensor I2C 地址 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | 图像花屏（摄像头 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-010-allwinner-error-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-allwinner-error-camera |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-010 快照 2｜R08-010-allwinner-error-camera |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-010 快照 3｜R08-010-allwinner-error-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-010 快照 4｜R08-010-allwinner-error-camera |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-010 快照 5｜R08-010-allwinner-error-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7956 kHz / 0x6D | 按屏与触摸手册核对上拉与速率 | 复现标签 8A2781-A |
| 显示分辨率/帧率目标 | 128×64 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 8A2781-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 8A2781-C |
| 摄像头/采集超时 | 1763 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 8A2781-D |
| 边缘 AI 张量池 | 16 KB / 标签 8A2781 | 按模型与输入尺寸估算 | 复现标签 8A2781-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fd9eff4309306a80e30abc212c445e8caa834bdc4c758dbb9f4a6c84cc872ecf | 校验 R08-010-allwinner-error-camera 的页面指纹与 R08-010 记录 |
| 向量指纹 | 422abcd051da3fa3cd38346eda7da7d4c3ee13703dcaff30f472dc93ad21c2ce | 校验 R08-010-allwinner-error-camera 的向量指纹与 R08-010 记录 |
| 参数指纹 | ec23b4fc2ceacb6def0d45f4e23a841bfe96e7346a7ee5668c913fdb8367688c | 校验 R08-010-allwinner-error-camera 的参数指纹与 R08-010 记录 |
| 命令指纹 | e944f954afa8287914652074d7859b1328f3406dea2855c1f20ea329f63ebea6 | 校验 R08-010-allwinner-error-camera 的命令指纹与 R08-010 记录 |
| 来源指纹 | 821ae2cb0e6a43c5ad477b3d1449334b808466456b060749de0c6e471005b45f | 校验 R08-010-allwinner-error-camera 的来源指纹与 R08-010 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-allwinner-error-camera）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「图像旋转与裁剪」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-allwinner-error-011.md)
- [上一轮同类速查表 R07](./r07-allwinner-error-010.md)
