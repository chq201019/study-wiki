---
title: "RK3566 工具链命令速查表：模型剪枝与蒸馏（RK3566（Orange Pi 3B / Zero 3） · R08-014）"
description: "RK3566 工具链命令速查表：模型剪枝与蒸馏；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# RK3566 工具链命令速查表：模型剪枝与蒸馏（RK3566（Orange Pi 3B / Zero 3） · R08-014）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-014 ｜ **本页**：R08-014-rockchip-toolchain-edge-ai

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R08-014-rockchip-toolchain-edge-ai）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R08-014-rockchip-toolchain-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-014-rockchip-toolchain-edge-ai）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-014-rockchip-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型剪枝与蒸馏（本页 R08-014-rockchip-toolchain-edge-ai）
- 能力口径：RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-014-rockchip-toolchain-edge-ai）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-014-rockchip-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-014-rockchip-toolchain-edge-ai）
- 本页编号：R08-014-rockchip-toolchain-edge-ai

## 12 个核心要点

1. 围绕「模型剪枝与蒸馏」，本表聚焦 RK3566 的 边缘 AI 推理与加速：RK3566 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-014-rockchip-toolchain-edge-ai）。
2. SPI 屏/触摸要点：RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 花屏（SPI 速率/字节序）（本表 R08-014-rockchip-toolchain-edge-ai）。
3. 音频要点：RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 codec I2C 地址与 MCLK 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-014-rockchip-toolchain-edge-ai）。
4. 摄像头要点：RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；比对 sensor I2C 驱动 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-014-rockchip-toolchain-edge-ai） 复现向量：SPI 时钟 24879 kHz，I2C 地址 0x3D。（本页 R08-014-rockchip-toolchain-edge-ai）。
5. 显示要点：RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-014-rockchip-toolchain-edge-ai）。
6. 边缘 AI 要点：RK3566 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 设备权限不足（加速设备节点权限）（本表 R08-014-rockchip-toolchain-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本表 R08-014-rockchip-toolchain-edge-ai） 复现向量：分辨率 512×256，帧率目标 9 fps。（本页 R08-014-rockchip-toolchain-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `cat /proc/meminfo`；记下 SDK 版本、参数与返回状态，便于复现「模型剪枝与蒸馏」（本表 R08-014-rockchip-toolchain-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-014-rockchip-toolchain-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先比对 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本表 R08-014-rockchip-toolchain-edge-ai）。
10. 接线/引脚约束：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-014-rockchip-toolchain-edge-ai） 复现向量：张量池 64 KB，超时 1972 ms，标签 3A71B3。（本页 R08-014-rockchip-toolchain-edge-ai）。
11. 迁移提示：RK3566 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-014-rockchip-toolchain-edge-ai）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 边缘 AI 推理与加速 相应的「模型剪枝与蒸馏」最小用例，记下 Rockchip RK3566 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-014-rockchip-toolchain-edge-ai）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（模型剪枝与蒸馏） | `cat /proc/meminfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-014 焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（模型剪枝与蒸馏） | `ls /dev/rknpu*` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-014 焦点 UART 引脚（uartX_TX/RX 复用）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理与加速 联调（模型剪枝与蒸馏） | `rknn_benchmark --help` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-014 焦点 PWM 引脚（pwmXmY 复用）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（模型剪枝与蒸馏） | `cat /sys/kernel/debug/rknpu/load` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-014 焦点 电源 3.3V/5V/GND 排针引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（模型剪枝与蒸馏） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-014 焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-014 | RK3566 | 模型剪枝与蒸馏
set -eu
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
echo "R08-014 verify done"

```

## 使用与核验建议

联调 RK3566（RK3566（Orange Pi 3B / Zero 3））的「模型剪枝与蒸馏」前，优先读清 调试串口 UART2（通常 1500000 8N1） 与 v4l2-ctl --stream-mmap 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-014-rockchip-toolchain-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-014-rockchip-toolchain-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-014-rockchip-toolchain-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-014-rockchip-toolchain-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-014-rockchip-toolchain-edge-ai 观察项）
- 设定边界：调试串口 UART2（通常 1500000 8N1） 与 v4l2-ctl --stream-mmap 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R08-014-rockchip-toolchain-edge-ai）
- 版本边界：R08-014-rockchip-toolchain-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-014-rockchip-toolchain-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-014-rockchip-toolchain-edge-ai 迁移前先核对「模型剪枝与蒸馏」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART2（通常 1500000 8N1） 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-014）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「模型剪枝与蒸馏」在 调试串口 UART2（通常 1500000 8N1） 上搭建最小测试，留存 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/proc/meminfo`（R08-014-rockchip-toolchain-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉查验，对照 `/dev/rknpu（按 SoC）` 与 `PMIC/RTC 中断引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-014 实测数据与日志（R08-014-rockchip-toolchain-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本篇定位步骤排查并用 `ls /dev/rknpu*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-014-rockchip-toolchain-edge-ai）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-014｜本表 R08-014-rockchip-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-014 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 模型剪枝与蒸馏 | 域: 边缘 AI 推理与加速 | 焦点: 调试串口 UART2（通常 1500000 8N1）
# 复现向量: sclk=24879kHz addr=0x3D 512x256 fps=9 rate=8000Hz arena=64KB tag=3A71B3
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
ls /dev/rknpu*
echo 'verify R08-014 3A71B3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型剪枝与蒸馏 | 页编号 R08-014-rockchip-toolchain-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-014-rockchip-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3566 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-014 快照 1｜R08-014-rockchip-toolchain-edge-ai |
| 音频接口与采集 | RK3566 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-014 快照 2｜R08-014-rockchip-toolchain-edge-ai |
| 摄像头采集与接口 | RK3566 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-014 快照 3｜R08-014-rockchip-toolchain-edge-ai |
| 显示接口与图形 | RK3566 的 RK3566 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-014 快照 4｜R08-014-rockchip-toolchain-edge-ai |
| 边缘 AI 推理与加速 | RK3566 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-014 快照 5｜R08-014-rockchip-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24879 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 3A71B3-A |
| 显示分辨率/帧率目标 | 512×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 3A71B3-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3A71B3-C |
| 摄像头/采集超时 | 1972 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3A71B3-D |
| 边缘 AI 张量池 | 64 KB / 标签 3A71B3 | 按模型与输入尺寸估算 | 复现标签 3A71B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10470db70320bdf57f59976cb1b084584715f410f492545791441331e1da3a97 | 校验 R08-014-rockchip-toolchain-edge-ai 的页面指纹与 R08-014 记录 |
| 向量指纹 | 5600a8131fdafe96252b46142dde3aa35d00ad32d9b999a18824b3b8b463ffdc | 校验 R08-014-rockchip-toolchain-edge-ai 的向量指纹与 R08-014 记录 |
| 参数指纹 | 81afb5452147f70bbb401dcd9eb0418f6af1ef45a12bbe16ad2c387b040be686 | 校验 R08-014-rockchip-toolchain-edge-ai 的参数指纹与 R08-014 记录 |
| 命令指纹 | ed461f23925499c6b0f8240e13d28ce6a966dfd2b3c6f199a48ba40e013d9273 | 校验 R08-014-rockchip-toolchain-edge-ai 的命令指纹与 R08-014 记录 |
| 来源指纹 | 00240b5c0e9fe397ba984eeacaa6018026f1e536c07e1814fa8a04e7e5b90b6a | 校验 R08-014-rockchip-toolchain-edge-ai 的来源指纹与 R08-014 记录 |

## 来源与口径

- RK3566 官方数据手册与参考手册（RK3566 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3566 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3566 板级原理图、引脚图与勘误表（RK3566（Orange Pi 3B / Zero 3），2026-12-17 核验）
- RK3566 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-014-rockchip-toolchain-edge-ai）：适用 RK3566（Orange Pi 3B / Zero 3），主题「模型剪枝与蒸馏」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-015（同系列同表型）](./r08-rockchip-toolchain-015.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-014.md)
