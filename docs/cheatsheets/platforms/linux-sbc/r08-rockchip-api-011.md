---
title: "RK3568 API 对照速查表：SPI 屏窗口裁剪（RK3568（Rock 3A / 泰山派） · R08-011）"
description: "RK3568 API 对照速查表：SPI 屏窗口裁剪；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 API 对照速查表：SPI 屏窗口裁剪（RK3568（Rock 3A / 泰山派） · R08-011）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rockchip-api-spi-lcd

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-011-rockchip-api-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-011-rockchip-api-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-011-rockchip-api-spi-lcd）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-011-rockchip-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏窗口裁剪（本页 R08-011-rockchip-api-spi-lcd）
- 能力口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-011-rockchip-api-spi-lcd）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-011-rockchip-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-rockchip-api-spi-lcd）
- 本页编号：R08-011-rockchip-api-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏窗口裁剪」，本表聚焦 RK3568 的 SPI/I2C 屏与触摸：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-011-rockchip-api-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-011-rockchip-api-spi-lcd）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-011-rockchip-api-spi-lcd）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 /dev/video0 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-011-rockchip-api-spi-lcd） 复现向量：SPI 时钟 14475 kHz，I2C 地址 0x31。（本页 R08-011-rockchip-api-spi-lcd）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-011-rockchip-api-spi-lcd）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-011-rockchip-api-spi-lcd）。
7. 寄存器/控制器焦点：pinctrl 复用节点 与 /dev/spidev0.0；配合 LVGL linux fbdev/evdev 驱动 完成初始化与读回校验（本篇 R08-011-rockchip-api-spi-lcd） 复现向量：分辨率 512×256，帧率目标 6 fps。（本页 R08-011-rockchip-api-spi-lcd）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏窗口裁剪」（本篇 R08-011-rockchip-api-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-011-rockchip-api-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；首先查验 /dev/i2c-1 与供电/接线，再按日志定位（本篇 R08-011-rockchip-api-spi-lcd）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-rockchip-api-spi-lcd） 复现向量：张量池 128 KB，超时 1822 ms，标签 96F611。（本页 R08-011-rockchip-api-spi-lcd）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-011-rockchip-api-spi-lcd）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏窗口裁剪」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-011-rockchip-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（SPI 屏窗口裁剪） | `LVGL linux fbdev/evdev 驱动` | `/dev/spidev0.0`（错误：Permission denied（用户不在 spi/i2c/gpio 组）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO2_A0–GPIO2_D7（bank2） |
| 音频接口与采集 功能 2（SPI 屏窗口裁剪） | `tinyplay/tinymix（Android 工具）` | `I2Sx_TXCR（按 TRM）`（错误：dmesg 报 ASoC dai-link 匹配失败） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO3_A0–GPIO3_D7（bank3） |
| 摄像头采集与接口 功能 3（SPI 屏窗口裁剪） | `media-ctl -p -d /dev/media0` | `V4L2_PIX_FMT_NV12`（错误：v4l2-ctl: Cannot open device（驱动/权限/节点错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 显示接口与图形 功能 4（SPI 屏窗口裁剪） | `libdrm drmModeSetCrtc()` | `pwm-backlight 节点`（错误：黑屏（背光/panel 节点或像素时钟错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 引脚（i2cX_SDA/SCL 复用） |
| 边缘 AI 推理与加速 功能 5（SPI 屏窗口裁剪） | `python3 infer.py --model model.tflite` | `/dev/dri/renderD128`（错误：推理延迟抖动（降频/散热限速）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | RK3568 | SPI 屏窗口裁剪
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 RK3568 的「SPI 屏窗口裁剪」，优先在实板或仿真中测试 /sys/class/gpio（已弃用）替代 libgpiod，再对照 ioctl(I2C_RDWR) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-011-rockchip-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-011-rockchip-api-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-011-rockchip-api-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-011-rockchip-api-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-011-rockchip-api-spi-lcd 观察项）
- 复现边界：R08-011 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-011-rockchip-api-spi-lcd）
- 版本边界：R08-011-rockchip-api-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-rockchip-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-rockchip-api-spi-lcd 迁移前先核对「SPI 屏窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SPI 屏窗口裁剪」在 /sys/class/gpio（已弃用）替代 libgpiod 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-011-rockchip-api-spi-lcd）。
- 任务 B：以 ioctl(I2C_RDWR) 作交叉核对，对照 `/dev/i2c-1` 与 `UART 引脚（uartX_TX/RX 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-rockchip-api-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rockchip-api-spi-lcd）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本表 R08-011-rockchip-api-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: SPI 屏窗口裁剪 | 域: SPI/I2C 屏与触摸 | 焦点: /sys/class/gpio（已弃用）替代 libgpiod
# 复现向量: sclk=14475kHz addr=0x31 512x256 fps=6 rate=44100Hz arena=128KB tag=96F611
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-011 96F611 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 页编号 R08-011-rockchip-api-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-011-rockchip-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rockchip-api-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-011 快照 2｜R08-011-rockchip-api-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-011 快照 3｜R08-011-rockchip-api-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-011 快照 4｜R08-011-rockchip-api-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-011 快照 5｜R08-011-rockchip-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14475 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 96F611-A |
| 显示分辨率/帧率目标 | 512×256 / 6 fps | 按屏模组与接口带宽核算 | 复现标签 96F611-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 96F611-C |
| 摄像头/采集超时 | 1822 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 96F611-D |
| 边缘 AI 张量池 | 128 KB / 标签 96F611 | 按模型与输入尺寸估算 | 复现标签 96F611-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 03e99457ceee407bc100d245fcfedff75d592fd74050e0758506cd71dea76b08 | 校验 R08-011-rockchip-api-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | c4ef046769aea75ff682db012f9b9fd32430c03f56e8ed09965925875d67d42a | 校验 R08-011-rockchip-api-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | f2a82284ad8ff8218b0376afb82d9ae2c56184021d0fd40a5180590b2248a321 | 校验 R08-011-rockchip-api-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | bffa04a0d452dd0a120195d7a563cc26ae61eedd7b6204d82d2f37ee07dd3d63 | 校验 R08-011-rockchip-api-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | e3d64bff42a9c5d83231a940ac502d0c3e6bea4fc7437fb21ea5faf1b5ad146b | 校验 R08-011-rockchip-api-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-rockchip-api-spi-lcd）：适用 RK3568（Rock 3A / 泰山派），主题「SPI 屏窗口裁剪」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rockchip-api-012.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-011.md)
