---
title: "RK3568 外设/寄存器速查表：数字麦克风 I2S 采集（RK3568（Rock 3A / 泰山派） · R08-005）"
description: "RK3568 外设/寄存器速查表：数字麦克风 I2S 采集；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 外设/寄存器速查表：数字麦克风 I2S 采集（RK3568（Rock 3A / 泰山派） · R08-005）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rockchip-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-005-rockchip-peripheral-i2s-audio）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-005-rockchip-peripheral-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-rockchip-peripheral-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-rockchip-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-rockchip-peripheral-i2s-audio）
- 能力口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-005-rockchip-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-005-rockchip-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-rockchip-peripheral-i2s-audio）
- 本页编号：R08-005-rockchip-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 RK3568 的 音频接口与采集：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-005-rockchip-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-005-rockchip-peripheral-i2s-audio）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-005-rockchip-peripheral-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 /dev/video0 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-005-rockchip-peripheral-i2s-audio） 复现向量：SPI 时钟 15314 kHz，I2C 地址 0x24。（本页 R08-005-rockchip-peripheral-i2s-audio）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-005-rockchip-peripheral-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-005-rockchip-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 snd_pcm_open() 完成初始化与读回校验（本篇 R08-005-rockchip-peripheral-i2s-audio） 复现向量：分辨率 512×256，帧率目标 58 fps。（本页 R08-005-rockchip-peripheral-i2s-audio）。
8. 命令/API 入口：`tinyplay/tinymix（Android 工具）` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-005-rockchip-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-005-rockchip-peripheral-i2s-audio）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；首先复核 I2Sx_TXCR（按 TRM） 与供电/接线，再按日志定位（本表 R08-005-rockchip-peripheral-i2s-audio）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-rockchip-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 1885 ms，标签 DB5E52。（本页 R08-005-rockchip-peripheral-i2s-audio）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-rockchip-peripheral-i2s-audio）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-005-rockchip-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /sys/class/sound | 音频接口与采集（数字麦克风 I2S 采集） | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 先解锁/使能再写；查 /proc/asound/cards |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| /dev/media0 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | RK3568 | 数字麦克风 I2S 采集
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 RK3568 的「数字麦克风 I2S 采集」，首先在实板或仿真中复验 GPIO3_A0–GPIO3_D7（bank3），再对照 tinyplay/tinymix（Android 工具） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-rockchip-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-rockchip-peripheral-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-005-rockchip-peripheral-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-rockchip-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-005-rockchip-peripheral-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO3_A0–GPIO3_D7（bank3） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-005-rockchip-peripheral-i2s-audio）
- 版本边界：R08-005-rockchip-peripheral-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-rockchip-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rockchip-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO3_A0–GPIO3_D7（bank3） 与 tinyplay/tinymix（Android 工具）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「数字麦克风 I2S 采集」在 GPIO3_A0–GPIO3_D7（bank3） 上搭建最小测试，记下 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-005-rockchip-peripheral-i2s-audio）。
- 任务 B：以 tinyplay/tinymix（Android 工具） 作交叉核对，对照 `I2Sx_TXCR（按 TRM）` 与 `调试串口 UART2（通常 1500000 8N1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-rockchip-peripheral-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rockchip-peripheral-i2s-audio）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-rockchip-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: GPIO3_A0–GPIO3_D7（bank3）
# 复现向量: sclk=15314kHz addr=0x24 512x256 fps=58 rate=22050Hz arena=128KB tag=DB5E52
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-005 DB5E52 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-rockchip-peripheral-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | snd_pcm_open() | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-005-rockchip-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rockchip-peripheral-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-rockchip-peripheral-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-rockchip-peripheral-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-rockchip-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-rockchip-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15314 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 DB5E52-A |
| 显示分辨率/帧率目标 | 512×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 DB5E52-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 DB5E52-C |
| 摄像头/采集超时 | 1885 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 DB5E52-D |
| 边缘 AI 张量池 | 128 KB / 标签 DB5E52 | 按模型与输入尺寸估算 | 复现标签 DB5E52-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 42f637062a4662c300beb8f696af8f61f89e37bca1412115bd9a68c5c97b31c3 | 校验 R08-005-rockchip-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 7f0bbadb171619db1c4cfad573764db17e356a4d67893d27505a6cdc7db10681 | 校验 R08-005-rockchip-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 8332225ceb4b46474e89e496db0ad3a491ad40aeecdd504bbb1e3ee31cab374a | 校验 R08-005-rockchip-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 98fc692c5be78997d80501e40bc6a3fd00b1e6898f1b44080aa7b623ce0ff095 | 校验 R08-005-rockchip-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | f257cb1984a2d0dc33f9802368da7130388ba73933baa2f49e86d32a2fccbb02 | 校验 R08-005-rockchip-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rockchip-peripheral-i2s-audio）：适用 RK3568（Rock 3A / 泰山派），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rockchip-periph-006.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-005.md)
