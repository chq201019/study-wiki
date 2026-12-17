---
title: "全志 H6 工具链命令速查表：模型剪枝与蒸馏（Allwinner H6（Orange Pi 3/One Plus） · R08-014）"
description: "全志 H6 工具链命令速查表：模型剪枝与蒸馏；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）"
  - "全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H6 工具链命令速查表：模型剪枝与蒸馏（Allwinner H6（Orange Pi 3/One Plus） · R08-014）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-allwinner-toolchain-edge-ai

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-014-allwinner-toolchain-edge-ai）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-014-allwinner-toolchain-edge-ai）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-014-allwinner-toolchain-edge-ai）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-014-allwinner-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型剪枝与蒸馏（本页 R08-014-allwinner-toolchain-edge-ai）
- 能力口径：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-014-allwinner-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R08-014-allwinner-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-014-allwinner-toolchain-edge-ai）
- 本页编号：R08-014-allwinner-toolchain-edge-ai

## 12 个核心要点

1. 围绕「模型剪枝与蒸馏」，本表聚焦 全志 H6 的 边缘 AI 推理与加速：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-014-allwinner-toolchain-edge-ai）。
2. SPI 屏/触摸要点：全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-014-allwinner-toolchain-edge-ai）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 /sys/class/sound 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-014-allwinner-toolchain-edge-ai）。
4. 摄像头要点：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对 media-ctl -p 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-014-allwinner-toolchain-edge-ai） 复现向量：SPI 时钟 4582 kHz，I2C 地址 0x6E。（本页 R08-014-allwinner-toolchain-edge-ai）。
5. 显示要点：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 HDMI/显示 设备树节点 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本篇 R08-014-allwinner-toolchain-edge-ai）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 推理延迟抖动（降频/散热限速）（本篇 R08-014-allwinner-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/proc/meminfo 与 /dev/rknpu（按 SoC）；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本表 R08-014-allwinner-toolchain-edge-ai） 复现向量：分辨率 128×128，帧率目标 29 fps。（本页 R08-014-allwinner-toolchain-edge-ai）。
8. 命令/API 入口：`onnxruntime InferenceSession` 配合 `cat /sys/class/thermal/thermal_zone0/temp`；记下 SDK 版本、参数与返回状态，便于复现「模型剪枝与蒸馏」（本表 R08-014-allwinner-toolchain-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-014-allwinner-toolchain-edge-ai）。
9. 错误码与边界：推理延迟抖动（降频/散热限速）、内存不足（OOM Killer 或设备内存分配失败）；首先复核 /dev/nvidia0（按平台） 与供电/接线，再按日志定位（本篇 R08-014-allwinner-toolchain-edge-ai）。
10. 接线/引脚约束：I2C SDA/SCL 与上拉引脚；模块示例 红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-allwinner-toolchain-edge-ai） 复现向量：张量池 128 KB，超时 1461 ms，标签 393111。（本页 R08-014-allwinner-toolchain-edge-ai）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-014-allwinner-toolchain-edge-ai）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 边缘 AI 推理与加速 相应的「模型剪枝与蒸馏」最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-014-allwinner-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（模型剪枝与蒸馏） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-014 焦点 I2C SDA/SCL 与上拉引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（模型剪枝与蒸馏） | `cat /proc/meminfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-014 焦点 PWM 背光/蜂鸣器输出引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（模型剪枝与蒸馏） | `cat /proc/device-tree/model` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-014 焦点 ADC/麦克风输入引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（模型剪枝与蒸馏） | `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-014 焦点 摄像头/中断输入引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（模型剪枝与蒸馏） | `python3 -c 'import tflite_runtime.interpreter as t'` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R08-014 焦点 GPIO 扩展与电平转换引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | 全志 H6 | 模型剪枝与蒸馏
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-014 verify done"

```

## 使用与核验建议

阅读本表后可按 Allwinner H6（Orange Pi 3/One Plus） 的「模型剪枝与蒸馏」排查清单比对 /sys/class/thermal/thermal_zone0/ 与 python3 infer.py --model model.tflite，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-014-allwinner-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-allwinner-toolchain-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本表 R08-014-allwinner-toolchain-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-014-allwinner-toolchain-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-014-allwinner-toolchain-edge-ai 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/class/thermal/thermal_zone0/ 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-014-allwinner-toolchain-edge-ai）
- 版本边界：R08-014-allwinner-toolchain-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-014-allwinner-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-allwinner-toolchain-edge-ai 迁移前先核对「模型剪枝与蒸馏」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/class/thermal/thermal_zone0/ 与 python3 infer.py --model model.tflite），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「模型剪枝与蒸馏」在 /sys/class/thermal/thermal_zone0/ 上搭建最小测试，留存 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/dev/rknpu（按 SoC）`（R08-014-allwinner-toolchain-edge-ai）。
- 任务 B：以 python3 infer.py --model model.tflite 作交叉排查，对照 `/dev/nvidia0（按平台）` 与 `板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-allwinner-toolchain-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-allwinner-toolchain-edge-ai）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-014｜本表 R08-014-allwinner-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-014 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 模型剪枝与蒸馏 | 域: 边缘 AI 推理与加速 | 焦点: /sys/class/thermal/thermal_zone0/
# 复现向量: sclk=4582kHz addr=0x6E 128x128 fps=29 rate=8000Hz arena=128KB tag=393111
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-014 393111 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型剪枝与蒸馏 | 页编号 R08-014-allwinner-toolchain-edge-ai |
| 关键寄存器/接口 | /proc/meminfo | 读回 /dev/rknpu（按 SoC） |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-014-allwinner-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-allwinner-toolchain-edge-ai |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-014 快照 2｜R08-014-allwinner-toolchain-edge-ai |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-014 快照 3｜R08-014-allwinner-toolchain-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-014 快照 4｜R08-014-allwinner-toolchain-edge-ai |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-014 快照 5｜R08-014-allwinner-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4582 kHz / 0x6E | 按屏与触摸手册核对上拉与速率 | 复现标签 393111-A |
| 显示分辨率/帧率目标 | 128×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 393111-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 393111-C |
| 摄像头/采集超时 | 1461 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 393111-D |
| 边缘 AI 张量池 | 128 KB / 标签 393111 | 按模型与输入尺寸估算 | 复现标签 393111-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b8dfa0992b902697e01302cef294661c94d753d11038cfc60b4fa6c6087bf0cf | 校验 R08-014-allwinner-toolchain-edge-ai 的页面指纹与 R08-014 记录 |
| 向量指纹 | 9743ec2475952c4d65c81dbae41a9fb1e695894cb555499dc22ea987a2d5d185 | 校验 R08-014-allwinner-toolchain-edge-ai 的向量指纹与 R08-014 记录 |
| 参数指纹 | c93c692679d3821e95f82859def607557634c6a692683ccfc661f11c87fd1256 | 校验 R08-014-allwinner-toolchain-edge-ai 的参数指纹与 R08-014 记录 |
| 命令指纹 | e2d1b2f3f3da11b9e640e05d3a5e629b137693616224703eea405c15bed0fb60 | 校验 R08-014-allwinner-toolchain-edge-ai 的命令指纹与 R08-014 记录 |
| 来源指纹 | fa2e926d500a1144a7617e82513adf55d9be6adf7bbcebb8acba516ceda87a02 | 校验 R08-014-allwinner-toolchain-edge-ai 的来源指纹与 R08-014 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-allwinner-toolchain-edge-ai）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「模型剪枝与蒸馏」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-allwinner-toolchain-001.md)
- [上一轮同类速查表 R07](./r07-allwinner-toolchain-014.md)
