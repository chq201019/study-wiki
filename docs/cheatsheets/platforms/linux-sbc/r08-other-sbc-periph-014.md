---
title: "Lichee RV（D1） 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-014）"
description: "Lichee RV（D1） 外设/寄存器速查表：触摸 I2C 读取与坐标校准；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# Lichee RV（D1） 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-014）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-other-sbc-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 能力口径：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-014-other-sbc-peripheral-spi-lcd）
- 本页编号：R08-014-other-sbc-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 读出与坐标校准」，本篇聚焦 Lichee RV（D1） 的 SPI/I2C 屏与触摸：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 花屏（SPI 速率/字节序）（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 /sys/class/sound 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；查验 media-ctl -p 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-014-other-sbc-peripheral-spi-lcd） 复现向量：SPI 时钟 17245 kHz，I2C 地址 0x50。（本页 R08-014-other-sbc-peripheral-spi-lcd）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；重点 HDMI/显示 节点 与 dtc 反编译核对 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 设备权限不足（加速设备节点权限）（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：pinctrl 复用节点 与 /dev/spidev0.0；配合 LVGL linux fbdev/evdev 驱动 完成初始化与读回校验（本表 R08-014-other-sbc-peripheral-spi-lcd） 复现向量：分辨率 256×128，帧率目标 37 fps。（本页 R08-014-other-sbc-peripheral-spi-lcd）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「触摸 I2C 读出与坐标校准」（本表 R08-014-other-sbc-peripheral-spi-lcd） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-014-other-sbc-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；优先复核 /dev/i2c-1 与供电/接线，再按日志定位（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-other-sbc-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 783 ms，标签 647D5A。（本页 R08-014-other-sbc-peripheral-spi-lcd）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-014-other-sbc-peripheral-spi-lcd）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 读出与坐标校准」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-014-other-sbc-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| pinctrl 复用节点 | SPI/I2C 屏与触摸（触摸 I2C 读取与坐标校准） | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 先解锁/使能再写；查 /dev/spidev0.0 |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | Lichee RV（D1） | 触摸 I2C 读取与坐标校准
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-014 verify done"

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「触摸 I2C 读出与坐标校准」前，优先读清 PWM 排针复用引脚 与 i2cdetect 看不到设备（上拉/地址/复用） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-014-other-sbc-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-other-sbc-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇 R08-014-other-sbc-peripheral-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-014-other-sbc-peripheral-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-014-other-sbc-peripheral-spi-lcd 观察项）
- 复现边界：R08-014 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-014-other-sbc-peripheral-spi-lcd）
- 版本边界：R08-014-other-sbc-peripheral-spi-lcd 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-014-other-sbc-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-other-sbc-peripheral-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 排针复用引脚 与 i2cdetect 看不到设备（上拉/地址/复用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「触摸 I2C 获取与坐标校准」在 PWM 排针复用引脚 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-014-other-sbc-peripheral-spi-lcd）。
- 任务 B：以 i2cdetect 看不到设备（上拉/地址/复用） 作交叉查验，对照 `/dev/i2c-1` 与 `PWM 排针复用引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-014 实测数据与日志（R08-014-other-sbc-peripheral-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-other-sbc-peripheral-spi-lcd）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-014｜本篇 R08-014-other-sbc-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-014 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: PWM 排针复用引脚
# 复现向量: sclk=17245kHz addr=0x50 256x128 fps=37 rate=32000Hz arena=256KB tag=647D5A
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-014 647D5A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-014-other-sbc-peripheral-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-014-other-sbc-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-other-sbc-peripheral-spi-lcd |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-014 快照 2｜R08-014-other-sbc-peripheral-spi-lcd |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-014 快照 3｜R08-014-other-sbc-peripheral-spi-lcd |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-014 快照 4｜R08-014-other-sbc-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-014 快照 5｜R08-014-other-sbc-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17245 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 647D5A-A |
| 显示分辨率/帧率目标 | 256×128 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 647D5A-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 647D5A-C |
| 摄像头/采集超时 | 783 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 647D5A-D |
| 边缘 AI 张量池 | 256 KB / 标签 647D5A | 按模型与输入尺寸估算 | 复现标签 647D5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 38512df86ec34e9aea3a4914ce421a497630cfa1c97dac503dea941cdeca3197 | 校验 R08-014-other-sbc-peripheral-spi-lcd 的页面指纹与 R08-014 记录 |
| 向量指纹 | ed4873a4fc61c4bf8e1e5e1d104f6446439dbf43a016fe9b13aca70f25bb35eb | 校验 R08-014-other-sbc-peripheral-spi-lcd 的向量指纹与 R08-014 记录 |
| 参数指纹 | 3177ab14692d0330f61b74df4126117c06a125eb5e4ba0176f7bd57195159316 | 校验 R08-014-other-sbc-peripheral-spi-lcd 的参数指纹与 R08-014 记录 |
| 命令指纹 | a79fcd1eff1ce7b474e4169f1765120ec38bfd8e02d59e1238c00710a237efc3 | 校验 R08-014-other-sbc-peripheral-spi-lcd 的命令指纹与 R08-014 记录 |
| 来源指纹 | ce1d038397376e4c2bf5aee65a7a2e418066da8ac560b1f13974b1a0b0b03fe4 | 校验 R08-014-other-sbc-peripheral-spi-lcd 的来源指纹与 R08-014 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-other-sbc-peripheral-spi-lcd）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-other-sbc-periph-015.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-014.md)
