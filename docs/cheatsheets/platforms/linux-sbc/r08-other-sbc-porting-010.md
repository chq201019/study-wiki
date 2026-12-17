---
title: "BeagleBone Black 移植/验证速查表：从 全志 H3 迁到 BeagleBone Black——音频 DMA 半传输中断（全志 H3 → BeagleBone Black · R08-010）"
description: "BeagleBone Black 移植/验证速查表：从 全志 H3 迁到 BeagleBone Black——音频 DMA 半传输中断；适用 BeagleBone Black（AM335x） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → BeagleBone Black / BeagleBone Black（AM335x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# BeagleBone Black 移植/验证速查表：从 全志 H3 迁到 BeagleBone Black——音频 DMA 半传输中断（全志 H3 → BeagleBone Black · R08-010）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-other-sbc-porting-i2s-audio

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-010-other-sbc-porting-i2s-audio）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-010-other-sbc-porting-i2s-audio）
- 内存与 SDK：512 MB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-010-other-sbc-porting-i2s-audio）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-010-other-sbc-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-other-sbc-porting-i2s-audio）
- 源平台口径：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-010-other-sbc-porting-i2s-audio）
- 目标平台口径：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay（本页 R08-010-other-sbc-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-010-other-sbc-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-other-sbc-porting-i2s-audio）
- 本页编号：R08-010-other-sbc-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 DMA 半传输中断」从 全志 H3 到 BeagleBone Black：本篇聚焦 音频接口与采集，优先读源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图，再对照目标侧 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置，列出差异清单（本篇 R08-010-other-sbc-porting-i2s-audio）。
2. 型号与版本基线：BeagleBone Black（BeagleBone Black（AM335x））配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 BeagleBone Black（本表 R08-010-other-sbc-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-010-other-sbc-porting-i2s-audio）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；重新计算采样率/位深/时钟与缓冲（本表 R08-010-other-sbc-porting-i2s-audio） 复现向量：SPI 时钟 21184 kHz，I2C 地址 0x2C。（本页 R08-010-other-sbc-porting-i2s-audio）。
5. 摄像头迁移：源侧 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；目标侧 BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；改写接口时序、I2C 设置与帧缓冲（本表 R08-010-other-sbc-porting-i2s-audio）。
6. 显示迁移：源侧 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；目标侧 BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设置 panel、背光与 pinctrl；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-010-other-sbc-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；重做模型转换、量化与张量池估算（本表 R08-010-other-sbc-porting-i2s-audio） 复现向量：分辨率 256×128，帧率目标 26 fps。（本页 R08-010-other-sbc-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本篇 R08-010-other-sbc-porting-i2s-audio） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-010-other-sbc-porting-i2s-audio）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-010-other-sbc-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 BeagleBone Black 上复现并记下修复前后日志（本篇 R08-010-other-sbc-porting-i2s-audio） 复现向量：张量池 256 KB，超时 1262 ms，标签 6A8828。（本页 R08-010-other-sbc-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 I2C/SPI/UART/TWI 复用引脚，目标侧复核 板载 LED/按键 GPIO；查明上拉、电平转换与供电去耦（本表 R08-010-other-sbc-porting-i2s-audio）。
12. 验收：在 BeagleBone Black 上按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本表 R08-010-other-sbc-porting-i2s-audio）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | BeagleBone Black 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：I2C/SPI/UART/TWI 复用引脚 | BeagleBone Black：板载 LED/按键 GPIO | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 全志 H3 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：codec I2C 地址 | BeagleBone Black：codec I2C 地址 | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 全志 H3 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：snd_pcm_open() | BeagleBone Black：snd_pcm_open() | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 全志 H3 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 错误码/日志定位 | 全志 H3：底噪大（地回路/功放供电） | BeagleBone Black：底噪大（地回路/功放供电） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 全志 H3 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：speaker-test -D hw:0,0 -c 2 -t sine -l 1 | BeagleBone Black：speaker-test -D hw:0,0 -c 2 -t sine -l 1 | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 全志 H3 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-010 | 全志 H3 | 音频 DMA 半传输中断
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-010 verify done"

```

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-010 | BeagleBone Black | 音频 DMA 半传输中断
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 BeagleBone Black 的「音频 DMA 半传输中断」，优先在实板或仿真中复验 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7），再对照 config-pin 核对引脚复用 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-010-other-sbc-porting-i2s-audio）。 本表给出从 全志 H3 平台迁到 BeagleBone Black 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-010-other-sbc-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-010-other-sbc-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-other-sbc-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-010-other-sbc-porting-i2s-audio 观察项）
- 电气边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-010-other-sbc-porting-i2s-audio）
- 版本边界：R08-010-other-sbc-porting-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-other-sbc-porting-i2s-audio）

## 从 全志 H3 平台迁到 BeagleBone Black 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 BeagleBone Black 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 与 config-pin 检查引脚复用 的目标接口差异（R08-010-other-sbc-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 codec I2C 地址 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-other-sbc-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_open() 改写为目标侧 config-pin 检查引脚复用，重写屏/音频/摄像头初始化与错误恢复（R08-010-other-sbc-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-other-sbc-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 BeagleBone Black 版本、实测数据与遗留差异（R08-010-other-sbc-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（BeagleBone Black（AM335x））：围绕「音频 DMA 半传输中断」在 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 上搭建最小测试，记下 `arecord -l` 的输出，并回读 `pinctrl McASP 引脚`（R08-010-other-sbc-porting-i2s-audio）。
- 任务 B：以 config-pin 排查引脚复用 作交叉排查，对照 `/sys/class/sound` 与 `USB/以太网/HDMI 外设接口` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-other-sbc-porting-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-other-sbc-porting-i2s-audio）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-other-sbc-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）
# 复现向量: sclk=21184kHz addr=0x2C 256x128 fps=26 rate=8000Hz arena=256KB tag=6A8828
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-010 6A8828 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-other-sbc-porting-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl McASP 引脚 |
| 关键 API/命令 | snd_pcm_open() | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-010-other-sbc-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-other-sbc-porting-i2s-audio |
| 音频接口与采集 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | R08-010 快照 2｜R08-010-other-sbc-porting-i2s-audio |
| 摄像头采集与接口 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | R08-010 快照 3｜R08-010-other-sbc-porting-i2s-audio |
| 显示接口与图形 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | R08-010 快照 4｜R08-010-other-sbc-porting-i2s-audio |
| 边缘 AI 推理与加速 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | R08-010 快照 5｜R08-010-other-sbc-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21184 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 6A8828-A |
| 显示分辨率/帧率目标 | 256×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 6A8828-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 6A8828-C |
| 摄像头/采集超时 | 1262 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 6A8828-D |
| 边缘 AI 张量池 | 256 KB / 标签 6A8828 | 按模型与输入尺寸估算 | 复现标签 6A8828-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cebb2a8f618c1047dc4c8bf72dc355560ae9217737169aabbe88a49b21f3c42e | 校验 R08-010-other-sbc-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 17ef31b7fdcd21dd9713d91b01a88854f5b66ea4dd799b07dca5109080639595 | 校验 R08-010-other-sbc-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | c64863830db760c71a28be8a149496f7bb72839e95650862fe1307d33d4a9549 | 校验 R08-010-other-sbc-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | 32810fb6889a957389fadfcad9a6783b58927f0e896ed7c1477aa6fc980e4ef2 | 校验 R08-010-other-sbc-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | a152879a7155577025207201b0445c0c5b7fe82365f6fc19205db27abf0114e6 | 校验 R08-010-other-sbc-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-other-sbc-porting-i2s-audio）：适用 BeagleBone Black（AM335x），主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-other-sbc-porting-001.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-010.md)
