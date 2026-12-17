---
title: "树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——音频 DMA 半传输中断（RK3568 → 树莓派 5 · R08-010）"
description: "树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——音频 DMA 半传输中断；适用 Raspberry Pi 5 (8GB) 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → 树莓派 5 / Raspberry Pi 5 (8GB) / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——音频 DMA 半传输中断（RK3568 → 树莓派 5 · R08-010）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rpi-porting-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-010-rpi-porting-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-010-rpi-porting-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-010-rpi-porting-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-010-rpi-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-rpi-porting-i2s-audio）
- 源平台口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-010-rpi-porting-i2s-audio）
- 目标平台口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-010-rpi-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-010-rpi-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-rpi-porting-i2s-audio）
- 本页编号：R08-010-rpi-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 DMA 半传输中断」从 RK3568 到 树莓派 5：本表聚焦 音频接口与采集，首先读源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire，再对照目标侧 录音用 USB 麦克风或 I2S MEMS 麦，列出差异清单（本表 R08-010-rpi-porting-i2s-audio）。
2. 型号与版本基线：树莓派 5（Raspberry Pi 5 (8GB)）配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 树莓派 5（本表 R08-010-rpi-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-010-rpi-porting-i2s-audio）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；重新计算采样率/位深/时钟与缓冲（本表 R08-010-rpi-porting-i2s-audio） 复现向量：SPI 时钟 6477 kHz，I2C 地址 0x57。（本页 R08-010-rpi-porting-i2s-audio）。
5. 摄像头迁移：源侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；目标侧 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；改写接口时序、I2C 设置与帧缓冲（本表 R08-010-rpi-porting-i2s-audio）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-010-rpi-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；目标侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-010-rpi-porting-i2s-audio） 复现向量：分辨率 128×64，帧率目标 7 fps。（本页 R08-010-rpi-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-010-rpi-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-010-rpi-porting-i2s-audio）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-010-rpi-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 树莓派 5 上复现并留存修复前后日志（本篇 R08-010-rpi-porting-i2s-audio） 复现向量：张量池 256 KB，超时 1371 ms，标签 9311B8。（本页 R08-010-rpi-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2），目标侧比对 物理 2/4：5V；查明上拉、电平转换与供电去耦（本篇 R08-010-rpi-porting-i2s-audio）。
12. 验收：在 树莓派 5 上按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本篇 R08-010-rpi-porting-i2s-audio）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 树莓派 5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 树莓派 5：物理 2/4：5V | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：I2Sx_TXCR（按 TRM） | 树莓派 5：dtoverlay=googlevoicehat-soundcard / i2s-mmap | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：snd_pcm_open() | 树莓派 5：snd_pcm_writei() | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 错误码/日志定位 | RK3568：底噪大（地回路/功放供电） | 树莓派 5：底噪大（地回路/功放供电） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：aplay -l | 树莓派 5：aplay -l | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-010 | RK3568 | 音频 DMA 半传输中断
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-010 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-010 | 树莓派 5 | 音频 DMA 半传输中断
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 树莓派 5 的「音频 DMA 半传输中断」，优先在实板或仿真中复验 物理 29/31：GPIO5/GPIO6，再对照 amixer cset numid=... 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-010-rpi-porting-i2s-audio）。 本表给出从 RK3568 平台迁到 树莓派 5 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-rpi-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本篇 R08-010-rpi-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-010-rpi-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-010-rpi-porting-i2s-audio 观察项）
- 电气边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 29/31：GPIO5/GPIO6 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-010-rpi-porting-i2s-audio）
- 版本边界：R08-010-rpi-porting-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-rpi-porting-i2s-audio）

## 从 RK3568 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 29/31：GPIO5/GPIO6 与 amixer cset numid=... 的目标接口差异（R08-010-rpi-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 dtoverlay=googlevoicehat-soundcard / i2s-mmap 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-rpi-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_writei() 改写为目标侧 amixer cset numid=...，重写屏/音频/摄像头初始化与错误恢复（R08-010-rpi-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-rpi-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-010-rpi-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「音频 DMA 半传输中断」在 物理 29/31：GPIO5/GPIO6 上搭建最小测试，记下 `cat /proc/asound/cards` 的输出，并回读 `PCM_CLK/GPIO18`（R08-010-rpi-porting-i2s-audio）。
- 任务 B：以 amixer cset numid=... 作交叉排查，对照 `PCM_FS/GPIO19` 与 `物理 12：GPIO18（PWM0/时钟）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rpi-porting-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rpi-porting-i2s-audio）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-rpi-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: 物理 29/31：GPIO5/GPIO6
# 复现向量: sclk=6477kHz addr=0x57 128x64 fps=7 rate=16000Hz arena=256KB tag=9311B8
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-010 9311B8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-rpi-porting-i2s-audio |
| 关键寄存器/接口 | dtoverlay=googlevoicehat-soundcard / i2s-mmap | 读回 PCM_CLK/GPIO18 |
| 关键 API/命令 | snd_pcm_writei() | 对应命令 aplay -l |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-010-rpi-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rpi-porting-i2s-audio |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-010 快照 2｜R08-010-rpi-porting-i2s-audio |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-010 快照 3｜R08-010-rpi-porting-i2s-audio |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-010 快照 4｜R08-010-rpi-porting-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-010 快照 5｜R08-010-rpi-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6477 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 9311B8-A |
| 显示分辨率/帧率目标 | 128×64 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 9311B8-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9311B8-C |
| 摄像头/采集超时 | 1371 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9311B8-D |
| 边缘 AI 张量池 | 256 KB / 标签 9311B8 | 按模型与输入尺寸估算 | 复现标签 9311B8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7894ca740fce53d077f53dbf6387b571d8fb399eb796ec905a8568c41c7cdbc9 | 校验 R08-010-rpi-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 24c29f408712084023e8922b11ad3209df8e07549f9c345ecb3147de4edd1a04 | 校验 R08-010-rpi-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 9ccf9a481c65a67286ae3294b1157d6e7ce8dc0e583d75c694e318976d711465 | 校验 R08-010-rpi-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | eb7a0e9b70d738e05220e94f086abd559287514515cc1efbc805b5cde36a9e4f | 校验 R08-010-rpi-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | fcb5dbe3b2ed0e0dfc6769c11b2ecfe53b07fb6bf17a43e3355ecf6d1bfd303c | 校验 R08-010-rpi-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-rpi-porting-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rpi-porting-011.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-010.md)
