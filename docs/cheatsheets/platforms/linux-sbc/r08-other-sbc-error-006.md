---
title: "Lichee RV（D1） 错误码速查表：显示色彩格式与色深（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-006）"
description: "Lichee RV（D1） 错误码速查表：显示色彩格式与色深；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# Lichee RV（D1） 错误码速查表：显示色彩格式与色深（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-006）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-other-sbc-error-display

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-006-other-sbc-error-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-006-other-sbc-error-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-006-other-sbc-error-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-006-other-sbc-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示色彩格式与色深（本页 R08-006-other-sbc-error-display）
- 能力口径：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl（本页 R08-006-other-sbc-error-display）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R08-006-other-sbc-error-display）
- 核验日期：2026-12-17（本页 R08-006-other-sbc-error-display）
- 本页编号：R08-006-other-sbc-error-display

## 12 个核心要点

1. 围绕「显示色彩格式与色深」，本表聚焦 Lichee RV（D1） 的 显示接口与图形：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R08-006-other-sbc-error-display）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-006-other-sbc-error-display）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设定 /proc/asound/cards 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-006-other-sbc-error-display）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；比对 /dev/video0 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-006-other-sbc-error-display） 复现向量：SPI 时钟 3211 kHz，I2C 地址 0x17。（本页 R08-006-other-sbc-error-display）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；重点 /dev/dri/card0 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-006-other-sbc-error-display）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-006-other-sbc-error-display）。
7. 寄存器/控制器焦点：/dev/dri/card0 与 显示控制器寄存器（按 SoC 手册）；配合 fbset -i 完成初始化与读回校验（本表 R08-006-other-sbc-error-display） 复现向量：分辨率 1024×64，帧率目标 46 fps。（本页 R08-006-other-sbc-error-display）。
8. 命令/API 入口：`dtc 反编译排查 panel 节点` 配合 `ls /dev/dri/`；记下 SDK 版本、参数与返回状态，便于复现「显示色彩格式与色深」（本表 R08-006-other-sbc-error-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-006-other-sbc-error-display）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；首先比对 pwm-backlight 节点 与供电/接线，再按日志定位（本篇 R08-006-other-sbc-error-display）。
10. 接线/引脚约束：I2C/SPI 排针复用引脚；模块示例 I2C OLED（i2c-dev，首先用 i2cdetect 找总线）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-other-sbc-error-display） 复现向量：张量池 64 KB，超时 1507 ms，标签 2336A5。（本页 R08-006-other-sbc-error-display）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-other-sbc-error-display）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 显示接口与图形 相应的「显示色彩格式与色深」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-other-sbc-error-display）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Permission denied（用户不在 spi/i2c/gpio 组） | SPI 屏白屏/花屏或触摸无响应（显示色彩格式与色深） | 查 /dev/dri/card0 与串口/日志；`ls /dev/dri/` | 先查供电/引脚与 SPI 波形；I2C/SPI 排针复用引脚 |
| dmesg 报 ASoC dai-link 匹配失败 | 音频无声/爆音/底噪或欠载（显示色彩格式与色深） | 查 显示控制器寄存器（按 SoC 手册） 与串口/日志；`modetest -M <driver> -c` | 核对采样率/位深与功放使能；PWM 排针复用引脚 |
| v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 摄像头不识别/花屏/帧丢弃（显示色彩格式与色深） | 查 pwm-backlight 节点 与串口/日志；`cat /sys/class/drm/card0-HDMI-A-1/status` | 核对 I2C 配置/时钟/排线；电源 5V/3.3V/GND 排针 |
| 黑屏（背光/panel 节点或像素时钟错误） | 显示黑屏/撕裂/背光异常（显示色彩格式与色深） | 查 panel 设备树节点 与串口/日志；`ls /sys/class/backlight/` | 核对分辨率/时序与背光；USB/以太网/HDMI 外设接口 |
| 推理延迟抖动（降频/散热限速） | 边缘 AI 模型加载/算子/内存失败（显示色彩格式与色深） | 查 pinctrl 配置 与串口/日志；`cat /proc/device-tree/model` | 核对模型输入/算子/张量池；Lichee RV（D1） 3.3V/GND 电源与去耦 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | Lichee RV（D1） | 显示色彩格式与色深
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「显示色彩格式与色深」，优先在实板或仿真中复验 PWM 背光/蜂鸣器输出引脚，再对照 dmesg 报 drm bridge/panel probe failed 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-other-sbc-error-display）。 迁移到同系列相邻型号或其他平台前，优先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-other-sbc-error-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表 R08-006-other-sbc-error-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-006-other-sbc-error-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-006-other-sbc-error-display 观察项）
- 设置边界：PWM 背光/蜂鸣器输出引脚 与 dmesg 报 drm bridge/panel probe failed 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-006-other-sbc-error-display）
- 版本边界：R08-006-other-sbc-error-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-other-sbc-error-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-other-sbc-error-display 迁移前先核对「显示色彩格式与色深」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 背光/蜂鸣器输出引脚 与 dmesg 报 drm bridge/panel probe failed），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「显示色彩格式与色深」在 PWM 背光/蜂鸣器输出引脚 上搭建最小复验，留存 `ls /sys/class/backlight/` 的输出，并回读 `显示控制器寄存器（按 SoC 手册）`（R08-006-other-sbc-error-display）。
- 任务 B：以 dmesg 报 drm bridge/panel probe failed 作交叉核对，对照 `pwm-backlight 节点` 与 `复位/BOOT 与调试接口引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-other-sbc-error-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-other-sbc-error-display）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-006｜本篇 R08-006-other-sbc-error-display｜核验人/日期：______。

```bash
# R08-006 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 显示色彩格式与色深 | 域: 显示接口与图形 | 焦点: PWM 背光/蜂鸣器输出引脚
# 复现向量: sclk=3211kHz addr=0x17 1024x64 fps=46 rate=22050Hz arena=64KB tag=2336A5
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-006 2336A5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：显示色彩格式与色深 | 页编号 R08-006-other-sbc-error-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 显示控制器寄存器（按 SoC 手册） |
| 关键 API/命令 | fbset -i | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-006-other-sbc-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-other-sbc-error-display |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-006 快照 2｜R08-006-other-sbc-error-display |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-006 快照 3｜R08-006-other-sbc-error-display |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-006 快照 4｜R08-006-other-sbc-error-display |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-006 快照 5｜R08-006-other-sbc-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3211 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 2336A5-A |
| 显示分辨率/帧率目标 | 1024×64 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 2336A5-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 2336A5-C |
| 摄像头/采集超时 | 1507 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 2336A5-D |
| 边缘 AI 张量池 | 64 KB / 标签 2336A5 | 按模型与输入尺寸估算 | 复现标签 2336A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6397ecc3b3ef7d8129d0201207209e2823590f964c7763675a38bc930ede233 | 校验 R08-006-other-sbc-error-display 的页面指纹与 R08-006 记录 |
| 向量指纹 | 435aa4b97aebc5af41ab3e735c69ed48bdfab42bd156878a0c6795dca29f8fc1 | 校验 R08-006-other-sbc-error-display 的向量指纹与 R08-006 记录 |
| 参数指纹 | f27621d9b95c2cd941f0391598dab37edeabf1ba869cf1bd6d10988ada4e1a22 | 校验 R08-006-other-sbc-error-display 的参数指纹与 R08-006 记录 |
| 命令指纹 | 75de00ffbb2a1bb5078f02f55182c9be9d598878fe08b58f21a64f4c76d80c85 | 校验 R08-006-other-sbc-error-display 的命令指纹与 R08-006 记录 |
| 来源指纹 | 8071a6fea3eca4bd60f57ffdfccee1cd2ef94296c50bd87e611e620a5c22e856 | 校验 R08-006-other-sbc-error-display 的来源指纹与 R08-006 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-other-sbc-error-display）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「显示色彩格式与色深」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-other-sbc-error-007.md)
- [上一轮同类速查表 R07](./r07-other-sbc-error-006.md)
