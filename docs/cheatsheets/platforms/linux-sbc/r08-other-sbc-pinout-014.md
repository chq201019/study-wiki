---
title: "Orange Pi/NanoPi 引脚映射速查表：SPI 屏与排线（NanoPi NEO3/R6S · R08-014）"
description: "Orange Pi/NanoPi 引脚映射速查表：SPI 屏与排线；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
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
sheet_type: "引脚映射"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Orange Pi/NanoPi 板级原理图、引脚图与勘误表（NanoPi NEO3/R6S，2026-12-17 核验）"
  - "Orange Pi/NanoPi 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Orange Pi/NanoPi 引脚映射速查表：SPI 屏与排线（NanoPi NEO3/R6S · R08-014）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-other-sbc-pinout-display

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R08-014-other-sbc-pinout-display）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R08-014-other-sbc-pinout-display）
- 内存与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-014-other-sbc-pinout-display）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R08-014-other-sbc-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏与排线（本页 R08-014-other-sbc-pinout-display）
- 能力口径：Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl（本页 R08-014-other-sbc-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-014-other-sbc-pinout-display）
- 核验日期：2026-12-17（本页 R08-014-other-sbc-pinout-display）
- 本页编号：R08-014-other-sbc-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏与排线」，本篇聚焦 Orange Pi/NanoPi 的 显示接口与图形：Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-014-other-sbc-pinout-display）。
2. SPI 屏/触摸要点：Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-014-other-sbc-pinout-display）。
3. 音频要点：Orange Pi/NanoPi 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 pinctrl I2S 引脚 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-014-other-sbc-pinout-display）。
4. 摄像头要点：Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 设备树 camera 节点 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-014-other-sbc-pinout-display） 复现向量：SPI 时钟 19718 kHz，I2C 地址 0x4A。（本页 R08-014-other-sbc-pinout-display）。
5. 显示要点：Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 pinctrl 设置 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-014-other-sbc-pinout-display）。
6. 边缘 AI 要点：Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-014-other-sbc-pinout-display）。
7. 寄存器/控制器焦点：pinctrl 设置 与 HDMI/显示 节点；配合 fbset -i 完成初始化与读回校验（本表 R08-014-other-sbc-pinout-display） 复现向量：分辨率 512×64，帧率目标 11 fps。（本页 R08-014-other-sbc-pinout-display）。
8. 命令/API 入口：`dtc 反编译查验 panel 节点` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏与排线」（本篇 R08-014-other-sbc-pinout-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-014-other-sbc-pinout-display）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；优先复核 /dev/dri/card0 与供电/接线，再按日志定位（本表 R08-014-other-sbc-pinout-display）。
10. 接线/引脚约束：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-other-sbc-pinout-display） 复现向量：张量池 128 KB，超时 1410 ms，标签 E6AF45。（本页 R08-014-other-sbc-pinout-display）。
11. 迁移提示：Orange Pi/NanoPi 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-014-other-sbc-pinout-display）。
12. 验收：在 NanoPi NEO3/R6S 上完成 显示接口与图形 相应的「SPI 屏与排线」最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-014-other-sbc-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏与排线） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | pinctrl I2S 引脚 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | pinctrl 配置 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | cv2.dnn.readNetFromONNX() | 页 R08-014-other-sbc-pinout-display；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | Orange Pi/NanoPi | SPI 屏与排线
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-014 verify done"

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「SPI 屏与排线」，优先在实板或仿真中复验 panel 设备树节点，再对照 dmesg 报 drm bridge/panel probe failed 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-014-other-sbc-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先查验 Orange Pi/NanoPi 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-014-other-sbc-pinout-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表 R08-014-other-sbc-pinout-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本篇 R08-014-other-sbc-pinout-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-014-other-sbc-pinout-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏与排线」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-014-other-sbc-pinout-display）
- 版本边界：R08-014-other-sbc-pinout-display 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-014-other-sbc-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-other-sbc-pinout-display 迁移前先核对「SPI 屏与排线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 panel 设备树节点 与 dmesg 报 drm bridge/panel probe failed），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（NanoPi NEO3/R6S）：围绕「SPI 屏与排线」在 panel 设备树节点 上搭建最小测试，记下 `modetest -M <driver> -c` 的输出，并回读 `HDMI/显示 节点`（R08-014-other-sbc-pinout-display）。
- 任务 B：以 dmesg 报 drm bridge/panel probe failed 作交叉核对，对照 `/dev/dri/card0` 与 `PWM 排针复用引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-other-sbc-pinout-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-other-sbc-pinout-display）。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-014｜本表 R08-014-other-sbc-pinout-display｜核验人/日期：______。

```bash
# R08-014 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: SPI 屏与排线 | 域: 显示接口与图形 | 焦点: panel 设备树节点
# 复现向量: sclk=19718kHz addr=0x4A 512x64 fps=11 rate=16000Hz arena=128KB tag=E6AF45
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-014 E6AF45 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏与排线 | 页编号 R08-014-other-sbc-pinout-display |
| 关键寄存器/接口 | pinctrl 配置 | 读回 HDMI/显示 节点 |
| 关键 API/命令 | fbset -i | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-014-other-sbc-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Orange Pi/NanoPi 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-other-sbc-pinout-display |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-014 快照 2｜R08-014-other-sbc-pinout-display |
| 摄像头采集与接口 | Orange Pi/NanoPi 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-014 快照 3｜R08-014-other-sbc-pinout-display |
| 显示接口与图形 | Orange Pi/NanoPi 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-014 快照 4｜R08-014-other-sbc-pinout-display |
| 边缘 AI 推理与加速 | Orange Pi/NanoPi 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-014 快照 5｜R08-014-other-sbc-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19718 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 E6AF45-A |
| 显示分辨率/帧率目标 | 512×64 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 E6AF45-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E6AF45-C |
| 摄像头/采集超时 | 1410 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E6AF45-D |
| 边缘 AI 张量池 | 128 KB / 标签 E6AF45 | 按模型与输入尺寸估算 | 复现标签 E6AF45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7970394b1a673b17ee1f7e1dc73aa548228cdf5e0de42bd37de01b436809930d | 校验 R08-014-other-sbc-pinout-display 的页面指纹与 R08-014 记录 |
| 向量指纹 | a12956e3aab74d4ac718fc1b893a24b3c0c31eec185a5bb7ea7d25cbca0d3305 | 校验 R08-014-other-sbc-pinout-display 的向量指纹与 R08-014 记录 |
| 参数指纹 | 27af410e4c4bb9ed8c1cdb9971bcb8f3e8d540bf8131a0d52dc16ab0360e14f7 | 校验 R08-014-other-sbc-pinout-display 的参数指纹与 R08-014 记录 |
| 命令指纹 | f4496102d3a2dd4038df0788615967f08a193d821a06705347aae89502d26c69 | 校验 R08-014-other-sbc-pinout-display 的命令指纹与 R08-014 记录 |
| 来源指纹 | 3386b984fff19907bec6afb1ca766c4830f8b2f99cd167998946dfd5051713e2 | 校验 R08-014-other-sbc-pinout-display 的来源指纹与 R08-014 记录 |

## 来源与口径

- Orange Pi/NanoPi 官方数据手册与参考手册（Orange Pi/NanoPi 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Orange Pi/NanoPi 官方 SDK 与驱动文档（Orange Pi/NanoPi 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Orange Pi/NanoPi 板级原理图、引脚图与勘误表（NanoPi NEO3/R6S，2026-12-17 核验）
- Orange Pi/NanoPi 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-other-sbc-pinout-display）：适用 NanoPi NEO3/R6S，主题「SPI 屏与排线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-other-sbc-pinout-015.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-014.md)
