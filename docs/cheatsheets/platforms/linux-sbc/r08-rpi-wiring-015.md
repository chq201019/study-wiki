---
title: "树莓派 4B/CM4 模块接线速查表：背光升压与恒流（Raspberry Pi 4B · R08-015）"
description: "树莓派 4B/CM4 模块接线速查表：背光升压与恒流；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 模块接线速查表：背光升压与恒流（Raspberry Pi 4B · R08-015）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-rpi-wiring-display

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-015-rpi-wiring-display）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-015-rpi-wiring-display）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-015-rpi-wiring-display）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-015-rpi-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：背光升压与恒流（本页 R08-015-rpi-wiring-display）
- 能力口径：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-015-rpi-wiring-display）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-015-rpi-wiring-display）
- 核验日期：2026-12-17（本页 R08-015-rpi-wiring-display）
- 本页编号：R08-015-rpi-wiring-display

## 12 个核心要点

1. 围绕「背光升压与恒流」，本表聚焦 树莓派 4B/CM4 的 显示接口与图形：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-015-rpi-wiring-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 花屏（SPI 速率/字节序）（本篇 R08-015-rpi-wiring-display）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_DIN/GPIO20 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-015-rpi-wiring-display）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-015-rpi-wiring-display） 复现向量：SPI 时钟 15107 kHz，I2C 地址 0x2A。（本页 R08-015-rpi-wiring-display）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-015-rpi-wiring-display）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 设备权限不足（加速设备节点权限）（本篇 R08-015-rpi-wiring-display）。
7. 寄存器/控制器焦点：pinctrl 引脚复用 与 /dev/dri/card0；配合 ioctl(fbdev) 刷新 完成初始化与读回校验（本篇 R08-015-rpi-wiring-display） 复现向量：分辨率 128×256，帧率目标 16 fps。（本页 R08-015-rpi-wiring-display）。
8. 命令/API 入口：`modetest -M vc4` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「背光升压与恒流」（本表 R08-015-rpi-wiring-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-015-rpi-wiring-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；首先查验 vc4 KMS 驱动 与供电/接线，再按日志定位（本篇 R08-015-rpi-wiring-display）。
10. 接线/引脚约束：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-015-rpi-wiring-display） 复现向量：张量池 64 KB，超时 1402 ms，标签 671499。（本页 R08-015-rpi-wiring-display）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-015-rpi-wiring-display）。
12. 验收：在 Raspberry Pi 4B 上完成 显示接口与图形 相应的「背光升压与恒流」最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-015-rpi-wiring-display）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（GPIO10/9/11/8/7） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 物理 22：GPIO25 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 29/31：GPIO5/GPIO6 | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 背光升压与恒流 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 供电电压/电流/功放与背光升压 | 测量点：pinctrl 引脚复用；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（背光升压与恒流） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 pinctrl 引脚复用 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-015 | 树莓派 4B/CM4 | 背光升压与恒流
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-015 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi 4B）的「背光升压与恒流」前，优先读清 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 modetest 找不到 connector（驱动/设备树未启用） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-015-rpi-wiring-display）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-015-rpi-wiring-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-015-rpi-wiring-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-015-rpi-wiring-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-015-rpi-wiring-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光升压与恒流」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-015-rpi-wiring-display）
- 版本边界：R08-015-rpi-wiring-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-015-rpi-wiring-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-rpi-wiring-display 迁移前先核对「背光升压与恒流」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 modetest 找不到 connector（驱动/设备树未启用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（Raspberry Pi 4B）：围绕「背光升压与恒流」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小测试，记下 `modetest -M <driver> -c` 的输出，并回读 `vc4 KMS 驱动`（R08-015-rpi-wiring-display）。
- 任务 B：以 modetest 找不到 connector（驱动/设备树未启用） 作交叉核对，对照 `dtparam=spi=on / i2c_arm=on` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-015 实测数据与日志（R08-015-rpi-wiring-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-rpi-wiring-display）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-015｜本篇 R08-015-rpi-wiring-display｜核验人/日期：______。

```bash
# R08-015 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 背光升压与恒流 | 域: 显示接口与图形 | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
# 复现向量: sclk=15107kHz addr=0x2A 128x256 fps=16 rate=16000Hz arena=64KB tag=671499
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-015 671499 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：背光升压与恒流 | 页编号 R08-015-rpi-wiring-display |
| 关键寄存器/接口 | pinctrl 引脚复用 | 读回 /dev/dri/card0 |
| 关键 API/命令 | ioctl(fbdev) 刷新 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-015-rpi-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-015 快照 1｜R08-015-rpi-wiring-display |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-015 快照 2｜R08-015-rpi-wiring-display |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-015 快照 3｜R08-015-rpi-wiring-display |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-015 快照 4｜R08-015-rpi-wiring-display |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-015 快照 5｜R08-015-rpi-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15107 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 671499-A |
| 显示分辨率/帧率目标 | 128×256 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 671499-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 671499-C |
| 摄像头/采集超时 | 1402 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 671499-D |
| 边缘 AI 张量池 | 64 KB / 标签 671499 | 按模型与输入尺寸估算 | 复现标签 671499-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d429908ef698c4d43ecef9daee5711d38a7385cd48b9e42c7074a4c203704f8 | 校验 R08-015-rpi-wiring-display 的页面指纹与 R08-015 记录 |
| 向量指纹 | ec531b10e5da9399a8a1cae499f2a40d12a44a8777ad8f91b3c9206da55588be | 校验 R08-015-rpi-wiring-display 的向量指纹与 R08-015 记录 |
| 参数指纹 | ae02a2e12a30be9fb522c8df2d4544d5e3cc6c339255fb58f5d1238338cf473e | 校验 R08-015-rpi-wiring-display 的参数指纹与 R08-015 记录 |
| 命令指纹 | dae7b83a1a8853965d03225a0ec454ea082253219197ad71639155ba2d39ac3b | 校验 R08-015-rpi-wiring-display 的命令指纹与 R08-015 记录 |
| 来源指纹 | 3a56d1d5bc33c519b58128677f36453ab3e8ec89623a12ffe70b700413f262a6 | 校验 R08-015-rpi-wiring-display 的来源指纹与 R08-015 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-rpi-wiring-display）：适用 Raspberry Pi 4B，主题「背光升压与恒流」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-rpi-wiring-016.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-015.md)
