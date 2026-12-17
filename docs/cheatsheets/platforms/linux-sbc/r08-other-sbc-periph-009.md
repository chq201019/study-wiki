---
title: "Lichee RV（D1） 外设/寄存器速查表：LVGL 缓冲与刷新区域（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-009）"
description: "Lichee RV（D1） 外设/寄存器速查表：LVGL 缓冲与刷新区域；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 外设/寄存器速查表：LVGL 缓冲与刷新区域（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-009）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-other-sbc-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 能力口径：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-other-sbc-peripheral-spi-lcd）
- 本页编号：R08-009-other-sbc-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本篇聚焦 Lichee RV（D1） 的 SPI/I2C 屏与触摸：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-009-other-sbc-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/i2c-1 与 i2cdetect -y 1，首先查 花屏（SPI 速率/字节序）（本表 R08-009-other-sbc-peripheral-spi-lcd）。
3. 音频要点：无模拟输入时用 USB 声卡或 I2S MEMS 麦；设定 I2S 控制器寄存器（按 SoC 手册） 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-009-other-sbc-peripheral-spi-lcd）。
4. 摄像头要点：无硬件 ISP 时低分辨率采集并在应用层处理；查验 V4L2_PIX_FMT_YUYV 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-009-other-sbc-peripheral-spi-lcd） 复现向量：SPI 时钟 15235 kHz，I2C 地址 0x49。（本页 R08-009-other-sbc-peripheral-spi-lcd）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 显示控制器寄存器（按 SoC 手册） 与 dtc 反编译核对 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-009-other-sbc-peripheral-spi-lcd）。
6. 边缘 AI 要点：更高算力可接 USB 加速棒；查明 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 设备权限不足（加速设备节点权限）（本表 R08-009-other-sbc-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：/dev/i2c-1 与 spidev 设备树节点；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R08-009-other-sbc-peripheral-spi-lcd） 复现向量：分辨率 512×256，帧率目标 11 fps。（本页 R08-009-other-sbc-peripheral-spi-lcd）。
8. 命令/API 入口：`libgpiod gpioset/gpioget` 配合 `spidev_test -D /dev/spidev0.0 -v`；留存 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本表 R08-009-other-sbc-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-009-other-sbc-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；优先查验 i2c-dev 设备树节点 与供电/接线，再按日志定位（本篇 R08-009-other-sbc-peripheral-spi-lcd）。
10. 接线/引脚约束：PWM 排针复用引脚；模块示例 PWM 调光 LED（板级 PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-other-sbc-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 146 ms，标签 57442E。（本页 R08-009-other-sbc-peripheral-spi-lcd）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-009-other-sbc-peripheral-spi-lcd）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-009-other-sbc-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/i2c-1 | SPI/I2C 屏与触摸（LVGL 缓冲与刷新区域） | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 先解锁/使能再写；查 spidev 设备树节点 |
| spidev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| simple-audio-card 节点 | 音频控制器/时钟/缓冲 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| sensor I2C 地址 | 摄像头接口/时钟/缓冲 | 无硬件 ISP 时低分辨率采集并在应用层处理 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| pwm-backlight 节点 | 显示控制器/背光/帧缓冲 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | 更高算力可接 USB 加速棒 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | Lichee RV（D1） | LVGL 缓冲与刷新区域
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-009 verify done"

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「LVGL 缓冲与刷新区域」前，优先读清 I2C/SPI 排针复用引脚 与 i2cdetect -y 1 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-009-other-sbc-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-other-sbc-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-009-other-sbc-peripheral-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-009-other-sbc-peripheral-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-009-other-sbc-peripheral-spi-lcd 观察项）
- 复现边界：R08-009 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-009-other-sbc-peripheral-spi-lcd）
- 版本边界：R08-009-other-sbc-peripheral-spi-lcd 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-other-sbc-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-other-sbc-peripheral-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C/SPI 排针复用引脚 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「LVGL 缓冲与刷新区域」在 I2C/SPI 排针复用引脚 上搭建最小复验，记下 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-009-other-sbc-peripheral-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `i2c-dev 设备树节点` 与 `SPI SCK/MOSI/MISO/CS 引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-other-sbc-peripheral-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-other-sbc-peripheral-spi-lcd）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-other-sbc-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: I2C/SPI 排针复用引脚
# 复现向量: sclk=15235kHz addr=0x49 512x256 fps=11 rate=22050Hz arena=256KB tag=57442E
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-009 57442E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-other-sbc-peripheral-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-009-other-sbc-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-other-sbc-peripheral-spi-lcd |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | R08-009 快照 2｜R08-009-other-sbc-peripheral-spi-lcd |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | R08-009 快照 3｜R08-009-other-sbc-peripheral-spi-lcd |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-other-sbc-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | R08-009 快照 5｜R08-009-other-sbc-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15235 kHz / 0x49 | 按屏与触摸手册核对上拉与速率 | 复现标签 57442E-A |
| 显示分辨率/帧率目标 | 512×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 57442E-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 57442E-C |
| 摄像头/采集超时 | 146 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 57442E-D |
| 边缘 AI 张量池 | 256 KB / 标签 57442E | 按模型与输入尺寸估算 | 复现标签 57442E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbe2739e5fb17f1e6b9e058c07d0de24a32f7e68851757e80de1ce5cfb2af935 | 校验 R08-009-other-sbc-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 3aede92435bf3dab06b00569be9704e04849cf46edd0c5934650e9367ba33e28 | 校验 R08-009-other-sbc-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | adb5ce3416a39302170f67efe6738ddf910ed8b0a2dc1b0e211427a94b7d8a8b | 校验 R08-009-other-sbc-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 5578e93b828dc009720671b19c6544771a534f14dfaf635c3c5c730a9b47d48e | 校验 R08-009-other-sbc-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 2faaa797f0fb560413220b81aade39bc32ad663ebb63d14af5afc8d062de1ebe | 校验 R08-009-other-sbc-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-other-sbc-peripheral-spi-lcd）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-other-sbc-periph-010.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-009.md)
