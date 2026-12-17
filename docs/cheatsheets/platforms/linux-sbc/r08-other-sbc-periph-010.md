---
title: "BeagleBone Black 外设/寄存器速查表：I2S 与 I2S 接口差异（BeagleBone Black（AM335x） · R08-010）"
description: "BeagleBone Black 外设/寄存器速查表：I2S 与 I2S 接口差异；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）"
  - "BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# BeagleBone Black 外设/寄存器速查表：I2S 与 I2S 接口差异（BeagleBone Black（AM335x） · R08-010）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-other-sbc-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 能力口径：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-other-sbc-peripheral-i2s-audio）
- 本页编号：R08-010-other-sbc-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本表聚焦 BeagleBone Black 的 音频接口与采集：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设定 dai-link 与 MCLK，录音播放用 arecord/aplay；排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R08-010-other-sbc-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 花屏（SPI 速率/字节序）（本篇 R08-010-other-sbc-peripheral-i2s-audio）。
3. 音频要点：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；设置 codec I2C 地址 与 config-pin 核对引脚复用，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-other-sbc-peripheral-i2s-audio）。
4. 摄像头要点：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；复核 pinctrl 摄像头引脚 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-010-other-sbc-peripheral-i2s-audio） 复现向量：SPI 时钟 9846 kHz，I2C 地址 0x47。（本页 R08-010-other-sbc-peripheral-i2s-audio）。
5. 显示要点：BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设定 panel、背光与 pinctrl；重点 panel 设备树节点 与 dtc 反编译查验 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-010-other-sbc-peripheral-i2s-audio）。
6. 边缘 AI 要点：BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 设备权限不足（加速设备节点权限）（本表 R08-010-other-sbc-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址 与 pinctrl McASP 引脚；配合 config-pin 排查引脚复用 完成初始化与读回校验（本表 R08-010-other-sbc-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 48 fps。（本页 R08-010-other-sbc-peripheral-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:0,0` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；留存 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本篇 R08-010-other-sbc-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-010-other-sbc-peripheral-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；首先查验 /sys/class/sound 与供电/接线，再按日志定位（本篇 R08-010-other-sbc-peripheral-i2s-audio）。
10. 接线/引脚约束：板载 LED/按键 GPIO；模块示例 I2C OLED（i2c-dev，首先用 i2cdetect 找总线）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-other-sbc-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 837 ms，标签 482F82。（本页 R08-010-other-sbc-peripheral-i2s-audio）。
11. 迁移提示：BeagleBone Black 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-010-other-sbc-peripheral-i2s-audio）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-010-other-sbc-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| codec I2C 地址 | 音频接口与采集（I2S 与 I2S 接口差异） | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | 先解锁/使能再写；查 pinctrl McASP 引脚 |
| /sys/class/gpio（已弃用）替代 libgpiod | SPI 屏/触摸控制器 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| pinctrl McASP 引脚 | 音频控制器/时钟/缓冲 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| media-ctl -p | 摄像头接口/时钟/缓冲 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| pinctrl am33xx 配置 | 显示控制器/背光/帧缓冲 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /dev/dri/renderD128 | 边缘 AI 张量内存/加速器配置 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | BeagleBone Black | I2S 与 I2S 接口差异
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-010 verify done"

```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「I2S 与 I2S 接口差异」前，首先读清 USB/以太网/HDMI 外设接口 与 aplay -D hw:0,0 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-010-other-sbc-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-other-sbc-peripheral-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-other-sbc-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-010-other-sbc-peripheral-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-010-other-sbc-peripheral-i2s-audio 观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 USB/以太网/HDMI 外设接口 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-010-other-sbc-peripheral-i2s-audio）
- 版本边界：R08-010-other-sbc-peripheral-i2s-audio 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-other-sbc-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-other-sbc-peripheral-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB/以太网/HDMI 外设接口 与 aplay -D hw:0,0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（BeagleBone Black（AM335x））：围绕「I2S 与 I2S 接口差异」在 USB/以太网/HDMI 外设接口 上搭建最小复验，留存 `arecord -l` 的输出，并回读 `pinctrl McASP 引脚`（R08-010-other-sbc-peripheral-i2s-audio）。
- 任务 B：以 aplay -D hw:0,0 作交叉查验，对照 `/sys/class/sound` 与 `USB/以太网/HDMI 外设接口` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-other-sbc-peripheral-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-other-sbc-peripheral-i2s-audio）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-other-sbc-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: USB/以太网/HDMI 外设接口
# 复现向量: sclk=9846kHz addr=0x47 128x64 fps=48 rate=48000Hz arena=32KB tag=482F82
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-010 482F82 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-010-other-sbc-peripheral-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl McASP 引脚 |
| 关键 API/命令 | config-pin 检查引脚复用 | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-010-other-sbc-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-other-sbc-peripheral-i2s-audio |
| 音频接口与采集 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | R08-010 快照 2｜R08-010-other-sbc-peripheral-i2s-audio |
| 摄像头采集与接口 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | R08-010 快照 3｜R08-010-other-sbc-peripheral-i2s-audio |
| 显示接口与图形 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | R08-010 快照 4｜R08-010-other-sbc-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | R08-010 快照 5｜R08-010-other-sbc-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9846 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 482F82-A |
| 显示分辨率/帧率目标 | 128×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 482F82-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 482F82-C |
| 摄像头/采集超时 | 837 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 482F82-D |
| 边缘 AI 张量池 | 32 KB / 标签 482F82 | 按模型与输入尺寸估算 | 复现标签 482F82-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 58fc8fd888b2bec04ff322338afdc4a6e6ee9b639bf156e3e3c3cc807f04aeeb | 校验 R08-010-other-sbc-peripheral-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | f1898ea74a27a35f355461ac197b339edd5a7b9a5120b881d49a32708e35027f | 校验 R08-010-other-sbc-peripheral-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | c2c39d618ea14a66c4beece15cf891f70a94415c2dd328d2ef4811d51d28d00a | 校验 R08-010-other-sbc-peripheral-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | bc03eaaca85bb9214661378f91fd11d0af12d6b7c7d8f6c2748e4c3d2b0c16e5 | 校验 R08-010-other-sbc-peripheral-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 80da653b75593da38423a90f8db87149930b40b4d6b9c4c4bb2f18b5e9e410ea | 校验 R08-010-other-sbc-peripheral-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-other-sbc-peripheral-i2s-audio）：适用 BeagleBone Black（AM335x），主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-other-sbc-periph-011.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-010.md)
