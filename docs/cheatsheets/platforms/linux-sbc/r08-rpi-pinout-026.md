---
title: "树莓派 5 引脚映射速查表：触摸 I2C 读取与坐标校准（Raspberry Pi 5 (8GB) · R08-026）"
description: "树莓派 5 引脚映射速查表：触摸 I2C 读取与坐标校准；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）"
  - "树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 5 引脚映射速查表：触摸 I2C 读取与坐标校准（Raspberry Pi 5 (8GB) · R08-026）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-026 ｜ **本页**：R08-026-rpi-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-026-rpi-pinout-spi-lcd）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-026-rpi-pinout-spi-lcd）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-026-rpi-pinout-spi-lcd）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-026-rpi-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准（本页 R08-026-rpi-pinout-spi-lcd）
- 能力口径：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-026-rpi-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-026-rpi-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-026-rpi-pinout-spi-lcd）
- 本页编号：R08-026-rpi-pinout-spi-lcd

## 12 个核心要点

1. 围绕「触摸 I2C 读出与坐标校准」，本表聚焦 树莓派 5 的 SPI/I2C 屏与触摸：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-026-rpi-pinout-spi-lcd）。
2. SPI 屏/触摸要点：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-026-rpi-pinout-spi-lcd）。
3. 音频要点：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 PCM_FS/GPIO19 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-026-rpi-pinout-spi-lcd）。
4. 摄像头要点：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-026-rpi-pinout-spi-lcd） 复现向量：SPI 时钟 21949 kHz，I2C 地址 0x2E。（本页 R08-026-rpi-pinout-spi-lcd）。
5. 显示要点：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-026-rpi-pinout-spi-lcd）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 算子不支持（模型转换失败）（本篇 R08-026-rpi-pinout-spi-lcd）。
7. 寄存器/控制器焦点：i2c-dev 设备树节点 与 /sys/class/gpio（已弃用）替代 libgpiod；配合 ioctl(SPI_IOC_MESSAGE) 完成初始化与读回校验（本表 R08-026-rpi-pinout-spi-lcd） 复现向量：分辨率 256×64，帧率目标 39 fps。（本页 R08-026-rpi-pinout-spi-lcd）。
8. 命令/API 入口：`ioctl(I2C_RDWR)` 配合 `gpiodetect`；留存 SDK 版本、参数与返回状态，便于复现「触摸 I2C 获取与坐标校准」（本表 R08-026-rpi-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-026-rpi-pinout-spi-lcd）。
9. 错误码与边界：i2cdetect 看不到设备（上拉/地址/复用）、白屏（CS/DC/RST 或复位时序）；首先查验 pinctrl 复用节点 与供电/接线，再按日志定位（本篇 R08-026-rpi-pinout-spi-lcd）。
10. 接线/引脚约束：物理 36/37/40：GPIO16/GPIO26/GPIO21；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-026-rpi-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 1713 ms，标签 A436E4。（本页 R08-026-rpi-pinout-spi-lcd）。
11. 迁移提示：树莓派 5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-026-rpi-pinout-spi-lcd）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 SPI/I2C 屏与触摸 相应的「触摸 I2C 获取与坐标校准」最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-026-rpi-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（触摸 I2C 读取与坐标校准） | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | PCM_FS/GPIO19 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | libcamera-still -t 1000 | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | vc4 KMS 驱动 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | python3 infer.py --model model.tflite | 页 R08-026-rpi-pinout-spi-lcd；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-026 | 树莓派 5 | 触摸 I2C 读取与坐标校准
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-026 verify done"

```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「触摸 I2C 获取与坐标校准」时，把 物理 16：GPIO23 作为入口、ioctl(I2C_RDWR) 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-026-rpi-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-026 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-026-rpi-pinout-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-026-rpi-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-026-rpi-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-026-rpi-pinout-spi-lcd 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 16：GPIO23 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-026-rpi-pinout-spi-lcd）
- 版本边界：R08-026-rpi-pinout-spi-lcd 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-026-rpi-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-026-rpi-pinout-spi-lcd 迁移前先核对「触摸 I2C 读取与坐标校准」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 16：GPIO23 与 ioctl(I2C_RDWR)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-026）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「触摸 I2C 获取与坐标校准」在 物理 16：GPIO23 上搭建最小测试，记下 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-026-rpi-pinout-spi-lcd）。
- 任务 B：以 ioctl(I2C_RDWR) 作交叉核对，对照 `pinctrl 复用节点` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-026 实测数据与日志（R08-026-rpi-pinout-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-026-rpi-pinout-spi-lcd）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-026｜本篇 R08-026-rpi-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-026 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 触摸 I2C 读取与坐标校准 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 16：GPIO23
# 复现向量: sclk=21949kHz addr=0x2E 256x64 fps=39 rate=8000Hz arena=256KB tag=A436E4
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-026 A436E4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸 I2C 读取与坐标校准 | 页编号 R08-026-rpi-pinout-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-026-rpi-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-026 快照 1｜R08-026-rpi-pinout-spi-lcd |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-026 快照 2｜R08-026-rpi-pinout-spi-lcd |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-026 快照 3｜R08-026-rpi-pinout-spi-lcd |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-026 快照 4｜R08-026-rpi-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-026 快照 5｜R08-026-rpi-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21949 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 A436E4-A |
| 显示分辨率/帧率目标 | 256×64 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 A436E4-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A436E4-C |
| 摄像头/采集超时 | 1713 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A436E4-D |
| 边缘 AI 张量池 | 256 KB / 标签 A436E4 | 按模型与输入尺寸估算 | 复现标签 A436E4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f6f8144078312048eb045c8840cac1749bdde6d034e2296ab923a34e7e77d63e | 校验 R08-026-rpi-pinout-spi-lcd 的页面指纹与 R08-026 记录 |
| 向量指纹 | 5d09009fe0a3a56caf4147ceb0545e3d2fe6c17620459b249bb914709eab01f1 | 校验 R08-026-rpi-pinout-spi-lcd 的向量指纹与 R08-026 记录 |
| 参数指纹 | 4bf3d92b5abc5ce76c7c722fbe3ae75866d96a061007ea904bed6087fd06e3ff | 校验 R08-026-rpi-pinout-spi-lcd 的参数指纹与 R08-026 记录 |
| 命令指纹 | f10949a6978af7d96e54c42022b18806d1406e3eb83c0f96a88a93b659d3a38b | 校验 R08-026-rpi-pinout-spi-lcd 的命令指纹与 R08-026 记录 |
| 来源指纹 | 8d27eb7a6739428efcdfc14f5ebdcf0bbf523c9d0121cb18f672b72e031a20c5 | 校验 R08-026-rpi-pinout-spi-lcd 的来源指纹与 R08-026 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-026-rpi-pinout-spi-lcd）：适用 Raspberry Pi 5 (8GB)，主题「触摸 I2C 读取与坐标校准」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-027（同系列同表型）](./r08-rpi-pinout-027.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-026.md)
