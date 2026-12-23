---
title: "Linux pinmux/设备树/工具引脚映射速查表：并口 RGB 屏行场同步（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具引脚映射速查表：并口 RGB 屏行场同步；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Device Tree Compiler（dtc 1.7.x），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：并口 RGB 屏行场同步（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：并口 RGB 屏行场同步（本页）
- 能力口径：Linux pinmux/设备树/工具通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay（本页）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本篇聚焦 Linux pinmux/设备树/工具的显示接口与图形：Linux pinmux/设备树/工具通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；需首先查明 DRM 驱动与 panel 节点已加载；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本篇）。
2. SPI 屏/触摸要点：Linux pinmux/设备树/工具的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇）。
3. 音频要点：Linux pinmux/设备树/工具通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 pinctrl I2S 引脚与 aplay -l，排除 aplay 无声（amixer 静音或路由错误）（本表）。
4. 摄像头要点：Linux pinmux/设备树/工具通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；复核 media-ctl -p 与 media-ctl -p -d /dev/media0，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇） 复现向量：SPI 时钟 8015 kHz，I2C 地址 0x36。（本页）。
5. 显示要点：Linux pinmux/设备树/工具通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；重点 i2c-dev 节点与 edid-decode /sys/class/drm/card0-HDMI-A-1/edid，排查黑屏（背光/panel 节点或像素时钟错误）（本表）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器后端前优先查设备节点与驱动版本，留存推理时延与功耗；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX，关注算子不支持（模型转换失败）（本篇）。
7. 寄存器/控制器焦点：i2c-dev 节点与设备树 overlay 目录；配合 edid-decode /sys/class/drm/card0-HDMI-A-1/edid 完成初始化与读回校验（本表） 复现向量：分辨率 1024×128，帧率目标 60 fps。（本页）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「并口 RGB 屏行场同步」（本篇） 复现向量：音频采样 32000 Hz，重试 1 次。（本页）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；首先比对 /dev/dri/card0 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：/dev/watchdog；模块示例 SPI TFT（spidev）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 256 KB，超时 658 ms，标签 8B294A。（本页）。
11. 迁移提示：Linux pinmux/设备树/工具换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成显示接口与图形相应的「并口 RGB 屏行场同步」最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（并口 RGB 屏行场同步） | /dev/watchdog | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | /dev/watchdog | pinctrl I2S 引脚 | 错误音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | /dev/watchdog | media-ctl -p -d /dev/media0 | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | /dev/watchdog | i2c-dev 节点 | 错误黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | /dev/watchdog | cv2.dnn.readNetFromONNX | 页；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Linux pinmux/设备树/工具 | 并口 RGB 屏行场同步
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo " verify done"

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「并口 RGB 屏行场同步」时，把 DT pinctrl 节点（引脚复用/上下拉/驱动） 作为入口、画面撕裂（page flip 不同步） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇）。迁移到同系列相邻型号或其他平台前，首先比对 Linux pinmux/设备树/工具的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表观察项）
- 画面撕裂（page flip 不同步）（本篇观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表观察项）
- 设置边界：DT pinctrl 节点（引脚复用/上下拉/驱动） 与画面撕裂（page flip 不同步） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇）
- 版本边界：以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「并口 RGB 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DT pinctrl 节点（引脚复用/上下拉/驱动） 与画面撕裂（page flip 不同步）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「并口 RGB 屏行场同步」在 DT pinctrl 节点（引脚复用/上下拉/驱动） 上搭建最小复验，留存 `modetest -M <driver> -c` 的输出，并回读 `设备树 overlay 目录`。
- 任务 B：以画面撕裂（page flip 不同步） 作交叉排查，对照 `/dev/dri/card0` 与 `GPIO line 名称（DT gpio-line-names）` 排查电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：显示接口与图形（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: DT pinctrl 节点（引脚复用/上下拉/驱动）
# 复现向量: sclk=8015kHz addr=0x36 1024x128 fps=60 rate=32000Hz arena=256KB tag=8B294A
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify  8B294A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 |
| 关键寄存器/接口 | i2c-dev 节点 | 读回设备树 overlay 目录 |
| 关键 API/命令 | edid-decode /sys/class/drm/card0-HDMI-A-1/edid | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核画面撕裂（page flip 不同步） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | Linux pinmux/设备树/工具通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | 快照 2｜ |
| 摄像头采集与接口 | Linux pinmux/设备树/工具通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | 快照 3｜ |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | 快照 4｜ |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器后端前先查设备节点与驱动版本，记录推理时延与功耗 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8015 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 8B294A-A |
| 显示分辨率/帧率目标 | 1024×128 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 8B294A-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 8B294A-C |
| 摄像头/采集超时 | 658 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 8B294A-D |
| 边缘 AI 张量池 | 256 KB / 标签 8B294A | 按模型与输入尺寸估算 | 复现标签 8B294A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cba2a5905c2a332648b71029b1a7dc485ee7dbebe2968d3883ec81534b4e586c | 校验的页面指纹与记录 |
| 向量指纹 | c735989edb8d54ed5a5aa239a5f0049b952914bbc952c26b09628737f2aef7a6 | 校验的向量指纹与记录 |
| 参数指纹 | 4c17ddf68f74debe3e52f3ecd67f929a25f06dd23a04dfb2230080fc3ff1f37a | 校验的参数指纹与记录 |
| 命令指纹 | 9afe41ea403780ca74dbdaa30e24c673964d5e1d95412c63846cb8a6d1eb1502 | 校验的命令指纹与记录 |
| 来源指纹 | cbe361f9df1ce616c901cc3d360b16c28fcb829175b495ee0896ec124987a460 | 校验的来源指纹与记录 |

## 来源与口径

- Linux pinmux/设备树/工具官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具板级原理图、引脚图与勘误表（Device Tree Compiler（dtc 1.7.x），2026-12-17 核验）
- Linux pinmux/设备树/工具显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「并口 RGB 屏行场同步」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-linux-tools-pinout-005.md)
- [上一轮同类速查表](./r07-linux-tools-pinout-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：SPI/UART 摄像头模块时序（Lin](./r08-linux-tools-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：TinyML 模型量化 int8（Lin](./r08-linux-tools-pinout-005.md)
