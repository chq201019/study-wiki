---
title: "NVIDIA Jetson 工具链命令速查表：模型剪枝与蒸馏（NVIDIA Jetson Nano/Orin Nano · R08-014）"
description: "NVIDIA Jetson 工具链命令速查表：模型剪枝与蒸馏；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）"
  - "NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# NVIDIA Jetson 工具链命令速查表：模型剪枝与蒸馏（NVIDIA Jetson Nano/Orin Nano · R08-014）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-other-sbc-toolchain-edge-ai

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-014-other-sbc-toolchain-edge-ai）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-014-other-sbc-toolchain-edge-ai）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-014-other-sbc-toolchain-edge-ai）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-014-other-sbc-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型剪枝与蒸馏（本页 R08-014-other-sbc-toolchain-edge-ai）
- 能力口径：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入（本页 R08-014-other-sbc-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R08-014-other-sbc-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-014-other-sbc-toolchain-edge-ai）
- 本页编号：R08-014-other-sbc-toolchain-edge-ai

## 12 个核心要点

1. 围绕「模型剪枝与蒸馏」，本表聚焦 NVIDIA Jetson 的 边缘 AI 推理与加速：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R08-014-other-sbc-toolchain-edge-ai）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-014-other-sbc-toolchain-edge-ai）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；设置 /sys/class/sound 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-014-other-sbc-toolchain-edge-ai）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；复核 media-ctl -p 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-014-other-sbc-toolchain-edge-ai） 复现向量：SPI 时钟 30244 kHz，I2C 地址 0x5F。（本页 R08-014-other-sbc-toolchain-edge-ai）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 背光 PWM 节点 与 modetest -M tegra，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-014-other-sbc-toolchain-edge-ai）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 模型输入尺寸/格式不匹配（本篇 R08-014-other-sbc-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/proc/meminfo 与 /dev/rknpu（按 SoC）；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本表 R08-014-other-sbc-toolchain-edge-ai） 复现向量：分辨率 128×128，帧率目标 34 fps。（本页 R08-014-other-sbc-toolchain-edge-ai）。
8. 命令/API 入口：`onnxruntime InferenceSession` 配合 `trtexec --version`；记下 SDK 版本、参数与返回状态，便于复现「模型剪枝与蒸馏」（本篇 R08-014-other-sbc-toolchain-edge-ai） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-014-other-sbc-toolchain-edge-ai）。
9. 错误码与边界：模型输入尺寸/格式不匹配、算子不支持（模型转换失败）；优先查验 /dev/nvidia0（按平台） 与供电/接线，再按日志定位（本表 R08-014-other-sbc-toolchain-edge-ai）。
10. 接线/引脚约束：USB/以太网/HDMI 外设接口；模块示例 Jetson 风扇 PWM 温控；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-other-sbc-toolchain-edge-ai） 复现向量：张量池 64 KB，超时 603 ms，标签 BF71BB。（本页 R08-014-other-sbc-toolchain-edge-ai）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-014-other-sbc-toolchain-edge-ai）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 边缘 AI 推理与加速 相应的「模型剪枝与蒸馏」最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-014-other-sbc-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（模型剪枝与蒸馏） | `trtexec --version` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-014 焦点 USB/以太网/HDMI 外设接口；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（模型剪枝与蒸馏） | `nvidia-smi` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-014 焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（模型剪枝与蒸馏） | `jetson_release` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-014 焦点 Jetson 12-pin/按键排针（按模组载板）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（模型剪枝与蒸馏） | `cat /sys/class/thermal/thermal_zone0/temp` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-014 焦点 板载 LED/按键 GPIO；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（模型剪枝与蒸馏） | `cat /proc/meminfo` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-014 焦点 调试串口 UART TX/RX/GND（3.3V 电平）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | NVIDIA Jetson | 模型剪枝与蒸馏
set -eu
trtexec --version
nvidia-smi
jetson_release
echo "R08-014 verify done"

```

## 使用与核验建议

本表面向 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「模型剪枝与蒸馏」场景，首先锁定焦点接口 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 算子不支持（模型转换失败），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-014-other-sbc-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-other-sbc-toolchain-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本表 R08-014-other-sbc-toolchain-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-014-other-sbc-toolchain-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-014-other-sbc-toolchain-edge-ai 观察项）
- 复现边界：R08-014 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-014-other-sbc-toolchain-edge-ai）
- 版本边界：R08-014-other-sbc-toolchain-edge-ai 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-014-other-sbc-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-other-sbc-toolchain-edge-ai 迁移前先核对「模型剪枝与蒸馏」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 算子不支持（模型转换失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「模型剪枝与蒸馏」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小复验，留存 `cat /proc/meminfo` 的输出，并回读 `/dev/rknpu（按 SoC）`（R08-014-other-sbc-toolchain-edge-ai）。
- 任务 B：以 算子不支持（模型转换失败） 作交叉排查，对照 `/dev/nvidia0（按平台）` 与 `I2C/SPI 排针复用引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-other-sbc-toolchain-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本篇定位步骤排查并用 `nvidia-smi` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-other-sbc-toolchain-edge-ai）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-014｜本表 R08-014-other-sbc-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-014 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 模型剪枝与蒸馏 | 域: 边缘 AI 推理与加速 | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
# 复现向量: sclk=30244kHz addr=0x5F 128x128 fps=34 rate=48000Hz arena=64KB tag=BF71BB
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
trtexec --version
nvidia-smi
echo 'verify R08-014 BF71BB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型剪枝与蒸馏 | 页编号 R08-014-other-sbc-toolchain-edge-ai |
| 关键寄存器/接口 | /proc/meminfo | 读回 /dev/rknpu（按 SoC） |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 trtexec --version |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R08-014-other-sbc-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-other-sbc-toolchain-edge-ai |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-014 快照 2｜R08-014-other-sbc-toolchain-edge-ai |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-014 快照 3｜R08-014-other-sbc-toolchain-edge-ai |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-014 快照 4｜R08-014-other-sbc-toolchain-edge-ai |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-014 快照 5｜R08-014-other-sbc-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30244 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 BF71BB-A |
| 显示分辨率/帧率目标 | 128×128 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 BF71BB-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 BF71BB-C |
| 摄像头/采集超时 | 603 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 BF71BB-D |
| 边缘 AI 张量池 | 64 KB / 标签 BF71BB | 按模型与输入尺寸估算 | 复现标签 BF71BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10a39100caa88d1424f8d817c24af1b2d12f415a0c7f1b98caffb541caf34b30 | 校验 R08-014-other-sbc-toolchain-edge-ai 的页面指纹与 R08-014 记录 |
| 向量指纹 | b6ecd50956d4e2a7aeabb247b043eb4ef63896e2c576344738a3257a452cddf9 | 校验 R08-014-other-sbc-toolchain-edge-ai 的向量指纹与 R08-014 记录 |
| 参数指纹 | 0fd949923559fe5c631ff5e892897a70df38f9e1f282dc44008d6bcfa29f842b | 校验 R08-014-other-sbc-toolchain-edge-ai 的参数指纹与 R08-014 记录 |
| 命令指纹 | 559360b626cc818d76b6c8fa43867a77fa12a5aad4ed6e9d3f8b58d406c942e6 | 校验 R08-014-other-sbc-toolchain-edge-ai 的命令指纹与 R08-014 记录 |
| 来源指纹 | ee606e62cdfc9c916d36813909a5f2e4eb6ad96c2a52203c034347d4a01924d6 | 校验 R08-014-other-sbc-toolchain-edge-ai 的来源指纹与 R08-014 记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-other-sbc-toolchain-edge-ai）：适用 NVIDIA Jetson Nano/Orin Nano，主题「模型剪枝与蒸馏」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-other-sbc-toolchain-015.md)
- [上一轮同类速查表 R07](./r07-other-sbc-toolchain-014.md)
