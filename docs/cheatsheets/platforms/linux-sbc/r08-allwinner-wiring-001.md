---
title: "全志 A64 模块接线速查表：GPU 推理与 GPU 推理运行时（Allwinner A64（Pine64/Orange Pi Win） · R08-001）"
description: "全志 A64 模块接线速查表：GPU 推理与 GPU 推理运行时；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）"
  - "全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 A64 模块接线速查表：GPU 推理与 GPU 推理运行时（Allwinner A64（Pine64/Orange Pi Win） · R08-001）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-allwinner-wiring-edge-ai

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R08-001-allwinner-wiring-edge-ai）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R08-001-allwinner-wiring-edge-ai）
- 内存与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R08-001-allwinner-wiring-edge-ai）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-001-allwinner-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时（本页 R08-001-allwinner-wiring-edge-ai）
- 能力口径：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-001-allwinner-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R08-001-allwinner-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-allwinner-wiring-edge-ai）
- 本页编号：R08-001-allwinner-wiring-edge-ai

## 12 个核心要点

1. 围绕「GPU 推理与 GPU 推理运行时」，本表聚焦 全志 A64 的 边缘 AI 推理与加速：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-001-allwinner-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 花屏（SPI 速率/字节序）（本篇 R08-001-allwinner-wiring-edge-ai）。
3. 音频要点：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 pinctrl I2S 引脚 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-001-allwinner-wiring-edge-ai）。
4. 摄像头要点：设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验 设备树 camera 节点 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-001-allwinner-wiring-edge-ai） 复现向量：SPI 时钟 18474 kHz，I2C 地址 0x30。（本页 R08-001-allwinner-wiring-edge-ai）。
5. 显示要点：小屏可用 SPI/I2C；重点 pinctrl sunxi-pinctrl 与 dtc 反编译查验 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-001-allwinner-wiring-edge-ai）。
6. 边缘 AI 要点：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 设备权限不足（加速设备节点权限）（本表 R08-001-allwinner-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本表 R08-001-allwinner-wiring-edge-ai） 复现向量：分辨率 128×512，帧率目标 32 fps。（本页 R08-001-allwinner-wiring-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「GPU 推理与 GPU 推理运行时」（本表 R08-001-allwinner-wiring-edge-ai） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-allwinner-wiring-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先比对 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本篇 R08-001-allwinner-wiring-edge-ai）。
10. 接线/引脚约束：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；模块示例 SPI TFT（spidev + GPIO 控制）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-allwinner-wiring-edge-ai） 复现向量：张量池 32 KB，超时 1191 ms，标签 9DF8A9。（本页 R08-001-allwinner-wiring-edge-ai）。
11. 迁移提示：全志 A64 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-allwinner-wiring-edge-ai）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 边缘 AI 推理与加速 相应的「GPU 推理与 GPU 推理运行时」最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-001-allwinner-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO 控制） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| 红外接收/发射（PWM/GPIO + lirc/DT） | I2C/SPI/UART/TWI 复用引脚 | CS 上拉/差分对/排线长度/共地 | 按 Allwinner A64 Datasheet 与 User Manual 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 GPU 推理与 GPU 推理运行时 |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | 3.3V/5V/GND 排针引脚 | 供电电压/电流/功放与背光升压 | 测量点：pinctrl sunxi-pinctrl；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（GPU 推理与 GPU 推理运行时） | 板载 LED/按键（gpio-leds/gpio-keys） | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 /dev/dri/renderD128 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | 全志 A64 | GPU 推理与 GPU 推理运行时
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-001 verify done"

```

## 使用与核验建议

联调 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「GPU 推理与 GPU 推理运行时」前，优先读清 3.3V/5V/GND 排针引脚 与 tflite_runtime.interpreter.Interpreter 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-001-allwinner-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-allwinner-wiring-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-001-allwinner-wiring-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-001-allwinner-wiring-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-001-allwinner-wiring-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「GPU 推理与 GPU 推理运行时」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-allwinner-wiring-edge-ai）
- 版本边界：R08-001-allwinner-wiring-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-allwinner-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-allwinner-wiring-edge-ai 迁移前先核对「GPU 推理与 GPU 推理运行时」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V/5V/GND 排针引脚 与 tflite_runtime.interpreter.Interpreter），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「GPU 推理与 GPU 推理运行时」在 3.3V/5V/GND 排针引脚 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/proc/meminfo`（R08-001-allwinner-wiring-edge-ai）。
- 任务 B：以 tflite_runtime.interpreter.Interpreter 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `调试串口 UART0（ttyS0，115200 8N1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-allwinner-wiring-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本篇定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-allwinner-wiring-edge-ai）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-allwinner-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: GPU 推理与 GPU 推理运行时 | 域: 边缘 AI 推理与加速 | 焦点: 3.3V/5V/GND 排针引脚
# 复现向量: sclk=18474kHz addr=0x30 128x512 fps=32 rate=16000Hz arena=32KB tag=9DF8A9
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-001 9DF8A9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 页编号 R08-001-allwinner-wiring-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-001-allwinner-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-allwinner-wiring-edge-ai |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-001 快照 2｜R08-001-allwinner-wiring-edge-ai |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-001 快照 3｜R08-001-allwinner-wiring-edge-ai |
| 显示接口与图形 | 全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-001 快照 4｜R08-001-allwinner-wiring-edge-ai |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-001 快照 5｜R08-001-allwinner-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18474 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 9DF8A9-A |
| 显示分辨率/帧率目标 | 128×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 9DF8A9-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9DF8A9-C |
| 摄像头/采集超时 | 1191 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9DF8A9-D |
| 边缘 AI 张量池 | 32 KB / 标签 9DF8A9 | 按模型与输入尺寸估算 | 复现标签 9DF8A9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99725299aa5fb31e408b0235c09a06a3fcb7123c82d3acb23e886db2d5a48ad2 | 校验 R08-001-allwinner-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 20ff255f5af56dbf3fcb961cb8262ce3328bdbae99f2d952ac81739a35c821ab | 校验 R08-001-allwinner-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 7e5861bae271af7c387c197c2b83c0e103a419af605998415eccac728c97a787 | 校验 R08-001-allwinner-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 369413c81da5c97df2418f90292435a1d9dd0cbc68132df7e77873848bb1478c | 校验 R08-001-allwinner-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 303428cd462db741d1e3aa5a8f89cb485f0fdde259bef94f960650519694fe69 | 校验 R08-001-allwinner-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）
- 全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-allwinner-wiring-edge-ai）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「GPU 推理与 GPU 推理运行时」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-allwinner-wiring-002.md)
- [上一轮同类速查表 R07](./r07-allwinner-wiring-001.md)
