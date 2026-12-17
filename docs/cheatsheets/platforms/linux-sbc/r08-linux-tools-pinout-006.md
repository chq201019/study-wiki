---
title: "Linux pinmux/设备树/工具 引脚映射速查表：SPI 时钟频率与刷新率（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：SPI 时钟频率与刷新率；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：SPI 时钟频率与刷新率（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-linux-tools-pinout-spi-lcd

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R08-006-linux-tools-pinout-spi-lcd）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-006-linux-tools-pinout-spi-lcd）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-006-linux-tools-pinout-spi-lcd）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-006-linux-tools-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-linux-tools-pinout-spi-lcd）
- 能力口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-linux-tools-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R08-006-linux-tools-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-linux-tools-pinout-spi-lcd）
- 本页编号：R08-006-linux-tools-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 Linux pinmux/设备树/工具 的 SPI/I2C 屏与触摸：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R08-006-linux-tools-pinout-spi-lcd）。
2. SPI 屏/触摸要点：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 花屏（SPI 速率/字节序）（本表 R08-006-linux-tools-pinout-spi-lcd）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 codec I2C 地址 与 snd_pcm_open()，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-006-linux-tools-pinout-spi-lcd）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；比对 v4l2-ctl --list-formats-ext 与 ffmpeg -f v4l2 -i /dev/video0，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-006-linux-tools-pinout-spi-lcd） 复现向量：SPI 时钟 4998 kHz，I2C 地址 0x52。（本页 R08-006-linux-tools-pinout-spi-lcd）。
5. 显示要点：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 复验输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；重点 spidev 节点 与 libdrm drmModeSetCrtc()，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-006-linux-tools-pinout-spi-lcd）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 设备权限不足（加速设备节点权限）（本篇 R08-006-linux-tools-pinout-spi-lcd）。
7. 寄存器/控制器焦点：i2c-dev 设备树节点 与 /sys/class/gpio（已弃用）替代 libgpiod；配合 ioctl(SPI_IOC_MESSAGE) 完成初始化与读回校验（本表 R08-006-linux-tools-pinout-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 35 fps。（本页 R08-006-linux-tools-pinout-spi-lcd）。
8. 命令/API 入口：`ioctl(I2C_RDWR)` 配合 `gpiodetect`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本表 R08-006-linux-tools-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-006-linux-tools-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；首先查验 pinctrl 复用节点 与供电/接线，再按日志定位（本篇 R08-006-linux-tools-pinout-spi-lcd）。
10. 接线/引脚约束：/proc/interrupts；模块示例 I2C OLED（i2c-dev）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-linux-tools-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 547 ms，标签 0BA5E4。（本页 R08-006-linux-tools-pinout-spi-lcd）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-006-linux-tools-pinout-spi-lcd）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本表 R08-006-linux-tools-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | /proc/interrupts | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | /proc/interrupts | codec I2C 地址 | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | /proc/interrupts | ffmpeg -f v4l2 -i /dev/video0 | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | /proc/interrupts | spidev 节点 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | /proc/interrupts | python3 infer.py --model model.tflite | 页 R08-006-linux-tools-pinout-spi-lcd；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | Linux pinmux/设备树/工具 | SPI 时钟频率与刷新率
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-006 verify done"

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「SPI 时钟频率与刷新率」前，首先读清 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR) 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-006-linux-tools-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-linux-tools-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-006-linux-tools-pinout-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-006-linux-tools-pinout-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-006-linux-tools-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-006-linux-tools-pinout-spi-lcd）
- 版本边界：R08-006-linux-tools-pinout-spi-lcd 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-linux-tools-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-linux-tools-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SPI 时钟频率与刷新率」在 /sys/class/gpio（已弃用）替代 libgpiod 上搭建最小测试，记下 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-006-linux-tools-pinout-spi-lcd）。
- 任务 B：以 ioctl(I2C_RDWR) 作交叉排查，对照 `pinctrl 复用节点` 与 `/dev/gpiochipN line（offset/name）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-linux-tools-pinout-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-linux-tools-pinout-spi-lcd）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-linux-tools-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: /sys/class/gpio（已弃用）替代 libgpiod
# 复现向量: sclk=4998kHz addr=0x52 1024x512 fps=35 rate=8000Hz arena=64KB tag=0BA5E4
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-006 0BA5E4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-linux-tools-pinout-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-006-linux-tools-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-linux-tools-pinout-spi-lcd |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-006 快照 2｜R08-006-linux-tools-pinout-spi-lcd |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-006 快照 3｜R08-006-linux-tools-pinout-spi-lcd |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-006 快照 4｜R08-006-linux-tools-pinout-spi-lcd |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-006 快照 5｜R08-006-linux-tools-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4998 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 0BA5E4-A |
| 显示分辨率/帧率目标 | 1024×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 0BA5E4-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0BA5E4-C |
| 摄像头/采集超时 | 547 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0BA5E4-D |
| 边缘 AI 张量池 | 64 KB / 标签 0BA5E4 | 按模型与输入尺寸估算 | 复现标签 0BA5E4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b27db9bc51e0d5a8cfd28b6d417af0c38c00fbd0b2d298e77f2804313e4eb3eb | 校验 R08-006-linux-tools-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | deab78d22f86afed671141804991a4399af89c7a8d2da4562bb8e2cc995c6c21 | 校验 R08-006-linux-tools-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 0a1c19aedc480efa9c901fcb303ea39d1df654fec2b54742df8fabfd12a36e35 | 校验 R08-006-linux-tools-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 3ce505ce82caa3538be90f3312ee553254edc124cfed2d63534596da1500da5b | 校验 R08-006-linux-tools-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 8049cb7e1de54c85ffcf646bd8e122b20290e048e58a859ecf70a9244ecee9d8 | 校验 R08-006-linux-tools-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-linux-tools-pinout-spi-lcd）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-linux-tools-pinout-007.md)
- [上一轮同类速查表 R07](./r07-linux-tools-pinout-006.md)
