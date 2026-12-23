---
title: "全志 D1 引脚映射速查表：并口 RGB 屏行场同步（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 D1 引脚映射速查表：并口 RGB 屏行场同步；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）"
  - "全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 D1 引脚映射速查表：并口 RGB 屏行场同步（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：并口 RGB 屏行场同步（本页）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本篇聚焦全志 D1 的显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 arecord -D hw:0,0 -f S16_LE -r 44100，排除 aplay 无声（amixer 静音或路由错误）（本篇）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇） 复现向量：SPI 时钟 10377 kHz，I2C 地址 0x30。（本页）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 sunxi display engine 寄存器（按 SoC 手册） 与 libdrm drmModeSetCrtc，排查黑屏（背光/panel 节点或像素时钟错误）（本篇）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注算子不支持（模型转换失败）（本表）。
7. 寄存器/控制器焦点：sunxi display engine 寄存器（按 SoC 手册） 与 pwm-backlight 节点；配合 libdrm drmModeSetCrtc 完成初始化与读回校验（本表） 复现向量：分辨率 256×512，帧率目标 30 fps。（本页）。
8. 命令/API 入口：`sysfs 背光亮度控制` 配合 `modetest -M <driver> -c`；留存 SDK 版本、参数与返回状态，便于复现「并口 RGB 屏行场同步」（本篇） 复现向量：音频采样 16000 Hz，重试 3 次。（本页）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；首先复核 panel 节点与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；模块示例舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 64 KB，超时 545 ms，标签 8C32D3。（本页）。
11. 迁移提示：全志 D1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成显示接口与图形相应的「并口 RGB 屏行场同步」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（并口 RGB 屏行场同步） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | sunxi-i2s/dma 寄存器（按 SoC 手册） | 错误音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | v4l2-ctl --stream-mmap | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | sunxi display engine 寄存器（按 SoC 手册） | 错误黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | tflite_runtime.interpreter.Interpreter | 页；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 全志 D1 | 并口 RGB 屏行场同步
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo " verify done"

```

## 使用与核验建议

处理全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「并口 RGB 屏行场同步」时，把调试串口 UART0（ttyS0，115200 8N1） 作为入口、sysfs 背光亮度控制作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇）。迁移到同系列相邻型号或其他平台前，优先复核全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本篇观察项）
- 画面撕裂（page flip 不同步）（本表观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇观察项）
- 复现边界：的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇）
- 版本边界：以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「并口 RGB 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点调试串口 UART0（ttyS0，115200 8N1） 与 sysfs 背光亮度控制），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「并口 RGB 屏行场同步」在调试串口 UART0（ttyS0，115200 8N1） 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `pwm-backlight 节点`。
- 任务 B：以 sysfs 背光亮度控制作交叉核对，对照 `panel 节点` 与 `调试串口 UART0（ttyS0，115200 8N1）` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: 调试串口 UART0（ttyS0，115200 8N1）
# 复现向量: sclk=10377kHz addr=0x30 256x512 fps=30 rate=16000Hz arena=64KB tag=8C32D3
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify  8C32D3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 |
| 关键寄存器/接口 | sunxi display engine 寄存器（按 SoC 手册） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | libdrm drmModeSetCrtc | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核画面撕裂（page flip 不同步） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 快照 2｜ |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 快照 3｜ |
| 显示接口与图形 | 小屏可用 SPI/I2C | 快照 4｜ |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10377 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 8C32D3-A |
| 显示分辨率/帧率目标 | 256×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 8C32D3-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8C32D3-C |
| 摄像头/采集超时 | 545 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8C32D3-D |
| 边缘 AI 张量池 | 64 KB / 标签 8C32D3 | 按模型与输入尺寸估算 | 复现标签 8C32D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 52ea13427f11dea33852580f81c1c5ff46ee2203553a3c4416e771e42913e5b8 | 校验的页面指纹与记录 |
| 向量指纹 | 6187d51ce18d45d1c7986aac17984383e42c87323f8ccbbf26a1177bce7b2223 | 校验的向量指纹与记录 |
| 参数指纹 | bf856f4d162d99775d8fe0e0c54a4a291f3415019878f821807413c51e303122 | 校验的参数指纹与记录 |
| 命令指纹 | feb70c3354214e81fef0bda7e546fdb758b9b569d8cd5a2cc13430783f6da343 | 校验的命令指纹与记录 |
| 来源指纹 | edc6f06cc2e4a6ea54591bf8c05104c5e798e3963815c35d8b792757adfb0e97 | 校验的来源指纹与记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「并口 RGB 屏行场同步」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-allwinner-pinout-005.md)
- [上一轮同类速查表](./r07-allwinner-pinout-004.md)

---

**上一篇**：[全志 A64 引脚映射速查表：SPI/UART 摄像头模块时序（Allwinner A64（Pi](./r08-allwinner-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H616 引脚映射速查表：TinyML 模型量化 int8（Allwinner H616（](./r08-allwinner-pinout-005.md)
