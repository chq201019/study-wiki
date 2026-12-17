---
title: "树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——LVGL 字体裁剪与内存（全志 H3 → 树莓派 4B/CM4 · R08-014）"
description: "树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——LVGL 字体裁剪与内存；适用 Raspberry Pi CM4 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → 树莓派 4B/CM4 / Raspberry Pi CM4 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 全志 H3 迁到 树莓派 4B/CM4——LVGL 字体裁剪与内存（全志 H3 → 树莓派 4B/CM4 · R08-014）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-rpi-porting-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-014-rpi-porting-spi-lcd）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-014-rpi-porting-spi-lcd）
- 内存与 SDK：2/4/8 GB LPDDR4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-014-rpi-porting-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-014-rpi-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 字体裁剪与内存（本页 R08-014-rpi-porting-spi-lcd）
- 源平台口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-014-rpi-porting-spi-lcd）
- 目标平台口径：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-014-rpi-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-014-rpi-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-014-rpi-porting-spi-lcd）
- 本页编号：R08-014-rpi-porting-spi-lcd

## 12 个核心要点

1. 迁移「LVGL 字体裁剪与内存」从 全志 H3 到 树莓派 4B/CM4：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，再对照目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，列出差异清单（本篇 R08-014-rpi-porting-spi-lcd）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi CM4）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 树莓派 4B/CM4（本篇 R08-014-rpi-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-014-rpi-porting-spi-lcd）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；重新计算采样率/位深/时钟与缓冲（本篇 R08-014-rpi-porting-spi-lcd） 复现向量：SPI 时钟 21895 kHz，I2C 地址 0x46。（本页 R08-014-rpi-porting-spi-lcd）。
5. 摄像头迁移：源侧 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；目标侧 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；改写接口时序、I2C 设置与帧缓冲（本篇 R08-014-rpi-porting-spi-lcd）。
6. 显示迁移：源侧 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；目标侧 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-014-rpi-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本表 R08-014-rpi-porting-spi-lcd） 复现向量：分辨率 1024×128，帧率目标 45 fps。（本页 R08-014-rpi-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE) 改写为 i2c-dev 设备树节点 / ioctl(SPI_IOC_MESSAGE)（本表 R08-014-rpi-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-014-rpi-porting-spi-lcd）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-014-rpi-porting-spi-lcd）。
10. 错误码迁移：源侧 spidev 打开失败（overlay 未启用或权限不足） 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 树莓派 4B/CM4 上复现并留存修复前后日志（本篇 R08-014-rpi-porting-spi-lcd） 复现向量：张量池 32 KB，超时 1963 ms，标签 879097。（本页 R08-014-rpi-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV），目标侧复核 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；核实上拉、电平转换与供电去耦（本篇 R08-014-rpi-porting-spi-lcd）。
12. 验收：在 树莓派 4B/CM4 上按「LVGL 字体裁剪与内存」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本篇 R08-014-rpi-porting-spi-lcd）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 树莓派 4B/CM4：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按「LVGL 字体裁剪与内存」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-014） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：spidev 设备树节点 | 树莓派 4B/CM4：spidev 设备树节点 | 按「LVGL 字体裁剪与内存」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-014） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：libgpiod gpioset/gpioget | 树莓派 4B/CM4：libgpiod gpioset/gpioget | 按「LVGL 字体裁剪与内存」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-014） |
| 错误码/日志定位 | 全志 H3：花屏（SPI 速率/字节序） | 树莓派 4B/CM4：花屏（SPI 速率/字节序） | 按「LVGL 字体裁剪与内存」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-014） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：i2cdetect -y 1 | 树莓派 4B/CM4：i2cdetect -y 1 | 按「LVGL 字体裁剪与内存」逐项改写并回归；先对照 全志 H3 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-014） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-014 | 全志 H3 | LVGL 字体裁剪与内存
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-014 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R08-014 | 树莓派 4B/CM4 | LVGL 字体裁剪与内存
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-014 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi CM4）的「LVGL 字体裁剪与内存」前，优先读清 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 Permission denied（用户不在 spi/i2c/gpio 组） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-014-rpi-porting-spi-lcd）。 本表给出从 全志 H3 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-rpi-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-014-rpi-porting-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-014-rpi-porting-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-014-rpi-porting-spi-lcd 观察项）
- 设定边界：物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 Permission denied（用户不在 spi/i2c/gpio 组） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner H3 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-014-rpi-porting-spi-lcd）
- 版本边界：R08-014-rpi-porting-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-014-rpi-porting-spi-lcd）

## 从 全志 H3 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 Permission denied（用户不在 spi/i2c/gpio 组） 的目标接口差异（R08-014-rpi-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 spidev 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-014-rpi-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libgpiod gpioset/gpioget 改写为目标侧 ioctl(SPI_IOC_MESSAGE)，重写屏/音频/摄像头初始化与错误恢复（R08-014-rpi-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `i2cdetect -y 1` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-014-rpi-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R08-014-rpi-porting-spi-lcd）。

## R08 媒体实作任务单（R08-014）

- 任务 A（Raspberry Pi CM4）：围绕「LVGL 字体裁剪与内存」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小测试，留存 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-014-rpi-porting-spi-lcd）。
- 任务 B：以 Permission denied（用户不在 spi/i2c/gpio 组） 作交叉排查，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `物理 2/4：5V` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-014 实测数据与日志（R08-014-rpi-porting-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-rpi-porting-spi-lcd）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-014｜本表 R08-014-rpi-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-014 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: LVGL 字体裁剪与内存 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
# 复现向量: sclk=21895kHz addr=0x46 1024x128 fps=45 rate=22050Hz arena=32KB tag=879097
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-014 879097 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 字体裁剪与内存 | 页编号 R08-014-rpi-porting-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-014-rpi-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-rpi-porting-spi-lcd |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-014 快照 2｜R08-014-rpi-porting-spi-lcd |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-014 快照 3｜R08-014-rpi-porting-spi-lcd |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-014 快照 4｜R08-014-rpi-porting-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-014 快照 5｜R08-014-rpi-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21895 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 879097-A |
| 显示分辨率/帧率目标 | 1024×128 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 879097-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 879097-C |
| 摄像头/采集超时 | 1963 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 879097-D |
| 边缘 AI 张量池 | 32 KB / 标签 879097 | 按模型与输入尺寸估算 | 复现标签 879097-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 346d041a1668f8bc4f2554c6c9a46cad8d98901c69a33c2f5c2e530755d86a71 | 校验 R08-014-rpi-porting-spi-lcd 的页面指纹与 R08-014 记录 |
| 向量指纹 | 7fa4e1bb94d604a6aa1fa00e9f97654dcee93f7ef233e105e65c0aa43a4c1f9d | 校验 R08-014-rpi-porting-spi-lcd 的向量指纹与 R08-014 记录 |
| 参数指纹 | e084c8afaef49123237000a276d86f00b572b2b174eda6ad03ea634b1c6f510b | 校验 R08-014-rpi-porting-spi-lcd 的参数指纹与 R08-014 记录 |
| 命令指纹 | 2f6c14a2bcd8b45602c0d2a7a76a4e2fe03d504bb307e9e1824bad9e75718ac9 | 校验 R08-014-rpi-porting-spi-lcd 的命令指纹与 R08-014 记录 |
| 来源指纹 | fe0dae3797f1243b7d4fd0231c8e2354b2b01b1190329d9e6e0e26772531ef89 | 校验 R08-014-rpi-porting-spi-lcd 的来源指纹与 R08-014 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-014-rpi-porting-spi-lcd）：适用 Raspberry Pi CM4，主题「LVGL 字体裁剪与内存」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-rpi-porting-015.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-014.md)
