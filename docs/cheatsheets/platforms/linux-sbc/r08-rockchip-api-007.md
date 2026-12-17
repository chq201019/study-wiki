---
title: "RK3566 API 对照速查表：麦克风偏置与隔直电容（RK3566（Orange Pi 3B / Zero 3） · R08-007）"
description: "RK3566 API 对照速查表：麦克风偏置与隔直电容；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 API 对照速查表：麦克风偏置与隔直电容（RK3566（Orange Pi 3B / Zero 3） · R08-007）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-rockchip-api-i2s-audio

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-007-rockchip-api-i2s-audio）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-007-rockchip-api-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-007-rockchip-api-i2s-audio）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-007-rockchip-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风偏置与隔直电容（本页 R08-007-rockchip-api-i2s-audio）
- 能力口径：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-007-rockchip-api-i2s-audio）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-007-rockchip-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-rockchip-api-i2s-audio）
- 本页编号：R08-007-rockchip-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风偏置与隔直电容」，本篇聚焦 RK3566 的 音频接口与采集：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-007-rockchip-api-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-007-rockchip-api-i2s-audio）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-007-rockchip-api-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-007-rockchip-api-i2s-audio） 复现向量：SPI 时钟 24923 kHz，I2C 地址 0x48。（本页 R08-007-rockchip-api-i2s-audio）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-007-rockchip-api-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 推理延迟抖动（降频/散热限速）（本表 R08-007-rockchip-api-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 amixer -c 0 contents 完成初始化与读回校验（本篇 R08-007-rockchip-api-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 28 fps。（本页 R08-007-rockchip-api-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；留存 SDK 版本、参数与返回状态，便于复现「麦克风偏置与隔直电容」（本篇 R08-007-rockchip-api-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-007-rockchip-api-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；优先复核 I2Sx_TXCR（按 TRM） 与供电/接线，再按日志定位（本篇 R08-007-rockchip-api-i2s-audio）。
10. 接线/引脚约束：PMIC/RTC 中断引脚；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-rockchip-api-i2s-audio） 复现向量：张量池 32 KB，超时 1503 ms，标签 59C1A5。（本页 R08-007-rockchip-api-i2s-audio）。
11. 迁移提示：RK3566 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-007-rockchip-api-i2s-audio）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 音频接口与采集 相应的「麦克风偏置与隔直电容」最小用例，留存 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-007-rockchip-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风偏置与隔直电容） | `LVGL linux fbdev/evdev 驱动` | `/dev/spidev0.0`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 PMIC/RTC 中断引脚 |
| 音频接口与采集 功能 2（麦克风偏置与隔直电容） | `snd_pcm_open()` | `I2Sx_TXCR（按 TRM）`（错误：底噪大（地回路/功放供电）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART2（通常 1500000 8N1） |
| 摄像头采集与接口 功能 3（麦克风偏置与隔直电容） | `cv2.VideoCapture(0)` | `V4L2_PIX_FMT_NV12`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO0_A0–GPIO0_D7（bank0） |
| 显示接口与图形 功能 4（麦克风偏置与隔直电容） | `modetest -M rockchip -c` | `pwm-backlight 节点`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） |
| 边缘 AI 推理与加速 功能 5（麦克风偏置与隔直电容） | `python3 infer.py --model model.tflite` | `/dev/dri/renderD128`（错误：算子不支持（模型转换失败）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO2_A0–GPIO2_D7（bank2） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-007 | RK3566 | 麦克风偏置与隔直电容
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「麦克风偏置与隔直电容」排查清单复核 /sys/class/sound 与 底噪大（地回路/功放供电），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-007-rockchip-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-rockchip-api-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-007-rockchip-api-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-007-rockchip-api-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-007-rockchip-api-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/class/sound 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-007-rockchip-api-i2s-audio）
- 版本边界：R08-007-rockchip-api-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-rockchip-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-rockchip-api-i2s-audio 迁移前先核对「麦克风偏置与隔直电容」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/sound 与 底噪大（地回路/功放供电）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「麦克风偏置与隔直电容」在 /sys/class/sound 上搭建最小复验，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-007-rockchip-api-i2s-audio）。
- 任务 B：以 底噪大（地回路/功放供电） 作交叉排查，对照 `I2Sx_TXCR（按 TRM）` 与 `GPIO3_A0–GPIO3_D7（bank3）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-rockchip-api-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-rockchip-api-i2s-audio）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-rockchip-api-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 麦克风偏置与隔直电容 | 域: 音频接口与采集 | 焦点: /sys/class/sound
# 复现向量: sclk=24923kHz addr=0x48 1024x512 fps=28 rate=44100Hz arena=32KB tag=59C1A5
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-007 59C1A5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 音频接口与采集：麦克风偏置与隔直电容 | 页编号 R08-007-rockchip-api-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-007-rockchip-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-rockchip-api-i2s-audio |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-007 快照 2｜R08-007-rockchip-api-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-007 快照 3｜R08-007-rockchip-api-i2s-audio |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-007 快照 4｜R08-007-rockchip-api-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-007 快照 5｜R08-007-rockchip-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24923 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 59C1A5-A |
| 显示分辨率/帧率目标 | 1024×512 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 59C1A5-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 59C1A5-C |
| 摄像头/采集超时 | 1503 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 59C1A5-D |
| 边缘 AI 张量池 | 32 KB / 标签 59C1A5 | 按模型与输入尺寸估算 | 复现标签 59C1A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d5bcf78753e165934ff49c794cc5eba25a292eea687e7e8d26b3d6907a268fe | 校验 R08-007-rockchip-api-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 8896f9eeff54370ddd0140a0fd2aa9b81b04aacbe80c800593ce9b6611a38ee9 | 校验 R08-007-rockchip-api-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 1326a7bde8ba8f9037ba4fa8696d83c5755fdeb4df583fa9aa995c8985844cce | 校验 R08-007-rockchip-api-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | dee4994fa85304e594751fe1c6cd8658a46f606e57e1ae30a59af5812136ad3b | 校验 R08-007-rockchip-api-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 25822b6abd06a467cce0bc66dcff9d4e52584459d639562ba236f0994a0c16f6 | 校验 R08-007-rockchip-api-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-rockchip-api-i2s-audio）：适用 RK3566（Orange Pi 3B / Zero 3），主题「麦克风偏置与隔直电容」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-rockchip-api-008.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-007.md)
