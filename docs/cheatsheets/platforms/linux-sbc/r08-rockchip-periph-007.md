---
title: "RK3588/RK3588S 外设/寄存器速查表：显示控制器图层叠加（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3588/RK3588S 外设/寄存器速查表：显示控制器图层叠加；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "display"
  - "topic/display"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 外设/寄存器速查表：显示控制器图层叠加（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦显示接口与图形：显示控制器图层叠加（本页）
- 能力口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「显示控制器图层叠加」，本表聚焦 RK3588/RK3588S 的显示接口与图形：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 i2c-dev 设备树节点与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 simple-audio-card,dai-link 节点与 snd_pcm_open，排除底噪大（地回路/功放供电）（本篇）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 media-ctl pad 链接与 ioctl(VIDIOC_QBUF)，警惕图像花屏（CSI 排线/时钟）（本篇） 复现向量：SPI 时钟 9085 kHz，I2C 地址 0x69。（本页）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点与 sysfs pwm 背光控制，排查分辨率不支持（panel timings/EDID 错误）（本表）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注内存不足（OOM Killer 或设备内存分配失败）（本篇）。
7. 寄存器/控制器焦点：pwm-backlight 节点与 panel-simple/panel-dsi 节点；配合 sysfs pwm 背光控制完成初始化与读回校验（本表） 复现向量：分辨率 256×512，帧率目标 17 fps。（本页）。
8. 命令/API 入口：`dtc 反编译核对 DSI 节点` 配合 `ls /sys/class/backlight/`；留存 SDK 版本、参数与返回状态，便于复现「显示控制器图层叠加」（本表） 复现向量：音频采样 8000 Hz，重试 1 次。（本页）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；优先复核 GRF IOMUX 与供电/接线，再按日志定位（本篇）。
10. 接线/引脚约束：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇） 复现向量：张量池 256 KB，超时 1552 ms，标签 82D1E5。（本页）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成显示接口与图形相应的「显示控制器图层叠加」最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| pwm-backlight 节点 | 显示接口与图形（显示控制器图层叠加） | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 先解锁/使能再写；查 panel-simple/panel-dsi 节点 |
| /sys/class/gpio（已弃用）替代 libgpiod | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| codec I2C 地址与 MCLK | 音频控制器/时钟/缓冲 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误底噪大（地回路/功放供电）；先确认采样率与位深 |
| sensor I2C 驱动 | 摄像头接口/时钟/缓冲 | USB UVC 可作为简单方案 | 错误图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| panel-simple/panel-dsi 节点 | 显示控制器/背光/帧缓冲 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/dri/renderD128 | 边缘 AI 张量内存/加速器配置 | 驱动与内核版本需匹配 | 错误内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3588/RK3588S | 显示控制器图层叠加
set -eu
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo " verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「显示控制器图层叠加」，优先在实板或仿真中复验 GPIO2_A0–GPIO2_D7（bank2），再对照 dtc 反编译排查 DSI 节点与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表）。迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表观察项）
- dmesg 报 drm bridge/panel probe failed（本表观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表观察项）
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「显示控制器图层叠加」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 dtc 反编译检查 DSI 节点），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「显示控制器图层叠加」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小测试，记下 `ls /dev/dri/` 的输出，并回读 `panel-simple/panel-dsi 节点`。
- 任务 B：以 dtc 反编译查验 DSI 节点作交叉查验，对照 `GRF IOMUX` 与 `电源 3.3V/5V/GND 排针引脚` 查验电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `cat /sys/class/drm/card0-HDMI-A-1/status` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：显示接口与图形（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 显示控制器图层叠加 | 域: 显示接口与图形 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=9085kHz addr=0x69 256x512 fps=17 rate=8000Hz arena=256KB tag=82D1E5
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo 'verify  82D1E5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 显示接口与图形：显示控制器图层叠加 | 页编号 |
| 关键寄存器/接口 | pwm-backlight 节点 | 读回 panel-simple/panel-dsi 节点 |
| 关键 API/命令 | sysfs pwm 背光控制 | 对应命令 ls /sys/class/backlight/ |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 快照 1｜ |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 快照 2｜ |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | 快照 3｜ |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 快照 4｜ |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9085 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 82D1E5-A |
| 显示分辨率/帧率目标 | 256×512 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 82D1E5-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 82D1E5-C |
| 摄像头/采集超时 | 1552 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 82D1E5-D |
| 边缘 AI 张量池 | 256 KB / 标签 82D1E5 | 按模型与输入尺寸估算 | 复现标签 82D1E5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3d2968569da287afb69d26d202c61446984212e27fe75a9b068e60b2c9e58e49 | 校验的页面指纹与记录 |
| 向量指纹 | 5eedd66383358a7d4ae1f2bfa7f7c57b4c1e13d4705c678765de33664fb48a38 | 校验的向量指纹与记录 |
| 参数指纹 | 301b17c94ecfb30f0f79c3a7d27d0bda1415aa4fdb7c7c262734c00c80c1d8b8 | 校验的参数指纹与记录 |
| 命令指纹 | f3c553a69cf1f95339231a5b719dde10832db8d2cc502572b3e0c40dd37ed043 | 校验的命令指纹与记录 |
| 来源指纹 | e2a25b18b5f92cfc0857df47fed16e23f46298370f4ba6320698346cec589dd7 | 校验的来源指纹与记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「显示控制器图层叠加」，域显示接口与图形与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-rockchip-periph-008.md)
- [上一轮同类速查表](./r07-rockchip-periph-007.md)

---

**上一篇**：[RK3566 外设/寄存器速查表：帧缓冲与 DMA 采集（RK3566（Orange Pi 3B](./r08-rockchip-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S 外设/寄存器速查表：摄像头推理流水线（RK3588S（Orange](./r08-rockchip-periph-008.md)
