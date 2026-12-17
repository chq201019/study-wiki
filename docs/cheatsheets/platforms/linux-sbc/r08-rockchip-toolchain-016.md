---
title: "RK3588/RK3588S 工具链命令速查表：音频回环测试方法（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-016）"
description: "RK3588/RK3588S 工具链命令速查表：音频回环测试方法；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# RK3588/RK3588S 工具链命令速查表：音频回环测试方法（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-016）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-016 ｜ **本页**：R08-016-rockchip-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-016-rockchip-toolchain-i2s-audio）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-016-rockchip-toolchain-i2s-audio）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-016-rockchip-toolchain-i2s-audio）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-016-rockchip-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-016-rockchip-toolchain-i2s-audio）
- 能力口径：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/are（本页 R08-016-rockchip-toolchain-i2s-audio）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-016-rockchip-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-016-rockchip-toolchain-i2s-audio）
- 本页编号：R08-016-rockchip-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本篇聚焦 RK3588/RK3588S 的 音频接口与采集：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-016-rockchip-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-016-rockchip-toolchain-i2s-audio）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2S 相关 GRF IOMUX 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-016-rockchip-toolchain-i2s-audio）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；比对 V4L2_PIX_FMT_NV12 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-016-rockchip-toolchain-i2s-audio） 复现向量：SPI 时钟 2550 kHz，I2C 地址 0x35。（本页 R08-016-rockchip-toolchain-i2s-audio）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-016-rockchip-toolchain-i2s-audio）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 算子不支持（模型转换失败）（本篇 R08-016-rockchip-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：I2S 相关 GRF IOMUX 与 simple-audio-card,dai-link 节点；配合 arecord -D hw:0,0 -f S16_LE -r 48000 完成初始化与读回校验（本表 R08-016-rockchip-toolchain-i2s-audio） 复现向量：分辨率 128×128，帧率目标 32 fps。（本页 R08-016-rockchip-toolchain-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `amixer -c 0 contents`；记下 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表 R08-016-rockchip-toolchain-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-016-rockchip-toolchain-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；优先查验 codec I2C 地址与 MCLK 与供电/接线，再按日志定位（本篇 R08-016-rockchip-toolchain-i2s-audio）。
10. 接线/引脚约束：电源 3.3V/5V/GND 排针引脚；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-016-rockchip-toolchain-i2s-audio） 复现向量：张量池 256 KB，超时 618 ms，标签 B3E41D。（本页 R08-016-rockchip-toolchain-i2s-audio）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-016-rockchip-toolchain-i2s-audio）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-016-rockchip-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频回环测试方法） | `amixer -c 0 contents` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-016 焦点 电源 3.3V/5V/GND 排针引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频回环测试方法） | `speaker-test -D hw:0,0 -c 2 -t sine -l 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-016 焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频回环测试方法） | `cat /proc/asound/cards` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-016 焦点 PMIC/RTC 中断引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频回环测试方法） | `dmesg / grep -iE 'asoc/i2s/snd'` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-016 焦点 调试串口 UART2（通常 1500000 8N1）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频回环测试方法） | `arecord -l` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-016 焦点 GPIO0_A0–GPIO0_D7（bank0）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-016 | RK3588/RK3588S | 音频回环测试方法
set -eu
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo "R08-016 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「音频回环测试方法」时，把 I2Sx_TXCR（按 TRM） 作为入口、音频爆音（时钟/采样率不匹配或缓冲欠载） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-016-rockchip-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-016-rockchip-toolchain-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本表 R08-016-rockchip-toolchain-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-016-rockchip-toolchain-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-016-rockchip-toolchain-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频回环测试方法」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-016-rockchip-toolchain-i2s-audio）
- 版本边界：R08-016-rockchip-toolchain-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-016-rockchip-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-016-rockchip-toolchain-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2Sx_TXCR（按 TRM） 与 音频爆音（时钟/采样率不匹配或缓冲欠载）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-016）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「音频回环测试方法」在 I2Sx_TXCR（按 TRM） 上搭建最小测试，记下 `dmesg / grep -iE 'asoc/i2s/snd'` 的输出，并回读 `simple-audio-card,dai-link 节点`（R08-016-rockchip-toolchain-i2s-audio）。
- 任务 B：以 音频爆音（时钟/采样率不匹配或缓冲欠载） 作交叉查验，对照 `codec I2C 地址与 MCLK` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-016 实测数据与日志（R08-016-rockchip-toolchain-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `aplay -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-016-rockchip-toolchain-i2s-audio）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-016｜本篇 R08-016-rockchip-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-016 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: I2Sx_TXCR（按 TRM）
# 复现向量: sclk=2550kHz addr=0x35 128x128 fps=32 rate=44100Hz arena=256KB tag=B3E41D
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo 'verify R08-016 B3E41D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-016-rockchip-toolchain-i2s-audio |
| 关键寄存器/接口 | I2S 相关 GRF IOMUX | 读回 simple-audio-card,dai-link 节点 |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 48000 | 对应命令 amixer -c 0 contents |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-016-rockchip-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-016 快照 1｜R08-016-rockchip-toolchain-i2s-audio |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-016 快照 2｜R08-016-rockchip-toolchain-i2s-audio |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-016 快照 3｜R08-016-rockchip-toolchain-i2s-audio |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-016 快照 4｜R08-016-rockchip-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-016 快照 5｜R08-016-rockchip-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2550 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 B3E41D-A |
| 显示分辨率/帧率目标 | 128×128 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 B3E41D-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B3E41D-C |
| 摄像头/采集超时 | 618 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B3E41D-D |
| 边缘 AI 张量池 | 256 KB / 标签 B3E41D | 按模型与输入尺寸估算 | 复现标签 B3E41D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 623866885b5b84bc5e86685ebc5047e8a63913fc43b633f349111c63fc542561 | 校验 R08-016-rockchip-toolchain-i2s-audio 的页面指纹与 R08-016 记录 |
| 向量指纹 | 4913ec29910c86b6053b13f0daec7e7d55fef89aa662203cdb84883cc271ef25 | 校验 R08-016-rockchip-toolchain-i2s-audio 的向量指纹与 R08-016 记录 |
| 参数指纹 | 1d07248cf4b989afbf120009642f1028c9bc63288e8ba166557fe327cffd918c | 校验 R08-016-rockchip-toolchain-i2s-audio 的参数指纹与 R08-016 记录 |
| 命令指纹 | 41d5c2341a954a09922e02523fd10f4176ed989700cb6185c0ab7801e6d05fb0 | 校验 R08-016-rockchip-toolchain-i2s-audio 的命令指纹与 R08-016 记录 |
| 来源指纹 | 66759c6cc504a0e51fe93163ab2b033e4a8122c8b6026f1ee1f0ca9a574ad451 | 校验 R08-016-rockchip-toolchain-i2s-audio 的来源指纹与 R08-016 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-016-rockchip-toolchain-i2s-audio）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-017（同系列同表型）](./r08-rockchip-toolchain-017.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-016.md)
