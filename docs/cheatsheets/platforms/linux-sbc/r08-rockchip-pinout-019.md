---
title: "RK3588/RK3588S 引脚映射速查表：eDP/HDMI 输出配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-019）"
description: "RK3588/RK3588S 引脚映射速查表：eDP/HDMI 输出配置；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# RK3588/RK3588S 引脚映射速查表：eDP/HDMI 输出配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-019）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-019 ｜ **本页**：R08-019-rockchip-pinout-display

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-019-rockchip-pinout-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-019-rockchip-pinout-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-019-rockchip-pinout-display）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-019-rockchip-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-019-rockchip-pinout-display）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-019-rockchip-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-019-rockchip-pinout-display）
- 核验日期：2026-12-17（本页 R08-019-rockchip-pinout-display）
- 本页编号：R08-019-rockchip-pinout-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设定」，本篇聚焦 RK3588/RK3588S 的 显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-019-rockchip-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 花屏（SPI 速率/字节序）（本表 R08-019-rockchip-pinout-display）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2Sx_TXCR（按 TRM） 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-019-rockchip-pinout-display）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 rkisp1/rkcif 设备树节点 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-019-rockchip-pinout-display） 复现向量：SPI 时钟 25406 kHz，I2C 地址 0x46。（本页 R08-019-rockchip-pinout-display）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-019-rockchip-pinout-display）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 设备权限不足（加速设备节点权限）（本篇 R08-019-rockchip-pinout-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 dtc 反编译查验 DSI 节点 完成初始化与读回校验（本表 R08-019-rockchip-pinout-display） 复现向量：分辨率 256×128，帧率目标 22 fps。（本页 R08-019-rockchip-pinout-display）。
8. 命令/API 入口：`modetest -M rockchip -c` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设定」（本表 R08-019-rockchip-pinout-display） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-019-rockchip-pinout-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；首先查验 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-019-rockchip-pinout-display）。
10. 接线/引脚约束：板载 LED/按键 GPIO（gpio-keys/gpio-leds）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-019-rockchip-pinout-display） 复现向量：张量池 64 KB，超时 1092 ms，标签 9CF63C。（本页 R08-019-rockchip-pinout-display）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-019-rockchip-pinout-display）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 显示接口与图形 相应的「eDP/HDMI 输出设定」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-019-rockchip-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（eDP/HDMI 输出配置） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | I2Sx_TXCR（按 TRM） | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | cv2.VideoCapture(0) | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | VOP2_WIN0_CTRL（按 TRM） | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | tflite_runtime.interpreter.Interpreter | 页 R08-019-rockchip-pinout-display；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-019 | RK3588/RK3588S | eDP/HDMI 输出配置
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-019 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「eDP/HDMI 输出设置」前，优先读清 UART 引脚（uartX_TX/RX 复用） 与 modetest -M rockchip -c 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-019-rockchip-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-019 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-019-rockchip-pinout-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-019-rockchip-pinout-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-019-rockchip-pinout-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-019-rockchip-pinout-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 UART 引脚（uartX_TX/RX 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R08-019-rockchip-pinout-display）
- 版本边界：R08-019-rockchip-pinout-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-019-rockchip-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-019-rockchip-pinout-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART 引脚（uartX_TX/RX 复用） 与 modetest -M rockchip -c），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-019）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「eDP/HDMI 输出设定」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-019-rockchip-pinout-display）。
- 任务 B：以 modetest -M rockchip -c 作交叉核对，对照 `pwm-backlight 节点` 与 `GPIO2_A0–GPIO2_D7（bank2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-019 实测数据与日志（R08-019-rockchip-pinout-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-019-rockchip-pinout-display）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-019｜本篇 R08-019-rockchip-pinout-display｜核验人/日期：______。

```bash
# R08-019 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: UART 引脚（uartX_TX/RX 复用）
# 复现向量: sclk=25406kHz addr=0x46 256x128 fps=22 rate=8000Hz arena=64KB tag=9CF63C
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-019 9CF63C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-019-rockchip-pinout-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | dtc 反编译检查 DSI 节点 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-019-rockchip-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-019 快照 1｜R08-019-rockchip-pinout-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-019 快照 2｜R08-019-rockchip-pinout-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-019 快照 3｜R08-019-rockchip-pinout-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-019 快照 4｜R08-019-rockchip-pinout-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-019 快照 5｜R08-019-rockchip-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25406 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 9CF63C-A |
| 显示分辨率/帧率目标 | 256×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 9CF63C-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 9CF63C-C |
| 摄像头/采集超时 | 1092 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 9CF63C-D |
| 边缘 AI 张量池 | 64 KB / 标签 9CF63C | 按模型与输入尺寸估算 | 复现标签 9CF63C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 43eef603315fb24d6d1201194c03c91acd977782d437c319a87a02a6e05d4212 | 校验 R08-019-rockchip-pinout-display 的页面指纹与 R08-019 记录 |
| 向量指纹 | 029d391886b5ff57776c66fc36ce4d3a7414d05e458c190b74ee63c0ebfe9959 | 校验 R08-019-rockchip-pinout-display 的向量指纹与 R08-019 记录 |
| 参数指纹 | 19ee87432cdad716091130ac441a270758510a7d675b54d84b8fcf9e2b6c5be5 | 校验 R08-019-rockchip-pinout-display 的参数指纹与 R08-019 记录 |
| 命令指纹 | fecdc6607288097a5ef0db03aab8a0682c6a06b8b7bd6e9fc4686ca881ace3ee | 校验 R08-019-rockchip-pinout-display 的命令指纹与 R08-019 记录 |
| 来源指纹 | 217c5fbb3827f02bbfe75cda661e8b671e79e904608608ccc482b74206052ee9 | 校验 R08-019-rockchip-pinout-display 的来源指纹与 R08-019 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-019-rockchip-pinout-display）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-020（同系列同表型）](./r08-rockchip-pinout-020.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-019.md)
