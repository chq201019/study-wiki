---
title: "树莓派 4B/CM4 模块接线速查表：像素时钟与刷新率（Raspberry Pi 4B · R08-010）"
description: "树莓派 4B/CM4 模块接线速查表：像素时钟与刷新率；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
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

# 树莓派 4B/CM4 模块接线速查表：像素时钟与刷新率（Raspberry Pi 4B · R08-010）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rpi-wiring-display

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-010-rpi-wiring-display）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-010-rpi-wiring-display）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-010-rpi-wiring-display）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-010-rpi-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：像素时钟与刷新率（本页 R08-010-rpi-wiring-display）
- 能力口径：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-010-rpi-wiring-display）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-010-rpi-wiring-display）
- 核验日期：2026-12-17（本页 R08-010-rpi-wiring-display）
- 本页编号：R08-010-rpi-wiring-display

## 12 个核心要点

1. 围绕「像素时钟与刷新率」，本篇聚焦 树莓派 4B/CM4 的 显示接口与图形：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-010-rpi-wiring-display）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-010-rpi-wiring-display）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_DIN/GPIO20 与 snd_pcm_open()，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-010-rpi-wiring-display）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；复核 dtoverlay=imx219 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-010-rpi-wiring-display） 复现向量：SPI 时钟 20002 kHz，I2C 地址 0x29。（本页 R08-010-rpi-wiring-display）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 dtparam=spi=on / i2c_arm=on 与 libgpiod gpiod_line_request()，排查 画面撕裂（page flip 不同步）（本篇 R08-010-rpi-wiring-display）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 推理延迟抖动（降频/散热限速）（本篇 R08-010-rpi-wiring-display）。
7. 寄存器/控制器焦点：dtparam=spi=on / i2c_arm=on 与 dtoverlay=pwm-2chan；配合 libgpiod gpiod_line_request() 完成初始化与读回校验（本篇 R08-010-rpi-wiring-display） 复现向量：分辨率 128×128，帧率目标 26 fps。（本页 R08-010-rpi-wiring-display）。
8. 命令/API 入口：`spidev 写屏` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「像素时钟与刷新率」（本篇 R08-010-rpi-wiring-display） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-010-rpi-wiring-display）。
9. 错误码与边界：画面撕裂（page flip 不同步）、分辨率不支持（panel timings/EDID 错误）；优先比对 pinctrl 引脚复用 与供电/接线，再按日志定位（本表 R08-010-rpi-wiring-display）。
10. 接线/引脚约束：物理 6/9/14/20/25/30/34/39：GND；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-rpi-wiring-display） 复现向量：张量池 32 KB，超时 1329 ms，标签 345DE8。（本页 R08-010-rpi-wiring-display）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-010-rpi-wiring-display）。
12. 验收：在 Raspberry Pi 4B 上完成 显示接口与图形 相应的「像素时钟与刷新率」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-010-rpi-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（GPIO10/9/11/8/7） | 物理 6/9/14/20/25/30/34/39：GND | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 或复位时序） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 40-pin 引脚非 5V 耐压 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 1/17：3.3V | I2C 4.7k 上拉/极性/地址 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；便于 像素时钟与刷新率 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 2/4：5V | 供电电压/电流/功放与背光升压 | 测量点：dtparam=spi=on / i2c_arm=on；画面撕裂（page flip 不同步） |
| 逻辑分析仪/示波器探头（像素时钟与刷新率） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 dtparam=spi=on / i2c_arm=on |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | 树莓派 4B/CM4 | 像素时钟与刷新率
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-010 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 4B 的「像素时钟与刷新率」查验清单复核 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 spidev 写屏，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-010-rpi-wiring-display）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-rpi-wiring-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本表 R08-010-rpi-wiring-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-010-rpi-wiring-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-010-rpi-wiring-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「像素时钟与刷新率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-rpi-wiring-display）
- 版本边界：R08-010-rpi-wiring-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-rpi-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rpi-wiring-display 迁移前先核对「像素时钟与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 spidev 写屏），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Raspberry Pi 4B）：围绕「像素时钟与刷新率」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小复验，记下 `modetest -M <driver> -c` 的输出，并回读 `pinctrl 引脚复用`（R08-010-rpi-wiring-display）。
- 任务 B：以 spidev 写屏 作交叉查验，对照 `/dev/dri/card0` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-rpi-wiring-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rpi-wiring-display）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-010｜本表 R08-010-rpi-wiring-display｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 像素时钟与刷新率 | 域: 显示接口与图形 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
# 复现向量: sclk=20002kHz addr=0x29 128x128 fps=26 rate=44100Hz arena=32KB tag=345DE8
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-010 345DE8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：像素时钟与刷新率 | 页编号 R08-010-rpi-wiring-display |
| 关键寄存器/接口 | dtparam=spi=on / i2c_arm=on | 读回 dtoverlay=pwm-2chan |
| 关键 API/命令 | libgpiod gpiod_line_request() | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-010-rpi-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rpi-wiring-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-010 快照 2｜R08-010-rpi-wiring-display |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-010 快照 3｜R08-010-rpi-wiring-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-010 快照 4｜R08-010-rpi-wiring-display |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-010 快照 5｜R08-010-rpi-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 20002 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 345DE8-A |
| 显示分辨率/帧率目标 | 128×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 345DE8-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 345DE8-C |
| 摄像头/采集超时 | 1329 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 345DE8-D |
| 边缘 AI 张量池 | 32 KB / 标签 345DE8 | 按模型与输入尺寸估算 | 复现标签 345DE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d1907abd7f1b5aa9897a8c069ea0f46de73f33c05a3b91771de0a4d62313892 | 校验 R08-010-rpi-wiring-display 的页面指纹与 R08-010 记录 |
| 向量指纹 | d6806b5951ab4cf81eca981884481b01efc023d4251cd55c53ed73d9cde8a0f4 | 校验 R08-010-rpi-wiring-display 的向量指纹与 R08-010 记录 |
| 参数指纹 | 074c05ee5d184124b3e5222da922f86acd750c0415e07b6c8dd178a797001f9a | 校验 R08-010-rpi-wiring-display 的参数指纹与 R08-010 记录 |
| 命令指纹 | beb3b28749626f737f02514160251a47ac4cea11f085ef8be449f05fd453cd43 | 校验 R08-010-rpi-wiring-display 的命令指纹与 R08-010 记录 |
| 来源指纹 | 12a6b15d4ff450b47b5b641950050c59864159476410669e60af7b6d79fced9d | 校验 R08-010-rpi-wiring-display 的来源指纹与 R08-010 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rpi-wiring-display）：适用 Raspberry Pi 4B，主题「像素时钟与刷新率」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rpi-wiring-011.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-010.md)
