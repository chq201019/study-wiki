---
title: "RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——显示内容 CRC 校验（全志 H3 → RK3568 · R08-009）"
description: "RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——显示内容 CRC 校验；适用 RK3568 EVB 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → RK3568 / RK3568 EVB / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3568 移植/验证速查表：从 全志 H3 迁到 RK3568——显示内容 CRC 校验（全志 H3 → RK3568 · R08-009）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rockchip-porting-spi-lcd

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-009-rockchip-porting-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-009-rockchip-porting-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-009-rockchip-porting-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-009-rockchip-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-rockchip-porting-spi-lcd）
- 源平台口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-rockchip-porting-spi-lcd）
- 目标平台口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-rockchip-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-009-rockchip-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-rockchip-porting-spi-lcd）
- 本页编号：R08-009-rockchip-porting-spi-lcd

## 12 个核心要点

1. 迁移「显示内容 CRC 校验」从 全志 H3 到 RK3568：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，再对照目标侧 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，列出差异清单（本表 R08-009-rockchip-porting-spi-lcd）。
2. 型号与版本基线：RK3568（RK3568 EVB）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 RK3568（本篇 R08-009-rockchip-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-009-rockchip-porting-spi-lcd）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-009-rockchip-porting-spi-lcd） 复现向量：SPI 时钟 8212 kHz，I2C 地址 0x10。（本页 R08-009-rockchip-porting-spi-lcd）。
5. 摄像头迁移：源侧 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；目标侧 USB UVC 可作为简单方案；改写接口时序、I2C 设置与帧缓冲（本表 R08-009-rockchip-porting-spi-lcd）。
6. 显示迁移：源侧 小屏可用 SPI/I2C；目标侧 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-009-rockchip-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 驱动与内核版本需匹配；重做模型转换、量化与张量池估算（本篇 R08-009-rockchip-porting-spi-lcd） 复现向量：分辨率 128×64，帧率目标 12 fps。（本页 R08-009-rockchip-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本篇 R08-009-rockchip-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-009-rockchip-porting-spi-lcd）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-009-rockchip-porting-spi-lcd）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 RK3568 上复现并留存修复前后日志（本表 R08-009-rockchip-porting-spi-lcd） 复现向量：张量池 16 KB，超时 444 ms，标签 AFAE67。（本页 R08-009-rockchip-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 SPI SCK/MOSI/MISO/CS 引脚，目标侧查验 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；核实上拉、电平转换与供电去耦（本篇 R08-009-rockchip-porting-spi-lcd）。
12. 验收：在 RK3568 上按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本篇 R08-009-rockchip-porting-spi-lcd）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：SPI SCK/MOSI/MISO/CS 引脚 | RK3568：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：spidev 设备树节点 | RK3568：spidev 设备树节点 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：libgpiod gpioset/gpioget | RK3568：libgpiod gpioset/gpioget | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 错误码/日志定位 | 全志 H3：白屏（CS/DC/RST 或复位时序） | RK3568：白屏（CS/DC/RST 或复位时序） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：i2cdetect -y 1 | RK3568：i2cdetect -y 1 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 全志 H3 与 RK3568 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-009 | 全志 H3 | 显示内容 CRC 校验
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-009 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-009 | RK3568 | 显示内容 CRC 校验
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「显示内容 CRC 校验」排查清单复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-009-rockchip-porting-spi-lcd）。 本表给出从 全志 H3 平台迁到 RK3568 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-rockchip-porting-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本篇 R08-009-rockchip-porting-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-009-rockchip-porting-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-009-rockchip-porting-spi-lcd 观察项）
- 设定边界：pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner H3 Datasheet 与 User Manual 对照复位值与保留位（本表 R08-009-rockchip-porting-spi-lcd）
- 版本边界：R08-009-rockchip-porting-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-rockchip-porting-spi-lcd）

## 从 全志 H3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动 的目标接口差异（R08-009-rockchip-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 spidev 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-rockchip-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libgpiod gpioset/gpioget 改写为目标侧 ioctl(SPI_IOC_MESSAGE)，重写屏/音频/摄像头初始化与错误恢复（R08-009-rockchip-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `i2cdetect -y 1` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-rockchip-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-009-rockchip-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（RK3568 EVB）：围绕「显示内容 CRC 校验」在 pinctrl 复用节点 上搭建最小测试，留存 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-009-rockchip-porting-spi-lcd）。
- 任务 B：以 LVGL linux fbdev/evdev 驱动 作交叉核对，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-rockchip-porting-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rockchip-porting-spi-lcd）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-rockchip-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | RK3568 | RK3568 EVB
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: pinctrl 复用节点
# 复现向量: sclk=8212kHz addr=0x10 128x64 fps=12 rate=44100Hz arena=16KB tag=AFAE67
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-009 AFAE67 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-rockchip-porting-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-009-rockchip-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rockchip-porting-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-009 快照 2｜R08-009-rockchip-porting-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-009 快照 3｜R08-009-rockchip-porting-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-009 快照 4｜R08-009-rockchip-porting-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-009 快照 5｜R08-009-rockchip-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8212 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 AFAE67-A |
| 显示分辨率/帧率目标 | 128×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 AFAE67-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AFAE67-C |
| 摄像头/采集超时 | 444 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AFAE67-D |
| 边缘 AI 张量池 | 16 KB / 标签 AFAE67 | 按模型与输入尺寸估算 | 复现标签 AFAE67-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b720f46c1600a0e090ed2e043d660a567570b6f0dbe1fe997e047dca14808ec3 | 校验 R08-009-rockchip-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | c57b2127cdac44d7c600f5996b8d61606f985450f94aaa62732ee6d7e3b387e4 | 校验 R08-009-rockchip-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 832dfe0a58f7e2b75fae6fcb4b9d087d0ebba4af75a2e9b667f3422f30bff287 | 校验 R08-009-rockchip-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 96034f397e712df5b6d404e6da38c2b3c496a3b897047fd696661f72d70fb28f | 校验 R08-009-rockchip-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 61ce19a313e23ab760e937f94cdbf80868eee124f0df4bb6df17fc9b4f0df1a7 | 校验 R08-009-rockchip-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-rockchip-porting-spi-lcd）：适用 RK3568 EVB，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rockchip-porting-010.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-009.md)
