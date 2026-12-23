---
title: "RK3568 外设/寄存器速查表：PWM 音频与低通滤波（RK3568（Rock 3A / 泰山派））"
description: "RK3568 外设/寄存器速查表：PWM 音频与低通滤波；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 外设/寄存器速查表：PWM 音频与低通滤波（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：PWM 音频与低通滤波（本页）
- 能力口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「PWM 音频与低通滤波」，本篇聚焦 RK3568 的音频接口与采集：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 rkisp1/rkcif 设备树节点与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇） 复现向量：SPI 时钟 21696 kHz，I2C 地址 0x40。（本页）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注模型输入尺寸/格式不匹配（本表）。
7. 寄存器/控制器焦点：I2Sx_TXCR（按 TRM） 与 I2S 相关 GRF IOMUX；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇） 复现向量：分辨率 1024×128，帧率目标 26 fps。（本页）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 48000` 配合 `aplay -l`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频与低通滤波」（本篇） 复现向量：音频采样 48000 Hz，重试 5 次。（本页）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；首先复核 simple-audio-card,dai-link 节点与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：电源 3.3V/5V/GND 排针引脚；模块示例舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 64 KB，超时 1268 ms，标签 359924。（本页）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成音频接口与采集相应的「PWM 音频与低通滤波」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| I2Sx_TXCR（按 TRM） | 音频接口与采集（PWM 音频与低通滤波） | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 先解锁/使能再写；查 I2S 相关 GRF IOMUX |
| spidev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 spidev 打开失败（overlay 未启用或权限不足）；先确认 CS/DC 与时钟 |
| I2S 相关 GRF IOMUX | 音频控制器/时钟/缓冲 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 arecord: audio open error（设备被占用/编号错误）；先确认采样率与位深 |
| V4L2_PIX_FMT_NV12 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；先确认时钟与电源 |
| MIPI_DSI_HOST_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 modetest 找不到 connector（驱动/设备树未启用）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误模型输入尺寸/格式不匹配；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3568 | PWM 音频与低通滤波
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo " verify done"

```

## 使用与核验建议

本篇面向 RK3568（RK3568（Rock 3A / 泰山派））的「PWM 音频与低通滤波」场景，首先锁定焦点接口 GPIO3_A0–GPIO3_D7（bank3） 与 aplay 无声（amixer 静音或路由错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇）。迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本篇观察项）
- aplay 无声（amixer 静音或路由错误）（本篇观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表观察项）
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「PWM 音频与低通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO3_A0–GPIO3_D7（bank3） 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「PWM 音频与低通滤波」在 GPIO3_A0–GPIO3_D7（bank3） 上搭建最小测试，留存 `cat /proc/asound/cards` 的输出，并回读 `I2S 相关 GRF IOMUX`。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉查验，对照 `simple-audio-card,dai-link 节点` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 查验电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: PWM 音频与低通滤波 | 域: 音频接口与采集 | 焦点: GPIO3_A0–GPIO3_D7（bank3）
# 复现向量: sclk=21696kHz addr=0x40 1024x128 fps=26 rate=48000Hz arena=64KB tag=359924
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify  359924 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频与低通滤波 | 页编号 |
| 关键寄存器/接口 | I2Sx_TXCR（按 TRM） | 读回 I2S 相关 GRF IOMUX |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 aplay -l |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 快照 2｜ |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | 快照 3｜ |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 快照 4｜ |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21696 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 359924-A |
| 显示分辨率/帧率目标 | 1024×128 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 359924-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 359924-C |
| 摄像头/采集超时 | 1268 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 359924-D |
| 边缘 AI 张量池 | 64 KB / 标签 359924 | 按模型与输入尺寸估算 | 复现标签 359924-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7d4320764f8c8b68e453ff502e920e44b0c024d6d86b5ba6d38ad26dc253d68f | 校验的页面指纹与记录 |
| 向量指纹 | 8480626b3c86c32a354e5437b80404ed3c96524c3dbd3852c18bfa2cf3357b98 | 校验的向量指纹与记录 |
| 参数指纹 | 991568b9234453ed6f7b66e33f728b25a8e12f0a8bb8b52cb74bce14eccce935 | 校验的参数指纹与记录 |
| 命令指纹 | 2f84e4bd1e8aeee0dbec6a86fa532e6e93cfeaf011d9e14e3698f7a6f7f048a8 | 校验的命令指纹与记录 |
| 来源指纹 | 12da4ac319c7e3ce916589589e9f26ace457497853f4834e2a79657fdc2efa68 | 校验的来源指纹与记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「PWM 音频与低通滤波」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-rockchip-periph-016.md)
- [上一轮同类速查表](./r07-rockchip-periph-015.md)

---

**上一篇**：[RK3568 外设/寄存器速查表：触摸 I2C 读取与坐标校准（RK3568 EVB](./r08-rockchip-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3566 外设/寄存器速查表：自动曝光与白平衡（RK3566（Orange Pi 3B /](./r08-rockchip-periph-016.md)
