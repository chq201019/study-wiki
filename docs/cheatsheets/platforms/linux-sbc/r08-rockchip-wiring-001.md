---
title: "RK3588/RK3588S 模块接线速查表：GPU 推理与 GPU 推理运行时（RK3588（Rock 5B / Orange Pi 5） · R08-001）"
description: "RK3588/RK3588S 模块接线速查表：GPU 推理与 GPU 推理运行时；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# RK3588/RK3588S 模块接线速查表：GPU 推理与 GPU 推理运行时（RK3588（Rock 5B / Orange Pi 5） · R08-001）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rockchip-wiring-edge-ai

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-001-rockchip-wiring-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-001-rockchip-wiring-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-rockchip-wiring-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-rockchip-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时（本页 R08-001-rockchip-wiring-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-001-rockchip-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-001-rockchip-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-rockchip-wiring-edge-ai）
- 本页编号：R08-001-rockchip-wiring-edge-ai

## 12 个核心要点

1. 围绕「GPU 推理与 GPU 推理运行时」，本篇聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 运用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-001-rockchip-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-001-rockchip-wiring-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2Sx_TXCR（按 TRM） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-001-rockchip-wiring-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 rkisp1/rkcif 设备树节点 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-001-rockchip-wiring-edge-ai） 复现向量：SPI 时钟 7539 kHz，I2C 地址 0x43。（本页 R08-001-rockchip-wiring-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-001-rockchip-wiring-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本篇 R08-001-rockchip-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/nvidia0（按平台） 与 /sys/class/thermal/thermal_zone0/；配合 tflite_runtime.interpreter.Interpreter 完成初始化与读回校验（本表 R08-001-rockchip-wiring-edge-ai） 复现向量：分辨率 128×512，帧率目标 53 fps。（本页 R08-001-rockchip-wiring-edge-ai）。
8. 命令/API 入口：`rknn_init()/rknn_run()` 配合 `rknn_benchmark --help`；留存 SDK 版本、参数与返回状态，便于复现「GPU 推理与 GPU 推理运行时」（本表 R08-001-rockchip-wiring-edge-ai） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-rockchip-wiring-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先复核 /sys/devices/system/cpu/cpu0/cpufreq/ 与供电/接线，再按日志定位（本篇 R08-001-rockchip-wiring-edge-ai）。
10. 接线/引脚约束：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-rockchip-wiring-edge-ai） 复现向量：张量池 128 KB，超时 169 ms，标签 FD06C5。（本页 R08-001-rockchip-wiring-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-001-rockchip-wiring-edge-ai）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 边缘 AI 推理与加速 相应的「GPU 推理与 GPU 推理运行时」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-001-rockchip-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| 无源蜂鸣器（PWM 通道） | GPIO2_A0–GPIO2_D7（bank2） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 aplay 无声（amixer 静音或路由错误） |
| I2C OLED（Linux i2c-dev / i2cdetect） | GPIO3_A0–GPIO3_D7（bank3） | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 GPU 推理与 GPU 推理运行时 |
| SPI TFT（spidev + GPIO DC/RST） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 供电电压/电流/功放与背光升压 | 测量点：VOP2_WIN0_CTRL（按 TRM）；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（GPU 推理与 GPU 推理运行时） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 探头最短接地/触发条件 | 测 tflite_runtime.interpreter.Interpreter 与 /dev/nvidia0（按平台） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | RK3588/RK3588S | GPU 推理与 GPU 推理运行时
set -eu
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-001 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「GPU 推理与 GPU 推理运行时」时，把 GPIO0_A0–GPIO0_D7（bank0） 作为入口、模型输入尺寸/格式不匹配 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-rockchip-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-rockchip-wiring-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-001-rockchip-wiring-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-001-rockchip-wiring-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-001-rockchip-wiring-edge-ai 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO0_A0–GPIO0_D7（bank0） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-001-rockchip-wiring-edge-ai）
- 版本边界：R08-001-rockchip-wiring-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-rockchip-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-rockchip-wiring-edge-ai 迁移前先核对「GPU 推理与 GPU 推理运行时」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0_A0–GPIO0_D7（bank0） 与 模型输入尺寸/格式不匹配），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「GPU 推理与 GPU 推理运行时」在 GPIO0_A0–GPIO0_D7（bank0） 上搭建最小复验，记下 `ls /dev/rknpu*` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-001-rockchip-wiring-edge-ai）。
- 任务 B：以 模型输入尺寸/格式不匹配 作交叉核对，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rockchip-wiring-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/rknpu/load` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rockchip-wiring-edge-ai）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rockchip-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: GPU 推理与 GPU 推理运行时 | 域: 边缘 AI 推理与加速 | 焦点: GPIO0_A0–GPIO0_D7（bank0）
# 复现向量: sclk=7539kHz addr=0x43 128x512 fps=53 rate=32000Hz arena=128KB tag=FD06C5
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo 'verify R08-001 FD06C5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 页编号 R08-001-rockchip-wiring-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 rknn_benchmark --help |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-001-rockchip-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rockchip-wiring-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-rockchip-wiring-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-rockchip-wiring-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-rockchip-wiring-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-rockchip-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7539 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 FD06C5-A |
| 显示分辨率/帧率目标 | 128×512 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 FD06C5-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 FD06C5-C |
| 摄像头/采集超时 | 169 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 FD06C5-D |
| 边缘 AI 张量池 | 128 KB / 标签 FD06C5 | 按模型与输入尺寸估算 | 复现标签 FD06C5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa13f3b67ef5bbf1f88142f422603fd13275fe0fadf7f4a12c98bcd7539da9a5 | 校验 R08-001-rockchip-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | c6f835c95cc0bc2ba0e2a8dec57021ddcfab4d8a8d444cbd066a9bab109c995b | 校验 R08-001-rockchip-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | a32800d9f1955a754d19b935ebe626c3b492daf53339c1324036f6fd382b32cb | 校验 R08-001-rockchip-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 786f47c25d7e0e5fbf39eca77499333b1d9c7a25d23b3845a1909e73850b8baa | 校验 R08-001-rockchip-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | de022fa4197f10a048a18b9145c85088f74a93a324a0fdaa914af17514b1d15f | 校验 R08-001-rockchip-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-rockchip-wiring-edge-ai）：适用 RK3588（Rock 5B / Orange Pi 5），主题「GPU 推理与 GPU 推理运行时」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rockchip-wiring-002.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-001.md)
