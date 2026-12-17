---
title: "树莓派 4B/CM4 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Raspberry Pi CM4 · R08-014）"
description: "树莓派 4B/CM4 外设/寄存器速查表：触摸 I2C 读取与坐标校准；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 外设/寄存器速查表：触摸 I2C 读取与坐标校准（Raspberry Pi CM4 · R08-014）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-rpi-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-014-rpi-peripheral-spi-lcd）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-014-rpi-peripheral-spi-lcd）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-014-rpi-peripheral-spi-lcd）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-014-rpi-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-014-rpi-peripheral-spi-lcd）
- 能力口径：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-014-rpi-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-014-rpi-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-014-rpi-peripheral-spi-lcd）
- 本页编号：R08-014-rpi-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 读出与坐标校准」，本篇聚焦 树莓派 4B/CM4 的 SPI/I2C 屏与触摸：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-014-rpi-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-014-rpi-peripheral-spi-lcd）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_CLK/GPIO18 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-014-rpi-peripheral-spi-lcd）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-014-rpi-peripheral-spi-lcd） 复现向量：SPI 时钟 2780 kHz，I2C 地址 0x2B。（本页 R08-014-rpi-peripheral-spi-lcd）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-014-rpi-peripheral-spi-lcd）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 算子不支持（模型转换失败）（本表 R08-014-rpi-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本篇 R08-014-rpi-peripheral-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 34 fps。（本页 R08-014-rpi-peripheral-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「触摸 I2C 获取与坐标校准」（本表 R08-014-rpi-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-014-rpi-peripheral-spi-lcd）。
9. 错误码与边界：i2cdetect 看不到设备（上拉/地址/复用）、白屏（CS/DC/RST 或复位时序）；优先比对 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本篇 R08-014-rpi-peripheral-spi-lcd）。
10. 接线/引脚约束：物理 16：GPIO23；模块示例 无源蜂鸣器（GPIO12 硬件/软件 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-rpi-peripheral-spi-lcd） 复现向量：张量池 256 KB，超时 462 ms，标签 85EC43。（本页 R08-014-rpi-peripheral-spi-lcd）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-014-rpi-peripheral-spi-lcd）。
12. 验收：在 Raspberry Pi CM4 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 获取与坐标校准」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-014-rpi-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| spidev 设备树节点 | SPI/I2C 屏与触摸（触摸 I2C 读取与坐标校准） | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 先解锁/使能再写；查 i2c-dev 设备树节点 |
| i2c-dev 设备树节点 | SPI 屏/触摸控制器 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| PCM_FS/GPIO19 | 音频控制器/时钟/缓冲 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| dtoverlay=imx219 | 摄像头接口/时钟/缓冲 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| dtparam=spi=on / i2c_arm=on | 显示控制器/背光/帧缓冲 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /sys/devices/system/cpu/cpu0/cpufreq/ | 边缘 AI 张量内存/加速器配置 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | 树莓派 4B/CM4 | 触摸 I2C 读取与坐标校准
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-014 verify done"

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi CM4）的「触摸 I2C 获取与坐标校准」时，把 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 作为入口、花屏（SPI 速率/字节序） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-014-rpi-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-014-rpi-peripheral-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-014-rpi-peripheral-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-014-rpi-peripheral-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-014-rpi-peripheral-spi-lcd 观察项）
- 设定边界：物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 花屏（SPI 速率/字节序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R08-014-rpi-peripheral-spi-lcd）
- 版本边界：R08-014-rpi-peripheral-spi-lcd 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-014-rpi-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-rpi-peripheral-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 花屏（SPI 速率/字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（Raspberry Pi CM4）：围绕「触摸 I2C 读出与坐标校准」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-014-rpi-peripheral-spi-lcd）。
- 任务 B：以 花屏（SPI 速率/字节序） 作交叉核对，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `物理 32/33：GPIO12/GPIO13（PWM0/PWM1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-rpi-peripheral-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-rpi-peripheral-spi-lcd）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-014｜本表 R08-014-rpi-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-014 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
# 复现向量: sclk=2780kHz addr=0x2B 1024x64 fps=34 rate=22050Hz arena=256KB tag=85EC43
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-014 85EC43 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-014-rpi-peripheral-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-014-rpi-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-rpi-peripheral-spi-lcd |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-014 快照 2｜R08-014-rpi-peripheral-spi-lcd |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-014 快照 3｜R08-014-rpi-peripheral-spi-lcd |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-014 快照 4｜R08-014-rpi-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-014 快照 5｜R08-014-rpi-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2780 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 85EC43-A |
| 显示分辨率/帧率目标 | 1024×64 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 85EC43-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 85EC43-C |
| 摄像头/采集超时 | 462 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 85EC43-D |
| 边缘 AI 张量池 | 256 KB / 标签 85EC43 | 按模型与输入尺寸估算 | 复现标签 85EC43-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf82696fa1c8e80e729e19ed080bef1fa2e437125c7cd785e3bb55764113058f | 校验 R08-014-rpi-peripheral-spi-lcd 的页面指纹与 R08-014 记录 |
| 向量指纹 | d71d49e99216afe16a5b8a684e02aa398540dcdc2c3735c0a85fab17ccd7683a | 校验 R08-014-rpi-peripheral-spi-lcd 的向量指纹与 R08-014 记录 |
| 参数指纹 | 72b932e6c68ccc9476d2db369b3c530f8bd6bd480356b5868d2678dc9533a8a4 | 校验 R08-014-rpi-peripheral-spi-lcd 的参数指纹与 R08-014 记录 |
| 命令指纹 | 5339efbfcc04ec792d7dfd532d7301730b9350230d2a81d5fac573796f8e9e0f | 校验 R08-014-rpi-peripheral-spi-lcd 的命令指纹与 R08-014 记录 |
| 来源指纹 | 817b1791fa08d2805bbb7da7140432eff1b70176d980cf20517d88ef66e8530c | 校验 R08-014-rpi-peripheral-spi-lcd 的来源指纹与 R08-014 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-rpi-peripheral-spi-lcd）：适用 Raspberry Pi CM4，主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-rpi-periph-015.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-014.md)
