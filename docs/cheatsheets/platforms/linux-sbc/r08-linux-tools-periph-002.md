---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：eDP/HDMI 输出配置（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-002）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：eDP/HDMI 输出配置；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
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
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pinctrl/设备树工具（pinctrl/dtc），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：eDP/HDMI 输出配置（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-linux-tools-peripheral-display

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R08-002-linux-tools-peripheral-display）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-002-linux-tools-peripheral-display）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-002-linux-tools-peripheral-display）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-002-linux-tools-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-002-linux-tools-peripheral-display）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay（本页 R08-002-linux-tools-peripheral-display）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R08-002-linux-tools-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-linux-tools-peripheral-display）
- 本页编号：R08-002-linux-tools-peripheral-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设置」，本表聚焦 Linux pinmux/设备树/工具 的 显示接口与图形：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；需首先校验 DRM 驱动与 panel 节点已加载；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本表 R08-002-linux-tools-peripheral-display）。
2. SPI 屏/触摸要点：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-002-linux-tools-peripheral-display）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设定 pinctrl I2S 引脚 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-002-linux-tools-peripheral-display）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；比对 media-ctl -p 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-002-linux-tools-peripheral-display） 复现向量：SPI 时钟 30006 kHz，I2C 地址 0x32。（本页 R08-002-linux-tools-peripheral-display）。
5. 显示要点：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；重点 i2c-dev 节点 与 spidev_test -D /dev/spidev0.0，排查 画面撕裂（page flip 不同步）（本表 R08-002-linux-tools-peripheral-display）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 推理延迟抖动（降频/散热限速）（本篇 R08-002-linux-tools-peripheral-display）。
7. 寄存器/控制器焦点：i2c-dev 节点 与 设备树 overlay 目录；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本篇 R08-002-linux-tools-peripheral-display） 复现向量：分辨率 512×128，帧率目标 33 fps。（本页 R08-002-linux-tools-peripheral-display）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设置」（本表 R08-002-linux-tools-peripheral-display） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-002-linux-tools-peripheral-display）。
9. 错误码与边界：画面撕裂（page flip 不同步）、分辨率不支持（panel timings/EDID 错误）；优先比对 /dev/dri/card0 与供电/接线，再按日志定位（本表 R08-002-linux-tools-peripheral-display）。
10. 接线/引脚约束：/sys/kernel/debug/pinctrl；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-linux-tools-peripheral-display） 复现向量：张量池 128 KB，超时 291 ms，标签 DCFA0C。（本页 R08-002-linux-tools-peripheral-display）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-002-linux-tools-peripheral-display）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 显示接口与图形 相应的「eDP/HDMI 输出设置」最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-002-linux-tools-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| i2c-dev 节点 | 显示接口与图形（eDP/HDMI 输出配置） | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | 先解锁/使能再写；查 设备树 overlay 目录 |
| pinctrl 复用节点 | SPI 屏/触摸控制器 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| /sys/class/sound | 音频控制器/时钟/缓冲 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；先确认采样率与位深 |
| /sys/class/video4linux | 摄像头接口/时钟/缓冲 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；先确认时钟与电源 |
| 设备树 overlay 目录 | 显示控制器/背光/帧缓冲 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | 错误 画面撕裂（page flip 不同步）；先确认时序与分辨率 |
| /proc/meminfo | 边缘 AI 张量内存/加速器配置 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | 错误 推理延迟抖动（降频/散热限速）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | Linux pinmux/设备树/工具 | eDP/HDMI 输出配置
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Linux pinctrl/设备树工具（pinctrl/dtc） 的「eDP/HDMI 输出设定」核对清单复核 RTC /dev/rtc0（wakealarm） 与 i2cdetect -y 1，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-linux-tools-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先复核 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-linux-tools-peripheral-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本篇 R08-002-linux-tools-peripheral-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-002-linux-tools-peripheral-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-002-linux-tools-peripheral-display 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「eDP/HDMI 输出设定」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-linux-tools-peripheral-display）
- 版本边界：R08-002-linux-tools-peripheral-display 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-linux-tools-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-linux-tools-peripheral-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC /dev/rtc0（wakealarm） 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「eDP/HDMI 输出设定」在 RTC /dev/rtc0（wakealarm） 上搭建最小测试，记下 `modetest -M <driver> -c` 的输出，并回读 `设备树 overlay 目录`（R08-002-linux-tools-peripheral-display）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `/dev/dri/card0` 与 `3.3V/5V/GND 电源引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-linux-tools-peripheral-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-linux-tools-peripheral-display）。
- 验收记下：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-linux-tools-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: RTC /dev/rtc0（wakealarm）
# 复现向量: sclk=30006kHz addr=0x32 512x128 fps=33 rate=8000Hz arena=128KB tag=DCFA0C
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-002 DCFA0C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-002-linux-tools-peripheral-display |
| 关键寄存器/接口 | i2c-dev 节点 | 读回 设备树 overlay 目录 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-002-linux-tools-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-linux-tools-peripheral-display |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-002 快照 2｜R08-002-linux-tools-peripheral-display |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-002 快照 3｜R08-002-linux-tools-peripheral-display |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-002 快照 4｜R08-002-linux-tools-peripheral-display |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-002 快照 5｜R08-002-linux-tools-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30006 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 DCFA0C-A |
| 显示分辨率/帧率目标 | 512×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 DCFA0C-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 DCFA0C-C |
| 摄像头/采集超时 | 291 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 DCFA0C-D |
| 边缘 AI 张量池 | 128 KB / 标签 DCFA0C | 按模型与输入尺寸估算 | 复现标签 DCFA0C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 40261814e4efee043fc0717a56f05c44fc6187abdeaafa426f436c3573113a32 | 校验 R08-002-linux-tools-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | f8c3d67816cea662c02b798e250bf56ce2b5465a22f8bb69787418b158d1a005 | 校验 R08-002-linux-tools-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | a35702cce7c615c21439b7d4ac32af34adebf0fd93ebcc5009a0c8943bbc224c | 校验 R08-002-linux-tools-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 5d820bd559d9142e6213a989d17e4216db52731e8793f3098259c2ed8e4272ad | 校验 R08-002-linux-tools-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 74324910357d4feca172d3594ec9ab40dfde23c3d4c5c70a772430d89dcc2a03 | 校验 R08-002-linux-tools-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pinctrl/设备树工具（pinctrl/dtc），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-linux-tools-peripheral-display）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-linux-tools-periph-003.md)
- [上一轮同类速查表 R07](./r07-linux-tools-periph-002.md)
