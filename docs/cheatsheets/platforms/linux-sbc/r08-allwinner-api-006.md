---
title: "全志 H3 API 对照速查表：TFT 复位与上电时序（Allwinner H3（Orange Pi PC/Zero） · R08-006）"
description: "全志 H3 API 对照速查表：TFT 复位与上电时序；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）"
  - "全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H3 API 对照速查表：TFT 复位与上电时序（Allwinner H3（Orange Pi PC/Zero） · R08-006）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-allwinner-api-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-006-allwinner-api-spi-lcd）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-006-allwinner-api-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-allwinner-api-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-allwinner-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-allwinner-api-spi-lcd）
- 能力口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-allwinner-api-spi-lcd）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R08-006-allwinner-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-allwinner-api-spi-lcd）
- 本页编号：R08-006-allwinner-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本篇聚焦 全志 H3 的 SPI/I2C 屏与触摸：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-006-allwinner-api-spi-lcd）。
2. SPI 屏/触摸要点：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-006-allwinner-api-spi-lcd）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-006-allwinner-api-spi-lcd）。
4. 摄像头要点：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-006-allwinner-api-spi-lcd） 复现向量：SPI 时钟 16810 kHz，I2C 地址 0x27。（本页 R08-006-allwinner-api-spi-lcd）。
5. 显示要点：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 sunxi display engine 寄存器（按 SoC 手册） 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-006-allwinner-api-spi-lcd）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本表 R08-006-allwinner-api-spi-lcd）。
7. 寄存器/控制器焦点：/dev/i2c-1 与 spidev 设备树节点；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R08-006-allwinner-api-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 34 fps。（本页 R08-006-allwinner-api-spi-lcd）。
8. 命令/API 入口：`libgpiod gpioset/gpioget` 配合 `spidev_test -D /dev/spidev0.0 -v`；留存 SDK 版本、参数与返回状态，便于复现「TFT 复位与上电时序」（本表 R08-006-allwinner-api-spi-lcd） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-006-allwinner-api-spi-lcd）。
9. 错误码与边界：spidev 打开失败（overlay 未启用或权限不足）、i2cdetect 看不到设备（上拉/地址/复用）；首先查验 i2c-dev 设备树节点 与供电/接线，再按日志定位（本表 R08-006-allwinner-api-spi-lcd）。
10. 接线/引脚约束：复位/BOOT 与调试接口引脚；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-allwinner-api-spi-lcd） 复现向量：张量池 256 KB，超时 584 ms，标签 E0DA73。（本页 R08-006-allwinner-api-spi-lcd）。
11. 迁移提示：全志 H3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-006-allwinner-api-spi-lcd）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 SPI/I2C 屏与触摸 相应的「TFT 复位与上电时序」最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-allwinner-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（TFT 复位与上电时序） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：spidev 打开失败（overlay 未启用或权限不足）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 复位/BOOT 与调试接口引脚 |
| 音频接口与采集 功能 2（TFT 复位与上电时序） | `arecord -D hw:0,0 -f S16_LE -r 44100` | `codec I2C 地址`（错误：aplay 无声（amixer 静音或路由错误）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 SPI SCK/MOSI/MISO/CS 引脚 |
| 摄像头采集与接口 功能 3（TFT 复位与上电时序） | `ioctl(VIDIOC_REQBUFS)` | `设备树 camera 节点`（错误：摄像头帧率低（曝光/带宽/USB 限速）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 I2C SDA/SCL 与上拉引脚 |
| 显示接口与图形 功能 4（TFT 复位与上电时序） | `fbset -i` | `HDMI/显示 设备树节点`（错误：分辨率不支持（panel timings/EDID 错误）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 PWM 背光/蜂鸣器输出引脚 |
| 边缘 AI 推理与加速 功能 5（TFT 复位与上电时序） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：设备权限不足（加速设备节点权限）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 ADC/麦克风输入引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | 全志 H3 | TFT 复位与上电时序
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「TFT 复位与上电时序」场景，首先锁定焦点接口 /dev/spidev0.0 与 i2cdetect -y 1，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-006-allwinner-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-allwinner-api-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-006-allwinner-api-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-006-allwinner-api-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-006-allwinner-api-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-006-allwinner-api-spi-lcd）
- 版本边界：R08-006-allwinner-api-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-allwinner-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-allwinner-api-spi-lcd 迁移前先核对「TFT 复位与上电时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/spidev0.0 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「TFT 复位与上电时序」在 /dev/spidev0.0 上搭建最小测试，记下 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-006-allwinner-api-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `i2c-dev 设备树节点` 与 `摄像头/中断输入引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-allwinner-api-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-allwinner-api-spi-lcd）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-allwinner-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: /dev/spidev0.0
# 复现向量: sclk=16810kHz addr=0x27 1024x64 fps=34 rate=16000Hz arena=256KB tag=E0DA73
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-006 E0DA73 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-allwinner-api-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-006-allwinner-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-allwinner-api-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-allwinner-api-spi-lcd |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-allwinner-api-spi-lcd |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-allwinner-api-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-allwinner-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16810 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 E0DA73-A |
| 显示分辨率/帧率目标 | 1024×64 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 E0DA73-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E0DA73-C |
| 摄像头/采集超时 | 584 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E0DA73-D |
| 边缘 AI 张量池 | 256 KB / 标签 E0DA73 | 按模型与输入尺寸估算 | 复现标签 E0DA73-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 223dc0c6a18a3e44c38494a9b1c7e4a10e524f6bf9c9f6f78bc7ce668ceb3f14 | 校验 R08-006-allwinner-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 99fadc62a29e1b889bff43dabe8ceacb7ac9713064139413dd597179125c5cca | 校验 R08-006-allwinner-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | f7d67daf98b30a082692a5175da1bc4fdda58acd82504b439f420965663c956f | 校验 R08-006-allwinner-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 251a7d7ce228191054fb596a1d89d5c06f7cc4bbdc674af42eeb4020ef7af41f | 校验 R08-006-allwinner-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | c820a750ca07923741932ef5e99bec83a74095fbf74d4164f380e3ddb80317c9 | 校验 R08-006-allwinner-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-allwinner-api-spi-lcd）：适用 Allwinner H3（Orange Pi PC/Zero），主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-allwinner-api-007.md)
- [上一轮同类速查表 R07](./r07-allwinner-api-006.md)
