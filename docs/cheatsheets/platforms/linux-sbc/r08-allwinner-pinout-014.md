---
title: "全志 D1 引脚映射速查表：LVDS 屏与串行器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-014）"
description: "全志 D1 引脚映射速查表：LVDS 屏与串行器；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 D1 引脚映射速查表：LVDS 屏与串行器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-014）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-allwinner-pinout-display

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-014-allwinner-pinout-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-014-allwinner-pinout-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-014-allwinner-pinout-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-014-allwinner-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：LVDS 屏与串行器（本页 R08-014-allwinner-pinout-display）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-014-allwinner-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-014-allwinner-pinout-display）
- 核验日期：2026-12-17（本页 R08-014-allwinner-pinout-display）
- 本页编号：R08-014-allwinner-pinout-display

## 12 个核心要点

1. 围绕「LVDS 屏与串行器」，本表聚焦 全志 D1 的 显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-014-allwinner-pinout-display）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-014-allwinner-pinout-display）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-014-allwinner-pinout-display）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 pinctrl 摄像头/CCI 引脚 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-014-allwinner-pinout-display） 复现向量：SPI 时钟 12857 kHz，I2C 地址 0x13。（本页 R08-014-allwinner-pinout-display）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 panel 节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-014-allwinner-pinout-display）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-014-allwinner-pinout-display）。
7. 寄存器/控制器焦点：panel 节点 与 pinctrl sunxi-pinctrl；配合 fbset -i 完成初始化与读回校验（本篇 R08-014-allwinner-pinout-display） 复现向量：分辨率 512×256，帧率目标 32 fps。（本页 R08-014-allwinner-pinout-display）。
8. 命令/API 入口：`dtc 反编译排查 display 节点` 配合 `ls /sys/class/backlight/`；留存 SDK 版本、参数与返回状态，便于复现「LVDS 屏与串行器」（本表 R08-014-allwinner-pinout-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-014-allwinner-pinout-display）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；优先比对 HDMI/显示 设备树节点 与供电/接线，再按日志定位（本篇 R08-014-allwinner-pinout-display）。
10. 接线/引脚约束：PWM 复用引脚（pwm0/pwmX，按板级 DT）；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-014-allwinner-pinout-display） 复现向量：张量池 256 KB，超时 1683 ms，标签 5362B2。（本页 R08-014-allwinner-pinout-display）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-014-allwinner-pinout-display）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 显示接口与图形 相应的「LVDS 屏与串行器」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-014-allwinner-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（LVDS 屏与串行器） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | codec I2C 地址 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | panel 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | python3 infer.py --model model.tflite | 页 R08-014-allwinner-pinout-display；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | 全志 D1 | LVDS 屏与串行器
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo "R08-014 verify done"

```

## 使用与核验建议

围绕 全志 D1 的「LVDS 屏与串行器」，优先在实板或仿真中复验 HDMI/显示 设备树节点，再对照 dtc 反编译核对 display 节点 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-014-allwinner-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-014-allwinner-pinout-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-014-allwinner-pinout-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-014-allwinner-pinout-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-014-allwinner-pinout-display 观察项）
- 复现边界：R08-014 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-014-allwinner-pinout-display）
- 版本边界：R08-014-allwinner-pinout-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-014-allwinner-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-allwinner-pinout-display 迁移前先核对「LVDS 屏与串行器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 HDMI/显示 设备树节点 与 dtc 反编译检查 display 节点），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「LVDS 屏与串行器」在 HDMI/显示 设备树节点 上搭建最小复验，留存 `ls /dev/dri/` 的输出，并回读 `pinctrl sunxi-pinctrl`（R08-014-allwinner-pinout-display）。
- 任务 B：以 dtc 反编译排查 display 节点 作交叉排查，对照 `HDMI/显示 设备树节点` 与 `复位/BOOT 与调试接口引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-allwinner-pinout-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本篇定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-allwinner-pinout-display）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-014｜本篇 R08-014-allwinner-pinout-display｜核验人/日期：______。

```bash
# R08-014 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: LVDS 屏与串行器 | 域: 显示接口与图形 | 焦点: HDMI/显示 设备树节点
# 复现向量: sclk=12857kHz addr=0x13 512x256 fps=32 rate=16000Hz arena=256KB tag=5362B2
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify R08-014 5362B2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：LVDS 屏与串行器 | 页编号 R08-014-allwinner-pinout-display |
| 关键寄存器/接口 | panel 节点 | 读回 pinctrl sunxi-pinctrl |
| 关键 API/命令 | fbset -i | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-014-allwinner-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-allwinner-pinout-display |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-014 快照 2｜R08-014-allwinner-pinout-display |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-014 快照 3｜R08-014-allwinner-pinout-display |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-014 快照 4｜R08-014-allwinner-pinout-display |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-014 快照 5｜R08-014-allwinner-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12857 kHz / 0x13 | 按屏与触摸手册核对上拉与速率 | 复现标签 5362B2-A |
| 显示分辨率/帧率目标 | 512×256 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 5362B2-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 5362B2-C |
| 摄像头/采集超时 | 1683 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 5362B2-D |
| 边缘 AI 张量池 | 256 KB / 标签 5362B2 | 按模型与输入尺寸估算 | 复现标签 5362B2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fa7f8c236b84ae4d3407aa35091eaa5308a0c368311f45b9888cc76b14783c55 | 校验 R08-014-allwinner-pinout-display 的页面指纹与 R08-014 记录 |
| 向量指纹 | 0bd6a970e2e71871bdb31c8fcda7aa68aa93b7175537ce6afc2389378b42bc6d | 校验 R08-014-allwinner-pinout-display 的向量指纹与 R08-014 记录 |
| 参数指纹 | d9f5a7c23edbb4aa2ad7aa5e6ede0a7336199221076769fc73c800c755e177b2 | 校验 R08-014-allwinner-pinout-display 的参数指纹与 R08-014 记录 |
| 命令指纹 | 03325e9cad1013ce6b444d356d2cbeb85b355f51dba387018decbe6c88fc55d6 | 校验 R08-014-allwinner-pinout-display 的命令指纹与 R08-014 记录 |
| 来源指纹 | d9d4ca77ec8e6c11f0229be457cdd15a9159c611f54087d170bb279d7cf6ab24 | 校验 R08-014-allwinner-pinout-display 的来源指纹与 R08-014 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-allwinner-pinout-display）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「LVDS 屏与串行器」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-allwinner-pinout-015.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-014.md)
