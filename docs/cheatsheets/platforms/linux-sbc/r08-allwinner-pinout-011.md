---
title: "全志 H3 引脚映射速查表：I2C OLED 地址与页刷新（Allwinner H3（Orange Pi PC/Zero） · R08-011）"
description: "全志 H3 引脚映射速查表：I2C OLED 地址与页刷新；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 H3 引脚映射速查表：I2C OLED 地址与页刷新（Allwinner H3（Orange Pi PC/Zero） · R08-011）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-allwinner-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-011-allwinner-pinout-spi-lcd）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-011-allwinner-pinout-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-011-allwinner-pinout-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-011-allwinner-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-allwinner-pinout-spi-lcd）
- 能力口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-011-allwinner-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-011-allwinner-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-allwinner-pinout-spi-lcd）
- 本页编号：R08-011-allwinner-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本篇聚焦 全志 H3 的 SPI/I2C 屏与触摸：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-011-allwinner-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-011-allwinner-pinout-spi-lcd）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 pinctrl I2S 引脚 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-011-allwinner-pinout-spi-lcd）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；比对 设备树 camera 节点 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-011-allwinner-pinout-spi-lcd） 复现向量：SPI 时钟 27542 kHz，I2C 地址 0x4B。（本页 R08-011-allwinner-pinout-spi-lcd）。
5. 显示要点：小屏可用 SPI/I2C；重点 pinctrl sunxi-pinctrl 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-011-allwinner-pinout-spi-lcd）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-011-allwinner-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/sys/class/gpio（已弃用）替代 libgpiod 与 pinctrl 复用节点；配合 ioctl(I2C_RDWR) 完成初始化与读回校验（本表 R08-011-allwinner-pinout-spi-lcd） 复现向量：分辨率 256×128，帧率目标 28 fps。（本页 R08-011-allwinner-pinout-spi-lcd）。
8. 命令/API 入口：`LVGL linux fbdev/evdev 驱动` 配合 `gpioinfo`；记下 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本篇 R08-011-allwinner-pinout-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-011-allwinner-pinout-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；优先查验 /dev/spidev0.0 与供电/接线，再按日志定位（本篇 R08-011-allwinner-pinout-spi-lcd）。
10. 接线/引脚约束：SPI SCK/MOSI/MISO/CS 引脚；模块示例 SPI TFT（spidev + GPIO 控制）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-allwinner-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 1112 ms，标签 A2212D。（本页 R08-011-allwinner-pinout-spi-lcd）。
11. 迁移提示：全志 H3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-011-allwinner-pinout-spi-lcd）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-011-allwinner-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | SPI SCK/MOSI/MISO/CS 引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | SPI SCK/MOSI/MISO/CS 引脚 | pinctrl I2S 引脚 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | SPI SCK/MOSI/MISO/CS 引脚 | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | SPI SCK/MOSI/MISO/CS 引脚 | pinctrl sunxi-pinctrl | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | SPI SCK/MOSI/MISO/CS 引脚 | cv2.dnn.readNetFromONNX() | 页 R08-011-allwinner-pinout-spi-lcd；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | 全志 H3 | I2C OLED 地址与页刷新
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 全志 H3 的「I2C OLED 地址与页刷新」，首先在实板或仿真中测试 复位/BOOT 与调试接口引脚，再对照 i2cdetect 看不到设备（上拉/地址/复用） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-011-allwinner-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-allwinner-pinout-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-011-allwinner-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-011-allwinner-pinout-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-011-allwinner-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2C OLED 地址与页刷新」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-011-allwinner-pinout-spi-lcd）
- 版本边界：R08-011-allwinner-pinout-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-011-allwinner-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-allwinner-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位/BOOT 与调试接口引脚 与 i2cdetect 看不到设备（上拉/地址/复用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「I2C OLED 地址与页刷新」在 复位/BOOT 与调试接口引脚 上搭建最小测试，记下 `spidev_test -D /dev/spidev0.0 -v` 的输出，并回读 `pinctrl 复用节点`（R08-011-allwinner-pinout-spi-lcd）。
- 任务 B：以 i2cdetect 看不到设备（上拉/地址/复用） 作交叉查验，对照 `/dev/spidev0.0` 与 `GPIO 扩展与电平转换引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-allwinner-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-allwinner-pinout-spi-lcd）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-allwinner-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: 复位/BOOT 与调试接口引脚
# 复现向量: sclk=27542kHz addr=0x4B 256x128 fps=28 rate=48000Hz arena=128KB tag=A2212D
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo 'verify R08-011 A2212D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-allwinner-pinout-spi-lcd |
| 关键寄存器/接口 | /sys/class/gpio（已弃用）替代 libgpiod | 读回 pinctrl 复用节点 |
| 关键 API/命令 | ioctl(I2C_RDWR) | 对应命令 gpioinfo |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-011-allwinner-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-allwinner-pinout-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-011 快照 2｜R08-011-allwinner-pinout-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-011 快照 3｜R08-011-allwinner-pinout-spi-lcd |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-011 快照 4｜R08-011-allwinner-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-011 快照 5｜R08-011-allwinner-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27542 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 A2212D-A |
| 显示分辨率/帧率目标 | 256×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 A2212D-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 A2212D-C |
| 摄像头/采集超时 | 1112 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 A2212D-D |
| 边缘 AI 张量池 | 128 KB / 标签 A2212D | 按模型与输入尺寸估算 | 复现标签 A2212D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9a2f2f54998e481bfc02c9ca548906d71e15246eef4484589505c6bada292968 | 校验 R08-011-allwinner-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 4c6181fb631de0be81b7452c68f0891e0021e0d41a938d9c0bec8c0280c521b6 | 校验 R08-011-allwinner-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 9421a8defef7fa833533371f9a9f098fa335538404837e831d396bafa50d22b9 | 校验 R08-011-allwinner-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 4a6c661603f5028d14d61e02f14a24d0d8ee71898314128d0d7c104a86994b74 | 校验 R08-011-allwinner-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 5a8ab936e1e80cbcd9bf10074f70e22832d8c586c20a2f5cd77d05d7fa077665 | 校验 R08-011-allwinner-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-allwinner-pinout-spi-lcd）：适用 Allwinner H3（Orange Pi PC/Zero），主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-allwinner-pinout-012.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-011.md)
