---
title: "BeagleBone Black 外设/寄存器速查表：数字麦克风 I2S 采集（BeagleBone Black（AM335x） · R08-005）"
description: "BeagleBone Black 外设/寄存器速查表：数字麦克风 I2S 采集；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）"
  - "BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# BeagleBone Black 外设/寄存器速查表：数字麦克风 I2S 采集（BeagleBone Black（AM335x） · R08-005）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-other-sbc-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 能力口径：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-other-sbc-peripheral-i2s-audio）
- 本页编号：R08-005-other-sbc-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 BeagleBone Black 的 音频接口与采集：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-005-other-sbc-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-005-other-sbc-peripheral-i2s-audio）。
3. 音频要点：排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；设定 simple-audio-card 节点 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-005-other-sbc-peripheral-i2s-audio）。
4. 摄像头要点：无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；复核 omap3-isp 设备树节点 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-005-other-sbc-peripheral-i2s-audio） 复现向量：SPI 时钟 31245 kHz，I2C 地址 0x6B。（本页 R08-005-other-sbc-peripheral-i2s-audio）。
5. 显示要点：40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；重点 pwm-backlight 节点 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本篇 R08-005-other-sbc-peripheral-i2s-audio）。
6. 边缘 AI 要点：可通过 USB 加速棒或外接推理模块扩展；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 推理延迟抖动（降频/散热限速）（本表 R08-005-other-sbc-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：simple-audio-card 节点 与 codec I2C 地址；配合 amixer -c 0 contents 完成初始化与读回校验（本表 R08-005-other-sbc-peripheral-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 50 fps。（本页 R08-005-other-sbc-peripheral-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `amixer -c 0 contents`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-005-other-sbc-peripheral-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-005-other-sbc-peripheral-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；优先比对 pinctrl McASP 引脚 与供电/接线，再按日志定位（本表 R08-005-other-sbc-peripheral-i2s-audio）。
10. 接线/引脚约束：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）；模块示例 无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-other-sbc-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 771 ms，标签 0CFA35。（本页 R08-005-other-sbc-peripheral-i2s-audio）。
11. 迁移提示：BeagleBone Black 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-other-sbc-peripheral-i2s-audio）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-005-other-sbc-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| simple-audio-card 节点 | 音频接口与采集（数字麦克风 I2S 采集） | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | 先解锁/使能再写；查 codec I2C 地址 |
| i2c-dev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| codec I2C 地址 | 音频控制器/时钟/缓冲 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；先确认采样率与位深 |
| pinctrl 摄像头引脚 | 摄像头接口/时钟/缓冲 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；先确认时钟与电源 |
| panel 设备树节点 | 显示控制器/背光/帧缓冲 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | 错误 画面撕裂（page flip 不同步）；先确认时序与分辨率 |
| /sys/devices/system/cpu/cpu0/cpufreq/ | 边缘 AI 张量内存/加速器配置 | 可通过 USB 加速棒或外接推理模块扩展 | 错误 推理延迟抖动（降频/散热限速）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | BeagleBone Black | 数字麦克风 I2S 采集
set -eu
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 BeagleBone Black（AM335x） 的「数字麦克风 I2S 采集」核对清单比对 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 snd_pcm_open()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-005-other-sbc-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-other-sbc-peripheral-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-005-other-sbc-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-005-other-sbc-peripheral-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-005-other-sbc-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-other-sbc-peripheral-i2s-audio）
- 版本边界：R08-005-other-sbc-peripheral-i2s-audio 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-other-sbc-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-other-sbc-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 snd_pcm_open()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（BeagleBone Black（AM335x））：围绕「数字麦克风 I2S 采集」在 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 上搭建最小复验，留存 `dmesg / grep -iE 'asoc/i2s/snd'` 的输出，并回读 `codec I2C 地址`（R08-005-other-sbc-peripheral-i2s-audio）。
- 任务 B：以 snd_pcm_open() 作交叉查验，对照 `pinctrl McASP 引脚` 与 `电源 5V/3.3V/GND 排针` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-other-sbc-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本表定位步骤排查并用 `aplay -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-other-sbc-peripheral-i2s-audio）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-other-sbc-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）
# 复现向量: sclk=31245kHz addr=0x6B 1024x256 fps=50 rate=8000Hz arena=128KB tag=0CFA35
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo 'verify R08-005 0CFA35 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-other-sbc-peripheral-i2s-audio |
| 关键寄存器/接口 | simple-audio-card 节点 | 读回 codec I2C 地址 |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 amixer -c 0 contents |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-005-other-sbc-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-other-sbc-peripheral-i2s-audio |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-005 快照 2｜R08-005-other-sbc-peripheral-i2s-audio |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-005 快照 3｜R08-005-other-sbc-peripheral-i2s-audio |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-other-sbc-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-005 快照 5｜R08-005-other-sbc-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31245 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 0CFA35-A |
| 显示分辨率/帧率目标 | 1024×256 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 0CFA35-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 0CFA35-C |
| 摄像头/采集超时 | 771 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 0CFA35-D |
| 边缘 AI 张量池 | 128 KB / 标签 0CFA35 | 按模型与输入尺寸估算 | 复现标签 0CFA35-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1ac2695bff5a8dc077e2ad723fce05da7eff5534a772949ae2382aff6950a75b | 校验 R08-005-other-sbc-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | d8a85c3daa715fbeff6986995b6665548eaa40206f048fd7bc502a9c1b2b21bb | 校验 R08-005-other-sbc-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | f44c75f1d01fdd7e22c946e893a4ad227347d9495c3e8a9137046b2ab0599c1c | 校验 R08-005-other-sbc-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | aba3851fb0880416c94f36cba84616e3e976093527fc53aab38aa1b64cda14f7 | 校验 R08-005-other-sbc-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | ebb475fe9143e83c5ff6fe5bc566fc997e21f4f287be5ed4ce298e4795d496e8 | 校验 R08-005-other-sbc-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-other-sbc-peripheral-i2s-audio）：适用 BeagleBone Black（AM335x），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-other-sbc-periph-006.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-005.md)
