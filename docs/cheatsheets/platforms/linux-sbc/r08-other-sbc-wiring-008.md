---
title: "Lichee RV（D1） 模块接线速查表：DAC 与功放使能时序（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-008）"
description: "Lichee RV（D1） 模块接线速查表：DAC 与功放使能时序；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# Lichee RV（D1） 模块接线速查表：DAC 与功放使能时序（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-008）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-other-sbc-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-008-other-sbc-wiring-i2s-audio）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-008-other-sbc-wiring-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-008-other-sbc-wiring-i2s-audio）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-008-other-sbc-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：DAC 与功放使能时序（本页 R08-008-other-sbc-wiring-i2s-audio）
- 能力口径：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord（本页 R08-008-other-sbc-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R08-008-other-sbc-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-008-other-sbc-wiring-i2s-audio）
- 本页编号：R08-008-other-sbc-wiring-i2s-audio

## 12 个核心要点

1. 围绕「DAC 与功放使能时序」，本表聚焦 Lichee RV（D1） 的 音频接口与采集：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；无模拟输入时用 USB 声卡或 I2S MEMS 麦；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R08-008-other-sbc-wiring-i2s-audio）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-008-other-sbc-wiring-i2s-audio）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 pinctrl I2S 引脚 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-008-other-sbc-wiring-i2s-audio）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 设备树 camera 节点 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-008-other-sbc-wiring-i2s-audio） 复现向量：SPI 时钟 13965 kHz，I2C 地址 0x62。（本页 R08-008-other-sbc-wiring-i2s-audio）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；重点 pinctrl 设定 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-008-other-sbc-wiring-i2s-audio）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本表 R08-008-other-sbc-wiring-i2s-audio）。
7. 寄存器/控制器焦点：pinctrl I2S 引脚 与 /sys/class/sound；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇 R08-008-other-sbc-wiring-i2s-audio） 复现向量：分辨率 512×64，帧率目标 28 fps。（本页 R08-008-other-sbc-wiring-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 48000` 配合 `cat /proc/asound/cards`；留存 SDK 版本、参数与返回状态，便于复现「DAC 与功放使能时序」（本篇 R08-008-other-sbc-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-008-other-sbc-wiring-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先查验 /proc/asound/cards 与供电/接线，再按日志定位（本表 R08-008-other-sbc-wiring-i2s-audio）。
10. 接线/引脚约束：I2C SDA/SCL 与上拉引脚；模块示例 PWM 调光 LED（板级 PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-other-sbc-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 1851 ms，标签 50F82E。（本页 R08-008-other-sbc-wiring-i2s-audio）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-008-other-sbc-wiring-i2s-audio）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 音频接口与采集 相应的「DAC 与功放使能时序」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-008-other-sbc-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（板级 PWM 通道） | I2C SDA/SCL 与上拉引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spidev 打开失败（overlay 未启用或权限不足） |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | PWM 背光/蜂鸣器输出引脚 | CS 上拉/差分对/排线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误 arecord: audio open error（设备被占用/编号错误） |
| 无源蜂鸣器（PWM/GPIO 方波） | ADC/麦克风输入引脚 | I2C 4.7k 上拉/极性/地址 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；便于 DAC 与功放使能时序 |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 摄像头/中断输入引脚 | 供电电压/电流/功放与背光升压 | 测量点：pinctrl 配置；modetest 找不到 connector（驱动/设备树未启用） |
| 逻辑分析仪/示波器探头（DAC 与功放使能时序） | GPIO 扩展与电平转换引脚 | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 pinctrl I2S 引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | Lichee RV（D1） | DAC 与功放使能时序
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-008 verify done"

```

## 使用与核验建议

本篇面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「DAC 与功放使能时序」场景，首先锁定焦点接口 USB/以太网/HDMI 外设接口 与 arecord -D hw:0,0 -f S16_LE -r 48000，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-008-other-sbc-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-other-sbc-wiring-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-008-other-sbc-wiring-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-008-other-sbc-wiring-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-008-other-sbc-wiring-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「DAC 与功放使能时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-008-other-sbc-wiring-i2s-audio）
- 版本边界：R08-008-other-sbc-wiring-i2s-audio 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-other-sbc-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-other-sbc-wiring-i2s-audio 迁移前先核对「DAC 与功放使能时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB/以太网/HDMI 外设接口 与 arecord -D hw:0,0 -f S16_LE -r 48000），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「DAC 与功放使能时序」在 USB/以太网/HDMI 外设接口 上搭建最小复验，留存 `aplay -l` 的输出，并回读 `/sys/class/sound`（R08-008-other-sbc-wiring-i2s-audio）。
- 任务 B：以 arecord -D hw:0,0 -f S16_LE -r 48000 作交叉查验，对照 `/proc/asound/cards` 与 `Lichee RV Dock 40-pin（D1，3.3V）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-other-sbc-wiring-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-other-sbc-wiring-i2s-audio）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-008｜本篇 R08-008-other-sbc-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-008 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: DAC 与功放使能时序 | 域: 音频接口与采集 | 焦点: USB/以太网/HDMI 外设接口
# 复现向量: sclk=13965kHz addr=0x62 512x64 fps=28 rate=48000Hz arena=64KB tag=50F82E
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify R08-008 50F82E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：DAC 与功放使能时序 | 页编号 R08-008-other-sbc-wiring-i2s-audio |
| 关键寄存器/接口 | pinctrl I2S 引脚 | 读回 /sys/class/sound |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-008-other-sbc-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-other-sbc-wiring-i2s-audio |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-other-sbc-wiring-i2s-audio |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-008 快照 3｜R08-008-other-sbc-wiring-i2s-audio |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-008 快照 4｜R08-008-other-sbc-wiring-i2s-audio |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-008 快照 5｜R08-008-other-sbc-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13965 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 50F82E-A |
| 显示分辨率/帧率目标 | 512×64 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 50F82E-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 50F82E-C |
| 摄像头/采集超时 | 1851 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 50F82E-D |
| 边缘 AI 张量池 | 64 KB / 标签 50F82E | 按模型与输入尺寸估算 | 复现标签 50F82E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89c21fe60d3ecb816717883ce1c325871980928e9b3ea5f1cc6c6461d441e233 | 校验 R08-008-other-sbc-wiring-i2s-audio 的页面指纹与 R08-008 记录 |
| 向量指纹 | d506b9852faf8c4a60d0e9286197e5ae3b5129db3618c30f7e99fa8b521e3ac7 | 校验 R08-008-other-sbc-wiring-i2s-audio 的向量指纹与 R08-008 记录 |
| 参数指纹 | 99f2545e98c7b3e19be98a4257b192a9742504835b946edbd34121ff98973f6e | 校验 R08-008-other-sbc-wiring-i2s-audio 的参数指纹与 R08-008 记录 |
| 命令指纹 | 62cb8302e53e206e8b987b05db118c6a60e0f77d322024ce6144e8edcdb886ab | 校验 R08-008-other-sbc-wiring-i2s-audio 的命令指纹与 R08-008 记录 |
| 来源指纹 | 6e171b607c4226fa1c51163dea9719ba0bc6afc8fdc68040bb4156d649be5537 | 校验 R08-008-other-sbc-wiring-i2s-audio 的来源指纹与 R08-008 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-other-sbc-wiring-i2s-audio）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「DAC 与功放使能时序」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-other-sbc-wiring-009.md)
- [上一轮同类速查表 R07](./r07-other-sbc-wiring-008.md)
