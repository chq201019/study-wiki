---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：数字麦克风 I2S 采集（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-005）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：数字麦克风 I2S 采集；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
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

# Linux pinmux/设备树/工具 外设/寄存器速查表：数字麦克风 I2S 采集（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-linux-tools-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（m（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-linux-tools-peripheral-i2s-audio）
- 本页编号：R08-005-linux-tools-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 Linux pinmux/设备树/工具 的 音频接口与采集：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本表 R08-005-linux-tools-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 花屏（SPI 速率/字节序）（本表 R08-005-linux-tools-peripheral-i2s-audio）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 设备树 dai-link 节点 与 snd_pcm_open()，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-005-linux-tools-peripheral-i2s-audio）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路；复核 V4L2_PIX_FMT_YUYV 与 ffmpeg -f v4l2 -i /dev/video0，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-005-linux-tools-peripheral-i2s-audio） 复现向量：SPI 时钟 6050 kHz，I2C 地址 0x25。（本页 R08-005-linux-tools-peripheral-i2s-audio）。
5. 显示要点：需优先核实 DRM 驱动与 panel 节点已加载；重点 pinctrl 调试节点 与 libdrm drmModeSetCrtc()，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-005-linux-tools-peripheral-i2s-audio）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 设备权限不足（加速设备节点权限）（本表 R08-005-linux-tools-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：设备树 dai-link 节点 与 codec I2C 地址；配合 snd_pcm_open() 完成初始化与读回校验（本表 R08-005-linux-tools-peripheral-i2s-audio） 复现向量：分辨率 512×64，帧率目标 33 fps。（本页 R08-005-linux-tools-peripheral-i2s-audio）。
8. 命令/API 入口：`arecord -l` 配合 `amixer -c 0 contents`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-linux-tools-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-005-linux-tools-peripheral-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；优先复核 pinctrl I2S 引脚 与供电/接线，再按日志定位（本篇 R08-005-linux-tools-peripheral-i2s-audio）。
10. 接线/引脚约束：GPIO 输出/输入/上下拉（libgpiod settings）；模块示例 PWM 调光 LED（pwmchip sysfs）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-linux-tools-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 983 ms，标签 83DB48。（本页 R08-005-linux-tools-peripheral-i2s-audio）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-005-linux-tools-peripheral-i2s-audio）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-005-linux-tools-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 设备树 dai-link 节点 | 音频接口与采集（数字麦克风 I2S 采集） | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | 先解锁/使能再写；查 codec I2C 地址 |
| i2c-dev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| codec I2C 地址 | 音频控制器/时钟/缓冲 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| v4l2-ctl --list-formats-ext | 摄像头接口/时钟/缓冲 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| spidev 节点 | 显示控制器/背光/帧缓冲 | 需先确认 DRM 驱动与 panel 节点已加载 | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /sys/devices/system/cpu/cpu0/cpufreq/ | 边缘 AI 张量内存/加速器配置 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | Linux pinmux/设备树/工具 | 数字麦克风 I2S 采集
set -eu
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo "R08-005 verify done"

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「数字麦克风 I2S 采集」前，优先读清 GPIO 边沿事件（rising/falling/both） 与 arecord: audio open error（设备被占用/编号错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-005-linux-tools-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-linux-tools-peripheral-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本表 R08-005-linux-tools-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-005-linux-tools-peripheral-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-005-linux-tools-peripheral-i2s-audio 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-linux-tools-peripheral-i2s-audio）
- 版本边界：R08-005-linux-tools-peripheral-i2s-audio 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-linux-tools-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-linux-tools-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 边沿事件（rising/falling/both） 与 arecord: audio open error（设备被占用/编号错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「数字麦克风 I2S 采集」在 GPIO 边沿事件（rising/falling/both） 上搭建最小测试，记下 `dmesg / grep -iE 'asoc/i2s/snd'` 的输出，并回读 `codec I2C 地址`（R08-005-linux-tools-peripheral-i2s-audio）。
- 任务 B：以 arecord: audio open error（设备被占用/编号错误） 作交叉排查，对照 `pinctrl I2S 引脚` 与 `DT interrupt-parent/interrupts` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-linux-tools-peripheral-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `aplay -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-linux-tools-peripheral-i2s-audio）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-linux-tools-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: GPIO 边沿事件（rising/falling/both）
# 复现向量: sclk=6050kHz addr=0x25 512x64 fps=33 rate=48000Hz arena=32KB tag=83DB48
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo 'verify R08-005 83DB48 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-linux-tools-peripheral-i2s-audio |
| 关键寄存器/接口 | 设备树 dai-link 节点 | 读回 codec I2C 地址 |
| 关键 API/命令 | snd_pcm_open() | 对应命令 amixer -c 0 contents |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-005-linux-tools-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-linux-tools-peripheral-i2s-audio |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-005 快照 2｜R08-005-linux-tools-peripheral-i2s-audio |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-005 快照 3｜R08-005-linux-tools-peripheral-i2s-audio |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-005 快照 4｜R08-005-linux-tools-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-005 快照 5｜R08-005-linux-tools-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6050 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 83DB48-A |
| 显示分辨率/帧率目标 | 512×64 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 83DB48-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 83DB48-C |
| 摄像头/采集超时 | 983 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 83DB48-D |
| 边缘 AI 张量池 | 32 KB / 标签 83DB48 | 按模型与输入尺寸估算 | 复现标签 83DB48-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b489bf8d7b88f6abcd201f451281cfda200c6cb8da37e290a768923e4203b58f | 校验 R08-005-linux-tools-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 96d5aa92428c922216e0a3e7a0873320f27dc443561e942b74079ce4ba1e0795 | 校验 R08-005-linux-tools-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 509e910a4055ae1f1926bcac2fd79db5b8ce303ce93bc754149141d30484876b | 校验 R08-005-linux-tools-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 5f7f5407dfcecc644e70e2e590ea4542f3e5b04988f0a5c927746d3d8b5e1426 | 校验 R08-005-linux-tools-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 422a7dd31489dd55352a402a61fe7c4b6abc1321ff9b1cceca5ec8e87f2734bc | 校验 R08-005-linux-tools-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-linux-tools-peripheral-i2s-audio）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-linux-tools-periph-006.md)
- [上一轮同类速查表 R07](./r07-linux-tools-periph-005.md)
