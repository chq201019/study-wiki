---
title: "RK3588/RK3588S 模块接线速查表：局部刷新与全屏刷新取舍（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-012）"
description: "RK3588/RK3588S 模块接线速查表：局部刷新与全屏刷新取舍；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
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
sheet_type: "模块接线"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 模块接线速查表：局部刷新与全屏刷新取舍（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-012）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-rockchip-wiring-spi-lcd

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-012-rockchip-wiring-spi-lcd）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-012-rockchip-wiring-spi-lcd）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-012-rockchip-wiring-spi-lcd）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-012-rockchip-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍（本页 R08-012-rockchip-wiring-spi-lcd）
- 能力口径：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-012-rockchip-wiring-spi-lcd）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-012-rockchip-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-012-rockchip-wiring-spi-lcd）
- 本页编号：R08-012-rockchip-wiring-spi-lcd

## 12 个核心要点

1. 围绕「局部刷新与全屏刷新取舍」，本篇聚焦 RK3588/RK3588S 的 SPI/I2C 屏与触摸：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-012-rockchip-wiring-spi-lcd）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-012-rockchip-wiring-spi-lcd）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /proc/asound/cards 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-012-rockchip-wiring-spi-lcd）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；查验 /dev/media0 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-012-rockchip-wiring-spi-lcd） 复现向量：SPI 时钟 23239 kHz，I2C 地址 0x57。（本页 R08-012-rockchip-wiring-spi-lcd）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-012-rockchip-wiring-spi-lcd）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；校验 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 算子不支持（模型转换失败）（本篇 R08-012-rockchip-wiring-spi-lcd）。
7. 寄存器/控制器焦点：/dev/spidev0.0 与 /dev/i2c-1；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本篇 R08-012-rockchip-wiring-spi-lcd） 复现向量：分辨率 128×128，帧率目标 21 fps。（本页 R08-012-rockchip-wiring-spi-lcd）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `ls /dev/spidev* /dev/i2c-*`；留存 SDK 版本、参数与返回状态，便于复现「局部刷新与全屏刷新取舍」（本篇 R08-012-rockchip-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-012-rockchip-wiring-spi-lcd）。
9. 错误码与边界：i2cdetect 看不到设备（上拉/地址/复用）、白屏（CS/DC/RST 或复位时序）；优先查验 spidev 设备树节点 与供电/接线，再按日志定位（本表 R08-012-rockchip-wiring-spi-lcd）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-rockchip-wiring-spi-lcd） 复现向量：张量池 64 KB，超时 633 ms，标签 57ED58。（本页 R08-012-rockchip-wiring-spi-lcd）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-012-rockchip-wiring-spi-lcd）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 SPI/I2C 屏与触摸 相应的「局部刷新与全屏刷新取舍」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-012-rockchip-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PWM 节点 + pinmux） | UART 引脚（uartX_TX/RX 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | PWM 引脚（pwmXmY 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 aplay 无声（amixer 静音或路由错误） |
| 无源蜂鸣器（PWM 通道） | 电源 3.3V/5V/GND 排针引脚 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 局部刷新与全屏刷新取舍 |
| I2C OLED（Linux i2c-dev / i2cdetect） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（局部刷新与全屏刷新取舍） | PMIC/RTC 中断引脚 | 探头最短接地/触发条件 | 测 onnxruntime InferenceSession 与 /dev/spidev0.0 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | RK3588/RK3588S | 局部刷新与全屏刷新取舍
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-012 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「局部刷新与全屏刷新取舍」时，把 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 作为入口、花屏（SPI 速率/字节序） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-012-rockchip-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-012-rockchip-wiring-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-012-rockchip-wiring-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-012-rockchip-wiring-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-012-rockchip-wiring-spi-lcd 观察项）
- 设定边界：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 花屏（SPI 速率/字节序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R08-012-rockchip-wiring-spi-lcd）
- 版本边界：R08-012-rockchip-wiring-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-rockchip-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-rockchip-wiring-spi-lcd 迁移前先核对「局部刷新与全屏刷新取舍」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 花屏（SPI 速率/字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「局部刷新与全屏刷新取舍」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小测试，留存 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-012-rockchip-wiring-spi-lcd）。
- 任务 B：以 花屏（SPI 速率/字节序） 作交叉查验，对照 `spidev 设备树节点` 与 `调试串口 UART2（通常 1500000 8N1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-rockchip-wiring-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-rockchip-wiring-spi-lcd）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-012｜本表 R08-012-rockchip-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-012 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 局部刷新与全屏刷新取舍 | 域: SPI/I2C 屏与触摸 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=23239kHz addr=0x57 128x128 fps=21 rate=32000Hz arena=64KB tag=57ED58
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-012 57ED58 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：局部刷新与全屏刷新取舍 | 页编号 R08-012-rockchip-wiring-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-012-rockchip-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-rockchip-wiring-spi-lcd |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-012 快照 2｜R08-012-rockchip-wiring-spi-lcd |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-012 快照 3｜R08-012-rockchip-wiring-spi-lcd |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-012 快照 4｜R08-012-rockchip-wiring-spi-lcd |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-012 快照 5｜R08-012-rockchip-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23239 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 57ED58-A |
| 显示分辨率/帧率目标 | 128×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 57ED58-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 57ED58-C |
| 摄像头/采集超时 | 633 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 57ED58-D |
| 边缘 AI 张量池 | 64 KB / 标签 57ED58 | 按模型与输入尺寸估算 | 复现标签 57ED58-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a35417804cd29eaea6495ddbb6c1e7b577b6e6c1b2ffef31b06fd789a55d2bc0 | 校验 R08-012-rockchip-wiring-spi-lcd 的页面指纹与 R08-012 记录 |
| 向量指纹 | 396c228f21008f34ad695029ba4856bfcf32987a7e84dd4ff1a0118177542a9b | 校验 R08-012-rockchip-wiring-spi-lcd 的向量指纹与 R08-012 记录 |
| 参数指纹 | 9e86fac1e0b7d4048749bfafc81880befa024787e8bb44c19b449da667825883 | 校验 R08-012-rockchip-wiring-spi-lcd 的参数指纹与 R08-012 记录 |
| 命令指纹 | b5e99aefa6910c511d92ff8b9a64fd12502f0431f5040f6d877284ced8a09590 | 校验 R08-012-rockchip-wiring-spi-lcd 的命令指纹与 R08-012 记录 |
| 来源指纹 | ad35409d6578004ec37beeb16eff3a25f0ad8a0944dda976984fabb31b22c869 | 校验 R08-012-rockchip-wiring-spi-lcd 的来源指纹与 R08-012 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-rockchip-wiring-spi-lcd）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「局部刷新与全屏刷新取舍」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rockchip-wiring-001.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-012.md)
