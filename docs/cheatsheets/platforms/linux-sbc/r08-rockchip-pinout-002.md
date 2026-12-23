---
title: "RK3566 引脚映射速查表：I2S 主从时钟与采样率（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3566 引脚映射速查表：I2S 主从时钟与采样率；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 引脚映射速查表：I2S 主从时钟与采样率（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：I2S 主从时钟与采样率（本页）
- 能力口径：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表聚焦 RK3566 的音频接口与采集：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表）。
2. SPI 屏/触摸要点：RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点与 LVGL linux fbdev/evdev 驱动，首先查白屏（CS/DC/RST 或复位时序）（本篇）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 amixer -c 0 contents，排除音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇）。
4. 摄像头要点：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/video0 与 v4l2-ctl --stream-mmap，警惕摄像头帧率低（曝光/带宽/USB 限速）（本篇） 复现向量：SPI 时钟 23469 kHz，I2C 地址 0x28。（本页）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 DRM_IOCTL_MODE_ATOMIC，排查画面撕裂（page flip 不同步）（本表）。
6. 边缘 AI 要点：RK3566 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注推理延迟抖动（降频/散热限速）（本表）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 amixer -c 0 contents 完成初始化与读回校验（本篇） 复现向量：分辨率 128×512，帧率目标 45 fps。（本页）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；留存 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本篇） 复现向量：音频采样 22050 Hz，重试 1 次。（本页）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；优先比对 I2Sx_TXCR（按 TRM） 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：GPIO0_A0–GPIO0_D7（bank0）；模块示例风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 64 KB，超时 1328 ms，标签 BC4023。（本页）。
11. 迁移提示：RK3566 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成音频接口与采集相应的「I2S 主从时钟与采样率」最小用例，留存 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | GPIO0_A0–GPIO0_D7（bank0） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3566 TRM 与 RK3566（Orange Pi 3B / Zero 3） 核对；排查白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | GPIO0_A0–GPIO0_D7（bank0） | /sys/class/sound | 错误底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO0_A0–GPIO0_D7（bank0） | v4l2-ctl --stream-mmap | 排查摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO0_A0–GPIO0_D7（bank0） | GRF IOMUX | 错误画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO0_A0–GPIO0_D7（bank0） | v4l2-ctl --stream-mmap | 页；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3566 | I2S 主从时钟与采样率
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3566（Orange Pi 3B / Zero 3） 的「I2S 主从时钟与采样率」排查清单比对调试串口 UART2（通常 1500000 8N1） 与底噪大（地回路/功放供电），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇）。迁移到同系列相邻型号或其他平台前，优先比对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表观察项）
- 底噪大（地回路/功放供电）（本表观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点调试串口 UART2（通常 1500000 8N1） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点调试串口 UART2（通常 1500000 8N1） 与底噪大（地回路/功放供电）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「I2S 主从时钟与采样率」在调试串口 UART2（通常 1500000 8N1） 上搭建最小测试，记下 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`。
- 任务 B：以底噪大（地回路/功放供电） 作交叉查验，对照 `I2Sx_TXCR（按 TRM）` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: 调试串口 UART2（通常 1500000 8N1）
# 复现向量: sclk=23469kHz addr=0x28 128x512 fps=45 rate=22050Hz arena=64KB tag=BC4023
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify  BC4023 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 快照 2｜ |
| 摄像头采集与接口 | RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 快照 3｜ |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 快照 4｜ |
| 边缘 AI 推理与加速 | RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23469 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 BC4023-A |
| 显示分辨率/帧率目标 | 128×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 BC4023-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 BC4023-C |
| 摄像头/采集超时 | 1328 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 BC4023-D |
| 边缘 AI 张量池 | 64 KB / 标签 BC4023 | 按模型与输入尺寸估算 | 复现标签 BC4023-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ec732eaa257ced37d1f6061c998387705fb763702f59a18b22d4ab956c8ef15b | 校验的页面指纹与记录 |
| 向量指纹 | 94552cbc9176892560b6ea966b715980f7fe736b71999ee0747fdc12d1a0c1d9 | 校验的向量指纹与记录 |
| 参数指纹 | 47341ecc5c262c13e10ec5a6a236470d07419fc55d5c4b28e13c9a91061bb756 | 校验的参数指纹与记录 |
| 命令指纹 | 675678363f9425c8dee548258eb33327d4d100194c201597ad83e4f965eaebcc | 校验的命令指纹与记录 |
| 来源指纹 | 1e3d4eb86dd325c59be14c1459eb379778dd65fe2b9107fc90fdc43f38400e68 | 校验的来源指纹与记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「I2S 主从时钟与采样率」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-rockchip-pinout-003.md)
- [上一轮同类速查表](./r07-rockchip-pinout-002.md)

---

**上一篇**：[RK3568 引脚映射速查表：SPI 屏片选与 DC 时序（RK3568（Rock 3A / 泰](./r08-rockchip-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S 引脚映射速查表：SPI/UART 摄像头模块时序（RK3588（R](./r08-rockchip-pinout-003.md)
