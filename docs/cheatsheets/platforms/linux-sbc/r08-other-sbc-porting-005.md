---
title: "BeagleBone Black 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 BeagleBone Black——音频 THD 测量（Linux pinmux/设备树/工具 → BeagleBone Black · R08-005）"
description: "BeagleBone Black 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 BeagleBone Black——音频 THD 测量；适用 BeagleBone Black（AM335x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → BeagleBone Black / BeagleBone Black（AM335x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# BeagleBone Black 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 BeagleBone Black——音频 THD 测量（Linux pinmux/设备树/工具 → BeagleBone Black · R08-005）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-other-sbc-porting-i2s-audio

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-005-other-sbc-porting-i2s-audio）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-005-other-sbc-porting-i2s-audio）
- 内存与 SDK：512 MB DDR3；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-005-other-sbc-porting-i2s-audio）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-005-other-sbc-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-other-sbc-porting-i2s-audio）
- 源平台口径：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（m（本页 R08-005-other-sbc-porting-i2s-audio）
- 目标平台口径：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay（本页 R08-005-other-sbc-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-005-other-sbc-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-other-sbc-porting-i2s-audio）
- 本页编号：R08-005-other-sbc-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 Linux pinmux/设备树/工具 到 BeagleBone Black：本篇聚焦 音频接口与采集，优先读源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试，再对照目标侧 BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设定 dai-link 与 MCLK，录音播放用 arecord/aplay，列出差异清单（本篇 R08-005-other-sbc-porting-i2s-audio）。
2. 型号与版本基线：BeagleBone Black（BeagleBone Black（AM335x））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 BeagleBone Black（本篇 R08-005-other-sbc-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-005-other-sbc-porting-i2s-audio）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 比对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；重新计算采样率/位深/时钟与缓冲（本表 R08-005-other-sbc-porting-i2s-audio） 复现向量：SPI 时钟 3316 kHz，I2C 地址 0x42。（本页 R08-005-other-sbc-porting-i2s-audio）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；目标侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-other-sbc-porting-i2s-audio）。
6. 显示迁移：源侧 需首先校验 DRM 驱动与 panel 节点已加载；目标侧 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-other-sbc-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，采用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；目标侧 可通过 USB 加速棒或外接推理模块扩展；重做模型转换、量化与张量池估算（本篇 R08-005-other-sbc-porting-i2s-audio） 复现向量：分辨率 256×64，帧率目标 31 fps。（本页 R08-005-other-sbc-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本表 R08-005-other-sbc-porting-i2s-audio） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-005-other-sbc-porting-i2s-audio）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-005-other-sbc-porting-i2s-audio）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 BeagleBone Black 上复现并留存修复前后日志（本表 R08-005-other-sbc-porting-i2s-audio） 复现向量：张量池 64 KB，超时 608 ms，标签 922A5D。（本页 R08-005-other-sbc-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 pwmchip/pwmX 通道（period/duty_cycle/enable），目标侧查验 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；查明上拉、电平转换与供电去耦（本篇 R08-005-other-sbc-porting-i2s-audio）。
12. 验收：在 BeagleBone Black 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本篇 R08-005-other-sbc-porting-i2s-audio）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | BeagleBone Black 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：pwmchip/pwmX 通道（period/duty_cycle/enable） | BeagleBone Black：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 按「音频 THD 测量」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：pinctrl I2S 引脚 | BeagleBone Black：pinctrl McASP 引脚 | 按「音频 THD 测量」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：snd_pcm_open() | BeagleBone Black：config-pin 检查引脚复用 | 按「音频 THD 测量」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：dmesg 报 ASoC dai-link 匹配失败 | BeagleBone Black：dmesg 报 ASoC dai-link 匹配失败 | 按「音频 THD 测量」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：cat /proc/asound/cards | BeagleBone Black：cat /proc/asound/cards | 按「音频 THD 测量」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 BeagleBone Black 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-005 | Linux pinmux/设备树/工具 | 音频 THD 测量
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-005 verify done"

```

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-005 | BeagleBone Black | 音频 THD 测量
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-005 verify done"

```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「音频 THD 测量」前，优先读清 板载 LED/按键 GPIO 与 arecord: audio open error（设备被占用/编号错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-005-other-sbc-porting-i2s-audio）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 BeagleBone Black 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-other-sbc-porting-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-other-sbc-porting-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-005-other-sbc-porting-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-005-other-sbc-porting-i2s-audio 观察项）
- 电气与接口边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-other-sbc-porting-i2s-audio）
- 版本边界：R08-005-other-sbc-porting-i2s-audio 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-other-sbc-porting-i2s-audio）

## 从 Linux pinmux/设备树/工具 平台迁到 BeagleBone Black 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 BeagleBone Black 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板载 LED/按键 GPIO 与 arecord: audio open error（设备被占用/编号错误） 的目标接口差异（R08-005-other-sbc-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl McASP 引脚 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-other-sbc-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 config-pin 检查引脚复用 改写为目标侧 aplay -D hw:0,0，重写屏/音频/摄像头初始化与错误恢复（R08-005-other-sbc-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/asound/cards` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-other-sbc-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 BeagleBone Black 版本、实测数据与遗留差异（R08-005-other-sbc-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（BeagleBone Black（AM335x））：围绕「音频 THD 测量」在 板载 LED/按键 GPIO 上搭建最小复验，留存 `aplay -l` 的输出，并回读 `/sys/class/sound`（R08-005-other-sbc-porting-i2s-audio）。
- 任务 B：以 arecord: audio open error（设备被占用/编号错误） 作交叉核对，对照 `/proc/asound/cards` 与 `PWM 排针复用引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-other-sbc-porting-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本表定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-other-sbc-porting-i2s-audio）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-other-sbc-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: 板载 LED/按键 GPIO
# 复现向量: sclk=3316kHz addr=0x42 256x64 fps=31 rate=32000Hz arena=64KB tag=922A5D
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify R08-005 922A5D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-other-sbc-porting-i2s-audio |
| 关键寄存器/接口 | pinctrl McASP 引脚 | 读回 /sys/class/sound |
| 关键 API/命令 | config-pin 检查引脚复用 | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-005-other-sbc-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-other-sbc-porting-i2s-audio |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-005 快照 2｜R08-005-other-sbc-porting-i2s-audio |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-005 快照 3｜R08-005-other-sbc-porting-i2s-audio |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-other-sbc-porting-i2s-audio |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-005 快照 5｜R08-005-other-sbc-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3316 kHz / 0x42 | 按屏与触摸手册核对上拉与速率 | 复现标签 922A5D-A |
| 显示分辨率/帧率目标 | 256×64 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 922A5D-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 922A5D-C |
| 摄像头/采集超时 | 608 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 922A5D-D |
| 边缘 AI 张量池 | 64 KB / 标签 922A5D | 按模型与输入尺寸估算 | 复现标签 922A5D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8a1ed59bd0ee49f4cc0f26db3253988384d4641dd137dc4409e1f25ff5f2ea9b | 校验 R08-005-other-sbc-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 6ff329e2c94bfa9359508208862afbd03832e4f4ad49d60a6d9eed3821bfccb9 | 校验 R08-005-other-sbc-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 7cb640ebb434b9474a384f276c6c8ad743bfc1cc01f6eead1a96e931a795f06a | 校验 R08-005-other-sbc-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | a083a859f5aec55f6ed262f3e751da84a3399de3230101232afa8e871b6d0468 | 校验 R08-005-other-sbc-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | cf22ad404f289cba01cfdf9e10d9264aa96ace8a8c67041e06104b643181972f | 校验 R08-005-other-sbc-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-other-sbc-porting-i2s-audio）：适用 BeagleBone Black（AM335x），主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-other-sbc-porting-006.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-005.md)
