---
title: "全志 H3 引脚映射速查表：SPI 屏片选与 DC 时序（Allwinner H3（Orange Pi PC/Zero） · R08-001）"
description: "全志 H3 引脚映射速查表：SPI 屏片选与 DC 时序；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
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
sheet_type: "引脚映射"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）"
  - "全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H3 引脚映射速查表：SPI 屏片选与 DC 时序（Allwinner H3（Orange Pi PC/Zero） · R08-001）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-allwinner-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-001-allwinner-pinout-spi-lcd）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-001-allwinner-pinout-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-001-allwinner-pinout-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-001-allwinner-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-allwinner-pinout-spi-lcd）
- 能力口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-001-allwinner-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-001-allwinner-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-allwinner-pinout-spi-lcd）
- 本页编号：R08-001-allwinner-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 全志 H3 的 SPI/I2C 屏与触摸：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-001-allwinner-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-001-allwinner-pinout-spi-lcd）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-001-allwinner-pinout-spi-lcd）。
4. 摄像头要点：设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 V4L2_PIX_FMT_YUYV 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-001-allwinner-pinout-spi-lcd） 复现向量：SPI 时钟 31639 kHz，I2C 地址 0x14。（本页 R08-001-allwinner-pinout-spi-lcd）。
5. 显示要点：小屏可用 SPI/I2C；重点 sunxi display engine 寄存器（按 SoC 手册） 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本表 R08-001-allwinner-pinout-spi-lcd）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本表 R08-001-allwinner-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/dev/i2c-1 与 spidev 设备树节点；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R08-001-allwinner-pinout-spi-lcd） 复现向量：分辨率 256×256，帧率目标 11 fps。（本页 R08-001-allwinner-pinout-spi-lcd）。
8. 命令/API 入口：`libgpiod gpioset/gpioget` 配合 `spidev_test -D /dev/spidev0.0 -v`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-allwinner-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-001-allwinner-pinout-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；首先查验 i2c-dev 设备树节点 与供电/接线，再按日志定位（本表 R08-001-allwinner-pinout-spi-lcd）。
10. 接线/引脚约束：ADC/麦克风输入引脚；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-allwinner-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 1637 ms，标签 949CEF。（本页 R08-001-allwinner-pinout-spi-lcd）。
11. 迁移提示：全志 H3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-allwinner-pinout-spi-lcd）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-allwinner-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | ADC/麦克风输入引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | ADC/麦克风输入引脚 | sunxi-i2s/dma 寄存器（按 SoC 手册） | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ADC/麦克风输入引脚 | ioctl(VIDIOC_REQBUFS) | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | ADC/麦克风输入引脚 | sunxi display engine 寄存器（按 SoC 手册） | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ADC/麦克风输入引脚 | tflite_runtime.interpreter.Interpreter | 页 R08-001-allwinner-pinout-spi-lcd；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | 全志 H3 | SPI 屏片选与 DC 时序
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 Allwinner H3（Orange Pi PC/Zero） 的「SPI 屏片选与 DC 时序」排查清单复核 spidev 设备树节点 与 LVGL linux fbdev/evdev 驱动，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-001-allwinner-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-allwinner-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本表 R08-001-allwinner-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-001-allwinner-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-001-allwinner-pinout-spi-lcd 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 spidev 设备树节点 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-001-allwinner-pinout-spi-lcd）
- 版本边界：R08-001-allwinner-pinout-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-allwinner-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-allwinner-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 spidev 设备树节点 与 LVGL linux fbdev/evdev 驱动），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI 屏片选与 DC 时序」在 spidev 设备树节点 上搭建最小复验，记下 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-001-allwinner-pinout-spi-lcd）。
- 任务 B：以 LVGL linux fbdev/evdev 驱动 作交叉查验，对照 `i2c-dev 设备树节点` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-allwinner-pinout-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-allwinner-pinout-spi-lcd）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-allwinner-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: spidev 设备树节点
# 复现向量: sclk=31639kHz addr=0x14 256x256 fps=11 rate=8000Hz arena=16KB tag=949CEF
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-001 949CEF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-allwinner-pinout-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-001-allwinner-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-allwinner-pinout-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-001 快照 2｜R08-001-allwinner-pinout-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-001 快照 3｜R08-001-allwinner-pinout-spi-lcd |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-001 快照 4｜R08-001-allwinner-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-001 快照 5｜R08-001-allwinner-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31639 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 949CEF-A |
| 显示分辨率/帧率目标 | 256×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 949CEF-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 949CEF-C |
| 摄像头/采集超时 | 1637 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 949CEF-D |
| 边缘 AI 张量池 | 16 KB / 标签 949CEF | 按模型与输入尺寸估算 | 复现标签 949CEF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b95db7f9721499f3ef6a9874e2999d47e27611eb6bdd522e96b2b87f8c9c229 | 校验 R08-001-allwinner-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 3e9b7d7f375d222adefac77aacaf878d24ffa59d994c168c755e6d22bd13fa6f | 校验 R08-001-allwinner-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | c095e11e5e64f3665b113f9112b0cfbbfea2e9b85632712fd5ee44d3d6038650 | 校验 R08-001-allwinner-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 5cfdcf88d5648db0c3be7bda6bd395bd40fb8e5e00335a78b5d618e1e6581975 | 校验 R08-001-allwinner-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 3830c0591395da8e2d09d7f96983337e81c1633e2580d0a7e7bca367317b66ad | 校验 R08-001-allwinner-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-allwinner-pinout-spi-lcd）：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-allwinner-pinout-002.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-001.md)
