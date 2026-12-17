---
title: "全志 D1 API 对照速查表：DRM/KMS 显示管线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-004）"
description: "全志 D1 API 对照速查表：DRM/KMS 显示管线；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）"
  - "全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 D1 API 对照速查表：DRM/KMS 显示管线（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-004）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-allwinner-api-display

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-004-allwinner-api-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-004-allwinner-api-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-004-allwinner-api-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-allwinner-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DRM/KMS 显示管线（本页 R08-004-allwinner-api-display）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-004-allwinner-api-display）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R08-004-allwinner-api-display）
- 核验日期：2026-12-17（本页 R08-004-allwinner-api-display）
- 本页编号：R08-004-allwinner-api-display

## 12 个核心要点

1. 围绕「DRM/KMS 显示管线」，本表聚焦 全志 D1 的 显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-004-allwinner-api-display）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-004-allwinner-api-display）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-004-allwinner-api-display）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 /dev/video0 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-004-allwinner-api-display） 复现向量：SPI 时钟 4824 kHz，I2C 地址 0x34。（本页 R08-004-allwinner-api-display）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 /dev/dri/card0 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本表 R08-004-allwinner-api-display）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本篇 R08-004-allwinner-api-display）。
7. 寄存器/控制器焦点：/dev/dri/card0 与 sunxi display engine 寄存器（按 SoC 手册）；配合 sysfs 背光亮度控制 完成初始化与读回校验（本表 R08-004-allwinner-api-display） 复现向量：分辨率 1024×64，帧率目标 58 fps。（本页 R08-004-allwinner-api-display）。
8. 命令/API 入口：`fbset -i` 配合 `ls /dev/dri/`；记下 SDK 版本、参数与返回状态，便于复现「DRM/KMS 显示管线」（本表 R08-004-allwinner-api-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-004-allwinner-api-display）。
9. 错误码与边界：画面撕裂（page flip 不同步）、分辨率不支持（panel timings/EDID 错误）；优先比对 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-004-allwinner-api-display）。
10. 接线/引脚约束：ADC/麦克风输入引脚；模块示例 PWM 调光 LED（pwm-sunxi 通道 + DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-allwinner-api-display） 复现向量：张量池 16 KB，超时 362 ms，标签 E4AFB1。（本页 R08-004-allwinner-api-display）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-allwinner-api-display）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 显示接口与图形 相应的「DRM/KMS 显示管线」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-allwinner-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（DRM/KMS 显示管线） | `spidev_test -D /dev/spidev0.0` | `/dev/i2c-1`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 ADC/麦克风输入引脚 |
| 音频接口与采集 功能 2（DRM/KMS 显示管线） | `snd_pcm_open()` | `simple-audio-card 节点`（错误：底噪大（地回路/功放供电）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 摄像头/中断输入引脚 |
| 摄像头采集与接口 功能 3（DRM/KMS 显示管线） | `fswebcam test.jpg` | `pinctrl 摄像头/CCI 引脚`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO 扩展与电平转换引脚 |
| 显示接口与图形 功能 4（DRM/KMS 显示管线） | `modetest -M sun4i-drm -c` | `pinctrl sunxi-pinctrl`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） |
| 边缘 AI 推理与加速 功能 5（DRM/KMS 显示管线） | `cv2.dnn.readNetFromONNX()` | `/proc/meminfo`（错误：算子不支持（模型转换失败）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | 全志 D1 | DRM/KMS 显示管线
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「DRM/KMS 显示管线」核对清单复核 复位/BOOT 与调试接口引脚 与 fbset -i，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-allwinner-api-display）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-allwinner-api-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本篇 R08-004-allwinner-api-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-004-allwinner-api-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-004-allwinner-api-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「DRM/KMS 显示管线」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-allwinner-api-display）
- 版本边界：R08-004-allwinner-api-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-allwinner-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-allwinner-api-display 迁移前先核对「DRM/KMS 显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位/BOOT 与调试接口引脚 与 fbset -i），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「DRM/KMS 显示管线」在 复位/BOOT 与调试接口引脚 上搭建最小复验，记下 `ls /sys/class/backlight/` 的输出，并回读 `sunxi display engine 寄存器（按 SoC 手册）`（R08-004-allwinner-api-display）。
- 任务 B：以 fbset -i 作交叉核对，对照 `pwm-backlight 节点` 与 `I2C/SPI/UART/TWI 复用引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-allwinner-api-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-allwinner-api-display）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-allwinner-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: DRM/KMS 显示管线 | 域: 显示接口与图形 | 焦点: 复位/BOOT 与调试接口引脚
# 复现向量: sclk=4824kHz addr=0x34 1024x64 fps=58 rate=22050Hz arena=16KB tag=E4AFB1
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-004 E4AFB1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：DRM/KMS 显示管线 | 页编号 R08-004-allwinner-api-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 sunxi display engine 寄存器（按 SoC 手册） |
| 关键 API/命令 | sysfs 背光亮度控制 | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-004-allwinner-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-allwinner-api-display |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-allwinner-api-display |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-allwinner-api-display |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-allwinner-api-display |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-allwinner-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4824 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 E4AFB1-A |
| 显示分辨率/帧率目标 | 1024×64 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 E4AFB1-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E4AFB1-C |
| 摄像头/采集超时 | 362 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E4AFB1-D |
| 边缘 AI 张量池 | 16 KB / 标签 E4AFB1 | 按模型与输入尺寸估算 | 复现标签 E4AFB1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e929cd03c1228c1df895e368cd7ee1317e374fea12162a9558bb4fafe26060b4 | 校验 R08-004-allwinner-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 9998c1a1a63ce6f66325a047d343454f5d4dd3fb92680e5038151ad57b5c0fac | 校验 R08-004-allwinner-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | cf476740a4737eb54d68fd264e5fa412036a3af42ae1dd6f030d89eb4738578f | 校验 R08-004-allwinner-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 411bea7fc26c8eea0548c8d0406edaf761651bbda802bc5e67972171675b1c22 | 校验 R08-004-allwinner-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 5bf05fa2735350eeeeab506251732484f2a974c6f2e064efb36cd1db4f5c6ce6 | 校验 R08-004-allwinner-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-allwinner-api-display）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「DRM/KMS 显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-allwinner-api-005.md)
- [上一轮同类速查表 R07](./r07-allwinner-api-004.md)
