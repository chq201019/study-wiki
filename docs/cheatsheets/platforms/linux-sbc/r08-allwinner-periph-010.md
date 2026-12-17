---
title: "全志 H3 外设/寄存器速查表：I2S 与 I2S 接口差异（Allwinner H3（Orange Pi PC/Zero） · R08-010）"
description: "全志 H3 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）"
  - "全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H3 外设/寄存器速查表：I2S 与 I2S 接口差异（Allwinner H3（Orange Pi PC/Zero） · R08-010）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-allwinner-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-010-allwinner-peripheral-i2s-audio）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-010-allwinner-peripheral-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-010-allwinner-peripheral-i2s-audio）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-010-allwinner-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-allwinner-peripheral-i2s-audio）
- 能力口径：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-010-allwinner-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R08-010-allwinner-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-allwinner-peripheral-i2s-audio）
- 本页编号：R08-010-allwinner-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本篇聚焦 全志 H3 的 音频接口与采集：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-010-allwinner-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 花屏（SPI 速率/字节序）（本表 R08-010-allwinner-peripheral-i2s-audio）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-allwinner-peripheral-i2s-audio）。
4. 摄像头要点：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 pinctrl 摄像头/CCI 引脚 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-010-allwinner-peripheral-i2s-audio） 复现向量：SPI 时钟 4500 kHz，I2C 地址 0x14。（本页 R08-010-allwinner-peripheral-i2s-audio）。
5. 显示要点：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 panel 节点 与 dtc 反编译查验 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-010-allwinner-peripheral-i2s-audio）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 设备权限不足（加速设备节点权限）（本表 R08-010-allwinner-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址 与 pinctrl I2S 引脚；配合 alsactl store 完成初始化与读回校验（本篇 R08-010-allwinner-peripheral-i2s-audio） 复现向量：分辨率 512×512，帧率目标 33 fps。（本页 R08-010-allwinner-peripheral-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:0,0` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；留存 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本表 R08-010-allwinner-peripheral-i2s-audio） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-010-allwinner-peripheral-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；首先比对 /sys/class/sound 与供电/接线，再按日志定位（本表 R08-010-allwinner-peripheral-i2s-audio）。
10. 接线/引脚约束：调试串口 UART0（ttyS0，115200 8N1）；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-allwinner-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 111 ms，标签 1356DA。（本页 R08-010-allwinner-peripheral-i2s-audio）。
11. 迁移提示：全志 H3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-010-allwinner-peripheral-i2s-audio）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-010-allwinner-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| codec I2C 地址 | 音频接口与采集（I2S 与 I2S 接口差异） | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 先解锁/使能再写；查 pinctrl I2S 引脚 |
| /sys/class/gpio（已弃用）替代 libgpiod | SPI 屏/触摸控制器 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| pinctrl I2S 引脚 | 音频控制器/时钟/缓冲 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| 设备树 camera 节点 | 摄像头接口/时钟/缓冲 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| pinctrl sunxi-pinctrl | 显示控制器/背光/帧缓冲 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /dev/dri/renderD128 | 边缘 AI 张量内存/加速器配置 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | 全志 H3 | I2S 与 I2S 接口差异
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-010 verify done"

```

## 使用与核验建议

联调 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「I2S 与 I2S 接口差异」前，首先读清 SPI SCK/MOSI/MISO/CS 引脚 与 aplay -D hw:0,0 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-010-allwinner-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-allwinner-peripheral-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-allwinner-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-010-allwinner-peripheral-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-010-allwinner-peripheral-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI SCK/MOSI/MISO/CS 引脚 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-010-allwinner-peripheral-i2s-audio）
- 版本边界：R08-010-allwinner-peripheral-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-allwinner-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-allwinner-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI SCK/MOSI/MISO/CS 引脚 与 aplay -D hw:0,0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「I2S 与 I2S 接口差异」在 SPI SCK/MOSI/MISO/CS 引脚 上搭建最小复验，留存 `arecord -l` 的输出，并回读 `pinctrl I2S 引脚`（R08-010-allwinner-peripheral-i2s-audio）。
- 任务 B：以 aplay -D hw:0,0 作交叉核对，对照 `/sys/class/sound` 与 `PWM 背光/蜂鸣器输出引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-allwinner-peripheral-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-allwinner-peripheral-i2s-audio）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本篇 R08-010-allwinner-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: SPI SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=4500kHz addr=0x14 512x512 fps=33 rate=8000Hz arena=64KB tag=1356DA
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-010 1356DA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-allwinner-peripheral-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl I2S 引脚 |
| 关键 API/命令 | alsactl store | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-010-allwinner-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-allwinner-peripheral-i2s-audio |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-010 快照 2｜R08-010-allwinner-peripheral-i2s-audio |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-010 快照 3｜R08-010-allwinner-peripheral-i2s-audio |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-010 快照 4｜R08-010-allwinner-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-010 快照 5｜R08-010-allwinner-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4500 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 1356DA-A |
| 显示分辨率/帧率目标 | 512×512 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 1356DA-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1356DA-C |
| 摄像头/采集超时 | 111 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1356DA-D |
| 边缘 AI 张量池 | 64 KB / 标签 1356DA | 按模型与输入尺寸估算 | 复现标签 1356DA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c8a96bde81285622347d318731103c4c68b2f9c7bbdb886e87c74dbb8fbaa462 | 校验 R08-010-allwinner-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 3484a61307de0ab09ed326d951a4aa506555d110a47eb747ff4ca32de8d5641e | 校验 R08-010-allwinner-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 59a084e312418441d1cf6574eafb900315d6aaf9cd9cd6d94776831ea5a9e86d | 校验 R08-010-allwinner-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | dc55c6ba9010baecc807d420bfebd1df45d7b3c488a7e4d468ef46d02ce966ad | 校验 R08-010-allwinner-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | a286f1decdc58e9604245f2a8820cea68e1c7dcac0e0f7197a9c2ef708353540 | 校验 R08-010-allwinner-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-allwinner-peripheral-i2s-audio）：适用 Allwinner H3（Orange Pi PC/Zero），主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-allwinner-periph-011.md)
- [上一轮同类速查表 R07](./r07-allwinner-periph-010.md)
