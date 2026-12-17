---
title: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——音频 DMA 半传输中断（树莓派 5 → RK3568 · R08-010）"
description: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——音频 DMA 半传输中断；适用 RK3568（Rock 3A / 泰山派） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3568 / RK3568（Rock 3A / 泰山派） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——音频 DMA 半传输中断（树莓派 5 → RK3568 · R08-010）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rockchip-porting-i2s-audio

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-010-rockchip-porting-i2s-audio）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-010-rockchip-porting-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-010-rockchip-porting-i2s-audio）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-010-rockchip-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 DMA 半传输中断（本页 R08-010-rockchip-porting-i2s-audio）
- 源平台口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-010-rockchip-porting-i2s-audio）
- 目标平台口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-010-rockchip-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-010-rockchip-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-010-rockchip-porting-i2s-audio）
- 本页编号：R08-010-rockchip-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 DMA 半传输中断」从 树莓派 5 到 RK3568：本表聚焦 音频接口与采集，首先读源侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay，再对照目标侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire，列出差异清单（本表 R08-010-rockchip-porting-i2s-audio）。
2. 型号与版本基线：RK3568（RK3568（Rock 3A / 泰山派））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 RK3568（本表 R08-010-rockchip-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-010-rockchip-porting-i2s-audio）。
4. 音频迁移：源侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；目标侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本表 R08-010-rockchip-porting-i2s-audio） 复现向量：SPI 时钟 1207 kHz，I2C 地址 0x10。（本页 R08-010-rockchip-porting-i2s-audio）。
5. 摄像头迁移：源侧 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；目标侧 RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；改写接口时序、I2C 设置与帧缓冲（本表 R08-010-rockchip-porting-i2s-audio）。
6. 显示迁移：源侧 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；目标侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-010-rockchip-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；重做模型转换、量化与张量池估算（本篇 R08-010-rockchip-porting-i2s-audio） 复现向量：分辨率 256×128，帧率目标 44 fps。（本页 R08-010-rockchip-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-010-rockchip-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-rockchip-porting-i2s-audio）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-010-rockchip-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 RK3568 上复现并留存修复前后日志（本表 R08-010-rockchip-porting-i2s-audio） 复现向量：张量池 32 KB，超时 529 ms，标签 7373D2。（本页 R08-010-rockchip-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 物理 2/4：5V，目标侧查验 GPIO0_A0–GPIO0_D7（bank0）；查明上拉、电平转换与供电去耦（本表 R08-010-rockchip-porting-i2s-audio）。
12. 验收：在 RK3568 上按「音频 DMA 半传输中断」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本篇 R08-010-rockchip-porting-i2s-audio）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 2/4：5V | RK3568：GPIO0_A0–GPIO0_D7（bank0） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 树莓派 5 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：dtoverlay=googlevoicehat-soundcard / i2s-mmap | RK3568：I2Sx_TXCR（按 TRM） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 树莓派 5 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：snd_pcm_writei() | RK3568：snd_pcm_open() | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 树莓派 5 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 错误码/日志定位 | 树莓派 5：底噪大（地回路/功放供电） | RK3568：底噪大（地回路/功放供电） | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 树莓派 5 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：aplay -l | RK3568：aplay -l | 按「音频 DMA 半传输中断」逐项改写并回归；先对照 树莓派 5 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-010） |

## 命令 / 代码片段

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

## 使用与核验建议

围绕 RK3568 的「音频 DMA 半传输中断」，首先在实板或仿真中测试 codec I2C 地址与 MCLK，再对照 tinyplay/tinymix（Android 工具） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-010-rockchip-porting-i2s-audio）。 本表给出从 树莓派 5 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-rockchip-porting-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本篇 R08-010-rockchip-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-010-rockchip-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-010-rockchip-porting-i2s-audio 观察项）
- 复现边界：R08-010 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-010-rockchip-porting-i2s-audio）
- 版本边界：R08-010-rockchip-porting-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-rockchip-porting-i2s-audio）

## 从 树莓派 5 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 codec I2C 地址与 MCLK 与 tinyplay/tinymix（Android 工具） 的目标接口差异（R08-010-rockchip-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2Sx_TXCR（按 TRM） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-rockchip-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_open() 改写为目标侧 tinyplay/tinymix（Android 工具），重写屏/音频/摄像头初始化与错误恢复（R08-010-rockchip-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-rockchip-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-010-rockchip-porting-i2s-audio）。

## R08 媒体实作任务单（R08-010）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「音频 DMA 半传输中断」在 codec I2C 地址与 MCLK 上搭建最小测试，记下 `cat /proc/asound/cards` 的输出，并回读 `I2S 相关 GRF IOMUX`（R08-010-rockchip-porting-i2s-audio）。
- 任务 B：以 tinyplay/tinymix（Android 工具） 作交叉排查，对照 `simple-audio-card,dai-link 节点` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-rockchip-porting-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rockchip-porting-i2s-audio）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-010｜本表 R08-010-rockchip-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-010 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 音频 DMA 半传输中断 | 域: 音频接口与采集 | 焦点: codec I2C 地址与 MCLK
# 复现向量: sclk=1207kHz addr=0x10 256x128 fps=44 rate=16000Hz arena=32KB tag=7373D2
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-010 7373D2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：音频 DMA 半传输中断 | 页编号 R08-010-rockchip-porting-i2s-audio |
| 关键寄存器/接口 | I2Sx_TXCR（按 TRM） | 读回 I2S 相关 GRF IOMUX |
| 关键 API/命令 | snd_pcm_open() | 对应命令 aplay -l |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-010-rockchip-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rockchip-porting-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-010 快照 2｜R08-010-rockchip-porting-i2s-audio |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-010 快照 3｜R08-010-rockchip-porting-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-010 快照 4｜R08-010-rockchip-porting-i2s-audio |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-010 快照 5｜R08-010-rockchip-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1207 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 7373D2-A |
| 显示分辨率/帧率目标 | 256×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 7373D2-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 7373D2-C |
| 摄像头/采集超时 | 529 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 7373D2-D |
| 边缘 AI 张量池 | 32 KB / 标签 7373D2 | 按模型与输入尺寸估算 | 复现标签 7373D2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 454c3467a48e4b2b109b1b5f44e7f3f2a253ecbed4b7dbd31ef01abeea0b7fa2 | 校验 R08-010-rockchip-porting-i2s-audio 的页面指纹与 R08-010 记录 |
| 向量指纹 | 54f5faa71e4ba1fa2955bc63724e63fba7d23197159d0c5d448750ccda6c2c94 | 校验 R08-010-rockchip-porting-i2s-audio 的向量指纹与 R08-010 记录 |
| 参数指纹 | 13d28fa0626ab07399b521d9e99c66282c8c24e59fbd478445eb04fa5abdbf10 | 校验 R08-010-rockchip-porting-i2s-audio 的参数指纹与 R08-010 记录 |
| 命令指纹 | e081006b89ca7df76714d7d668de1f5536e1fb0860c512a896a048a718812a09 | 校验 R08-010-rockchip-porting-i2s-audio 的命令指纹与 R08-010 记录 |
| 来源指纹 | 3ed819d6934fd1c22158d6c89d4435a3c0e85fe1b987275bc24d240592011cbe | 校验 R08-010-rockchip-porting-i2s-audio 的来源指纹与 R08-010 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-rockchip-porting-i2s-audio）：适用 RK3568（Rock 3A / 泰山派），主题「音频 DMA 半传输中断」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rockchip-porting-011.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-010.md)
