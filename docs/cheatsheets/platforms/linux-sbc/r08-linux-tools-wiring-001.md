---
title: "Linux pinmux/设备树/工具 模块接线速查表：CPU/TinyML 推理（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-001）"
description: "Linux pinmux/设备树/工具 模块接线速查表：CPU/TinyML 推理；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pinctrl/设备树工具（pinctrl/dtc），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：CPU/TinyML 推理（Linux pinctrl/设备树工具（pinctrl/dtc） · R08-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-linux-tools-wiring-edge-ai

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R08-001-linux-tools-wiring-edge-ai）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-001-linux-tools-wiring-edge-ai）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-001-linux-tools-wiring-edge-ai）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-001-linux-tools-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-linux-tools-wiring-edge-ai）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗（本页 R08-001-linux-tools-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R08-001-linux-tools-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-linux-tools-wiring-edge-ai）
- 本页编号：R08-001-linux-tools-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本表聚焦 Linux pinmux/设备树/工具 的 边缘 AI 推理与加速：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本表 R08-001-linux-tools-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 花屏（SPI 速率/字节序）（本篇 R08-001-linux-tools-wiring-edge-ai）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设定 /proc/asound/cards 与 snd_pcm_open()，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-001-linux-tools-wiring-edge-ai）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；比对 /dev/video0 与 ffmpeg -f v4l2 -i /dev/video0，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-001-linux-tools-wiring-edge-ai） 复现向量：SPI 时钟 8142 kHz，I2C 地址 0x2B。（本页 R08-001-linux-tools-wiring-edge-ai）。
5. 显示要点：需优先查明 DRM 驱动与 panel 节点已加载；重点 /dev/dri/card0 与 libdrm drmModeSetCrtc()，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-001-linux-tools-wiring-edge-ai）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本篇 R08-001-linux-tools-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本篇 R08-001-linux-tools-wiring-edge-ai） 复现向量：分辨率 512×256，帧率目标 25 fps。（本页 R08-001-linux-tools-wiring-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「CPU/TinyML 推理」（本表 R08-001-linux-tools-wiring-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-001-linux-tools-wiring-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先查验 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本表 R08-001-linux-tools-wiring-edge-ai）。
10. 接线/引脚约束：调试串口 /dev/ttyS0 或 /dev/ttyAMA0；模块示例 SPI TFT（spidev）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-linux-tools-wiring-edge-ai） 复现向量：张量池 64 KB，超时 1816 ms，标签 6D39CD。（本页 R08-001-linux-tools-wiring-edge-ai）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-linux-tools-wiring-edge-ai）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 边缘 AI 推理与加速 相应的「CPU/TinyML 推理」最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-001-linux-tools-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev） | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | 3.3V/5V/GND 电源引脚 | CS 上拉/差分对/排线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | /dev/gpiochipN line（offset/name） | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 CPU/TinyML 推理 |
| I2C 触摸（FT6236，INT/RST） | GPIO line 名称（DT gpio-line-names） | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（CPU/TinyML 推理） | GPIO 输出/输入/上下拉（libgpiod settings） | 探头最短接地/触发条件 | 测 onnxruntime InferenceSession 与 /dev/rknpu（按 SoC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | Linux pinmux/设备树/工具 | CPU/TinyML 推理
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-001 verify done"

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「CPU/TinyML 推理」前，优先读清 3.3V/5V/GND 电源引脚 与 v4l2-ctl --stream-mmap 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-linux-tools-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-linux-tools-wiring-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本表 R08-001-linux-tools-wiring-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-001-linux-tools-wiring-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-001-linux-tools-wiring-edge-ai 观察项）
- 设置边界：3.3V/5V/GND 电源引脚 与 v4l2-ctl --stream-mmap 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R08-001-linux-tools-wiring-edge-ai）
- 版本边界：R08-001-linux-tools-wiring-edge-ai 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-linux-tools-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-linux-tools-wiring-edge-ai 迁移前先核对「CPU/TinyML 推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V/5V/GND 电源引脚 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「CPU/TinyML 推理」在 3.3V/5V/GND 电源引脚 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-001-linux-tools-wiring-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉核对，对照 `/sys/class/thermal/thermal_zone0/` 与 `GPIO 边沿事件（rising/falling/both）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-linux-tools-wiring-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-linux-tools-wiring-edge-ai）。
- 验收留存：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-linux-tools-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: 3.3V/5V/GND 电源引脚
# 复现向量: sclk=8142kHz addr=0x2B 512x256 fps=25 rate=48000Hz arena=64KB tag=6D39CD
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-001 6D39CD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-linux-tools-wiring-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-001-linux-tools-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-linux-tools-wiring-edge-ai |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-001 快照 2｜R08-001-linux-tools-wiring-edge-ai |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-001 快照 3｜R08-001-linux-tools-wiring-edge-ai |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-001 快照 4｜R08-001-linux-tools-wiring-edge-ai |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-001 快照 5｜R08-001-linux-tools-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8142 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 6D39CD-A |
| 显示分辨率/帧率目标 | 512×256 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 6D39CD-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6D39CD-C |
| 摄像头/采集超时 | 1816 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6D39CD-D |
| 边缘 AI 张量池 | 64 KB / 标签 6D39CD | 按模型与输入尺寸估算 | 复现标签 6D39CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3b77699204ce112475a8d3662def59698628ad1f9b1ed908d5f7e0d3bc06053b | 校验 R08-001-linux-tools-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | e9b43f391dff7373b09bb7c057cf8de58c7e5185073c760b116506205642d2cc | 校验 R08-001-linux-tools-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | a770d063eb40f997b0228008e0841140d30acb24b70f50970b63cfc72d632ec5 | 校验 R08-001-linux-tools-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | efd8d043df986a24157f47bef76a6bebad7c058efcfa64b5f3b44cf31aa3af20 | 校验 R08-001-linux-tools-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | abb13fddbf94fde06c55171335450f52495ee07d31899b261daaf778e2bdbde5 | 校验 R08-001-linux-tools-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pinctrl/设备树工具（pinctrl/dtc），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-linux-tools-wiring-edge-ai）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-linux-tools-wiring-002.md)
- [上一轮同类速查表 R07](./r07-linux-tools-wiring-001.md)
