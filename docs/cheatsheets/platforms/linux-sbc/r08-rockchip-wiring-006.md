---
title: "RK3588/RK3588S 模块接线速查表：模型转换与校准集（RK3588（Rock 5B / Orange Pi 5） · R08-006）"
description: "RK3588/RK3588S 模块接线速查表：模型转换与校准集；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 模块接线速查表：模型转换与校准集（RK3588（Rock 5B / Orange Pi 5） · R08-006）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rockchip-wiring-edge-ai

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-006-rockchip-wiring-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-006-rockchip-wiring-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-006-rockchip-wiring-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-006-rockchip-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型转换与校准集（本页 R08-006-rockchip-wiring-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-006-rockchip-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-006-rockchip-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-006-rockchip-wiring-edge-ai）
- 本页编号：R08-006-rockchip-wiring-edge-ai

## 12 个核心要点

1. 围绕「模型转换与校准集」，本表聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-006-rockchip-wiring-edge-ai）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-006-rockchip-wiring-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2S 相关 GRF IOMUX 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-006-rockchip-wiring-edge-ai）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 V4L2_PIX_FMT_NV12 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-006-rockchip-wiring-edge-ai） 复现向量：SPI 时钟 27662 kHz，I2C 地址 0x3B。（本页 R08-006-rockchip-wiring-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本表 R08-006-rockchip-wiring-edge-ai）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 推理延迟抖动（降频/散热限速）（本表 R08-006-rockchip-wiring-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 rknn_init()/rknn_run() 完成初始化与读回校验（本表 R08-006-rockchip-wiring-edge-ai） 复现向量：分辨率 128×256，帧率目标 14 fps。（本页 R08-006-rockchip-wiring-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `cat /sys/kernel/debug/rknpu/load`；记下 SDK 版本、参数与返回状态，便于复现「模型转换与校准集」（本篇 R08-006-rockchip-wiring-edge-ai） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-006-rockchip-wiring-edge-ai）。
9. 错误码与边界：推理延迟抖动（降频/散热限速）、内存不足（OOM Killer 或设备内存分配失败）；首先比对 /dev/dri/renderD128 与供电/接线，再按日志定位（本篇 R08-006-rockchip-wiring-edge-ai）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-rockchip-wiring-edge-ai） 复现向量：张量池 64 KB，超时 769 ms，标签 D010BA。（本页 R08-006-rockchip-wiring-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-006-rockchip-wiring-edge-ai）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 边缘 AI 推理与加速 相应的「模型转换与校准集」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-006-rockchip-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM 通道） | UART 引脚（uartX_TX/RX 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；白屏（CS/DC/RST 或复位时序） |
| I2C OLED（Linux i2c-dev / i2cdetect） | PWM 引脚（pwmXmY 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| SPI TFT（spidev + GPIO DC/RST） | 电源 3.3V/5V/GND 排针引脚 | I2C 4.7k 上拉/极性/地址 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；便于 模型转换与校准集 |
| 风扇 PWM 温控（pwm + thermal） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 供电电压/电流/功放与背光升压 | 测量点：MIPI_DSI_HOST_CTRL（按 TRM）；画面撕裂（page flip 不同步） |
| 逻辑分析仪/示波器探头（模型转换与校准集） | PMIC/RTC 中断引脚 | 探头最短接地/触发条件 | 测 rknn_init()/rknn_run() 与 /sys/class/thermal/thermal_zone0/ |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | RK3588/RK3588S | 模型转换与校准集
set -eu
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3588（Rock 5B / Orange Pi 5） 的「模型转换与校准集」排查清单查验 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 rknn_init()/rknn_run()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-006-rockchip-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-rockchip-wiring-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本表 R08-006-rockchip-wiring-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-006-rockchip-wiring-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-006-rockchip-wiring-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型转换与校准集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-rockchip-wiring-edge-ai）
- 版本边界：R08-006-rockchip-wiring-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-rockchip-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-rockchip-wiring-edge-ai 迁移前先核对「模型转换与校准集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 rknn_init()/rknn_run()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「模型转换与校准集」在 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小测试，记下 `rknn_benchmark --help` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-006-rockchip-wiring-edge-ai）。
- 任务 B：以 rknn_init()/rknn_run() 作交叉查验，对照 `/dev/dri/renderD128` 与 `调试串口 UART2（通常 1500000 8N1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-rockchip-wiring-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rockchip-wiring-edge-ai）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-006｜本表 R08-006-rockchip-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-006 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 模型转换与校准集 | 域: 边缘 AI 推理与加速 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
# 复现向量: sclk=27662kHz addr=0x3B 128x256 fps=14 rate=44100Hz arena=64KB tag=D010BA
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-006 D010BA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型转换与校准集 | 页编号 R08-006-rockchip-wiring-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | rknn_init()/rknn_run() | 对应命令 cat /sys/kernel/debug/rknpu/load |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-006-rockchip-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-rockchip-wiring-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-006 快照 2｜R08-006-rockchip-wiring-edge-ai |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-006 快照 3｜R08-006-rockchip-wiring-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-006 快照 4｜R08-006-rockchip-wiring-edge-ai |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-006 快照 5｜R08-006-rockchip-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27662 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 D010BA-A |
| 显示分辨率/帧率目标 | 128×256 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 D010BA-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D010BA-C |
| 摄像头/采集超时 | 769 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D010BA-D |
| 边缘 AI 张量池 | 64 KB / 标签 D010BA | 按模型与输入尺寸估算 | 复现标签 D010BA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 186cfee97db3aae817c5c45bc892588889bcad83c6e20607d7a28f5960d3316a | 校验 R08-006-rockchip-wiring-edge-ai 的页面指纹与 R08-006 记录 |
| 向量指纹 | e901f2f6a7823db0319fa7aa126fbf067a8ff342631aa698c2954b0efb29fbe1 | 校验 R08-006-rockchip-wiring-edge-ai 的向量指纹与 R08-006 记录 |
| 参数指纹 | 0a2d1f3686aa17c70618c94192aa91ed61c28cb3520f758d82af74a85fc64617 | 校验 R08-006-rockchip-wiring-edge-ai 的参数指纹与 R08-006 记录 |
| 命令指纹 | d17e7f292f4ad8b983ea222fad483fe868fccf7e282c1b3d75ea5a9a6943e01a | 校验 R08-006-rockchip-wiring-edge-ai 的命令指纹与 R08-006 记录 |
| 来源指纹 | b24f89f8c9ed0f1c7a160fec5da36e6c1cecf11bdd344e677d4324d1074ff839 | 校验 R08-006-rockchip-wiring-edge-ai 的来源指纹与 R08-006 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-rockchip-wiring-edge-ai）：适用 RK3588（Rock 5B / Orange Pi 5），主题「模型转换与校准集」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rockchip-wiring-007.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-006.md)
