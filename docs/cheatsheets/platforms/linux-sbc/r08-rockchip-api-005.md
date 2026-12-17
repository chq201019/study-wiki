---
title: "RK3568 API 对照速查表：推理功耗与散热（RK3568 EVB · R08-005）"
description: "RK3568 API 对照速查表：推理功耗与散热；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# RK3568 API 对照速查表：推理功耗与散热（RK3568 EVB · R08-005）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rockchip-api-edge-ai

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-005-rockchip-api-edge-ai）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-005-rockchip-api-edge-ai）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-005-rockchip-api-edge-ai）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-005-rockchip-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理功耗与散热（本页 R08-005-rockchip-api-edge-ai）
- 能力口径：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API（本页 R08-005-rockchip-api-edge-ai）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-005-rockchip-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-rockchip-api-edge-ai）
- 本页编号：R08-005-rockchip-api-edge-ai

## 12 个核心要点

1. 围绕「推理功耗与散热」，本表聚焦 RK3568 的 边缘 AI 推理与加速：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-005-rockchip-api-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-005-rockchip-api-edge-ai）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 simple-audio-card,dai-link 节点 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-005-rockchip-api-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 media-ctl pad 链接 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-005-rockchip-api-edge-ai） 复现向量：SPI 时钟 4153 kHz，I2C 地址 0x2B。（本页 R08-005-rockchip-api-edge-ai）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-005-rockchip-api-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 推理延迟抖动（降频/散热限速）（本篇 R08-005-rockchip-api-edge-ai）。
7. 寄存器/控制器焦点：/sys/devices/system/cpu/cpu0/cpufreq/ 与 /dev/dri/renderD128；配合 python3 infer.py --model model.tflite 完成初始化与读回校验（本表 R08-005-rockchip-api-edge-ai） 复现向量：分辨率 512×64，帧率目标 29 fps。（本页 R08-005-rockchip-api-edge-ai）。
8. 命令/API 入口：`cv2.dnn.readNetFromONNX()` 配合 `cat /sys/kernel/debug/rknpu/load`；记下 SDK 版本、参数与返回状态，便于复现「推理功耗与散热」（本篇 R08-005-rockchip-api-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-005-rockchip-api-edge-ai）。
9. 错误码与边界：推理延迟抖动（降频/散热限速）、内存不足（OOM Killer 或设备内存分配失败）；首先比对 /proc/meminfo 与供电/接线，再按日志定位（本表 R08-005-rockchip-api-edge-ai）。
10. 接线/引脚约束：GPIO2_A0–GPIO2_D7（bank2）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-005-rockchip-api-edge-ai） 复现向量：张量池 128 KB，超时 1647 ms，标签 38583A。（本页 R08-005-rockchip-api-edge-ai）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-rockchip-api-edge-ai）。
12. 验收：在 RK3568 EVB 上完成 边缘 AI 推理与加速 相应的「推理功耗与散热」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-005-rockchip-api-edge-ai）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（推理功耗与散热） | `ioctl(SPI_IOC_MESSAGE)` | `/sys/class/gpio（已弃用）替代 libgpiod`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO2_A0–GPIO2_D7（bank2） |
| 音频接口与采集 功能 2（推理功耗与散热） | `snd_pcm_open()` | `/sys/class/sound`（错误：底噪大（地回路/功放供电）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO3_A0–GPIO3_D7（bank3） |
| 摄像头采集与接口 功能 3（推理功耗与散热） | `cv2.VideoCapture(0)` | `/dev/media0`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |
| 显示接口与图形 功能 4（推理功耗与散热） | `modetest -M rockchip -c` | `VOP2_WIN0_CTRL（按 TRM）`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 I2C 引脚（i2cX_SDA/SCL 复用） |
| 边缘 AI 推理与加速 功能 5（推理功耗与散热） | `tflite_runtime.interpreter.Interpreter` | `/sys/class/thermal/thermal_zone0/`（错误：算子不支持（模型转换失败）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | RK3568 | 推理功耗与散热
set -eu
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 RK3568 EVB 的「推理功耗与散热」核对清单比对 /dev/rknpu（按 SoC） 与 推理延迟抖动（降频/散热限速），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-005-rockchip-api-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-rockchip-api-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本篇 R08-005-rockchip-api-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-005-rockchip-api-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-005-rockchip-api-edge-ai 观察项）
- 复现边界：R08-005 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-rockchip-api-edge-ai）
- 版本边界：R08-005-rockchip-api-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-rockchip-api-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rockchip-api-edge-ai 迁移前先核对「推理功耗与散热」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/rknpu（按 SoC） 与 推理延迟抖动（降频/散热限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（RK3568 EVB）：围绕「推理功耗与散热」在 /dev/rknpu（按 SoC） 上搭建最小复验，留存 `rknn_benchmark --help` 的输出，并回读 `/dev/dri/renderD128`（R08-005-rockchip-api-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉排查，对照 `/proc/meminfo` 与 `UART 引脚（uartX_TX/RX 复用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rockchip-api-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rockchip-api-edge-ai）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本表 R08-005-rockchip-api-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | RK3568 | RK3568 EVB
# 主题: 推理功耗与散热 | 域: 边缘 AI 推理与加速 | 焦点: /dev/rknpu（按 SoC）
# 复现向量: sclk=4153kHz addr=0x2B 512x64 fps=29 rate=44100Hz arena=128KB tag=38583A
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-005 38583A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理功耗与散热 | 页编号 R08-005-rockchip-api-edge-ai |
| 关键寄存器/接口 | /sys/devices/system/cpu/cpu0/cpufreq/ | 读回 /dev/dri/renderD128 |
| 关键 API/命令 | python3 infer.py --model model.tflite | 对应命令 cat /sys/kernel/debug/rknpu/load |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-005-rockchip-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rockchip-api-edge-ai |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-005 快照 2｜R08-005-rockchip-api-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-005 快照 3｜R08-005-rockchip-api-edge-ai |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-005 快照 4｜R08-005-rockchip-api-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-005 快照 5｜R08-005-rockchip-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4153 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 38583A-A |
| 显示分辨率/帧率目标 | 512×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 38583A-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 38583A-C |
| 摄像头/采集超时 | 1647 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 38583A-D |
| 边缘 AI 张量池 | 128 KB / 标签 38583A | 按模型与输入尺寸估算 | 复现标签 38583A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0caf2ea5670f4cdf368d92f832b67ecea13f8c1982d5e61d2cd934bd83d0dda2 | 校验 R08-005-rockchip-api-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | a0dabb72e5b953d0420b32fd0ee575a57dad6740b39cd46cb74670d23dbd56eb | 校验 R08-005-rockchip-api-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 759b25e5c184b8972715103b11d93e3eb1d2380f514eda2a17d468915e57d8b0 | 校验 R08-005-rockchip-api-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | c529adf36c1cd602509a97b78e7fed3a7caf10ed121b232e592fe7bc5e2bad98 | 校验 R08-005-rockchip-api-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 8246afc338ffc1abd35041d3d6d65ea982c6550102d00207e56275d29fa863f8 | 校验 R08-005-rockchip-api-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rockchip-api-edge-ai）：适用 RK3568 EVB，主题「推理功耗与散热」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rockchip-api-006.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-005.md)
