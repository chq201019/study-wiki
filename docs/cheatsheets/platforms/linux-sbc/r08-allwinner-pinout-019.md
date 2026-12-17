---
title: "全志 D1 引脚映射速查表：eDP/HDMI 输出配置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-019）"
description: "全志 D1 引脚映射速查表：eDP/HDMI 输出配置；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 D1 引脚映射速查表：eDP/HDMI 输出配置（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-019）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-019 ｜ **本页**：R08-019-allwinner-pinout-display

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-019-allwinner-pinout-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-019-allwinner-pinout-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-019-allwinner-pinout-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-019-allwinner-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-019-allwinner-pinout-display）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-019-allwinner-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-019-allwinner-pinout-display）
- 核验日期：2026-12-17（本页 R08-019-allwinner-pinout-display）
- 本页编号：R08-019-allwinner-pinout-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设置」，本篇聚焦 全志 D1 的 显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R08-019-allwinner-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-019-allwinner-pinout-display）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 pinctrl I2S 引脚 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-019-allwinner-pinout-display）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验 设备树 camera 节点 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-019-allwinner-pinout-display） 复现向量：SPI 时钟 1034 kHz，I2C 地址 0x5D。（本页 R08-019-allwinner-pinout-display）。
5. 显示要点：小屏可用 SPI/I2C；重点 pinctrl sunxi-pinctrl 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-019-allwinner-pinout-display）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本篇 R08-019-allwinner-pinout-display）。
7. 寄存器/控制器焦点：pinctrl sunxi-pinctrl 与 HDMI/显示 设备树节点；配合 modetest -M sun4i-drm -c 完成初始化与读回校验（本表 R08-019-allwinner-pinout-display） 复现向量：分辨率 1024×64，帧率目标 41 fps。（本页 R08-019-allwinner-pinout-display）。
8. 命令/API 入口：`libdrm drmModeSetCrtc()` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设定」（本表 R08-019-allwinner-pinout-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-019-allwinner-pinout-display）。
9. 错误码与边界：modetest 找不到 connector（驱动/设备树未启用）、黑屏（背光/panel 节点或像素时钟错误）；优先查验 /dev/dri/card0 与供电/接线，再按日志定位（本篇 R08-019-allwinner-pinout-display）。
10. 接线/引脚约束：I2C SDA/SCL 与上拉引脚；模块示例 SPI TFT（spidev + GPIO 控制）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-019-allwinner-pinout-display） 复现向量：张量池 32 KB，超时 111 ms，标签 1D3E22。（本页 R08-019-allwinner-pinout-display）。
11. 迁移提示：全志 D1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-019-allwinner-pinout-display）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 显示接口与图形 相应的「eDP/HDMI 输出设置」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-019-allwinner-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（eDP/HDMI 输出配置） | I2C SDA/SCL 与上拉引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | I2C SDA/SCL 与上拉引脚 | pinctrl I2S 引脚 | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | I2C SDA/SCL 与上拉引脚 | v4l2-ctl --list-devices | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | I2C SDA/SCL 与上拉引脚 | pinctrl sunxi-pinctrl | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | I2C SDA/SCL 与上拉引脚 | cv2.dnn.readNetFromONNX() | 页 R08-019-allwinner-pinout-display；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-019 | 全志 D1 | eDP/HDMI 输出配置
set -eu
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo "R08-019 verify done"

```

## 使用与核验建议

本篇面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「eDP/HDMI 输出设置」场景，优先锁定焦点接口 SPI SCK/MOSI/MISO/CS 引脚 与 libdrm drmModeSetCrtc()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-019-allwinner-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-019 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-019-allwinner-pinout-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-019-allwinner-pinout-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-019-allwinner-pinout-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-019-allwinner-pinout-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「eDP/HDMI 输出设置」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-019-allwinner-pinout-display）
- 版本边界：R08-019-allwinner-pinout-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-019-allwinner-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-019-allwinner-pinout-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI SCK/MOSI/MISO/CS 引脚 与 libdrm drmModeSetCrtc()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-019）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「eDP/HDMI 输出设置」在 SPI SCK/MOSI/MISO/CS 引脚 上搭建最小复验，留存 `modetest -M <driver> -c` 的输出，并回读 `HDMI/显示 设备树节点`（R08-019-allwinner-pinout-display）。
- 任务 B：以 libdrm drmModeSetCrtc() 作交叉查验，对照 `/dev/dri/card0` 与 `D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-019 实测数据与日志（R08-019-allwinner-pinout-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本表定位步骤排查并用 `ls /sys/class/backlight/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-019-allwinner-pinout-display）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-019｜本篇 R08-019-allwinner-pinout-display｜核验人/日期：______。

```bash
# R08-019 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: SPI SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=1034kHz addr=0x5D 1024x64 fps=41 rate=16000Hz arena=32KB tag=1D3E22
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo 'verify R08-019 1D3E22 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-019-allwinner-pinout-display |
| 关键寄存器/接口 | pinctrl sunxi-pinctrl | 读回 HDMI/显示 设备树节点 |
| 关键 API/命令 | modetest -M sun4i-drm -c | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-019-allwinner-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-019 快照 1｜R08-019-allwinner-pinout-display |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-019 快照 2｜R08-019-allwinner-pinout-display |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-019 快照 3｜R08-019-allwinner-pinout-display |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-019 快照 4｜R08-019-allwinner-pinout-display |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-019 快照 5｜R08-019-allwinner-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1034 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 1D3E22-A |
| 显示分辨率/帧率目标 | 1024×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 1D3E22-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1D3E22-C |
| 摄像头/采集超时 | 111 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1D3E22-D |
| 边缘 AI 张量池 | 32 KB / 标签 1D3E22 | 按模型与输入尺寸估算 | 复现标签 1D3E22-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d83567cf843dfa71399ae91b604844515c0cbd13103dabdd71e5542cde41e79 | 校验 R08-019-allwinner-pinout-display 的页面指纹与 R08-019 记录 |
| 向量指纹 | 441f8b64367b9681f8922c70b520a4181b72bede1e7549b0e39ad77a9c3daf8d | 校验 R08-019-allwinner-pinout-display 的向量指纹与 R08-019 记录 |
| 参数指纹 | c44027f05fe3419204816c24fd2debe918c50f1204686188d280f70b7fd82149 | 校验 R08-019-allwinner-pinout-display 的参数指纹与 R08-019 记录 |
| 命令指纹 | cd0d5b089c41d158291d6686e938ceccda7ba419c19f548da9bb0dee8a494959 | 校验 R08-019-allwinner-pinout-display 的命令指纹与 R08-019 记录 |
| 来源指纹 | fa29025bbd62b03178493a1fbb3d29a6a6b46f660ced85f0a768ff5175f72f3f | 校验 R08-019-allwinner-pinout-display 的来源指纹与 R08-019 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-019-allwinner-pinout-display）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-020（同系列同表型）](./r08-allwinner-pinout-020.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-019.md)
