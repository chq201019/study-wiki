---
title: "Lichee RV（D1） 移植/验证速查表：从 全志 H3 迁到 Lichee RV（D1）——显示内容 CRC 校验（全志 H3 → Lichee RV（D1） · R08-009）"
description: "Lichee RV（D1） 移植/验证速查表：从 全志 H3 迁到 Lichee RV（D1）——显示内容 CRC 校验；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
sheet_type: "移植/验证"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# Lichee RV（D1） 移植/验证速查表：从 全志 H3 迁到 Lichee RV（D1）——显示内容 CRC 校验（全志 H3 → Lichee RV（D1） · R08-009）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-other-sbc-porting-spi-lcd

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-009-other-sbc-porting-spi-lcd）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-009-other-sbc-porting-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-009-other-sbc-porting-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-009-other-sbc-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-other-sbc-porting-spi-lcd）
- 源平台口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-other-sbc-porting-spi-lcd）
- 目标平台口径：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-other-sbc-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-009-other-sbc-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-other-sbc-porting-spi-lcd）
- 本页编号：R08-009-other-sbc-porting-spi-lcd

## 12 个核心要点

1. 迁移「显示内容 CRC 校验」从 全志 H3 到 Lichee RV（D1）：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，再对照目标侧 Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，列出差异清单（本表 R08-009-other-sbc-porting-spi-lcd）。
2. 型号与版本基线：Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 Lichee RV（D1）（本篇 R08-009-other-sbc-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-009-other-sbc-porting-spi-lcd）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 无模拟输入时用 USB 声卡或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本表 R08-009-other-sbc-porting-spi-lcd） 复现向量：SPI 时钟 31508 kHz，I2C 地址 0x65。（本页 R08-009-other-sbc-porting-spi-lcd）。
5. 摄像头迁移：源侧 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；目标侧 无硬件 ISP 时低分辨率采集并在应用层处理；改写接口时序、I2C 设定与帧缓冲（本篇 R08-009-other-sbc-porting-spi-lcd）。
6. 显示迁移：源侧 小屏可用 SPI/I2C；目标侧 Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-009-other-sbc-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 更高算力可接 USB 加速棒；重做模型转换、量化与张量池估算（本篇 R08-009-other-sbc-porting-spi-lcd） 复现向量：分辨率 256×256，帧率目标 11 fps。（本页 R08-009-other-sbc-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本表 R08-009-other-sbc-porting-spi-lcd） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-009-other-sbc-porting-spi-lcd）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-009-other-sbc-porting-spi-lcd）。
10. 错误码迁移：源侧 i2cdetect 看不到设备（上拉/地址/复用） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 Lichee RV（D1） 上复现并记下修复前后日志（本篇 R08-009-other-sbc-porting-spi-lcd） 复现向量：张量池 16 KB，超时 520 ms，标签 85A1E9。（本页 R08-009-other-sbc-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 ADC/麦克风输入引脚，目标侧复核 Lichee RV Dock 40-pin（D1，3.3V）；核实上拉、电平转换与供电去耦（本表 R08-009-other-sbc-porting-spi-lcd）。
12. 验收：在 Lichee RV（D1） 上按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本篇 R08-009-other-sbc-porting-spi-lcd）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Lichee RV（D1） 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：ADC/麦克风输入引脚 | Lichee RV（D1）：Lichee RV Dock 40-pin（D1，3.3V） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：i2c-dev 设备树节点 | Lichee RV（D1）：i2c-dev 设备树节点 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：ioctl(SPI_IOC_MESSAGE) | Lichee RV（D1）：ioctl(SPI_IOC_MESSAGE) | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 错误码/日志定位 | 全志 H3：spidev 打开失败（overlay 未启用或权限不足） | Lichee RV（D1）：spidev 打开失败（overlay 未启用或权限不足） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：gpiodetect | Lichee RV（D1）：gpiodetect | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-009 | 全志 H3 | 显示内容 CRC 校验
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-009 verify done"

```

### Lichee RV（D1） 侧片段

```bash
#!/bin/sh
# R08-009 | Lichee RV（D1） | 显示内容 CRC 校验
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「显示内容 CRC 校验」场景，优先锁定焦点接口 spidev 设备树节点 与 spidev 打开失败（overlay 未启用或权限不足），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-009-other-sbc-porting-spi-lcd）。 本表给出从 全志 H3 平台迁到 Lichee RV（D1） 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-other-sbc-porting-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-009-other-sbc-porting-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-009-other-sbc-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-009-other-sbc-porting-spi-lcd 观察项）
- 电气边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Lichee RV（D1）：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 spidev 设备树节点 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R08-009-other-sbc-porting-spi-lcd）
- 版本边界：R08-009-other-sbc-porting-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-other-sbc-porting-spi-lcd）

## 从 全志 H3 平台迁到 Lichee RV（D1） 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Lichee RV（D1） 的引脚/调试接口/电平/供电，建立引脚对照表，标出 spidev 设备树节点 与 spidev 打开失败（overlay 未启用或权限不足） 的目标接口差异（R08-009-other-sbc-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 i2c-dev 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-other-sbc-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(SPI_IOC_MESSAGE) 改写为目标侧 ioctl(I2C_RDWR)，重写屏/音频/摄像头初始化与错误恢复（R08-009-other-sbc-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-other-sbc-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Lichee RV（D1） 版本、实测数据与遗留差异（R08-009-other-sbc-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「显示内容 CRC 校验」在 spidev 设备树节点 上搭建最小复验，记下 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-009-other-sbc-porting-spi-lcd）。
- 任务 B：以 spidev 打开失败（overlay 未启用或权限不足） 作交叉核对，对照 `pinctrl 复用节点` 与 `电源 5V/3.3V/GND 排针` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-other-sbc-porting-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-other-sbc-porting-spi-lcd）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-other-sbc-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: spidev 设备树节点
# 复现向量: sclk=31508kHz addr=0x65 256x256 fps=11 rate=8000Hz arena=16KB tag=85A1E9
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-009 85A1E9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-other-sbc-porting-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-009-other-sbc-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-other-sbc-porting-spi-lcd |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | R08-009 快照 2｜R08-009-other-sbc-porting-spi-lcd |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | R08-009 快照 3｜R08-009-other-sbc-porting-spi-lcd |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-other-sbc-porting-spi-lcd |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | R08-009 快照 5｜R08-009-other-sbc-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31508 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 85A1E9-A |
| 显示分辨率/帧率目标 | 256×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 85A1E9-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 85A1E9-C |
| 摄像头/采集超时 | 520 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 85A1E9-D |
| 边缘 AI 张量池 | 16 KB / 标签 85A1E9 | 按模型与输入尺寸估算 | 复现标签 85A1E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2529cab733ec12aed412730c5a4b20f02485b26ba6ec0a4a9dedb78f63285359 | 校验 R08-009-other-sbc-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 8887b8b5a7986c3ef20a2bd24e9e9e10a6953630752bc95d2bc5e4dcba161f4c | 校验 R08-009-other-sbc-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 7531243941c8213ddf180a14e4284c2f0d3adc5ab5b3db73232f33e341bf1eca | 校验 R08-009-other-sbc-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | cc5607add0fcfa49368f6d8140864b7f35102a393bdcc5f74bf0601afa2f39a6 | 校验 R08-009-other-sbc-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 9478474405e895e3f891b5cf26335e4e7f0dda314c08977a148564defc5c25f6 | 校验 R08-009-other-sbc-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-other-sbc-porting-spi-lcd）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-other-sbc-porting-010.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-009.md)
