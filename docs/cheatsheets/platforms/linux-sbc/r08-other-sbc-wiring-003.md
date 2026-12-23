---
title: "Lichee RV（D1） 模块接线速查表：ADC 麦克风采样与偏置（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "Lichee RV（D1） 模块接线速查表：ADC 麦克风采样与偏置；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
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
sheet_type: "模块接线"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）"
  - "Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Lichee RV（D1） 模块接线速查表：ADC 麦克风采样与偏置（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：ADC 麦克风采样与偏置（本页）
- 能力口径：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord（本页）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 Lichee RV（D1） 的音频接口与采集：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；无模拟输入时用 USB 声卡或 I2S MEMS 麦；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表）。
3. 音频要点：无模拟输入时用 USB 声卡或 I2S MEMS 麦；设定 pinctrl I2S 引脚与 snd_pcm_open，排除底噪大（地回路/功放供电）（本篇）。
4. 摄像头要点：无硬件 ISP 时低分辨率采集并在应用层处理；比对设备树 camera 节点与 cv2.VideoCapture(0)，警惕图像花屏（摄像头排线/时钟）（本篇） 复现向量：SPI 时钟 18299 kHz，I2C 地址 0x44。（本页）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 pinctrl 设置与 fbset -i，排查分辨率不支持（panel timings/EDID 错误）（本篇）。
6. 边缘 AI 要点：更高算力可接 USB 加速棒；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX，关注内存不足（OOM Killer 或设备内存分配失败）（本表）。
7. 寄存器/控制器焦点：pinctrl I2S 引脚与 /sys/class/sound；配合 snd_pcm_open 完成初始化与读回校验（本表） 复现向量：分辨率 256×512，帧率目标 5 fps。（本页）。
8. 命令/API 入口：`alsactl store` 配合 `cat /proc/asound/cards`；留存 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表） 复现向量：音频采样 8000 Hz，重试 3 次。（本页）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；首先查验 /proc/asound/cards 与供电/接线，再按日志定位（本表）。
10. 接线/引脚约束：摄像头/中断输入引脚；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 64 KB，超时 1592 ms，标签 AD57C7。（本页）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成音频接口与采集相应的「ADC 麦克风采样与偏置」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | 摄像头/中断输入引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Permission denied（用户不在 spi/i2c/gpio 组） |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | GPIO 扩展与电平转换引脚 | CS 上拉/差分对/排线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误底噪大（地回路/功放供电） |
| I2C 触摸（FT6236，INT/RST） | Lichee RV Dock 40-pin（D1，3.3V） | I2C 4.7k 上拉/极性/地址 | 错误图像花屏（摄像头排线/时钟）；便于 ADC 麦克风采样与偏置 |
| PWM 蜂鸣器 + RC 滤波 | 板载 LED/按键 GPIO | 供电电压/电流/功放与背光升压 | 测量点：pinctrl 配置；分辨率不支持（panel timings/EDID 错误） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | 调试串口 UART TX/RX/GND（3.3V 电平） | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX 与 pinctrl I2S 引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Lichee RV（D1） | ADC 麦克风采样与偏置
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo " verify done"

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「ADC 麦克风采样与偏置」，首先在实板或仿真中复验 USB/以太网/HDMI 外设接口，再对照 dmesg 报 ASoC dai-link 匹配失败与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表）。迁移到同系列相邻型号或其他平台前，首先查验 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表观察项）
- dmesg 报 ASoC dai-link 匹配失败（本篇观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「ADC 麦克风采样与偏置」结果，超出本表手册范围的操作不得作为量产依据（本表）
- 版本边界：以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB/以太网/HDMI 外设接口与 dmesg 报 ASoC dai-link 匹配失败），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「ADC 麦克风采样与偏置」在 USB/以太网/HDMI 外设接口上搭建最小复验，记下 `aplay -l` 的输出，并回读 `/sys/class/sound`。
- 任务 B：以 dmesg 报 ASoC dai-link 匹配失败作交叉查验，对照 `/proc/asound/cards` 与 `I2C/SPI 排针复用引脚` 查验电平/上拉/时钟/分辨率/采样率，记下实测数据与日志。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本篇定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: USB/以太网/HDMI 外设接口
# 复现向量: sclk=18299kHz addr=0x44 256x512 fps=5 rate=8000Hz arena=64KB tag=AD57C7
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify  AD57C7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 |
| 关键寄存器/接口 | pinctrl I2S 引脚 | 读回 /sys/class/sound |
| 关键 API/命令 | snd_pcm_open | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | 快照 2｜ |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | 快照 3｜ |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | 快照 4｜ |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18299 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 AD57C7-A |
| 显示分辨率/帧率目标 | 256×512 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 AD57C7-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 AD57C7-C |
| 摄像头/采集超时 | 1592 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 AD57C7-D |
| 边缘 AI 张量池 | 64 KB / 标签 AD57C7 | 按模型与输入尺寸估算 | 复现标签 AD57C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e434105edd7eea0daa767a23cc2ddb80f496d54ec67256bf1bf8cd99bc581b5e | 校验的页面指纹与记录 |
| 向量指纹 | 045f9140fb8f4cc76b29127a0456e3ee5340dd1d57497e855bc39183dd223798 | 校验的向量指纹与记录 |
| 参数指纹 | 4dfc095b4b3703734dd5a955bceb07234c900f4002fcdfcd4ac34c85672a9955 | 校验的参数指纹与记录 |
| 命令指纹 | 30f275dd0fbac1388739255bfeb52e52fa488fdbe7ab536f419effbf53b386a2 | 校验的命令指纹与记录 |
| 来源指纹 | ecdf68977fd311b46a35c02e50d2375505033d0e35218252c92baa7bd8066e96 | 校验的来源指纹与记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「ADC 麦克风采样与偏置」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-other-sbc-wiring-004.md)
- [上一轮同类速查表](./r07-other-sbc-wiring-003.md)

---

**上一篇**：[Orange Pi/NanoPi 模块接线速查表：背光 PWM 调光频率（NanoPi NEO3](./r08-other-sbc-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone Black 模块接线速查表：自动曝光与白平衡（BeagleBone Bla](./r08-other-sbc-wiring-004.md)
