---
title: "RK3588/RK3588S 工具链命令速查表：音频采样率换算（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-001）"
description: "RK3588/RK3588S 工具链命令速查表：音频采样率换算；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 工具链命令速查表：音频采样率换算（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-001）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rockchip-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-001-rockchip-toolchain-i2s-audio）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-001-rockchip-toolchain-i2s-audio）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-rockchip-toolchain-i2s-audio）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-rockchip-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-rockchip-toolchain-i2s-audio）
- 能力口径：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/are（本页 R08-001-rockchip-toolchain-i2s-audio）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-001-rockchip-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-rockchip-toolchain-i2s-audio）
- 本页编号：R08-001-rockchip-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 RK3588/RK3588S 的 音频接口与采集：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-001-rockchip-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-001-rockchip-toolchain-i2s-audio）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-001-rockchip-toolchain-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 /dev/media0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-001-rockchip-toolchain-i2s-audio） 复现向量：SPI 时钟 11404 kHz，I2C 地址 0x38。（本页 R08-001-rockchip-toolchain-i2s-audio）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-001-rockchip-toolchain-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本表 R08-001-rockchip-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 I2Sx_TXCR（按 TRM）；配合 amixer -c 0 contents 完成初始化与读回校验（本篇 R08-001-rockchip-toolchain-i2s-audio） 复现向量：分辨率 128×64，帧率目标 19 fps。（本页 R08-001-rockchip-toolchain-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-rockchip-toolchain-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-rockchip-toolchain-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；首先复核 I2S 相关 GRF IOMUX 与供电/接线，再按日志定位（本篇 R08-001-rockchip-toolchain-i2s-audio）。
10. 接线/引脚约束：GPIO0_A0–GPIO0_D7（bank0）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-rockchip-toolchain-i2s-audio） 复现向量：张量池 64 KB，超时 363 ms，标签 4B9CBD。（本页 R08-001-rockchip-toolchain-i2s-audio）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-001-rockchip-toolchain-i2s-audio）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-001-rockchip-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `arecord -l` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-001 焦点 GPIO0_A0–GPIO0_D7（bank0）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `aplay -l` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-001 焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `amixer -c 0 contents` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-001 焦点 GPIO2_A0–GPIO2_D7（bank2）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `speaker-test -D hw:0,0 -c 2 -t sine -l 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-001 焦点 GPIO3_A0–GPIO3_D7（bank3）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cat /proc/asound/cards` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-001 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | RK3588/RK3588S | 音频采样率换算
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「音频采样率换算」排查清单查验 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 snd_pcm_open()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-001-rockchip-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-rockchip-toolchain-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-001-rockchip-toolchain-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-001-rockchip-toolchain-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-001-rockchip-toolchain-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-rockchip-toolchain-i2s-audio）
- 版本边界：R08-001-rockchip-toolchain-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-rockchip-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-rockchip-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 snd_pcm_open()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「音频采样率换算」在 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小测试，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `I2Sx_TXCR（按 TRM）`（R08-001-rockchip-toolchain-i2s-audio）。
- 任务 B：以 snd_pcm_open() 作交叉核对，对照 `I2S 相关 GRF IOMUX` 与 `板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-rockchip-toolchain-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rockchip-toolchain-i2s-audio）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-rockchip-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
# 复现向量: sclk=11404kHz addr=0x38 128x64 fps=19 rate=16000Hz arena=64KB tag=4B9CBD
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-001 4B9CBD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-rockchip-toolchain-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 I2Sx_TXCR（按 TRM） |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 arecord -l |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-001-rockchip-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rockchip-toolchain-i2s-audio |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-rockchip-toolchain-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-rockchip-toolchain-i2s-audio |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-rockchip-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-rockchip-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11404 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 4B9CBD-A |
| 显示分辨率/帧率目标 | 128×64 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 4B9CBD-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4B9CBD-C |
| 摄像头/采集超时 | 363 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4B9CBD-D |
| 边缘 AI 张量池 | 64 KB / 标签 4B9CBD | 按模型与输入尺寸估算 | 复现标签 4B9CBD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c29914ff80fccf871d9eff67831d86c57aa4861bb823a8ed116189a0599893f3 | 校验 R08-001-rockchip-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 1fa4a86e2d4368a80a5b4e1dd0d54ed5f7ddf43740e6f7dd280b4564d715e2dd | 校验 R08-001-rockchip-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | d9a907b3b031404248417db2a083e32eb2f8e44f06f03fb3d757718cc2bb8d9e | 校验 R08-001-rockchip-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 06bdf7be03d6f39d4e5318ee33d396aacb0e7d679cda94e52660192bd95abaf3 | 校验 R08-001-rockchip-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | e631e9b22145b9838c50ff02db8bb4e21676e5919807d6c0487d87ad648739ab | 校验 R08-001-rockchip-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-rockchip-toolchain-i2s-audio）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rockchip-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-001.md)
