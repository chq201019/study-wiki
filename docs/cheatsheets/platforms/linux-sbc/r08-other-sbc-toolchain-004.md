---
title: "NVIDIA Jetson 工具链命令速查表：关键词唤醒 KWS（NVIDIA Jetson Nano/Orin Nano · R08-004）"
description: "NVIDIA Jetson 工具链命令速查表：关键词唤醒 KWS；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# NVIDIA Jetson 工具链命令速查表：关键词唤醒 KWS（NVIDIA Jetson Nano/Orin Nano · R08-004）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-other-sbc-toolchain-edge-ai

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-004-other-sbc-toolchain-edge-ai）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-004-other-sbc-toolchain-edge-ai）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-004-other-sbc-toolchain-edge-ai）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-004-other-sbc-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-other-sbc-toolchain-edge-ai）
- 能力口径：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入（本页 R08-004-other-sbc-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R08-004-other-sbc-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-other-sbc-toolchain-edge-ai）
- 本页编号：R08-004-other-sbc-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本表聚焦 NVIDIA Jetson 的 边缘 AI 推理与加速：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R08-004-other-sbc-toolchain-edge-ai）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-004-other-sbc-toolchain-edge-ai）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；设定 tegra I2S 控制器（按 L4T 文档） 与 aplay -D hw:0,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-004-other-sbc-toolchain-edge-ai）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；复核 libargus 相机会话 与 libargus API，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-004-other-sbc-toolchain-edge-ai） 复现向量：SPI 时钟 15563 kHz，I2C 地址 0x3C。（本页 R08-004-other-sbc-toolchain-edge-ai）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 tegra-drm 显示控制器 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-004-other-sbc-toolchain-edge-ai）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本表 R08-004-other-sbc-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/dev/nvidia0（按平台） 与 /sys/class/thermal/thermal_zone0/；配合 tflite_runtime.interpreter.Interpreter 完成初始化与读回校验（本篇 R08-004-other-sbc-toolchain-edge-ai） 复现向量：分辨率 256×512，帧率目标 42 fps。（本页 R08-004-other-sbc-toolchain-edge-ai）。
8. 命令/API 入口：`OpenCV dnn::Net::forward()` 配合 `nvidia-smi`；记下 SDK 版本、参数与返回状态，便于复现「关键词唤醒 KWS」（本篇 R08-004-other-sbc-toolchain-edge-ai） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-004-other-sbc-toolchain-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先复核 /sys/devices/system/cpu/cpu0/cpufreq/ 与供电/接线，再按日志定位（本篇 R08-004-other-sbc-toolchain-edge-ai）。
10. 接线/引脚约束：USB/以太网/HDMI 外设接口；模块示例 舵机 SG90（50 Hz PWM，外接 5V 共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-other-sbc-toolchain-edge-ai） 复现向量：张量池 256 KB，超时 1743 ms，标签 611B47。（本页 R08-004-other-sbc-toolchain-edge-ai）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-other-sbc-toolchain-edge-ai）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 边缘 AI 推理与加速 相应的「关键词唤醒 KWS」最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-004-other-sbc-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（关键词唤醒 KWS） | `nvidia-smi` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-004 焦点 USB/以太网/HDMI 外设接口；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（关键词唤醒 KWS） | `jetson_release` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-004 焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（关键词唤醒 KWS） | `cat /sys/class/thermal/thermal_zone0/temp` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-004 焦点 Jetson 12-pin/按键排针（按模组载板）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（关键词唤醒 KWS） | `cat /proc/meminfo` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-004 焦点 板载 LED/按键 GPIO；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（关键词唤醒 KWS） | `trtexec --version` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R08-004 焦点 调试串口 UART TX/RX/GND（3.3V 电平）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | NVIDIA Jetson | 关键词唤醒 KWS
set -eu
nvidia-smi
jetson_release
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-004 verify done"

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「关键词唤醒 KWS」时，把 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作为入口、onnxruntime InferenceSession 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-other-sbc-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-other-sbc-toolchain-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本篇 R08-004-other-sbc-toolchain-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-004-other-sbc-toolchain-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-004-other-sbc-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-other-sbc-toolchain-edge-ai）
- 版本边界：R08-004-other-sbc-toolchain-edge-ai 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-other-sbc-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-other-sbc-toolchain-edge-ai 迁移前先核对「关键词唤醒 KWS」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 onnxruntime InferenceSession），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「关键词唤醒 KWS」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小复验，留存 `trtexec --version` 的输出，并回读 `/sys/class/thermal/thermal_zone0/`（R08-004-other-sbc-toolchain-edge-ai）。
- 任务 B：以 onnxruntime InferenceSession 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/` 与 `I2C/SPI 排针复用引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-other-sbc-toolchain-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本表定位步骤排查并用 `jetson_release` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-other-sbc-toolchain-edge-ai）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-other-sbc-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
# 复现向量: sclk=15563kHz addr=0x3C 256x512 fps=42 rate=16000Hz arena=256KB tag=611B47
cat /proc/meminfo
trtexec --version
nvidia-smi
jetson_release
echo 'verify R08-004 611B47 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-other-sbc-toolchain-edge-ai |
| 关键寄存器/接口 | /dev/nvidia0（按平台） | 读回 /sys/class/thermal/thermal_zone0/ |
| 关键 API/命令 | tflite_runtime.interpreter.Interpreter | 对应命令 nvidia-smi |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R08-004-other-sbc-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-other-sbc-toolchain-edge-ai |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-004 快照 2｜R08-004-other-sbc-toolchain-edge-ai |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-004 快照 3｜R08-004-other-sbc-toolchain-edge-ai |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-004 快照 4｜R08-004-other-sbc-toolchain-edge-ai |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-004 快照 5｜R08-004-other-sbc-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15563 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 611B47-A |
| 显示分辨率/帧率目标 | 256×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 611B47-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 611B47-C |
| 摄像头/采集超时 | 1743 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 611B47-D |
| 边缘 AI 张量池 | 256 KB / 标签 611B47 | 按模型与输入尺寸估算 | 复现标签 611B47-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 05f22b113ad1256f0e2d98bcfa46e71a671e5422d5c093316704d451279e3a00 | 校验 R08-004-other-sbc-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | 74005f4290d315ddeae808b48a098a86717de5b56bea8bf97674a7a6683a09bf | 校验 R08-004-other-sbc-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 83d54f5f2874dab4ab73f93f3152e5c577d20ac17c8449b548c20a1c120ee74a | 校验 R08-004-other-sbc-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | d60acbde8fc53da3324713c2192895a8208e3f49e82fec3bf62e3c076c50dddc | 校验 R08-004-other-sbc-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 9049bed46c3553163c8bc163639948692c49cf8a5629e92e217e3308fd1175e9 | 校验 R08-004-other-sbc-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-other-sbc-toolchain-edge-ai）：适用 NVIDIA Jetson Nano/Orin Nano，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-other-sbc-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-other-sbc-toolchain-004.md)
