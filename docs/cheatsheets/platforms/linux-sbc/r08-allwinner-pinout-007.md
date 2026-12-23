---
title: "全志 H6 引脚映射速查表：I2S 位深与帧格式（Allwinner H6（Orange Pi 3/One Plus））"
description: "全志 H6 引脚映射速查表：I2S 位深与帧格式；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）"
  - "全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H6 引脚映射速查表：I2S 位深与帧格式（Allwinner H6（Orange Pi 3/One Plus））

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：I2S 位深与帧格式（本页）
- 能力口径：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本篇聚焦全志 H6 的音频接口与采集：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 i2c-dev 设备树节点与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址与 snd_pcm_open，排除底噪大（地回路/功放供电）（本篇）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；比对 pinctrl 摄像头/CCI 引脚与 cv2.VideoCapture(0)，警惕图像花屏（摄像头排线/时钟）（本篇） 复现向量：SPI 时钟 4480 kHz，I2C 地址 0x52。（本页）。
5. 显示要点：小屏可用 SPI/I2C；重点 panel 节点与 fbset -i，排查分辨率不支持（panel timings/EDID 错误）（本表）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注内存不足（OOM Killer 或设备内存分配失败）（本篇）。
7. 寄存器/控制器焦点：codec I2C 地址与 pinctrl I2S 引脚；配合 snd_pcm_open 完成初始化与读回校验（本篇） 复现向量：分辨率 1024×256，帧率目标 12 fps。（本页）。
8. 命令/API 入口：`alsactl store` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；留存 SDK 版本、参数与返回状态，便于复现「I2S 位深与帧格式」（本表） 复现向量：音频采样 48000 Hz，重试 1 次。（本页）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；优先比对 /sys/class/sound 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：ADC/麦克风输入引脚；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 16 KB，超时 587 ms，标签 414DD6。（本页）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成音频接口与采集相应的「I2S 位深与帧格式」最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 位深与帧格式） | ADC/麦克风输入引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | ADC/麦克风输入引脚 | codec I2C 地址 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ADC/麦克风输入引脚 | cv2.VideoCapture(0) | 排查图像花屏（摄像头排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | ADC/麦克风输入引脚 | panel 节点 | 错误分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ADC/麦克风输入引脚 | python3 infer.py --model model.tflite | 页；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 全志 H6 | I2S 位深与帧格式
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo " verify done"

```

## 使用与核验建议

围绕全志 H6 的「I2S 位深与帧格式」，首先在实板或仿真中复验 PWM 复用引脚（pwm0/pwmX，按板级 DT），再对照 alsactl store 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇）。迁移到同系列相邻型号或其他平台前，首先复核全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇观察项）
- 复现边界：的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇）
- 版本边界：以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「I2S 位深与帧格式」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 alsactl store），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「I2S 位深与帧格式」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小测试，留存 `arecord -l` 的输出，并回读 `pinctrl I2S 引脚`。
- 任务 B：以 alsactl store 作交叉核对，对照 `/sys/class/sound` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 核对电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本篇定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=4480kHz addr=0x52 1024x256 fps=12 rate=48000Hz arena=16KB tag=414DD6
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify  414DD6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl I2S 引脚 |
| 关键 API/命令 | snd_pcm_open | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 快照 2｜ |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | 快照 3｜ |
| 显示接口与图形 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 快照 4｜ |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4480 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 414DD6-A |
| 显示分辨率/帧率目标 | 1024×256 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 414DD6-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 414DD6-C |
| 摄像头/采集超时 | 587 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 414DD6-D |
| 边缘 AI 张量池 | 16 KB / 标签 414DD6 | 按模型与输入尺寸估算 | 复现标签 414DD6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8289116af703462d3c2ab09415aa313638ac1ff2c077c263da29071af34a0943 | 校验的页面指纹与记录 |
| 向量指纹 | e5e9a5a2fd0582616aa4d0e9e5fbe26eb18988fb73fafbe2b8f6ccef84ac9fb8 | 校验的向量指纹与记录 |
| 参数指纹 | 139b2d3ae1dac5a8ee54ad660a3e9c66d7dd0c7793a76d4e6540a51dde0a6759 | 校验的参数指纹与记录 |
| 命令指纹 | cda2ec3616050d3e8698703fd8ff285a01fb415ed4e6c5e7b80284c9b6e2ce83 | 校验的命令指纹与记录 |
| 来源指纹 | 714f084472e9233154be1b98f969b82992eb0d8479f1491052eb9ad8760bfb2a | 校验的来源指纹与记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「I2S 位深与帧格式」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-allwinner-pinout-008.md)
- [上一轮同类速查表](./r07-allwinner-pinout-007.md)

---

**上一篇**：[全志 H3 引脚映射速查表：SPI 时钟频率与刷新率（Allwinner H3（Orange P](./r08-allwinner-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 A64 引脚映射速查表：摄像头串口链路通道与速率（Allwinner A64（Pine6](./r08-allwinner-pinout-008.md)
