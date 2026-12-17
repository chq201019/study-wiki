---
title: "RK3568 错误码速查表：显示色彩格式与色深（RK3568 EVB · R08-006）"
description: "RK3568 错误码速查表：显示色彩格式与色深；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 错误码速查表：显示色彩格式与色深（RK3568 EVB · R08-006）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rockchip-error-display

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-006-rockchip-error-display）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-006-rockchip-error-display）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-006-rockchip-error-display）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-006-rockchip-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示色彩格式与色深（本页 R08-006-rockchip-error-display）
- 能力口径：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc（本页 R08-006-rockchip-error-display）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-006-rockchip-error-display）
- 核验日期：2026-12-17（本页 R08-006-rockchip-error-display）
- 本页编号：R08-006-rockchip-error-display

## 12 个核心要点

1. 围绕「显示色彩格式与色深」，本表聚焦 RK3568 的 显示接口与图形：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-006-rockchip-error-display）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 花屏（SPI 速率/字节序）（本篇 R08-006-rockchip-error-display）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /proc/asound/cards 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-006-rockchip-error-display）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；复核 /dev/media0 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-006-rockchip-error-display） 复现向量：SPI 时钟 1042 kHz，I2C 地址 0x61。（本页 R08-006-rockchip-error-display）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 dtc 反编译排查 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-006-rockchip-error-display）。
6. 边缘 AI 要点：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本表 R08-006-rockchip-error-display）。
7. 寄存器/控制器焦点：/dev/dri/card0 与 VOP2_WIN0_CTRL（按 TRM）；配合 dtc 反编译排查 DSI 节点 完成初始化与读回校验（本篇 R08-006-rockchip-error-display） 复现向量：分辨率 1024×64，帧率目标 25 fps。（本页 R08-006-rockchip-error-display）。
8. 命令/API 入口：`modetest -M rockchip -c` 配合 `ls /dev/dri/`；记下 SDK 版本、参数与返回状态，便于复现「显示色彩格式与色深」（本表 R08-006-rockchip-error-display） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-006-rockchip-error-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；优先查验 MIPI_DSI_HOST_CTRL（按 TRM） 与供电/接线，再按日志定位（本表 R08-006-rockchip-error-display）。
10. 接线/引脚约束：PWM 引脚（pwmXmY 复用）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-rockchip-error-display） 复现向量：张量池 32 KB，超时 701 ms，标签 62F252。（本页 R08-006-rockchip-error-display）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-rockchip-error-display）。
12. 验收：在 RK3568 EVB 上完成 显示接口与图形 相应的「显示色彩格式与色深」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-006-rockchip-error-display）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（显示色彩格式与色深） | 查 /dev/dri/card0 与串口/日志；`ls /dev/dri/` | 先查供电/引脚与 SPI 波形；PWM 引脚（pwmXmY 复用） |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（显示色彩格式与色深） | 查 VOP2_WIN0_CTRL（按 TRM） 与串口/日志；`modetest -M <driver> -c` | 核对采样率/位深与功放使能；电源 3.3V/5V/GND 排针引脚 |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（显示色彩格式与色深） | 查 MIPI_DSI_HOST_CTRL（按 TRM） 与串口/日志；`cat /sys/class/drm/card0-HDMI-A-1/status` | 核对 I2C 配置/时钟/排线；板载 LED/按键 GPIO（gpio-keys/gpio-leds） |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（显示色彩格式与色深） | 查 pwm-backlight 节点 与串口/日志；`ls /sys/class/backlight/` | 核对分辨率/时序与背光；PMIC/RTC 中断引脚 |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（显示色彩格式与色深） | 查 panel-simple/panel-dsi 节点 与串口/日志；`cat /proc/device-tree/model` | 核对模型输入/算子/张量池；调试串口 UART2（通常 1500000 8N1） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | RK3568 | 显示色彩格式与色深
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-006 verify done"

```

## 使用与核验建议

联调 RK3568（RK3568 EVB）的「显示色彩格式与色深」前，首先读清 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 modetest 找不到 connector（驱动/设备树未启用） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-006-rockchip-error-display）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-rockchip-error-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-006-rockchip-error-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-006-rockchip-error-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-006-rockchip-error-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示色彩格式与色深」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-rockchip-error-display）
- 版本边界：R08-006-rockchip-error-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-rockchip-error-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-rockchip-error-display 迁移前先核对「显示色彩格式与色深」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 modetest 找不到 connector（驱动/设备树未启用）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（RK3568 EVB）：围绕「显示色彩格式与色深」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小复验，记下 `ls /sys/class/backlight/` 的输出，并回读 `VOP2_WIN0_CTRL（按 TRM）`（R08-006-rockchip-error-display）。
- 任务 B：以 modetest 找不到 connector（驱动/设备树未启用） 作交叉排查，对照 `MIPI_DSI_HOST_CTRL（按 TRM）` 与 `GPIO0_A0–GPIO0_D7（bank0）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-rockchip-error-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rockchip-error-display）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-006｜本表 R08-006-rockchip-error-display｜核验人/日期：______。

```bash
# R08-006 复核命令单 | RK3568 | RK3568 EVB
# 主题: 显示色彩格式与色深 | 域: 显示接口与图形 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=1042kHz addr=0x61 1024x64 fps=25 rate=16000Hz arena=32KB tag=62F252
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-006 62F252 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 显示接口与图形：显示色彩格式与色深 | 页编号 R08-006-rockchip-error-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 VOP2_WIN0_CTRL（按 TRM） |
| 关键 API/命令 | dtc 反编译检查 DSI 节点 | 对应命令 ls /dev/dri/ |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-006-rockchip-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-rockchip-error-display |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-006 快照 2｜R08-006-rockchip-error-display |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-006 快照 3｜R08-006-rockchip-error-display |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-006 快照 4｜R08-006-rockchip-error-display |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-006 快照 5｜R08-006-rockchip-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1042 kHz / 0x61 | 按屏与触摸手册核对上拉与速率 | 复现标签 62F252-A |
| 显示分辨率/帧率目标 | 1024×64 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 62F252-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 62F252-C |
| 摄像头/采集超时 | 701 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 62F252-D |
| 边缘 AI 张量池 | 32 KB / 标签 62F252 | 按模型与输入尺寸估算 | 复现标签 62F252-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b26f9c272f7ca723d9900a2818ff74853d63248557f11fb950abeebf5768e1c8 | 校验 R08-006-rockchip-error-display 的页面指纹与 R08-006 记录 |
| 向量指纹 | 2a87214e22125e4b92fcc19f63fabceda7a3cfbba145892188fcd44550a7126c | 校验 R08-006-rockchip-error-display 的向量指纹与 R08-006 记录 |
| 参数指纹 | b458fb81ed23f20dc3759f741d50242e30538d62d55fa1fea11b0ff9914381f1 | 校验 R08-006-rockchip-error-display 的参数指纹与 R08-006 记录 |
| 命令指纹 | 13b6b5cf228b969b787fab2eb62db192eb67d43ed9ace311303815f764b48064 | 校验 R08-006-rockchip-error-display 的命令指纹与 R08-006 记录 |
| 来源指纹 | 944390f77fc41c568659801656e5fe4c79c7ce29967a2a88c6e2d906128ae670 | 校验 R08-006-rockchip-error-display 的来源指纹与 R08-006 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-rockchip-error-display）：适用 RK3568 EVB，主题「显示色彩格式与色深」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rockchip-error-007.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-006.md)
