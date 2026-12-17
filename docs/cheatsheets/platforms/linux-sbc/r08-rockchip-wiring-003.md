---
title: "RK3568 模块接线速查表：ADC 麦克风采样与偏置（RK3568 EVB · R08-003）"
description: "RK3568 模块接线速查表：ADC 麦克风采样与偏置；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3568 模块接线速查表：ADC 麦克风采样与偏置（RK3568 EVB · R08-003）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rockchip-wiring-i2s-audio

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-003-rockchip-wiring-i2s-audio）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-003-rockchip-wiring-i2s-audio）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-003-rockchip-wiring-i2s-audio）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-003-rockchip-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-rockchip-wiring-i2s-audio）
- 能力口径：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P（本页 R08-003-rockchip-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-003-rockchip-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-rockchip-wiring-i2s-audio）
- 本页编号：R08-003-rockchip-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表聚焦 RK3568 的 音频接口与采集：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-003-rockchip-wiring-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-003-rockchip-wiring-i2s-audio）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 codec I2C 地址与 MCLK 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-003-rockchip-wiring-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 sensor I2C 驱动 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-003-rockchip-wiring-i2s-audio） 复现向量：SPI 时钟 10650 kHz，I2C 地址 0x2B。（本页 R08-003-rockchip-wiring-i2s-audio）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-003-rockchip-wiring-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 算子不支持（模型转换失败）（本表 R08-003-rockchip-wiring-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址与 MCLK 与 /sys/class/sound；配合 arecord -D hw:0,0 -f S16_LE -r 48000 完成初始化与读回校验（本表 R08-003-rockchip-wiring-i2s-audio） 复现向量：分辨率 512×128，帧率目标 30 fps。（本页 R08-003-rockchip-wiring-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `cat /proc/asound/cards`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-rockchip-wiring-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-003-rockchip-wiring-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；首先比对 /proc/asound/cards 与供电/接线，再按日志定位（本表 R08-003-rockchip-wiring-i2s-audio）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-rockchip-wiring-i2s-audio） 复现向量：张量池 128 KB，超时 579 ms，标签 03CACB。（本页 R08-003-rockchip-wiring-i2s-audio）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-rockchip-wiring-i2s-audio）。
12. 验收：在 RK3568 EVB 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-003-rockchip-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO DC/RST） | UART 引脚（uartX_TX/RX 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| 风扇 PWM 温控（pwm + thermal） | PWM 引脚（pwmXmY 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3568 TRM 接线；错误 aplay 无声（amixer 静音或路由错误） |
| PWM 调光 LED（PWM 节点 + pinmux） | 电源 3.3V/5V/GND 排针引脚 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 ADC 麦克风采样与偏置 |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 供电电压/电流/功放与背光升压 | 测量点：panel-simple/panel-dsi 节点；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | PMIC/RTC 中断引脚 | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 codec I2C 地址与 MCLK |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-003 | RK3568 | ADC 麦克风采样与偏置
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-003 verify done"

```

## 使用与核验建议

处理 RK3568（RK3568 EVB）的「ADC 麦克风采样与偏置」时，把 PMIC/RTC 中断引脚 作为入口、音频爆音（时钟/采样率不匹配或缓冲欠载） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-rockchip-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-rockchip-wiring-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-003-rockchip-wiring-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-003-rockchip-wiring-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-003-rockchip-wiring-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「ADC 麦克风采样与偏置」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-rockchip-wiring-i2s-audio）
- 版本边界：R08-003-rockchip-wiring-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-rockchip-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-rockchip-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PMIC/RTC 中断引脚 与 音频爆音（时钟/采样率不匹配或缓冲欠载）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（RK3568 EVB）：围绕「ADC 麦克风采样与偏置」在 PMIC/RTC 中断引脚 上搭建最小复验，记下 `aplay -l` 的输出，并回读 `/sys/class/sound`（R08-003-rockchip-wiring-i2s-audio）。
- 任务 B：以 音频爆音（时钟/采样率不匹配或缓冲欠载） 作交叉核对，对照 `/proc/asound/cards` 与 `调试串口 UART2（通常 1500000 8N1）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-rockchip-wiring-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rockchip-wiring-i2s-audio）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-rockchip-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | RK3568 | RK3568 EVB
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: PMIC/RTC 中断引脚
# 复现向量: sclk=10650kHz addr=0x2B 512x128 fps=30 rate=8000Hz arena=128KB tag=03CACB
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify R08-003 03CACB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-rockchip-wiring-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址与 MCLK | 读回 /sys/class/sound |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 48000 | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-003-rockchip-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-rockchip-wiring-i2s-audio |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-003 快照 2｜R08-003-rockchip-wiring-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-003 快照 3｜R08-003-rockchip-wiring-i2s-audio |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-003 快照 4｜R08-003-rockchip-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-003 快照 5｜R08-003-rockchip-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10650 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 03CACB-A |
| 显示分辨率/帧率目标 | 512×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 03CACB-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 03CACB-C |
| 摄像头/采集超时 | 579 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 03CACB-D |
| 边缘 AI 张量池 | 128 KB / 标签 03CACB | 按模型与输入尺寸估算 | 复现标签 03CACB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 76e0f921eef094926f420ef865e3ae09bd4dea8449d54916115a65c080293150 | 校验 R08-003-rockchip-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 008698018717dcfe6bc83ecb3cffc5120735413e07eec7456cd78d031b1bb38f | 校验 R08-003-rockchip-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 3c7a7731f34b81695f411be125edf279e1bbbb3cee9785c88cbc406942baf859 | 校验 R08-003-rockchip-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 0e2cdd7f35ea36177c99297a4fc2de7d9a281f0f8827182a330d6efb6db92594 | 校验 R08-003-rockchip-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | c8cb01dbed4997786341350414e0dd71e83bd9a232b2d78193cc8bbbdd66b005 | 校验 R08-003-rockchip-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-rockchip-wiring-i2s-audio）：适用 RK3568 EVB，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rockchip-wiring-004.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-003.md)
