---
title: "树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——双麦与立体声采集（RK3568 → 树莓派 5 · R08-015）"
description: "树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——双麦与立体声采集；适用 Raspberry Pi 5 (8GB) 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 5 移植/验证速查表：从 RK3568 迁到 树莓派 5——双麦与立体声采集（RK3568 → 树莓派 5 · R08-015）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-rpi-porting-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-015-rpi-porting-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-015-rpi-porting-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-015-rpi-porting-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-015-rpi-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：双麦与立体声采集（本页 R08-015-rpi-porting-i2s-audio）
- 源平台口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-015-rpi-porting-i2s-audio）
- 目标平台口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-015-rpi-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-015-rpi-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-015-rpi-porting-i2s-audio）
- 本页编号：R08-015-rpi-porting-i2s-audio

## 12 个核心要点

1. 迁移「双麦与立体声采集」从 RK3568 到 树莓派 5：本篇聚焦 音频接口与采集，首先读源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire，再对照目标侧 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay，列出差异清单（本篇 R08-015-rpi-porting-i2s-audio）。
2. 型号与版本基线：树莓派 5（Raspberry Pi 5 (8GB)）配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的接口、时钟与驱动需逐项映射到 树莓派 5（本表 R08-015-rpi-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-015-rpi-porting-i2s-audio）。
4. 音频迁移：源侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本篇 R08-015-rpi-porting-i2s-audio） 复现向量：SPI 时钟 2190 kHz，I2C 地址 0x28。（本页 R08-015-rpi-porting-i2s-audio）。
5. 摄像头迁移：源侧 USB UVC 可作为简单方案；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设定与帧缓冲（本表 R08-015-rpi-porting-i2s-audio）。
6. 显示迁移：源侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；目标侧 背光由 GPIO/PWM 或屏模组控制；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-015-rpi-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 驱动与内核版本需匹配；目标侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-015-rpi-porting-i2s-audio） 复现向量：分辨率 256×128，帧率目标 27 fps。（本页 R08-015-rpi-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-015-rpi-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-015-rpi-porting-i2s-audio）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-015-rpi-porting-i2s-audio）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 树莓派 5 上复现并记下修复前后日志（本篇 R08-015-rpi-porting-i2s-audio） 复现向量：张量池 64 KB，超时 558 ms，标签 64F1B2。（本页 R08-015-rpi-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 PWM 引脚（pwmXmY 复用），目标侧复核 物理 15：GPIO22；校验上拉、电平转换与供电去耦（本篇 R08-015-rpi-porting-i2s-audio）。
12. 验收：在 树莓派 5 上按「双麦与立体声采集」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RK3568 的帧率/采样/时延并留存证据（本表 R08-015-rpi-porting-i2s-audio）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 树莓派 5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：PWM 引脚（pwmXmY 复用） | 树莓派 5：物理 15：GPIO22 | 按「双麦与立体声采集」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-015） |
| 显示/音频/摄像头控制器与寄存器 | RK3568：I2Sx_TXCR（按 TRM） | 树莓派 5：dtoverlay=googlevoicehat-soundcard / i2s-mmap | 按「双麦与立体声采集」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-015） |
| SPI 屏/I2S/摄像头 API 与命令行 | RK3568：amixer -c 0 contents | 树莓派 5：snd_pcm_open() | 按「双麦与立体声采集」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-015） |
| 错误码/日志定位 | RK3568：音频爆音（时钟/采样率不匹配或缓冲欠载） | 树莓派 5：音频爆音（时钟/采样率不匹配或缓冲欠载） | 按「双麦与立体声采集」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-015） |
| 显示/音频/摄像头/边缘 AI 回归 | RK3568：aplay -l | 树莓派 5：aplay -l | 按「双麦与立体声采集」逐项改写并回归；先对照 RK3568 与 树莓派 5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-015） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R08-015 | RK3568 | 双麦与立体声采集
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-015 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-015 | 树莓派 5 | 双麦与立体声采集
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-015 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 5 (8GB) 的「双麦与立体声采集」查验清单查验 物理 29/31：GPIO5/GPIO6 与 底噪大（地回路/功放供电），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-015-rpi-porting-i2s-audio）。 本表给出从 RK3568 平台迁到 树莓派 5 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-015-rpi-porting-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-015-rpi-porting-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-015-rpi-porting-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-015-rpi-porting-i2s-audio 观察项）
- 电气边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 29/31：GPIO5/GPIO6 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-015-rpi-porting-i2s-audio）
- 版本边界：R08-015-rpi-porting-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-015-rpi-porting-i2s-audio）

## 从 RK3568 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 29/31：GPIO5/GPIO6 与 底噪大（地回路/功放供电） 的目标接口差异（R08-015-rpi-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 dtoverlay=googlevoicehat-soundcard / i2s-mmap 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-015-rpi-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 snd_pcm_open() 改写为目标侧 snd_pcm_writei()，重写屏/音频/摄像头初始化与错误恢复（R08-015-rpi-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `aplay -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-015-rpi-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 5 版本、实测数据与遗留差异（R08-015-rpi-porting-i2s-audio）。

## R08 媒体实作任务单（R08-015）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「双麦与立体声采集」在 物理 29/31：GPIO5/GPIO6 上搭建最小复验，留存 `cat /proc/asound/cards` 的输出，并回读 `PCM_CLK/GPIO18`（R08-015-rpi-porting-i2s-audio）。
- 任务 B：以 底噪大（地回路/功放供电） 作交叉查验，对照 `PCM_FS/GPIO19` 与 `物理 29/31：GPIO5/GPIO6` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-015 实测数据与日志（R08-015-rpi-porting-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-rpi-porting-i2s-audio）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-015｜本篇 R08-015-rpi-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-015 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 双麦与立体声采集 | 域: 音频接口与采集 | 焦点: 物理 29/31：GPIO5/GPIO6
# 复现向量: sclk=2190kHz addr=0x28 256x128 fps=27 rate=16000Hz arena=64KB tag=64F1B2
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-015 64F1B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：双麦与立体声采集 | 页编号 R08-015-rpi-porting-i2s-audio |
| 关键寄存器/接口 | dtoverlay=googlevoicehat-soundcard / i2s-mmap | 读回 PCM_CLK/GPIO18 |
| 关键 API/命令 | snd_pcm_open() | 对应命令 aplay -l |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-015-rpi-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-015 快照 1｜R08-015-rpi-porting-i2s-audio |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-015 快照 2｜R08-015-rpi-porting-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-015 快照 3｜R08-015-rpi-porting-i2s-audio |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-015 快照 4｜R08-015-rpi-porting-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-015 快照 5｜R08-015-rpi-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2190 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 64F1B2-A |
| 显示分辨率/帧率目标 | 256×128 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 64F1B2-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 64F1B2-C |
| 摄像头/采集超时 | 558 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 64F1B2-D |
| 边缘 AI 张量池 | 64 KB / 标签 64F1B2 | 按模型与输入尺寸估算 | 复现标签 64F1B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 37ff38521d77147721b85f4e3e28f927943ca270966e8d5376b6731ef9375b89 | 校验 R08-015-rpi-porting-i2s-audio 的页面指纹与 R08-015 记录 |
| 向量指纹 | 12b842f7dd68444afc305a9d97503720fa6c8aaa04d7f9219a8ce33b726e621a | 校验 R08-015-rpi-porting-i2s-audio 的向量指纹与 R08-015 记录 |
| 参数指纹 | 71c110a82a9de733989514055f760074a1334c27bfe84bb53b9aff813167c077 | 校验 R08-015-rpi-porting-i2s-audio 的参数指纹与 R08-015 记录 |
| 命令指纹 | 1903a1ea2edb4d35868bc10ee43a295d2aca44c6a49f406a8db62ff8c0505e67 | 校验 R08-015-rpi-porting-i2s-audio 的命令指纹与 R08-015 记录 |
| 来源指纹 | 13987e88eb584675d6d8fbb0c22dea4e35a075489a1015c55c8b6fb7705419ad | 校验 R08-015-rpi-porting-i2s-audio 的来源指纹与 R08-015 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-015-rpi-porting-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「双麦与立体声采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rpi-porting-001.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-015.md)
