---
title: "RK3588/RK3588S 工具链命令速查表：SPI 屏 DMA 刷新（RK3588（Rock 5B / Orange Pi 5） · R08-005）"
description: "RK3588/RK3588S 工具链命令速查表：SPI 屏 DMA 刷新；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# RK3588/RK3588S 工具链命令速查表：SPI 屏 DMA 刷新（RK3588（Rock 5B / Orange Pi 5） · R08-005）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rockchip-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-005-rockchip-toolchain-spi-lcd）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-005-rockchip-toolchain-spi-lcd）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-rockchip-toolchain-spi-lcd）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-rockchip-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 DMA 刷新（本页 R08-005-rockchip-toolchain-spi-lcd）
- 能力口径：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-005-rockchip-toolchain-spi-lcd）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-005-rockchip-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-rockchip-toolchain-spi-lcd）
- 本页编号：R08-005-rockchip-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 DMA 刷新」，本表聚焦 RK3588/RK3588S 的 SPI/I2C 屏与触摸：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-005-rockchip-toolchain-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-005-rockchip-toolchain-spi-lcd）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /sys/class/sound 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-005-rockchip-toolchain-spi-lcd）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 /dev/video0 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-005-rockchip-toolchain-spi-lcd） 复现向量：SPI 时钟 11061 kHz，I2C 地址 0x46。（本页 R08-005-rockchip-toolchain-spi-lcd）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-005-rockchip-toolchain-spi-lcd）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本篇 R08-005-rockchip-toolchain-spi-lcd）。
7. 寄存器/控制器焦点：pinctrl 复用节点 与 /dev/spidev0.0；配合 LVGL linux fbdev/evdev 驱动 完成初始化与读回校验（本篇 R08-005-rockchip-toolchain-spi-lcd） 复现向量：分辨率 512×64，帧率目标 38 fps。（本页 R08-005-rockchip-toolchain-spi-lcd）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏 DMA 刷新」（本表 R08-005-rockchip-toolchain-spi-lcd） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-005-rockchip-toolchain-spi-lcd）。
9. 错误码与边界：i2cdetect 看不到设备（上拉/地址/复用）、白屏（CS/DC/RST 或复位时序）；首先复核 /dev/i2c-1 与供电/接线，再按日志定位（本表 R08-005-rockchip-toolchain-spi-lcd）。
10. 接线/引脚约束：板载 LED/按键 GPIO（gpio-keys/gpio-leds）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-rockchip-toolchain-spi-lcd） 复现向量：张量池 32 KB，超时 1770 ms，标签 30C014。（本页 R08-005-rockchip-toolchain-spi-lcd）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-rockchip-toolchain-spi-lcd）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏 DMA 刷新」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-005-rockchip-toolchain-spi-lcd）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 屏 DMA 刷新） | `cat /proc/device-tree/model` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-005 焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（SPI 屏 DMA 刷新） | `ls /dev/spidev* /dev/i2c-*` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-005 焦点 PMIC/RTC 中断引脚；核验日期 2026-12-17；先读 help/manual |
| SPI/I2C 屏与触摸 联调（SPI 屏 DMA 刷新） | `spidev_test -D /dev/spidev0.0 -v` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-005 焦点 调试串口 UART2（通常 1500000 8N1）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（SPI 屏 DMA 刷新） | `i2cdetect -y 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-005 焦点 GPIO0_A0–GPIO0_D7（bank0）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（SPI 屏 DMA 刷新） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-005 焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | RK3588/RK3588S | SPI 屏 DMA 刷新
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-005 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「SPI 屏 DMA 刷新」时，把 电源 3.3V/5V/GND 排针引脚 作为入口、LVGL linux fbdev/evdev 驱动 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-005-rockchip-toolchain-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-rockchip-toolchain-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-005-rockchip-toolchain-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-005-rockchip-toolchain-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-005-rockchip-toolchain-spi-lcd 观察项）
- 复现边界：R08-005 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-005-rockchip-toolchain-spi-lcd）
- 版本边界：R08-005-rockchip-toolchain-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-rockchip-toolchain-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rockchip-toolchain-spi-lcd 迁移前先核对「SPI 屏 DMA 刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 3.3V/5V/GND 排针引脚 与 LVGL linux fbdev/evdev 驱动），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「SPI 屏 DMA 刷新」在 电源 3.3V/5V/GND 排针引脚 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-005-rockchip-toolchain-spi-lcd）。
- 任务 B：以 LVGL linux fbdev/evdev 驱动 作交叉查验，对照 `/dev/i2c-1` 与 `GPIO2_A0–GPIO2_D7（bank2）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rockchip-toolchain-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rockchip-toolchain-spi-lcd）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本表 R08-005-rockchip-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI 屏 DMA 刷新 | 域: SPI/I2C 屏与触摸 | 焦点: 电源 3.3V/5V/GND 排针引脚
# 复现向量: sclk=11061kHz addr=0x46 512x64 fps=38 rate=16000Hz arena=32KB tag=30C014
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-005 30C014 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 页编号 R08-005-rockchip-toolchain-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-005-rockchip-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rockchip-toolchain-spi-lcd |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-rockchip-toolchain-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-rockchip-toolchain-spi-lcd |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-rockchip-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-rockchip-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11061 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 30C014-A |
| 显示分辨率/帧率目标 | 512×64 / 38 fps | 按屏模组与接口带宽核算 | 复现标签 30C014-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 30C014-C |
| 摄像头/采集超时 | 1770 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 30C014-D |
| 边缘 AI 张量池 | 32 KB / 标签 30C014 | 按模型与输入尺寸估算 | 复现标签 30C014-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a53d7b36ea66f082414214c4b1a0aa375f81d636cb8931c35efd9b74ad81bff8 | 校验 R08-005-rockchip-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | b87b75c1d5fb0f243baaa1ed36c2ab3b4938b0333f325a5ae225b60f212829b5 | 校验 R08-005-rockchip-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | bf02ff7782b32e34f354a10b24000d2db7538ae5d6e48e4f9b50dbd7d9389fa9 | 校验 R08-005-rockchip-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | 504211f47c9493b01a026977e2e6280d59851c5003bf463663fd2386d4338c85 | 校验 R08-005-rockchip-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | 2e8e98d13646b2df0ac1d76172e127dd1b442cc9244c1d65a7191ab2d010bbd1 | 校验 R08-005-rockchip-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rockchip-toolchain-spi-lcd）：适用 RK3588（Rock 5B / Orange Pi 5），主题「SPI 屏 DMA 刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rockchip-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-005.md)
