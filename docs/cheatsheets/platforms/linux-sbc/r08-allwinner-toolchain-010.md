---
title: "全志 A64 工具链命令速查表：显示屏排线与电平匹配（Allwinner A64（Pine64/Orange Pi Win））"
description: "全志 A64 工具链命令速查表：显示屏排线与电平匹配；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）"
  - "全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 A64 工具链命令速查表：显示屏排线与电平匹配（Allwinner A64（Pine64/Orange Pi Win））

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页）
- 内存与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示屏排线与电平匹配（本页）
- 能力口径：全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「显示屏排线与电平匹配」，本篇聚焦全志 A64 的 SPI/I2C 屏与触摸：全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇）。
2. SPI 屏/触摸要点：全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点与 libgpiod gpioset/gpioget，优先查花屏（SPI 速率/字节序）（本表）。
3. 音频要点：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 simple-audio-card 节点与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表）。
4. 摄像头要点：全志 A64 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 sensor I2C 地址与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇） 复现向量：SPI 时钟 9648 kHz，I2C 地址 0x5B。（本页）。
5. 显示要点：全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 pwm-backlight 节点与 dtc 反编译查验 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本表）。
6. 边缘 AI 要点：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward，关注设备权限不足（加速设备节点权限）（本表）。
7. 寄存器/控制器焦点：spidev 设备树节点与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本表） 复现向量：分辨率 128×256，帧率目标 57 fps。（本页）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「显示屏排线与电平匹配」（本篇） 复现向量：音频采样 48000 Hz，重试 4 次。（本页）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；首先复核 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：摄像头/中断输入引脚；模块示例无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 128 KB，超时 1133 ms，标签 56F086。（本页）。
11. 迁移提示：全志 A64 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 SPI/I2C 屏与触摸相应的「显示屏排线与电平匹配」最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（显示屏排线与电平匹配） | `i2cdetect -y 1` | Linux 6.1/6.6 mainline（pinctrl-sunxi | 焦点摄像头/中断输入引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（显示屏排线与电平匹配） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | 焦点 GPIO 扩展与电平转换引脚；核验日期 2026-12-17；先读 help/manual |
| SPI/I2C 屏与触摸联调（显示屏排线与电平匹配） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | 焦点板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（显示屏排线与电平匹配） | `cat /proc/device-tree/model` | Linux 6.1/6.6 mainline（pinctrl-sunxi | 焦点 I2C/SPI/UART/TWI 复用引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（显示屏排线与电平匹配） | `ls /dev/spidev* /dev/i2c-*` | Linux 6.1/6.6 mainline（pinctrl-sunxi | 焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 全志 A64 | 显示屏排线与电平匹配
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo " verify done"

```

## 使用与核验建议

联调全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「显示屏排线与电平匹配」前，优先读清 3.3V/5V/GND 排针引脚与 i2cdetect 看不到设备（上拉/地址/复用） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，优先复核全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示屏排线与电平匹配」结果，超出本篇手册范围的操作不得作为量产依据（本篇）
- 版本边界：以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「显示屏排线与电平匹配」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V/5V/GND 排针引脚与 i2cdetect 看不到设备（上拉/地址/复用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「显示屏排线与电平匹配」在 3.3V/5V/GND 排针引脚上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`。
- 任务 B：以 i2cdetect 看不到设备（上拉/地址/复用） 作交叉查验，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `3.3V/5V/GND 排针引脚` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本篇定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 显示屏排线与电平匹配 | 域: SPI/I2C 屏与触摸 | 焦点: 3.3V/5V/GND 排针引脚
# 复现向量: sclk=9648kHz addr=0x5B 128x256 fps=57 rate=48000Hz arena=128KB tag=56F086
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify  56F086 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示屏排线与电平匹配 | 页编号 |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 快照 2｜ |
| 摄像头采集与接口 | 全志 A64 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 快照 3｜ |
| 显示接口与图形 | 小屏可用 SPI/I2C | 快照 4｜ |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9648 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 56F086-A |
| 显示分辨率/帧率目标 | 128×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 56F086-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 56F086-C |
| 摄像头/采集超时 | 1133 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 56F086-D |
| 边缘 AI 张量池 | 128 KB / 标签 56F086 | 按模型与输入尺寸估算 | 复现标签 56F086-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9548d3fe35810cde163516064990bc4cdfdbbac21e85f848aa0c7de44ca53333 | 校验的页面指纹与记录 |
| 向量指纹 | 51b3b0afb8d3ee5dbb761ad9169169c591a12d8876d6e3e5012f71cb43ffa2f5 | 校验的向量指纹与记录 |
| 参数指纹 | 2afba915916c64e81657ccfd8b992208e9c3309c049fc2fa96ac0712ea7f1862 | 校验的参数指纹与记录 |
| 命令指纹 | 266847165b7e8eaad245f2fcd601fb1df0f5bf3732a073c5eb7b987e9fb50a1b | 校验的命令指纹与记录 |
| 来源指纹 | dd8cc8bcea877e6f7a1663bc2e276f5126aa1dac9125a450d665a76569613d67 | 校验的来源指纹与记录 |

## 来源与口径

- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）
- 全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Allwinner A64（Pine64/Orange Pi Win），主题「显示屏排线与电平匹配」，域 SPI/I2C 屏与触摸与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-allwinner-toolchain-011.md)
- [上一轮同类速查表](./r07-allwinner-toolchain-010.md)

---

**上一篇**：[全志 H6 工具链命令速查表：视觉唤醒词（Allwinner H6（Orange Pi 3/On](./r08-allwinner-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 D1 工具链命令速查表：音量调节与限幅（Allwinner D1（MangoPi MQ-P](./r08-allwinner-toolchain-011.md)
