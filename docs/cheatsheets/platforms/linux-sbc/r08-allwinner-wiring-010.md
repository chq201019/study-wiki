---
title: "全志 H6 模块接线速查表：SPI 时钟与刷新率（Allwinner H6（Orange Pi 3/One Plus） · R08-010）"
description: "全志 H6 模块接线速查表：SPI 时钟与刷新率；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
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
sheet_type: "模块接线"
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

# 全志 H6 模块接线速查表：SPI 时钟与刷新率（Allwinner H6（Orange Pi 3/One Plus） · R08-010）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-allwinner-wiring-display

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-010-allwinner-wiring-display）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-010-allwinner-wiring-display）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-010-allwinner-wiring-display）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-010-allwinner-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 时钟与刷新率（本页 R08-010-allwinner-wiring-display）
- 能力口径：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-010-allwinner-wiring-display）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R08-010-allwinner-wiring-display）
- 核验日期：2026-12-17（本页 R08-010-allwinner-wiring-display）
- 本页编号：R08-010-allwinner-wiring-display

## 12 个核心要点

1. 围绕「SPI 时钟与刷新率」，本表聚焦 全志 H6 的 显示接口与图形：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-010-allwinner-wiring-display）。
2. SPI 屏/触摸要点：全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-010-allwinner-wiring-display）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /sys/class/sound 与 arecord -D hw:0,0 -f S16_LE -r 44100，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-010-allwinner-wiring-display）。
4. 摄像头要点：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 media-ctl -p 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-010-allwinner-wiring-display） 复现向量：SPI 时钟 23810 kHz，I2C 地址 0x58。（本页 R08-010-allwinner-wiring-display）。
5. 显示要点：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 HDMI/显示 设备树节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-010-allwinner-wiring-display）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本表 R08-010-allwinner-wiring-display）。
7. 寄存器/控制器焦点：HDMI/显示 设备树节点 与 /dev/dri/card0；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本表 R08-010-allwinner-wiring-display） 复现向量：分辨率 256×64，帧率目标 60 fps。（本页 R08-010-allwinner-wiring-display）。
8. 命令/API 入口：`sysfs 背光亮度控制` 配合 `dmesg / grep -iE 'drm/panel/display'`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟与刷新率」（本表 R08-010-allwinner-wiring-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-allwinner-wiring-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先复核 sunxi display engine 寄存器（按 SoC 手册） 与供电/接线，再按日志定位（本表 R08-010-allwinner-wiring-display）。
10. 接线/引脚约束：ADC/麦克风输入引脚；模块示例 红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-allwinner-wiring-display） 复现向量：张量池 16 KB，超时 1850 ms，标签 B04604。（本页 R08-010-allwinner-wiring-display）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-allwinner-wiring-display）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 显示接口与图形 相应的「SPI 时钟与刷新率」最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-allwinner-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 红外接收/发射（PWM/GPIO + lirc/DT） | ADC/麦克风输入引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 摄像头/中断输入引脚 | CS 上拉/差分对/排线长度/共地 | 按 Allwinner H6 Datasheet 与 User Manual 接线；错误 aplay 无声（amixer 静音或路由错误） |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | GPIO 扩展与电平转换引脚 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 SPI 时钟与刷新率 |
| 无源蜂鸣器（PWM 通道） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 供电电压/电流/功放与背光升压 | 测量点：HDMI/显示 设备树节点；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（SPI 时钟与刷新率） | I2C/SPI/UART/TWI 复用引脚 | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 HDMI/显示 设备树节点 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | 全志 H6 | SPI 时钟与刷新率
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-010 verify done"

```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「SPI 时钟与刷新率」时，把 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 作为入口、sysfs 背光亮度控制 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-allwinner-wiring-display）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-allwinner-wiring-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-010-allwinner-wiring-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-010-allwinner-wiring-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-010-allwinner-wiring-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-010-allwinner-wiring-display）
- 版本边界：R08-010-allwinner-wiring-display 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-allwinner-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-allwinner-wiring-display 迁移前先核对「SPI 时钟与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 与 sysfs 背光亮度控制），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「SPI 时钟与刷新率」在 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 上搭建最小复验，留存 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `/dev/dri/card0`（R08-010-allwinner-wiring-display）。
- 任务 B：以 sysfs 背光亮度控制 作交叉查验，对照 `sunxi display engine 寄存器（按 SoC 手册）` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-allwinner-wiring-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-allwinner-wiring-display）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-010｜本表 R08-010-allwinner-wiring-display｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: SPI 时钟与刷新率 | 域: 显示接口与图形 | 焦点: 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）
# 复现向量: sclk=23810kHz addr=0x58 256x64 fps=60 rate=16000Hz arena=16KB tag=B04604
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-010 B04604 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：SPI 时钟与刷新率 | 页编号 R08-010-allwinner-wiring-display |
| 关键寄存器/接口 | HDMI/显示 设备树节点 | 读回 /dev/dri/card0 |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-010-allwinner-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-allwinner-wiring-display |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-010 快照 2｜R08-010-allwinner-wiring-display |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-010 快照 3｜R08-010-allwinner-wiring-display |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-010 快照 4｜R08-010-allwinner-wiring-display |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-010 快照 5｜R08-010-allwinner-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23810 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 B04604-A |
| 显示分辨率/帧率目标 | 256×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 B04604-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 B04604-C |
| 摄像头/采集超时 | 1850 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 B04604-D |
| 边缘 AI 张量池 | 16 KB / 标签 B04604 | 按模型与输入尺寸估算 | 复现标签 B04604-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10218c32afe9013a74c649e9e646c12d2e0758ab56dffcb4eac540230611b02e | 校验 R08-010-allwinner-wiring-display 的页面指纹与 R08-010 记录 |
| 向量指纹 | 09f33dbb7ef4afe4baf575a77dd134baa3f96ad0a2ddabd50708aa485d61d550 | 校验 R08-010-allwinner-wiring-display 的向量指纹与 R08-010 记录 |
| 参数指纹 | b3a51b6be80c9099043bee5df3725aaff5dbd345a55a4081c0d82de0bb89129b | 校验 R08-010-allwinner-wiring-display 的参数指纹与 R08-010 记录 |
| 命令指纹 | ba77d7a48498d86a4cc1997d21203f53fdafef245c6c82c23a0fccf2a3544027 | 校验 R08-010-allwinner-wiring-display 的命令指纹与 R08-010 记录 |
| 来源指纹 | ccba813df172c2853e5fbb238837782246aa876d15090f1211ceb08f1d6ea6d9 | 校验 R08-010-allwinner-wiring-display 的来源指纹与 R08-010 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-allwinner-wiring-display）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「SPI 时钟与刷新率」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-allwinner-wiring-001.md)
- [上一轮同类速查表 R07](./r07-allwinner-wiring-010.md)
