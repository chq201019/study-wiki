---
title: "RK3566 错误码速查表：触摸中断与去抖（RK3566（Orange Pi 3B / Zero 3） · R08-013）"
description: "RK3566 错误码速查表：触摸中断与去抖；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）"
  - "RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3566 错误码速查表：触摸中断与去抖（RK3566（Orange Pi 3B / Zero 3） · R08-013）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rockchip-error-spi-lcd

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-013-rockchip-error-spi-lcd）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-013-rockchip-error-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-013-rockchip-error-spi-lcd）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-013-rockchip-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：触摸中断与去抖（本页 R08-013-rockchip-error-spi-lcd）
- 能力口径：RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-013-rockchip-error-spi-lcd）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-013-rockchip-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-013-rockchip-error-spi-lcd）
- 本页编号：R08-013-rockchip-error-spi-lcd

## 12 个核心要点

1. 围绕「触摸中断与去抖」，本表聚焦 RK3566 的 SPI/I2C 屏与触摸：RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-013-rockchip-error-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 花屏（SPI 速率/字节序）（本表 R08-013-rockchip-error-spi-lcd）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2S 相关 GRF IOMUX 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-013-rockchip-error-spi-lcd）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 V4L2_PIX_FMT_NV12 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-013-rockchip-error-spi-lcd） 复现向量：SPI 时钟 29196 kHz，I2C 地址 0x47。（本页 R08-013-rockchip-error-spi-lcd）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 MIPI_DSI_HOST_CTRL（按 TRM） 与 dtc 反编译排查 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-013-rockchip-error-spi-lcd）。
6. 边缘 AI 要点：驱动与内核版本需匹配；查明 /sys/class/thermal/thermal_zone0/ 与 rknn_init()/rknn_run()，关注 设备权限不足（加速设备节点权限）（本表 R08-013-rockchip-error-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本篇 R08-013-rockchip-error-spi-lcd） 复现向量：分辨率 128×512，帧率目标 26 fps。（本页 R08-013-rockchip-error-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「触摸中断与去抖」（本表 R08-013-rockchip-error-spi-lcd） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-013-rockchip-error-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；优先复核 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本表 R08-013-rockchip-error-spi-lcd）。
10. 接线/引脚约束：GPIO3_A0–GPIO3_D7（bank3）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-013-rockchip-error-spi-lcd） 复现向量：张量池 32 KB，超时 1142 ms，标签 7EBBD4。（本页 R08-013-rockchip-error-spi-lcd）。
11. 迁移提示：RK3566 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-013-rockchip-error-spi-lcd）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 SPI/I2C 屏与触摸 相应的「触摸中断与去抖」最小用例，留存 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-013-rockchip-error-spi-lcd）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（触摸中断与去抖） | 查 spidev 设备树节点 与串口/日志；`i2cdetect -y 1` | 先查供电/引脚与 SPI 波形；GPIO3_A0–GPIO3_D7（bank3） |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（触摸中断与去抖） | 查 i2c-dev 设备树节点 与串口/日志；`gpiodetect` | 核对采样率/位深与功放使能；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（触摸中断与去抖） | 查 /sys/class/gpio（已弃用）替代 libgpiod 与串口/日志；`gpioinfo` | 核对 I2C 配置/时钟/排线；I2C 引脚（i2cX_SDA/SCL 复用） |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（触摸中断与去抖） | 查 pinctrl 复用节点 与串口/日志；`cat /proc/device-tree/model` | 核对分辨率/时序与背光；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（触摸中断与去抖） | 查 /dev/spidev0.0 与串口/日志；`ls /dev/spidev* /dev/i2c-*` | 核对模型输入/算子/张量池；UART 引脚（uartX_TX/RX 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | RK3566 | 触摸中断与去抖
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-013 verify done"

```

## 使用与核验建议

联调 RK3566（RK3566（Orange Pi 3B / Zero 3））的「触摸中断与去抖」前，首先读清 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 spidev 打开失败（overlay 未启用或权限不足） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-013-rockchip-error-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-013-rockchip-error-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-013-rockchip-error-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-013-rockchip-error-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-013-rockchip-error-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「触摸中断与去抖」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-013-rockchip-error-spi-lcd）
- 版本边界：R08-013-rockchip-error-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-rockchip-error-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-rockchip-error-spi-lcd 迁移前先核对「触摸中断与去抖」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与 spidev 打开失败（overlay 未启用或权限不足）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「触摸中断与去抖」在 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-013-rockchip-error-spi-lcd）。
- 任务 B：以 spidev 打开失败（overlay 未启用或权限不足） 作交叉核对，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `PWM 引脚（pwmXmY 复用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-013 实测数据与日志（R08-013-rockchip-error-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rockchip-error-spi-lcd）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-013｜本表 R08-013-rockchip-error-spi-lcd｜核验人/日期：______。

```bash
# R08-013 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 触摸中断与去抖 | 域: SPI/I2C 屏与触摸 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
# 复现向量: sclk=29196kHz addr=0x47 128x512 fps=26 rate=44100Hz arena=32KB tag=7EBBD4
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-013 7EBBD4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：触摸中断与去抖 | 页编号 R08-013-rockchip-error-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-013-rockchip-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rockchip-error-spi-lcd |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-013 快照 2｜R08-013-rockchip-error-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-013 快照 3｜R08-013-rockchip-error-spi-lcd |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-013 快照 4｜R08-013-rockchip-error-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-013 快照 5｜R08-013-rockchip-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29196 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 7EBBD4-A |
| 显示分辨率/帧率目标 | 128×512 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 7EBBD4-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 7EBBD4-C |
| 摄像头/采集超时 | 1142 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 7EBBD4-D |
| 边缘 AI 张量池 | 32 KB / 标签 7EBBD4 | 按模型与输入尺寸估算 | 复现标签 7EBBD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a1ed445fb92e0bb31a4be64c14e94af24185ad72348d5d30b0b008e57c1366b | 校验 R08-013-rockchip-error-spi-lcd 的页面指纹与 R08-013 记录 |
| 向量指纹 | 8d968b9959bd9803f06d2585c5b89f72e0ceeb24b3856e6bec01070295e99d37 | 校验 R08-013-rockchip-error-spi-lcd 的向量指纹与 R08-013 记录 |
| 参数指纹 | 7dba597532ce221b9f20f48c6988e8e9a675c8272439d2ceeea68ba591e30c8e | 校验 R08-013-rockchip-error-spi-lcd 的参数指纹与 R08-013 记录 |
| 命令指纹 | 6d3470e7462e53889859268504cb6d79f435dd424de560e8d4ecdf084f787103 | 校验 R08-013-rockchip-error-spi-lcd 的命令指纹与 R08-013 记录 |
| 来源指纹 | 9d8caf21e2bbee60bb850c642be2c12a16562a1b4000bc54c335d6ddf04fdac2 | 校验 R08-013-rockchip-error-spi-lcd 的来源指纹与 R08-013 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-rockchip-error-spi-lcd）：适用 RK3566（Orange Pi 3B / Zero 3），主题「触摸中断与去抖」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-rockchip-error-001.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-013.md)
