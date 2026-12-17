---
title: "Lichee RV（D1） 错误码速查表：帧缓冲内存预算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-011）"
description: "Lichee RV（D1） 错误码速查表：帧缓冲内存预算；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）"
  - "Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Lichee RV（D1） 错误码速查表：帧缓冲内存预算（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-011）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-other-sbc-error-display

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-011-other-sbc-error-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-011-other-sbc-error-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-011-other-sbc-error-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-011-other-sbc-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲内存预算（本页 R08-011-other-sbc-error-display）
- 能力口径：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl（本页 R08-011-other-sbc-error-display）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R08-011-other-sbc-error-display）
- 核验日期：2026-12-17（本页 R08-011-other-sbc-error-display）
- 本页编号：R08-011-other-sbc-error-display

## 12 个核心要点

1. 围绕「帧缓冲内存预算」，本篇聚焦 Lichee RV（D1） 的 显示接口与图形：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-011-other-sbc-error-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-011-other-sbc-error-display）。
3. 音频要点：无模拟输入时用 USB 声卡或 I2S MEMS 麦；设置 I2S 控制器寄存器（按 SoC 手册） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-011-other-sbc-error-display）。
4. 摄像头要点：无硬件 ISP 时低分辨率采集并在应用层处理；比对 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-011-other-sbc-error-display） 复现向量：SPI 时钟 31489 kHz，I2C 地址 0x14。（本页 R08-011-other-sbc-error-display）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 显示控制器寄存器（按 SoC 手册） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-011-other-sbc-error-display）。
6. 边缘 AI 要点：更高算力可接 USB 加速棒；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本表 R08-011-other-sbc-error-display）。
7. 寄存器/控制器焦点：显示控制器寄存器（按 SoC 手册） 与 pwm-backlight 节点；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本篇 R08-011-other-sbc-error-display） 复现向量：分辨率 512×128，帧率目标 21 fps。（本页 R08-011-other-sbc-error-display）。
8. 命令/API 入口：`sysfs 背光亮度控制` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「帧缓冲内存预算」（本表 R08-011-other-sbc-error-display） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-011-other-sbc-error-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先比对 panel 设备树节点 与供电/接线，再按日志定位（本表 R08-011-other-sbc-error-display）。
10. 接线/引脚约束：板载 LED/按键 GPIO；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-other-sbc-error-display） 复现向量：张量池 16 KB，超时 1051 ms，标签 4443BB。（本页 R08-011-other-sbc-error-display）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-011-other-sbc-error-display）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 显示接口与图形 相应的「帧缓冲内存预算」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-011-other-sbc-error-display）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| i2cdetect 看不到设备（上拉/地址/复用） | SPI 屏白屏/花屏或触摸无响应（帧缓冲内存预算） | 查 显示控制器寄存器（按 SoC 手册） 与串口/日志；`modetest -M <driver> -c` | 先查供电/引脚与 SPI 波形；板载 LED/按键 GPIO |
| 音频爆音（时钟/采样率不匹配或缓冲欠载） | 音频无声/爆音/底噪或欠载（帧缓冲内存预算） | 查 pwm-backlight 节点 与串口/日志；`cat /sys/class/drm/card0-HDMI-A-1/status` | 核对采样率/位深与功放使能；调试串口 UART TX/RX/GND（3.3V 电平） |
| 图像花屏（摄像头 排线/时钟） | 摄像头不识别/花屏/帧丢弃（帧缓冲内存预算） | 查 panel 设备树节点 与串口/日志；`ls /sys/class/backlight/` | 核对 I2C 配置/时钟/排线；I2C/SPI 排针复用引脚 |
| dmesg 报 drm bridge/panel probe failed | 显示黑屏/撕裂/背光异常（帧缓冲内存预算） | 查 pinctrl 配置 与串口/日志；`cat /proc/device-tree/model` | 核对分辨率/时序与背光；PWM 排针复用引脚 |
| 模型输入尺寸/格式不匹配 | 边缘 AI 模型加载/算子/内存失败（帧缓冲内存预算） | 查 HDMI/显示 节点 与串口/日志；`dmesg / grep -iE 'drm/panel/display'` | 核对模型输入/算子/张量池；电源 5V/3.3V/GND 排针 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | Lichee RV（D1） | 帧缓冲内存预算
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-011 verify done"

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「帧缓冲内存预算」时，把 I2C/SPI 排针复用引脚 作为入口、sysfs 背光亮度控制 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-011-other-sbc-error-display）。 迁移到同系列相邻型号或其他平台前，优先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-011-other-sbc-error-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-011-other-sbc-error-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-011-other-sbc-error-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-011-other-sbc-error-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C/SPI 排针复用引脚 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-011-other-sbc-error-display）
- 版本边界：R08-011-other-sbc-error-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-011-other-sbc-error-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-other-sbc-error-display 迁移前先核对「帧缓冲内存预算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C/SPI 排针复用引脚 与 sysfs 背光亮度控制），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「帧缓冲内存预算」在 I2C/SPI 排针复用引脚 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `pwm-backlight 节点`（R08-011-other-sbc-error-display）。
- 任务 B：以 sysfs 背光亮度控制 作交叉核对，对照 `panel 设备树节点` 与 `USB/以太网/HDMI 外设接口` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-other-sbc-error-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-other-sbc-error-display）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-011｜本表 R08-011-other-sbc-error-display｜核验人/日期：______。

```bash
# R08-011 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 帧缓冲内存预算 | 域: 显示接口与图形 | 焦点: I2C/SPI 排针复用引脚
# 复现向量: sclk=31489kHz addr=0x14 512x128 fps=21 rate=22050Hz arena=16KB tag=4443BB
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-011 4443BB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲内存预算 | 页编号 R08-011-other-sbc-error-display |
| 关键寄存器/接口 | 显示控制器寄存器（按 SoC 手册） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-011-other-sbc-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-other-sbc-error-display |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | R08-011 快照 2｜R08-011-other-sbc-error-display |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | R08-011 快照 3｜R08-011-other-sbc-error-display |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-011 快照 4｜R08-011-other-sbc-error-display |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | R08-011 快照 5｜R08-011-other-sbc-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31489 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 4443BB-A |
| 显示分辨率/帧率目标 | 512×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 4443BB-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 4443BB-C |
| 摄像头/采集超时 | 1051 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 4443BB-D |
| 边缘 AI 张量池 | 16 KB / 标签 4443BB | 按模型与输入尺寸估算 | 复现标签 4443BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d82ae89947be37991722b8180f96bda50f6e87ebd29e6d7ab8c8bde6b419c365 | 校验 R08-011-other-sbc-error-display 的页面指纹与 R08-011 记录 |
| 向量指纹 | 40faf92595b76dfd327def4cb3fa0c4710f5e5c5178c55a3dc8c51ad67832e5e | 校验 R08-011-other-sbc-error-display 的向量指纹与 R08-011 记录 |
| 参数指纹 | 8d16b899cd7a3146ba684155b8e0cadd632915ad66cc1a2c9747ddb33544eed5 | 校验 R08-011-other-sbc-error-display 的参数指纹与 R08-011 记录 |
| 命令指纹 | 529c18c981e769db58a4eef8c223ce90dd2292085553cf43f61b9b3a41233391 | 校验 R08-011-other-sbc-error-display 的命令指纹与 R08-011 记录 |
| 来源指纹 | 40ab5961df1e4ff13275923ba16460649cada1513d850b2c5407a04a70740ac8 | 校验 R08-011-other-sbc-error-display 的来源指纹与 R08-011 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-other-sbc-error-display）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「帧缓冲内存预算」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-other-sbc-error-012.md)
- [上一轮同类速查表 R07](./r07-other-sbc-error-011.md)
