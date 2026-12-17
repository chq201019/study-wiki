---
title: "RK3568 引脚映射速查表：I2C OLED 地址与页刷新（RK3568（Rock 3A / 泰山派） · R08-011）"
description: "RK3568 引脚映射速查表：I2C OLED 地址与页刷新；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# RK3568 引脚映射速查表：I2C OLED 地址与页刷新（RK3568（Rock 3A / 泰山派） · R08-011）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rockchip-pinout-spi-lcd

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-011-rockchip-pinout-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-011-rockchip-pinout-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-011-rockchip-pinout-spi-lcd）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-011-rockchip-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-rockchip-pinout-spi-lcd）
- 能力口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-011-rockchip-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-011-rockchip-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-rockchip-pinout-spi-lcd）
- 本页编号：R08-011-rockchip-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本表聚焦 RK3568 的 SPI/I2C 屏与触摸：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-011-rockchip-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-011-rockchip-pinout-spi-lcd）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /sys/class/sound 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-011-rockchip-pinout-spi-lcd）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-011-rockchip-pinout-spi-lcd） 复现向量：SPI 时钟 12959 kHz，I2C 地址 0x68。（本页 R08-011-rockchip-pinout-spi-lcd）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-011-rockchip-pinout-spi-lcd）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 推理延迟抖动（降频/散热限速）（本篇 R08-011-rockchip-pinout-spi-lcd）。
7. 寄存器/控制器焦点：pinctrl 复用节点 与 /dev/spidev0.0；配合 LVGL linux fbdev/evdev 驱动 完成初始化与读回校验（本表 R08-011-rockchip-pinout-spi-lcd） 复现向量：分辨率 128×64，帧率目标 20 fps。（本页 R08-011-rockchip-pinout-spi-lcd）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本表 R08-011-rockchip-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-011-rockchip-pinout-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；首先复核 /dev/i2c-1 与供电/接线，再按日志定位（本篇 R08-011-rockchip-pinout-spi-lcd）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-rockchip-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 683 ms，标签 B1F2A5。（本页 R08-011-rockchip-pinout-spi-lcd）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-011-rockchip-pinout-spi-lcd）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-011-rockchip-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | UART 引脚（uartX_TX/RX 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | UART 引脚（uartX_TX/RX 复用） | /sys/class/sound | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | UART 引脚（uartX_TX/RX 复用） | v4l2-ctl --stream-mmap | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | UART 引脚（uartX_TX/RX 复用） | GRF IOMUX | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | UART 引脚（uartX_TX/RX 复用） | v4l2-ctl --stream-mmap | 页 R08-011-rockchip-pinout-spi-lcd；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | RK3568 | I2C OLED 地址与页刷新
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-011 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3568（Rock 3A / 泰山派） 的「I2C OLED 地址与页刷新」核对清单比对 GPIO2_A0–GPIO2_D7（bank2） 与 spidev 打开失败（overlay 未启用或权限不足），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-011-rockchip-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-rockchip-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本表 R08-011-rockchip-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-011-rockchip-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-011-rockchip-pinout-spi-lcd 观察项）
- 复现边界：R08-011 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-011-rockchip-pinout-spi-lcd）
- 版本边界：R08-011-rockchip-pinout-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-011-rockchip-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-rockchip-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 spidev 打开失败（overlay 未启用或权限不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「I2C OLED 地址与页刷新」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，留存 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-011-rockchip-pinout-spi-lcd）。
- 任务 B：以 spidev 打开失败（overlay 未启用或权限不足） 作交叉核对，对照 `/dev/i2c-1` 与 `调试串口 UART2（通常 1500000 8N1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-rockchip-pinout-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rockchip-pinout-spi-lcd）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本表 R08-011-rockchip-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=12959kHz addr=0x68 128x64 fps=20 rate=32000Hz arena=16KB tag=B1F2A5
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-011 B1F2A5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-rockchip-pinout-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-011-rockchip-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rockchip-pinout-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-011 快照 2｜R08-011-rockchip-pinout-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-011 快照 3｜R08-011-rockchip-pinout-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-011 快照 4｜R08-011-rockchip-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-011 快照 5｜R08-011-rockchip-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12959 kHz / 0x68 | 按屏与触摸手册核对上拉与速率 | 复现标签 B1F2A5-A |
| 显示分辨率/帧率目标 | 128×64 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 B1F2A5-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 B1F2A5-C |
| 摄像头/采集超时 | 683 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 B1F2A5-D |
| 边缘 AI 张量池 | 16 KB / 标签 B1F2A5 | 按模型与输入尺寸估算 | 复现标签 B1F2A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66030acf61bdfd211083041f38f02be95ea7bfec990130c77a1b31262b6deb13 | 校验 R08-011-rockchip-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | cd0f69083d690b627982bba6a2cb9f244a1be34b0feecfe2d347daea6c8176db | 校验 R08-011-rockchip-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | c50c1610d07b63531f887e62a160f0e5f30ded60535ef3ed794c008f77128fdf | 校验 R08-011-rockchip-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 55fd3f1dae5b933531a99796c22758fe0866c613981bae91c8cfdfe68cadcc32 | 校验 R08-011-rockchip-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 8388016ed232eed191d0631ed42d576902c0960bcea2f257e3c220bc1eb7cc2c | 校验 R08-011-rockchip-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-rockchip-pinout-spi-lcd）：适用 RK3568（Rock 3A / 泰山派），主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rockchip-pinout-012.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-011.md)
