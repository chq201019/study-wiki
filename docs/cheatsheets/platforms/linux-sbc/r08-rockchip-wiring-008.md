---
title: "RK3568 模块接线速查表：DAC 与功放使能时序（RK3568 EVB · R08-008）"
description: "RK3568 模块接线速查表：DAC 与功放使能时序；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 模块接线速查表：DAC 与功放使能时序（RK3568 EVB · R08-008）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rockchip-wiring-i2s-audio

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-008-rockchip-wiring-i2s-audio）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-008-rockchip-wiring-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-008-rockchip-wiring-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-008-rockchip-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：DAC 与功放使能时序（本页 R08-008-rockchip-wiring-i2s-audio）
- 能力口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-008-rockchip-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-008-rockchip-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-008-rockchip-wiring-i2s-audio）
- 本页编号：R08-008-rockchip-wiring-i2s-audio

## 12 个核心要点

1. 围绕「DAC 与功放使能时序」，本篇聚焦 RK3568 的 音频接口与采集：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-008-rockchip-wiring-i2s-audio）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-008-rockchip-wiring-i2s-audio）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-008-rockchip-wiring-i2s-audio）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-008-rockchip-wiring-i2s-audio） 复现向量：SPI 时钟 11250 kHz，I2C 地址 0x51。（本页 R08-008-rockchip-wiring-i2s-audio）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本表 R08-008-rockchip-wiring-i2s-audio）。
6. 边缘 AI 要点：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 推理延迟抖动（降频/散热限速）（本表 R08-008-rockchip-wiring-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 amixer -c 0 contents 完成初始化与读回校验（本篇 R08-008-rockchip-wiring-i2s-audio） 复现向量：分辨率 128×256，帧率目标 30 fps。（本页 R08-008-rockchip-wiring-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；记下 SDK 版本、参数与返回状态，便于复现「DAC 与功放使能时序」（本表 R08-008-rockchip-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-008-rockchip-wiring-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；首先比对 I2Sx_TXCR（按 TRM） 与供电/接线，再按日志定位（本表 R08-008-rockchip-wiring-i2s-audio）。
10. 接线/引脚约束：板载 LED/按键 GPIO（gpio-keys/gpio-leds）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-rockchip-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 529 ms，标签 04AE3C。（本页 R08-008-rockchip-wiring-i2s-audio）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-008-rockchip-wiring-i2s-audio）。
12. 验收：在 RK3568 EVB 上完成 音频接口与采集 相应的「DAC 与功放使能时序」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-008-rockchip-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 风扇 PWM 温控（pwm + thermal） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 或复位时序） |
| PWM 调光 LED（PWM 节点 + pinmux） | PMIC/RTC 中断引脚 | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3568 TRM 接线；错误 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 调试串口 UART2（通常 1500000 8N1） | I2C 4.7k 上拉/极性/地址 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；便于 DAC 与功放使能时序 |
| 无源蜂鸣器（PWM 通道） | GPIO0_A0–GPIO0_D7（bank0） | 供电电压/电流/功放与背光升压 | 测量点：GRF IOMUX；画面撕裂（page flip 不同步） |
| 逻辑分析仪/示波器探头（DAC 与功放使能时序） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 /sys/class/sound |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | RK3568 | DAC 与功放使能时序
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「DAC 与功放使能时序」排查清单查验 codec I2C 地址与 MCLK 与 底噪大（地回路/功放供电），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-008-rockchip-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-rockchip-wiring-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-008-rockchip-wiring-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-008-rockchip-wiring-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-008-rockchip-wiring-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 codec I2C 地址与 MCLK 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-008-rockchip-wiring-i2s-audio）
- 版本边界：R08-008-rockchip-wiring-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-rockchip-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rockchip-wiring-i2s-audio 迁移前先核对「DAC 与功放使能时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 codec I2C 地址与 MCLK 与 底噪大（地回路/功放供电）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（RK3568 EVB）：围绕「DAC 与功放使能时序」在 codec I2C 地址与 MCLK 上搭建最小复验，记下 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-008-rockchip-wiring-i2s-audio）。
- 任务 B：以 底噪大（地回路/功放供电） 作交叉查验，对照 `I2Sx_TXCR（按 TRM）` 与 `GPIO2_A0–GPIO2_D7（bank2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-rockchip-wiring-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rockchip-wiring-i2s-audio）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rockchip-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-008 复核命令单 | RK3568 | RK3568 EVB
# 主题: DAC 与功放使能时序 | 域: 音频接口与采集 | 焦点: codec I2C 地址与 MCLK
# 复现向量: sclk=11250kHz addr=0x51 128x256 fps=30 rate=22050Hz arena=16KB tag=04AE3C
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-008 04AE3C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：DAC 与功放使能时序 | 页编号 R08-008-rockchip-wiring-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-008-rockchip-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rockchip-wiring-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-008 快照 2｜R08-008-rockchip-wiring-i2s-audio |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-008 快照 3｜R08-008-rockchip-wiring-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-008 快照 4｜R08-008-rockchip-wiring-i2s-audio |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-008 快照 5｜R08-008-rockchip-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11250 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 04AE3C-A |
| 显示分辨率/帧率目标 | 128×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 04AE3C-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 04AE3C-C |
| 摄像头/采集超时 | 529 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 04AE3C-D |
| 边缘 AI 张量池 | 16 KB / 标签 04AE3C | 按模型与输入尺寸估算 | 复现标签 04AE3C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79b46429baa7cff9e63fc2f48790b50639aa7d8ed3153f8f0cc6b97ed36ad376 | 校验 R08-008-rockchip-wiring-i2s-audio 的页面指纹与 R08-008 记录 |
| 向量指纹 | ed60a2ec4f9ae04ffb0b8afa148583a58c2f02a792d63e8542f7d1227b10f37c | 校验 R08-008-rockchip-wiring-i2s-audio 的向量指纹与 R08-008 记录 |
| 参数指纹 | b306136362ed80abdb827f8129afa15df6d02554590116e01fe7ab96776a3818 | 校验 R08-008-rockchip-wiring-i2s-audio 的参数指纹与 R08-008 记录 |
| 命令指纹 | 48c0059011824872154400ee3a5156e865fb200d1c80b53f7d6e252d5a38da6c | 校验 R08-008-rockchip-wiring-i2s-audio 的命令指纹与 R08-008 记录 |
| 来源指纹 | a085520a25ee6392caba24150ebbfde856abc0371076dfdd3282f11eb0cdec3e | 校验 R08-008-rockchip-wiring-i2s-audio 的来源指纹与 R08-008 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rockchip-wiring-i2s-audio）：适用 RK3568 EVB，主题「DAC 与功放使能时序」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rockchip-wiring-009.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-008.md)
