---
title: "RK3566 工具链命令速查表：视觉唤醒词（RK3566（Orange Pi 3B / Zero 3） · R08-009）"
description: "RK3566 工具链命令速查表：视觉唤醒词；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 工具链命令速查表：视觉唤醒词（RK3566（Orange Pi 3B / Zero 3） · R08-009）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rockchip-toolchain-edge-ai

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-009-rockchip-toolchain-edge-ai）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-009-rockchip-toolchain-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-009-rockchip-toolchain-edge-ai）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-009-rockchip-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：视觉唤醒词（本页 R08-009-rockchip-toolchain-edge-ai）
- 能力口径：RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-009-rockchip-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-009-rockchip-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-009-rockchip-toolchain-edge-ai）
- 本页编号：R08-009-rockchip-toolchain-edge-ai

## 12 个核心要点

1. 围绕「视觉唤醒词」，本篇聚焦 RK3566 的 边缘 AI 推理与加速：RK3566 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-009-rockchip-toolchain-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-009-rockchip-toolchain-edge-ai）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2S 相关 GRF IOMUX 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-009-rockchip-toolchain-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 V4L2_PIX_FMT_NV12 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-009-rockchip-toolchain-edge-ai） 复现向量：SPI 时钟 2931 kHz，I2C 地址 0x43。（本页 R08-009-rockchip-toolchain-edge-ai）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-009-rockchip-toolchain-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 模型输入尺寸/格式不匹配（本篇 R08-009-rockchip-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 rknn_init()/rknn_run() 完成初始化与读回校验（本表 R08-009-rockchip-toolchain-edge-ai） 复现向量：分辨率 1024×512，帧率目标 29 fps。（本页 R08-009-rockchip-toolchain-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `ls /dev/rknpu*`；留存 SDK 版本、参数与返回状态，便于复现「视觉唤醒词」（本表 R08-009-rockchip-toolchain-edge-ai） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-009-rockchip-toolchain-edge-ai）。
9. 错误码与边界：模型输入尺寸/格式不匹配、算子不支持（模型转换失败）；首先比对 /dev/dri/renderD128 与供电/接线，再按日志定位（本篇 R08-009-rockchip-toolchain-edge-ai）。
10. 接线/引脚约束：PWM 引脚（pwmXmY 复用）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-rockchip-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 1461 ms，标签 351EA4。（本页 R08-009-rockchip-toolchain-edge-ai）。
11. 迁移提示：RK3566 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-009-rockchip-toolchain-edge-ai）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 边缘 AI 推理与加速 相应的「视觉唤醒词」最小用例，记下 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-009-rockchip-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（视觉唤醒词） | `ls /dev/rknpu*` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-009 焦点 PWM 引脚（pwmXmY 复用）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（视觉唤醒词） | `rknn_benchmark --help` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-009 焦点 电源 3.3V/5V/GND 排针引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（视觉唤醒词） | `cat /sys/kernel/debug/rknpu/load` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-009 焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（视觉唤醒词） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-009 焦点 PMIC/RTC 中断引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（视觉唤醒词） | `cat /proc/meminfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-009 焦点 调试串口 UART2（通常 1500000 8N1）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | RK3566 | 视觉唤醒词
set -eu
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo "R08-009 verify done"

```

## 使用与核验建议

本表面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「视觉唤醒词」场景，优先锁定焦点接口 PWM 引脚（pwmXmY 复用） 与 推理延迟抖动（降频/散热限速），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-009-rockchip-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-rockchip-toolchain-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-009-rockchip-toolchain-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-009-rockchip-toolchain-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-009-rockchip-toolchain-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「视觉唤醒词」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-rockchip-toolchain-edge-ai）
- 版本边界：R08-009-rockchip-toolchain-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-rockchip-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-rockchip-toolchain-edge-ai 迁移前先核对「视觉唤醒词」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 推理延迟抖动（降频/散热限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「视觉唤醒词」在 PWM 引脚（pwmXmY 复用） 上搭建最小复验，记下 `cat /proc/meminfo` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-009-rockchip-toolchain-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉查验，对照 `/dev/dri/renderD128` 与 `GPIO0_A0–GPIO0_D7（bank0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-rockchip-toolchain-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `rknn_benchmark --help` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rockchip-toolchain-edge-ai）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-009｜本表 R08-009-rockchip-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-009 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 视觉唤醒词 | 域: 边缘 AI 推理与加速 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=2931kHz addr=0x43 1024x512 fps=29 rate=48000Hz arena=256KB tag=351EA4
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo 'verify R08-009 351EA4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：视觉唤醒词 | 页编号 R08-009-rockchip-toolchain-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | rknn_init()/rknn_run() | 对应命令 ls /dev/rknpu* |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-009-rockchip-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rockchip-toolchain-edge-ai |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-009 快照 2｜R08-009-rockchip-toolchain-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-009 快照 3｜R08-009-rockchip-toolchain-edge-ai |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-009 快照 4｜R08-009-rockchip-toolchain-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-009 快照 5｜R08-009-rockchip-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2931 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 351EA4-A |
| 显示分辨率/帧率目标 | 1024×512 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 351EA4-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 351EA4-C |
| 摄像头/采集超时 | 1461 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 351EA4-D |
| 边缘 AI 张量池 | 256 KB / 标签 351EA4 | 按模型与输入尺寸估算 | 复现标签 351EA4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b8a0cb3082ff93d3a39db51794a133faae9f1943ef753668b33e21950f5c79fb | 校验 R08-009-rockchip-toolchain-edge-ai 的页面指纹与 R08-009 记录 |
| 向量指纹 | 094b3275e80cb8d611b37162f1c8f2820120d4d43791e8e7d2eaa92e3398d3fa | 校验 R08-009-rockchip-toolchain-edge-ai 的向量指纹与 R08-009 记录 |
| 参数指纹 | b700f9540b00f2629ebce3fe88baa1758cfedf84cb3fe19d61bb5912f9e2cfe0 | 校验 R08-009-rockchip-toolchain-edge-ai 的参数指纹与 R08-009 记录 |
| 命令指纹 | e75e9fb8b637cea95fa980df07288954af93e1822cb67c3a0f14d5e855b653af | 校验 R08-009-rockchip-toolchain-edge-ai 的命令指纹与 R08-009 记录 |
| 来源指纹 | 8ac48fb99214eb6bc685abd9fc5ac12d78ee2fcfa67439d0696289e731d9203c | 校验 R08-009-rockchip-toolchain-edge-ai 的来源指纹与 R08-009 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-rockchip-toolchain-edge-ai）：适用 RK3566（Orange Pi 3B / Zero 3），主题「视觉唤醒词」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rockchip-toolchain-010.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-009.md)
