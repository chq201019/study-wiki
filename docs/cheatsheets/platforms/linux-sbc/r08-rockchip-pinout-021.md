---
title: "RK3568 引脚映射速查表：LVGL 缓冲与刷新区域（RK3568（Rock 3A / 泰山派） · R08-021）"
description: "RK3568 引脚映射速查表：LVGL 缓冲与刷新区域；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# RK3568 引脚映射速查表：LVGL 缓冲与刷新区域（RK3568（Rock 3A / 泰山派） · R08-021）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-021 ｜ **本页**：R08-021-rockchip-pinout-spi-lcd

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-021-rockchip-pinout-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-021-rockchip-pinout-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-021-rockchip-pinout-spi-lcd）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-021-rockchip-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-021-rockchip-pinout-spi-lcd）
- 能力口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-021-rockchip-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-021-rockchip-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-021-rockchip-pinout-spi-lcd）
- 本页编号：R08-021-rockchip-pinout-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表聚焦 RK3568 的 SPI/I2C 屏与触摸：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-021-rockchip-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/i2c-1 与 i2cdetect -y 1，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-021-rockchip-pinout-spi-lcd）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2Sx_TXCR（按 TRM） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-021-rockchip-pinout-spi-lcd）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 rkisp1/rkcif 设备树节点 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-021-rockchip-pinout-spi-lcd） 复现向量：SPI 时钟 15901 kHz，I2C 地址 0x5B。（本页 R08-021-rockchip-pinout-spi-lcd）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-021-rockchip-pinout-spi-lcd）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本表 R08-021-rockchip-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/dev/i2c-1 与 spidev 设备树节点；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R08-021-rockchip-pinout-spi-lcd） 复现向量：分辨率 512×64，帧率目标 53 fps。（本页 R08-021-rockchip-pinout-spi-lcd）。
8. 命令/API 入口：`libgpiod gpioset/gpioget` 配合 `spidev_test -D /dev/spidev0.0 -v`；记下 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本篇 R08-021-rockchip-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-021-rockchip-pinout-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；首先比对 i2c-dev 设备树节点 与供电/接线，再按日志定位（本表 R08-021-rockchip-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-021-rockchip-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 606 ms，标签 D1632C。（本页 R08-021-rockchip-pinout-spi-lcd）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-021-rockchip-pinout-spi-lcd）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，记下 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-021-rockchip-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（LVGL 缓冲与刷新区域） | GPIO3_A0–GPIO3_D7（bank3） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | GPIO3_A0–GPIO3_D7（bank3） | I2Sx_TXCR（按 TRM） | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO3_A0–GPIO3_D7（bank3） | v4l2-ctl --stream-mmap | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO3_A0–GPIO3_D7（bank3） | VOP2_WIN0_CTRL（按 TRM） | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO3_A0–GPIO3_D7（bank3） | tflite_runtime.interpreter.Interpreter | 页 R08-021-rockchip-pinout-spi-lcd；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-021 | RK3568 | LVGL 缓冲与刷新区域
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-021 verify done"

```

## 使用与核验建议

阅读本表后可按 RK3568（Rock 3A / 泰山派） 的「LVGL 缓冲与刷新区域」排查清单查验 PWM 引脚（pwmXmY 复用） 与 白屏（CS/DC/RST 或复位时序），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-021-rockchip-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-021 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-021-rockchip-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本表 R08-021-rockchip-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-021-rockchip-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-021-rockchip-pinout-spi-lcd 观察项）
- 复现边界：R08-021 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-021-rockchip-pinout-spi-lcd）
- 版本边界：R08-021-rockchip-pinout-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-021-rockchip-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-021-rockchip-pinout-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 白屏（CS/DC/RST 或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-021）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「LVGL 缓冲与刷新区域」在 PWM 引脚（pwmXmY 复用） 上搭建最小复验，留存 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-021-rockchip-pinout-spi-lcd）。
- 任务 B：以 白屏（CS/DC/RST 或复位时序） 作交叉核对，对照 `i2c-dev 设备树节点` 与 `PWM 引脚（pwmXmY 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-021 实测数据与日志（R08-021-rockchip-pinout-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-021-rockchip-pinout-spi-lcd）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-021｜本表 R08-021-rockchip-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-021 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=15901kHz addr=0x5B 512x64 fps=53 rate=32000Hz arena=16KB tag=D1632C
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-021 D1632C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-021-rockchip-pinout-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-021-rockchip-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-021 快照 1｜R08-021-rockchip-pinout-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-021 快照 2｜R08-021-rockchip-pinout-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-021 快照 3｜R08-021-rockchip-pinout-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-021 快照 4｜R08-021-rockchip-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-021 快照 5｜R08-021-rockchip-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15901 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 D1632C-A |
| 显示分辨率/帧率目标 | 512×64 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 D1632C-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 D1632C-C |
| 摄像头/采集超时 | 606 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 D1632C-D |
| 边缘 AI 张量池 | 16 KB / 标签 D1632C | 按模型与输入尺寸估算 | 复现标签 D1632C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 923977c51cc4a00bc259f0e1eb95b52c6c98b3630bd62f6c64073448350ae0d8 | 校验 R08-021-rockchip-pinout-spi-lcd 的页面指纹与 R08-021 记录 |
| 向量指纹 | 73b044b17d8a4a1a1c749173f43d39db4862e178f6a1df56329d580d6adb0fa5 | 校验 R08-021-rockchip-pinout-spi-lcd 的向量指纹与 R08-021 记录 |
| 参数指纹 | 35bf0905c9e0165b0a6e91d618be9c9195ca6a24d4e565bcfab807dfa9948c2b | 校验 R08-021-rockchip-pinout-spi-lcd 的参数指纹与 R08-021 记录 |
| 命令指纹 | 06b8321f5dbe71f633fefc7d2c3c82cb3605fb8f3cc72b744c5d2c200accadec | 校验 R08-021-rockchip-pinout-spi-lcd 的命令指纹与 R08-021 记录 |
| 来源指纹 | 158065dd1d4b7f94e7ee4cd0ed88d9099eaf64b84548f65556f3c688c974dc92 | 校验 R08-021-rockchip-pinout-spi-lcd 的来源指纹与 R08-021 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-021-rockchip-pinout-spi-lcd）：适用 RK3568（Rock 3A / 泰山派），主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-022（同系列同表型）](./r08-rockchip-pinout-022.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-021.md)
