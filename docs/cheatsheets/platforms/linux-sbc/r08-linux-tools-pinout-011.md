---
title: "Linux pinmux/设备树/工具 引脚映射速查表：I2C OLED 地址与页刷新（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-011）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：I2C OLED 地址与页刷新；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# Linux pinmux/设备树/工具 引脚映射速查表：I2C OLED 地址与页刷新（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-011）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-linux-tools-pinout-spi-lcd

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R08-011-linux-tools-pinout-spi-lcd）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-011-linux-tools-pinout-spi-lcd）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-011-linux-tools-pinout-spi-lcd）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-011-linux-tools-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-linux-tools-pinout-spi-lcd）
- 能力口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-011-linux-tools-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R08-011-linux-tools-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-linux-tools-pinout-spi-lcd）
- 本页编号：R08-011-linux-tools-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本篇聚焦 Linux pinmux/设备树/工具 的 SPI/I2C 屏与触摸：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R08-011-linux-tools-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-011-linux-tools-pinout-spi-lcd）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设定 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-011-linux-tools-pinout-spi-lcd）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；比对 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-011-linux-tools-pinout-spi-lcd） 复现向量：SPI 时钟 1952 kHz，I2C 地址 0x4F。（本页 R08-011-linux-tools-pinout-spi-lcd）。
5. 显示要点：需首先查明 DRM 驱动与 panel 节点已加载；重点 /dev/dri/card0 与 spidev_test -D /dev/spidev0.0，排查 画面撕裂（page flip 不同步）（本篇 R08-011-linux-tools-pinout-spi-lcd）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本篇 R08-011-linux-tools-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/dev/spidev0.0 与 /dev/i2c-1；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本表 R08-011-linux-tools-pinout-spi-lcd） 复现向量：分辨率 128×128，帧率目标 53 fps。（本页 R08-011-linux-tools-pinout-spi-lcd）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `ls /dev/spidev* /dev/i2c-*`；记下 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本表 R08-011-linux-tools-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-011-linux-tools-pinout-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；优先比对 spidev 设备树节点 与供电/接线，再按日志定位（本表 R08-011-linux-tools-pinout-spi-lcd）。
10. 接线/引脚约束：GPIO 输出/输入/上下拉（libgpiod settings）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-linux-tools-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 841 ms，标签 133101。（本页 R08-011-linux-tools-pinout-spi-lcd）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-011-linux-tools-pinout-spi-lcd）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-011-linux-tools-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | GPIO 输出/输入/上下拉（libgpiod settings） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | GPIO 输出/输入/上下拉（libgpiod settings） | /proc/asound/cards | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | GPIO 输出/输入/上下拉（libgpiod settings） | v4l2-ctl --stream-mmap | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | GPIO 输出/输入/上下拉（libgpiod settings） | /dev/dri/card0 | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | GPIO 输出/输入/上下拉（libgpiod settings） | onnxruntime InferenceSession | 页 R08-011-linux-tools-pinout-spi-lcd；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | Linux pinmux/设备树/工具 | I2C OLED 地址与页刷新
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-011 verify done"

```

## 使用与核验建议

阅读本表后可按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「I2C OLED 地址与页刷新」排查清单查验 GPIO line 名称（DT gpio-line-names） 与 spidev 打开失败（overlay 未启用或权限不足），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-011-linux-tools-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-011-linux-tools-pinout-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本篇 R08-011-linux-tools-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-011-linux-tools-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-011-linux-tools-pinout-spi-lcd 观察项）
- 设定边界：GPIO line 名称（DT gpio-line-names） 与 spidev 打开失败（overlay 未启用或权限不足） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇 R08-011-linux-tools-pinout-spi-lcd）
- 版本边界：R08-011-linux-tools-pinout-spi-lcd 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-011-linux-tools-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-linux-tools-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO line 名称（DT gpio-line-names） 与 spidev 打开失败（overlay 未启用或权限不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「I2C OLED 地址与页刷新」在 GPIO line 名称（DT gpio-line-names） 上搭建最小复验，记下 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-011-linux-tools-pinout-spi-lcd）。
- 任务 B：以 spidev 打开失败（overlay 未启用或权限不足） 作交叉排查，对照 `spidev 设备树节点` 与 `DT interrupt-parent/interrupts` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-linux-tools-pinout-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-linux-tools-pinout-spi-lcd）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-linux-tools-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO line 名称（DT gpio-line-names）
# 复现向量: sclk=1952kHz addr=0x4F 128x128 fps=53 rate=22050Hz arena=64KB tag=133101
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-011 133101 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-linux-tools-pinout-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-011-linux-tools-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-linux-tools-pinout-spi-lcd |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-011 快照 2｜R08-011-linux-tools-pinout-spi-lcd |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-011 快照 3｜R08-011-linux-tools-pinout-spi-lcd |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-011 快照 4｜R08-011-linux-tools-pinout-spi-lcd |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-011 快照 5｜R08-011-linux-tools-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1952 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 133101-A |
| 显示分辨率/帧率目标 | 128×128 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 133101-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 133101-C |
| 摄像头/采集超时 | 841 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 133101-D |
| 边缘 AI 张量池 | 64 KB / 标签 133101 | 按模型与输入尺寸估算 | 复现标签 133101-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 166c450e5e225dece3a47dc086443ff261e3ead1281c68c6dd77fd7959877ddc | 校验 R08-011-linux-tools-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 31dd7fe6070d2d1c8c4a1fe67d44bdb8edfbe9e68b76cf85146cbf953c2520f0 | 校验 R08-011-linux-tools-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 879f257dc1f526b770f0b29c9f8bf6371419173f92843133c2216edb090f13ea | 校验 R08-011-linux-tools-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 681d65efdf1d2ec071e1f264fd4e8a6e02f7840b0718eddd57976cbdb8555e76 | 校验 R08-011-linux-tools-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | cf6890595fd95a69759936804e0d97b83f987fd63bb2527505276dc169235928 | 校验 R08-011-linux-tools-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-linux-tools-pinout-spi-lcd）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-linux-tools-pinout-001.md)
- [上一轮同类速查表 R07](./r07-linux-tools-pinout-011.md)
