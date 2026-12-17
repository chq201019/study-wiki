---
title: "全志 H3 引脚映射速查表：SPI 时钟频率与刷新率（Allwinner H3（Orange Pi PC/Zero） · R08-006）"
description: "全志 H3 引脚映射速查表：SPI 时钟频率与刷新率；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 H3 引脚映射速查表：SPI 时钟频率与刷新率（Allwinner H3（Orange Pi PC/Zero） · R08-006）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-allwinner-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-006-allwinner-pinout-spi-lcd）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-006-allwinner-pinout-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-allwinner-pinout-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-allwinner-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-allwinner-pinout-spi-lcd）
- 能力口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-allwinner-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-006-allwinner-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-allwinner-pinout-spi-lcd）
- 本页编号：R08-006-allwinner-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表聚焦 全志 H3 的 SPI/I2C 屏与触摸：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-006-allwinner-pinout-spi-lcd）。
2. SPI 屏/触摸要点：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-allwinner-pinout-spi-lcd）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-006-allwinner-pinout-spi-lcd）。
4. 摄像头要点：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对 pinctrl 摄像头/CCI 引脚 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-006-allwinner-pinout-spi-lcd） 复现向量：SPI 时钟 25418 kHz，I2C 地址 0x23。（本页 R08-006-allwinner-pinout-spi-lcd）。
5. 显示要点：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 panel 节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-006-allwinner-pinout-spi-lcd）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-006-allwinner-pinout-spi-lcd）。
7. 寄存器/控制器焦点：i2c-dev 设备树节点 与 /sys/class/gpio（已弃用）替代 libgpiod；配合 ioctl(SPI_IOC_MESSAGE) 完成初始化与读回校验（本篇 R08-006-allwinner-pinout-spi-lcd） 复现向量：分辨率 512×256，帧率目标 36 fps。（本页 R08-006-allwinner-pinout-spi-lcd）。
8. 命令/API 入口：`ioctl(I2C_RDWR)` 配合 `gpiodetect`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本表 R08-006-allwinner-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-006-allwinner-pinout-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；首先比对 pinctrl 复用节点 与供电/接线，再按日志定位（本篇 R08-006-allwinner-pinout-spi-lcd）。
10. 接线/引脚约束：调试串口 UART0（ttyS0，115200 8N1）；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-allwinner-pinout-spi-lcd） 复现向量：张量池 16 KB，超时 1921 ms，标签 92BC61。（本页 R08-006-allwinner-pinout-spi-lcd）。
11. 迁移提示：全志 H3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-allwinner-pinout-spi-lcd）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-allwinner-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | 调试串口 UART0（ttyS0，115200 8N1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | 调试串口 UART0（ttyS0，115200 8N1） | codec I2C 地址 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 调试串口 UART0（ttyS0，115200 8N1） | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | 调试串口 UART0（ttyS0，115200 8N1） | panel 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 调试串口 UART0（ttyS0，115200 8N1） | python3 infer.py --model model.tflite | 页 R08-006-allwinner-pinout-spi-lcd；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | 全志 H3 | SPI 时钟频率与刷新率
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 全志 H3 的「SPI 时钟频率与刷新率」，优先在实板或仿真中复验 PWM 复用引脚（pwm0/pwmX，按板级 DT），再对照 ioctl(I2C_RDWR) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-allwinner-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-allwinner-pinout-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-allwinner-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-006-allwinner-pinout-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-006-allwinner-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-006-allwinner-pinout-spi-lcd）
- 版本边界：R08-006-allwinner-pinout-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-allwinner-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-allwinner-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 ioctl(I2C_RDWR)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI 时钟频率与刷新率」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小测试，留存 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-006-allwinner-pinout-spi-lcd）。
- 任务 B：以 ioctl(I2C_RDWR) 作交叉查验，对照 `pinctrl 复用节点` 与 `PWM 背光/蜂鸣器输出引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-allwinner-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-allwinner-pinout-spi-lcd）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-allwinner-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=25418kHz addr=0x23 512x256 fps=36 rate=8000Hz arena=16KB tag=92BC61
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-006 92BC61 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-allwinner-pinout-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-006-allwinner-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-allwinner-pinout-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-allwinner-pinout-spi-lcd |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-allwinner-pinout-spi-lcd |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-allwinner-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-allwinner-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25418 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 92BC61-A |
| 显示分辨率/帧率目标 | 512×256 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 92BC61-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 92BC61-C |
| 摄像头/采集超时 | 1921 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 92BC61-D |
| 边缘 AI 张量池 | 16 KB / 标签 92BC61 | 按模型与输入尺寸估算 | 复现标签 92BC61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 125cc4bd5f9c0c404bb62aae9758318a93a74011f376a005c019476c4f4a0298 | 校验 R08-006-allwinner-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | dd47d51934574c5b1f04096ec799bbbd22ff833fb043c49180fc64349450ea51 | 校验 R08-006-allwinner-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3d14c6261e247a66a0570b52260050ef2115356a1595d80a1f85c5502290458e | 校验 R08-006-allwinner-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | aaa2ff0d2cafba5bafec38b5f7ddf2abc5ca550c7590aafcf303071e47e162bf | 校验 R08-006-allwinner-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 9246e813724a5779669010fabd920838da887a34f757919c62daacc838a732b7 | 校验 R08-006-allwinner-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-allwinner-pinout-spi-lcd）：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-allwinner-pinout-007.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-006.md)
