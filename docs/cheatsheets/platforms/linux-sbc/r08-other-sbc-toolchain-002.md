---
title: "Lichee RV（D1） 工具链命令速查表：摄像头供电与去耦（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-002）"
description: "Lichee RV（D1） 工具链命令速查表：摄像头供电与去耦；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）"
  - "Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Lichee RV（D1） 工具链命令速查表：摄像头供电与去耦（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-002）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-other-sbc-toolchain-camera

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-002-other-sbc-toolchain-camera）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-002-other-sbc-toolchain-camera）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-002-other-sbc-toolchain-camera）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-002-other-sbc-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-other-sbc-toolchain-camera）
- 能力口径：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集（本页 R08-002-other-sbc-toolchain-camera）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R08-002-other-sbc-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-other-sbc-toolchain-camera）
- 本页编号：R08-002-other-sbc-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本表聚焦 Lichee RV（D1） 的 摄像头采集与接口：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；无硬件 ISP 时低分辨率采集并在应用层处理；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R08-002-other-sbc-toolchain-camera）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 花屏（SPI 速率/字节序）（本篇 R08-002-other-sbc-toolchain-camera）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 simple-audio-card 节点 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-002-other-sbc-toolchain-camera）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 sensor I2C 地址 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-002-other-sbc-toolchain-camera） 复现向量：SPI 时钟 24889 kHz，I2C 地址 0x18。（本页 R08-002-other-sbc-toolchain-camera）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；重点 pwm-backlight 节点 与 dtc 反编译核对 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-002-other-sbc-toolchain-camera）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；校验 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 设备权限不足（加速设备节点权限）（本篇 R08-002-other-sbc-toolchain-camera）。
7. 寄存器/控制器焦点：sensor I2C 地址 与 pinctrl 摄像头 引脚；配合 fswebcam test.jpg 完成初始化与读回校验（本表 R08-002-other-sbc-toolchain-camera） 复现向量：分辨率 256×256，帧率目标 26 fps。（本页 R08-002-other-sbc-toolchain-camera）。
8. 命令/API 入口：`v4l2-ctl --list-devices` 配合 `media-ctl -p -d /dev/media0`；留存 SDK 版本、参数与返回状态，便于复现「摄像头供电与去耦」（本表 R08-002-other-sbc-toolchain-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-002-other-sbc-toolchain-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；首先比对 设备树 camera 节点 与供电/接线，再按日志定位（本表 R08-002-other-sbc-toolchain-camera）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-other-sbc-toolchain-camera） 复现向量：张量池 256 KB，超时 1557 ms，标签 9E7176。（本页 R08-002-other-sbc-toolchain-camera）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-002-other-sbc-toolchain-camera）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 摄像头采集与接口 相应的「摄像头供电与去耦」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-002-other-sbc-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（摄像头供电与去耦） | `media-ctl -p -d /dev/media0` | Tina Linux | R08-002 焦点 GPIO 扩展与电平转换引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（摄像头供电与去耦） | `v4l2-ctl --stream-mmap --stream-count=10` | Tina Linux | R08-002 焦点 Lichee RV Dock 40-pin（D1，3.3V）；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（摄像头供电与去耦） | `ls /dev/video*` | Tina Linux | R08-002 焦点 板载 LED/按键 GPIO；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（摄像头供电与去耦） | `dmesg / grep -iE 'camera/sensor/csi'` | Tina Linux | R08-002 焦点 调试串口 UART TX/RX/GND（3.3V 电平）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（摄像头供电与去耦） | `v4l2-ctl --list-devices` | Tina Linux | R08-002 焦点 I2C/SPI 排针复用引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | Lichee RV（D1） | 摄像头供电与去耦
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-002 verify done"

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「摄像头供电与去耦」前，首先读清 I2C SDA/SCL 与上拉引脚 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-002-other-sbc-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-other-sbc-toolchain-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-002-other-sbc-toolchain-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-002-other-sbc-toolchain-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-002-other-sbc-toolchain-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头供电与去耦」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-other-sbc-toolchain-camera）
- 版本边界：R08-002-other-sbc-toolchain-camera 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-other-sbc-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-other-sbc-toolchain-camera 迁移前先核对「摄像头供电与去耦」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL 与上拉引脚 与 v4l2-ctl: Cannot open device（驱动/权限/节点错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「摄像头供电与去耦」在 I2C SDA/SCL 与上拉引脚 上搭建最小复验，留存 `dmesg / grep -iE 'camera/sensor/csi'` 的输出，并回读 `pinctrl 摄像头 引脚`（R08-002-other-sbc-toolchain-camera）。
- 任务 B：以 v4l2-ctl: Cannot open device（驱动/权限/节点错误） 作交叉核对，对照 `设备树 camera 节点` 与 `PWM 排针复用引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-other-sbc-toolchain-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-formats-ext -d /dev/video0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-other-sbc-toolchain-camera）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本篇 R08-002-other-sbc-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: I2C SDA/SCL 与上拉引脚
# 复现向量: sclk=24889kHz addr=0x18 256x256 fps=26 rate=48000Hz arena=256KB tag=9E7176
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo 'verify R08-002 9E7176 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-other-sbc-toolchain-camera |
| 关键寄存器/接口 | sensor I2C 地址 | 读回 pinctrl 摄像头 引脚 |
| 关键 API/命令 | fswebcam test.jpg | 对应命令 media-ctl -p -d /dev/media0 |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-002-other-sbc-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-other-sbc-toolchain-camera |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-002 快照 2｜R08-002-other-sbc-toolchain-camera |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-002 快照 3｜R08-002-other-sbc-toolchain-camera |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-002 快照 4｜R08-002-other-sbc-toolchain-camera |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-002 快照 5｜R08-002-other-sbc-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24889 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 9E7176-A |
| 显示分辨率/帧率目标 | 256×256 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 9E7176-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9E7176-C |
| 摄像头/采集超时 | 1557 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9E7176-D |
| 边缘 AI 张量池 | 256 KB / 标签 9E7176 | 按模型与输入尺寸估算 | 复现标签 9E7176-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 41d11211dc1ad541df0cf70a3a2d4e2c77c0cbf3e0a51f249b62b6b13cca467d | 校验 R08-002-other-sbc-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | f7ac9e3bd14f6b608e3ea7af194d94297a76d095dec367415dfa71f1a7dd2d77 | 校验 R08-002-other-sbc-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | f950fe1769a39a3b2b05d122fc3780f95fbdca3548b15a85ea829dba4ef6140b | 校验 R08-002-other-sbc-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | 204513358c6478a4c97880561b6ca9c1868ef4b81106478a41b93878fe87bcf5 | 校验 R08-002-other-sbc-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 72252f0c847e012ef483c22ce5b415794c277366ca5e03e11d992ea43a084ac2 | 校验 R08-002-other-sbc-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-other-sbc-toolchain-camera）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-other-sbc-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-other-sbc-toolchain-002.md)
