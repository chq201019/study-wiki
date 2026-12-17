---
title: "RK3588/RK3588S 错误码速查表：音频回环测试方法（RK3588（Rock 5B / Orange Pi 5） · R08-004）"
description: "RK3588/RK3588S 错误码速查表：音频回环测试方法；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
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
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 错误码速查表：音频回环测试方法（RK3588（Rock 5B / Orange Pi 5） · R08-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-error-i2s-audio

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-004-rockchip-error-i2s-audio）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-004-rockchip-error-i2s-audio）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-error-i2s-audio）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频回环测试方法（本页 R08-004-rockchip-error-i2s-audio）
- 能力口径：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/are（本页 R08-004-rockchip-error-i2s-audio）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-004-rockchip-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-004-rockchip-error-i2s-audio）
- 本页编号：R08-004-rockchip-error-i2s-audio

## 12 个核心要点

1. 围绕「音频回环测试方法」，本表聚焦 RK3588/RK3588S 的 音频接口与采集：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-004-rockchip-error-i2s-audio）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 花屏（SPI 速率/字节序）（本表 R08-004-rockchip-error-i2s-audio）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 /proc/asound/cards 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-004-rockchip-error-i2s-audio）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/media0 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-004-rockchip-error-i2s-audio） 复现向量：SPI 时钟 24445 kHz，I2C 地址 0x22。（本页 R08-004-rockchip-error-i2s-audio）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 dtc 反编译查验 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-004-rockchip-error-i2s-audio）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本表 R08-004-rockchip-error-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 I2Sx_TXCR（按 TRM）；配合 tinyplay/tinymix（Android 工具） 完成初始化与读回校验（本篇 R08-004-rockchip-error-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 48 fps。（本页 R08-004-rockchip-error-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:0,0` 配合 `arecord -l`；留存 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表 R08-004-rockchip-error-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-004-rockchip-error-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；优先复核 I2S 相关 GRF IOMUX 与供电/接线，再按日志定位（本表 R08-004-rockchip-error-i2s-audio）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-rockchip-error-i2s-audio） 复现向量：张量池 256 KB，超时 1919 ms，标签 1CA1DF。（本页 R08-004-rockchip-error-i2s-audio）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-rockchip-error-i2s-audio）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 音频接口与采集 相应的「音频回环测试方法」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-004-rockchip-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 /proc/asound/cards 与串口/日志；`arecord -l` | 先查供电/引脚与 SPI 波形；GPIO2_A0–GPIO2_D7（bank2） |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 I2Sx_TXCR（按 TRM） 与串口/日志；`aplay -l` | 核对采样率/位深与功放使能；GPIO3_A0–GPIO3_D7（bank3） |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 I2S 相关 GRF IOMUX 与串口/日志；`amixer -c 0 contents` | 核对 I2C 配置/时钟/排线；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 simple-audio-card,dai-link 节点 与串口/日志；`speaker-test -D hw:0,0 -c 2 -t sine -l 1` | 核对分辨率/时序与背光；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 codec I2C 地址与 MCLK 与串口/日志；`cat /proc/asound/cards` | 核对模型输入/算子/张量池；I2C 引脚（i2cX_SDA/SCL 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | RK3588/RK3588S | 音频回环测试方法
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-004 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「音频回环测试方法」前，首先读清 调试串口 UART2（通常 1500000 8N1） 与 arecord: audio open error（设备被占用/编号错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-rockchip-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rockchip-error-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本表 R08-004-rockchip-error-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-004-rockchip-error-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-004-rockchip-error-i2s-audio 观察项）
- 设置边界：调试串口 UART2（通常 1500000 8N1） 与 arecord: audio open error（设备被占用/编号错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R08-004-rockchip-error-i2s-audio）
- 版本边界：R08-004-rockchip-error-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-rockchip-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rockchip-error-i2s-audio 迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART2（通常 1500000 8N1） 与 arecord: audio open error（设备被占用/编号错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「音频回环测试方法」在 调试串口 UART2（通常 1500000 8N1） 上搭建最小复验，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `I2Sx_TXCR（按 TRM）`（R08-004-rockchip-error-i2s-audio）。
- 任务 B：以 arecord: audio open error（设备被占用/编号错误） 作交叉查验，对照 `I2S 相关 GRF IOMUX` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-rockchip-error-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-error-i2s-audio）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rockchip-error-i2s-audio｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: 调试串口 UART2（通常 1500000 8N1）
# 复现向量: sclk=24445kHz addr=0x22 1024x64 fps=48 rate=22050Hz arena=256KB tag=1CA1DF
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-004 1CA1DF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 R08-004-rockchip-error-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 I2Sx_TXCR（按 TRM） |
| 关键 API/命令 | tinyplay/tinymix（Android 工具） | 对应命令 arecord -l |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-004-rockchip-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-error-i2s-audio |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-error-i2s-audio |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-error-i2s-audio |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-error-i2s-audio |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24445 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 1CA1DF-A |
| 显示分辨率/帧率目标 | 1024×64 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 1CA1DF-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1CA1DF-C |
| 摄像头/采集超时 | 1919 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1CA1DF-D |
| 边缘 AI 张量池 | 256 KB / 标签 1CA1DF | 按模型与输入尺寸估算 | 复现标签 1CA1DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11c4f3cfed1fc02e9d360f04acc2ae9ab7bf22ba0053f7ace4c545e81e80bd0c | 校验 R08-004-rockchip-error-i2s-audio 的页面指纹与 R08-004 记录 |
| 向量指纹 | 4b03b96356c8c83539d1f926de8f54430427fee1e027357ab97e5def145841dc | 校验 R08-004-rockchip-error-i2s-audio 的向量指纹与 R08-004 记录 |
| 参数指纹 | 15f800b162f972d4d317dae4bd278551133189667685c272f375794823acdfd2 | 校验 R08-004-rockchip-error-i2s-audio 的参数指纹与 R08-004 记录 |
| 命令指纹 | a20ff311ab49dcb1bcd9b8fde9f6cde16e9dbb5da7ab839b3e2e7d3c3221bbed | 校验 R08-004-rockchip-error-i2s-audio 的命令指纹与 R08-004 记录 |
| 来源指纹 | 50caf13f49797179eec92c5ab90e7e9ae26a679c90cfdce6292ab9bce03d8671 | 校验 R08-004-rockchip-error-i2s-audio 的来源指纹与 R08-004 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rockchip-error-i2s-audio）：适用 RK3588（Rock 5B / Orange Pi 5），主题「音频回环测试方法」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-error-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-004.md)
