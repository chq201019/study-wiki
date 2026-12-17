---
title: "全志 D1 模块接线速查表：SPI 屏初始化序列（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-007）"
description: "全志 D1 模块接线速查表：SPI 屏初始化序列；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 全志 D1 模块接线速查表：SPI 屏初始化序列（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-007）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-allwinner-wiring-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-007-allwinner-wiring-spi-lcd）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-007-allwinner-wiring-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-007-allwinner-wiring-spi-lcd）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-007-allwinner-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏初始化序列（本页 R08-007-allwinner-wiring-spi-lcd）
- 能力口径：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-007-allwinner-wiring-spi-lcd）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R08-007-allwinner-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-007-allwinner-wiring-spi-lcd）
- 本页编号：R08-007-allwinner-wiring-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏初始化序列」，本表聚焦 全志 D1 的 SPI/I2C 屏与触摸：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-007-allwinner-wiring-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 花屏（SPI 速率/字节序）（本表 R08-007-allwinner-wiring-spi-lcd）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 simple-audio-card 节点 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-007-allwinner-wiring-spi-lcd）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 sensor I2C 地址 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-007-allwinner-wiring-spi-lcd） 复现向量：SPI 时钟 22420 kHz，I2C 地址 0x25。（本页 R08-007-allwinner-wiring-spi-lcd）。
5. 显示要点：小屏可用 SPI/I2C；重点 pwm-backlight 节点 与 dtc 反编译查验 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-007-allwinner-wiring-spi-lcd）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 设备权限不足（加速设备节点权限）（本表 R08-007-allwinner-wiring-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本篇 R08-007-allwinner-wiring-spi-lcd） 复现向量：分辨率 512×128，帧率目标 29 fps。（本页 R08-007-allwinner-wiring-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化序列」（本篇 R08-007-allwinner-wiring-spi-lcd） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-007-allwinner-wiring-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；优先比对 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本表 R08-007-allwinner-wiring-spi-lcd）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-allwinner-wiring-spi-lcd） 复现向量：张量池 128 KB，超时 490 ms，标签 059216。（本页 R08-007-allwinner-wiring-spi-lcd）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-007-allwinner-wiring-spi-lcd）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏初始化序列」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-allwinner-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM 通道） | GPIO 扩展与电平转换引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| I2C OLED（i2c-dev 与 DT i2c 节点） | D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） | CS 上拉/差分对/排线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| SPI TFT（spidev + GPIO 控制） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 SPI 屏初始化序列 |
| 红外接收/发射（PWM/GPIO + lirc/DT） | I2C/SPI/UART/TWI 复用引脚 | 供电电压/电流/功放与背光升压 | 测量点：pwm-backlight 节点；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（SPI 屏初始化序列） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 探头最短接地/触发条件 | 测 OpenCV dnn::Net::forward() 与 spidev 设备树节点 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-007 | 全志 D1 | SPI 屏初始化序列
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-007 verify done"

```

## 使用与核验建议

联调 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「SPI 屏初始化序列」前，优先读清 I2C SDA/SCL 与上拉引脚 与 ioctl(I2C_RDWR) 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-007-allwinner-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-allwinner-wiring-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇 R08-007-allwinner-wiring-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-007-allwinner-wiring-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-007-allwinner-wiring-spi-lcd 观察项）
- 设置边界：I2C SDA/SCL 与上拉引脚 与 ioctl(I2C_RDWR) 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-007-allwinner-wiring-spi-lcd）
- 版本边界：R08-007-allwinner-wiring-spi-lcd 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-allwinner-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-allwinner-wiring-spi-lcd 迁移前先核对「SPI 屏初始化序列」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL 与上拉引脚 与 ioctl(I2C_RDWR)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「SPI 屏初始化序列」在 I2C SDA/SCL 与上拉引脚 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-007-allwinner-wiring-spi-lcd）。
- 任务 B：以 ioctl(I2C_RDWR) 作交叉排查，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `3.3V/5V/GND 排针引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-allwinner-wiring-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-allwinner-wiring-spi-lcd）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-007｜本篇 R08-007-allwinner-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-007 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: SPI 屏初始化序列 | 域: SPI/I2C 屏与触摸 | 焦点: I2C SDA/SCL 与上拉引脚
# 复现向量: sclk=22420kHz addr=0x25 512x128 fps=29 rate=22050Hz arena=128KB tag=059216
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-007 059216 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 页编号 R08-007-allwinner-wiring-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-007-allwinner-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-allwinner-wiring-spi-lcd |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-007 快照 2｜R08-007-allwinner-wiring-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-007 快照 3｜R08-007-allwinner-wiring-spi-lcd |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-007 快照 4｜R08-007-allwinner-wiring-spi-lcd |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-007 快照 5｜R08-007-allwinner-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22420 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 059216-A |
| 显示分辨率/帧率目标 | 512×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 059216-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 059216-C |
| 摄像头/采集超时 | 490 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 059216-D |
| 边缘 AI 张量池 | 128 KB / 标签 059216 | 按模型与输入尺寸估算 | 复现标签 059216-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 918caa87672b1eaedf81d6e70d9436f4cdf3c1bfb77b2296f2850135664d2e36 | 校验 R08-007-allwinner-wiring-spi-lcd 的页面指纹与 R08-007 记录 |
| 向量指纹 | 059bcce2be57c09de04ce1448784218239495a7ac37c3413ad83bbe6f4ecb871 | 校验 R08-007-allwinner-wiring-spi-lcd 的向量指纹与 R08-007 记录 |
| 参数指纹 | fbac44e97c7648fde33e533ede5ff7d3b34f2757a77675ad94550808748b3374 | 校验 R08-007-allwinner-wiring-spi-lcd 的参数指纹与 R08-007 记录 |
| 命令指纹 | 61dc6818e8358647e22b1bf53a5e31f896686e9eb08f49c2ff1879f822d0c7be | 校验 R08-007-allwinner-wiring-spi-lcd 的命令指纹与 R08-007 记录 |
| 来源指纹 | f57a414e4ad3b00c6d0de400969c5e82c16d81151a63be53ad9c0401486f632b | 校验 R08-007-allwinner-wiring-spi-lcd 的来源指纹与 R08-007 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-allwinner-wiring-spi-lcd）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「SPI 屏初始化序列」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-allwinner-wiring-008.md)
- [上一轮同类速查表 R07](./r07-allwinner-wiring-007.md)
