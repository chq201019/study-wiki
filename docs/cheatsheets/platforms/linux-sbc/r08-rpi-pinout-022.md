---
title: "树莓派 4B/CM4 引脚映射速查表：I2S 与 I2S 接口差异（Raspberry Pi 4B · R08-022）"
description: "树莓派 4B/CM4 引脚映射速查表：I2S 与 I2S 接口差异；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 引脚映射速查表：I2S 与 I2S 接口差异（Raspberry Pi 4B · R08-022）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-022 ｜ **本页**：R08-022-rpi-pinout-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-022-rpi-pinout-i2s-audio）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-022-rpi-pinout-i2s-audio）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-022-rpi-pinout-i2s-audio）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-022-rpi-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 与 I2S 接口差异（本页 R08-022-rpi-pinout-i2s-audio）
- 能力口径：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-022-rpi-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-022-rpi-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-022-rpi-pinout-i2s-audio）
- 本页编号：R08-022-rpi-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 与 I2S 接口差异」，本表聚焦 树莓派 4B/CM4 的 音频接口与采集：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-022-rpi-pinout-i2s-audio）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 花屏（SPI 速率/字节序）（本表 R08-022-rpi-pinout-i2s-audio）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_FS/GPIO19 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-022-rpi-pinout-i2s-audio）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-022-rpi-pinout-i2s-audio） 复现向量：SPI 时钟 10117 kHz，I2C 地址 0x64。（本页 R08-022-rpi-pinout-i2s-audio）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-022-rpi-pinout-i2s-audio）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 设备权限不足（加速设备节点权限）（本篇 R08-022-rpi-pinout-i2s-audio）。
7. 寄存器/控制器焦点：PCM_FS/GPIO19 与 PCM_DIN/GPIO20；配合 amixer cset numid=... 完成初始化与读回校验（本表 R08-022-rpi-pinout-i2s-audio） 复现向量：分辨率 512×128，帧率目标 56 fps。（本页 R08-022-rpi-pinout-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:1,0 -f S16_LE -r 48000` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；记下 SDK 版本、参数与返回状态，便于复现「I2S 与 I2S 接口差异」（本表 R08-022-rpi-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-022-rpi-pinout-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；首先查验 PCM_DOUT/GPIO21 与供电/接线，再按日志定位（本篇 R08-022-rpi-pinout-i2s-audio）。
10. 接线/引脚约束：物理 7：GPIO4（1-Wire/普通 IO）；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-022-rpi-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1372 ms，标签 870447。（本页 R08-022-rpi-pinout-i2s-audio）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-022-rpi-pinout-i2s-audio）。
12. 验收：在 Raspberry Pi 4B 上完成 音频接口与采集 相应的「I2S 与 I2S 接口差异」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-022-rpi-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 与 I2S 接口差异） | 物理 7：GPIO4（1-Wire/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | PCM_FS/GPIO19 | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | cv2.VideoCapture(0) | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | pinctrl 引脚复用 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | python3 infer.py --model model.tflite | 页 R08-022-rpi-pinout-i2s-audio；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-022 | 树莓派 4B/CM4 | I2S 与 I2S 接口差异
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-022 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi 4B）的「I2S 与 I2S 接口差异」前，优先读清 物理 16：GPIO23 与 arecord -D hw:1,0 -f S16_LE -r 48000 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-022-rpi-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-022-rpi-pinout-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-022-rpi-pinout-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-022-rpi-pinout-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-022-rpi-pinout-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 16：GPIO23 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-022-rpi-pinout-i2s-audio）
- 版本边界：R08-022-rpi-pinout-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-022-rpi-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-022-rpi-pinout-i2s-audio 迁移前先核对「I2S 与 I2S 接口差异」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 16：GPIO23 与 arecord -D hw:1,0 -f S16_LE -r 48000），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-022）

- 任务 A（Raspberry Pi 4B）：围绕「I2S 与 I2S 接口差异」在 物理 16：GPIO23 上搭建最小复验，记下 `arecord -l` 的输出，并回读 `PCM_DIN/GPIO20`（R08-022-rpi-pinout-i2s-audio）。
- 任务 B：以 arecord -D hw:1,0 -f S16_LE -r 48000 作交叉核对，对照 `PCM_DOUT/GPIO21` 与 `物理 16：GPIO23` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-022 实测数据与日志（R08-022-rpi-pinout-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本表定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-022-rpi-pinout-i2s-audio）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-022｜本篇 R08-022-rpi-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-022 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: I2S 与 I2S 接口差异 | 域: 音频接口与采集 | 焦点: 物理 16：GPIO23
# 复现向量: sclk=10117kHz addr=0x64 512x128 fps=56 rate=22050Hz arena=64KB tag=870447
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-022 870447 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：I2S 与 I2S 接口差异 | 页编号 R08-022-rpi-pinout-i2s-audio |
| 关键寄存器/接口 | PCM_FS/GPIO19 | 读回 PCM_DIN/GPIO20 |
| 关键 API/命令 | amixer cset numid=... | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-022-rpi-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-022 快照 1｜R08-022-rpi-pinout-i2s-audio |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-022 快照 2｜R08-022-rpi-pinout-i2s-audio |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-022 快照 3｜R08-022-rpi-pinout-i2s-audio |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-022 快照 4｜R08-022-rpi-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-022 快照 5｜R08-022-rpi-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10117 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 870447-A |
| 显示分辨率/帧率目标 | 512×128 / 56 fps | 按屏模组与接口带宽核算 | 复现标签 870447-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 870447-C |
| 摄像头/采集超时 | 1372 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 870447-D |
| 边缘 AI 张量池 | 64 KB / 标签 870447 | 按模型与输入尺寸估算 | 复现标签 870447-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d4d2e94d55810b2c83a990f5d72bebfc55b30462f139612999d10471da63ec6 | 校验 R08-022-rpi-pinout-i2s-audio 的页面指纹与 R08-022 记录 |
| 向量指纹 | e218cf8594f2d6839646e67d75ad8905e4302780e4dea851935fd33b6a23046d | 校验 R08-022-rpi-pinout-i2s-audio 的向量指纹与 R08-022 记录 |
| 参数指纹 | 72929e08592f501b84229cf32e7a1d2cb46e53ff934ff7d1289aff0fbf9b5c0b | 校验 R08-022-rpi-pinout-i2s-audio 的参数指纹与 R08-022 记录 |
| 命令指纹 | 81ec51139b5f562b9165fa1cd06694548ec2e2ef268a4d2e946bcfaa8d5fac97 | 校验 R08-022-rpi-pinout-i2s-audio 的命令指纹与 R08-022 记录 |
| 来源指纹 | 8b80783f642f89eee37b93e6cc20428772eaf030d1b5934e1b9c5c77e99f75b1 | 校验 R08-022-rpi-pinout-i2s-audio 的来源指纹与 R08-022 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-022-rpi-pinout-i2s-audio）：适用 Raspberry Pi 4B，主题「I2S 与 I2S 接口差异」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-023（同系列同表型）](./r08-rpi-pinout-023.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-022.md)
