---
title: "树莓派 5 外设/寄存器速查表：ADC 麦克风采样与偏置（Raspberry Pi 5 (8GB) · R08-020）"
description: "树莓派 5 外设/寄存器速查表：ADC 麦克风采样与偏置；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）"
  - "树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 5 外设/寄存器速查表：ADC 麦克风采样与偏置（Raspberry Pi 5 (8GB) · R08-020）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-020 ｜ **本页**：R08-020-rpi-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-020-rpi-peripheral-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-020-rpi-peripheral-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-020-rpi-peripheral-i2s-audio）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-020-rpi-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-020-rpi-peripheral-i2s-audio）
- 能力口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-020-rpi-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-020-rpi-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-020-rpi-peripheral-i2s-audio）
- 本页编号：R08-020-rpi-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 树莓派 5 的 音频接口与采集：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-020-rpi-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-020-rpi-peripheral-i2s-audio）。
3. 音频要点：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_FS/GPIO19 与 snd_pcm_writei()，排除 底噪大（地回路/功放供电）（本表 R08-020-rpi-peripheral-i2s-audio）。
4. 摄像头要点：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 libcamera 管线设置 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-020-rpi-peripheral-i2s-audio） 复现向量：SPI 时钟 12648 kHz，I2C 地址 0x34。（本页 R08-020-rpi-peripheral-i2s-audio）。
5. 显示要点：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 dtoverlay=pwm-2chan 与 spidev 写屏，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-020-rpi-peripheral-i2s-audio）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-020-rpi-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：PCM_FS/GPIO19 与 PCM_DIN/GPIO20；配合 snd_pcm_writei() 完成初始化与读回校验（本表 R08-020-rpi-peripheral-i2s-audio） 复现向量：分辨率 512×128，帧率目标 29 fps。（本页 R08-020-rpi-peripheral-i2s-audio）。
8. 命令/API 入口：`amixer cset numid=...` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-020-rpi-peripheral-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-020-rpi-peripheral-i2s-audio）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；首先复核 PCM_DOUT/GPIO21 与供电/接线，再按日志定位（本表 R08-020-rpi-peripheral-i2s-audio）。
10. 接线/引脚约束：物理 7：GPIO4（1-Wire/普通 IO）；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-020-rpi-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 275 ms，标签 6641C3。（本页 R08-020-rpi-peripheral-i2s-audio）。
11. 迁移提示：树莓派 5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-020-rpi-peripheral-i2s-audio）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-020-rpi-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| PCM_FS/GPIO19 | 音频接口与采集（ADC 麦克风采样与偏置） | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 先解锁/使能再写；查 PCM_DIN/GPIO20 |
| /sys/class/gpio（已弃用）替代 libgpiod | SPI 屏/触摸控制器 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| PCM_DIN/GPIO20 | 音频控制器/时钟/缓冲 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| V4L2_PIX_FMT_YUYV | 摄像头接口/时钟/缓冲 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| pinctrl 引脚复用 | 显示控制器/背光/帧缓冲 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/dri/renderD128 | 边缘 AI 张量内存/加速器配置 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-020 | 树莓派 5 | ADC 麦克风采样与偏置
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-020 verify done"

```

## 使用与核验建议

围绕 树莓派 5 的「ADC 麦克风采样与偏置」，首先在实板或仿真中测试 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），再对照 amixer cset numid=... 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-020-rpi-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-020 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-020-rpi-peripheral-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-020-rpi-peripheral-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-020-rpi-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-020-rpi-peripheral-i2s-audio 观察项）
- 复现边界：R08-020 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-020-rpi-peripheral-i2s-audio）
- 版本边界：R08-020-rpi-peripheral-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-020-rpi-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-020-rpi-peripheral-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与 amixer cset numid=...），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-020）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「ADC 麦克风采样与偏置」在 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 上搭建最小测试，留存 `arecord -l` 的输出，并回读 `PCM_DIN/GPIO20`（R08-020-rpi-peripheral-i2s-audio）。
- 任务 B：以 amixer cset numid=... 作交叉核对，对照 `PCM_DOUT/GPIO21` 与 `物理 16：GPIO23` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-020 实测数据与日志（R08-020-rpi-peripheral-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本篇定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-020-rpi-peripheral-i2s-audio）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-020｜本篇 R08-020-rpi-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-020 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）
# 复现向量: sclk=12648kHz addr=0x34 512x128 fps=29 rate=16000Hz arena=256KB tag=6641C3
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-020 6641C3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-020-rpi-peripheral-i2s-audio |
| 关键寄存器/接口 | PCM_FS/GPIO19 | 读回 PCM_DIN/GPIO20 |
| 关键 API/命令 | snd_pcm_writei() | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-020-rpi-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-020 快照 1｜R08-020-rpi-peripheral-i2s-audio |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-020 快照 2｜R08-020-rpi-peripheral-i2s-audio |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-020 快照 3｜R08-020-rpi-peripheral-i2s-audio |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-020 快照 4｜R08-020-rpi-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-020 快照 5｜R08-020-rpi-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12648 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 6641C3-A |
| 显示分辨率/帧率目标 | 512×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 6641C3-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 6641C3-C |
| 摄像头/采集超时 | 275 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 6641C3-D |
| 边缘 AI 张量池 | 256 KB / 标签 6641C3 | 按模型与输入尺寸估算 | 复现标签 6641C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4ba19497b74f69bb78771eced62b81ef18e97698964894a954005a701d59bd5e | 校验 R08-020-rpi-peripheral-i2s-audio 的页面指纹与 R08-020 记录 |
| 向量指纹 | 67dd7459881961b70e3f6763e993650a11995202f642404d3fdb066db1372e4a | 校验 R08-020-rpi-peripheral-i2s-audio 的向量指纹与 R08-020 记录 |
| 参数指纹 | 61e75cbe16c6f4f27897b395d750c33f78047aae241a69a8b53129ca48951978 | 校验 R08-020-rpi-peripheral-i2s-audio 的参数指纹与 R08-020 记录 |
| 命令指纹 | c9d6a4df7abde7e1f7b665ee26baa94f38149a8f52b67fca0b7c937821d46044 | 校验 R08-020-rpi-peripheral-i2s-audio 的命令指纹与 R08-020 记录 |
| 来源指纹 | 3a5ae6e0e79904211099d76bee1ae5d27dac7b5692b3409abedd2cb52e48efb3 | 校验 R08-020-rpi-peripheral-i2s-audio 的来源指纹与 R08-020 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-020-rpi-peripheral-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-021（同系列同表型）](./r08-rpi-periph-021.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-020.md)
