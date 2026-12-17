---
title: "RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——面板时序参数读取（树莓派 5 → RK3588/RK3588S · R08-007）"
description: "RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——面板时序参数读取；适用 RK3588（Rock 5B / Orange Pi 5） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# RK3588/RK3588S 移植/验证速查表：从 树莓派 5 迁到 RK3588/RK3588S——面板时序参数读取（树莓派 5 → RK3588/RK3588S · R08-007）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-rockchip-porting-display

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-007-rockchip-porting-display）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-007-rockchip-porting-display）
- 内存与 SDK：4–32 GB LPDDR4X/5；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-007-rockchip-porting-display）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-007-rockchip-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：面板时序参数读取（本页 R08-007-rockchip-porting-display）
- 源平台口径：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-007-rockchip-porting-display）
- 目标平台口径：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI（本页 R08-007-rockchip-porting-display）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R08-007-rockchip-porting-display）
- 核验日期：2026-12-17（本页 R08-007-rockchip-porting-display）
- 本页编号：R08-007-rockchip-porting-display

## 12 个核心要点

1. 迁移「面板时序参数读出」从 树莓派 5 到 RK3588/RK3588S：本篇聚焦 显示接口与图形，首先读源侧 背光由 GPIO/PWM 或屏模组控制，再对照目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点，列出差异清单（本篇 R08-007-rockchip-porting-display）。
2. 型号与版本基线：RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 RK3588/RK3588S（本篇 R08-007-rockchip-porting-display）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-007-rockchip-porting-display）。
4. 音频迁移：源侧 录音用 USB 麦克风或 I2S MEMS 麦；目标侧 RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；重新计算采样率/位深/时钟与缓冲（本篇 R08-007-rockchip-porting-display） 复现向量：SPI 时钟 5199 kHz，I2C 地址 0x25。（本页 R08-007-rockchip-porting-display）。
5. 摄像头迁移：源侧 Pi Zero 等板型以 USB/CSI 支持为准；目标侧 USB UVC 可作为简单方案；改写接口时序、I2C 设定与帧缓冲（本篇 R08-007-rockchip-porting-display）。
6. 显示迁移：源侧 背光由 GPIO/PWM 或屏模组控制；目标侧 RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-007-rockchip-porting-display）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 驱动与内核版本需匹配；重做模型转换、量化与张量池估算（本篇 R08-007-rockchip-porting-display） 复现向量：分辨率 256×64，帧率目标 49 fps。（本页 R08-007-rockchip-porting-display）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本篇 R08-007-rockchip-porting-display） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-007-rockchip-porting-display）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-007-rockchip-porting-display）。
10. 错误码迁移：源侧 花屏（SPI 速率/字节序） 映射到目标侧 花屏（SPI 速率/字节序）；在 RK3588/RK3588S 上复现并记下修复前后日志（本表 R08-007-rockchip-porting-display） 复现向量：张量池 256 KB，超时 684 ms，标签 DB97B1。（本页 R08-007-rockchip-porting-display）。
11. 引脚/接线迁移：源侧比对 物理 2/4：5V，目标侧比对 PWM 引脚（pwmXmY 复用）；查明上拉、电平转换与供电去耦（本篇 R08-007-rockchip-porting-display）。
12. 验收：在 RK3588/RK3588S 上按「面板时序参数读出」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本篇 R08-007-rockchip-porting-display）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 2/4：5V | RK3588/RK3588S：PWM 引脚（pwmXmY 复用） | 按「面板时序参数读取」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：dtoverlay=pwm-2chan | RK3588/RK3588S：VOP2_WIN0_CTRL（按 TRM） | 按「面板时序参数读取」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：spidev 写屏 | RK3588/RK3588S：sysfs pwm 背光控制 | 按「面板时序参数读取」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 错误码/日志定位 | 树莓派 5：分辨率不支持（panel timings/EDID 错误） | RK3588/RK3588S：分辨率不支持（panel timings/EDID 错误） | 按「面板时序参数读取」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：modetest -M &lt;driver> -c | RK3588/RK3588S：modetest -M &lt;driver> -c | 按「面板时序参数读取」逐项改写并回归；先对照 树莓派 5 与 RK3588/RK3588S 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-007） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-007 | 树莓派 5 | 面板时序参数读取
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-007 verify done"

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R08-007 | RK3588/RK3588S | 面板时序参数读取
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-007 verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「面板时序参数读出」，优先在实板或仿真中测试 GPIO2_A0–GPIO2_D7（bank2），再对照 dtc 反编译排查 DSI 节点 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-007-rockchip-porting-display）。 本表给出从 树莓派 5 平台迁到 RK3588/RK3588S 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-rockchip-porting-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本篇 R08-007-rockchip-porting-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-007-rockchip-porting-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-007-rockchip-porting-display 观察项）
- 复现边界：R08-007 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-007-rockchip-porting-display）
- 版本边界：R08-007-rockchip-porting-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-rockchip-porting-display）

## 从 树莓派 5 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO2_A0–GPIO2_D7（bank2） 与 dtc 反编译检查 DSI 节点 的目标接口差异（R08-007-rockchip-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 VOP2_WIN0_CTRL（按 TRM） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-rockchip-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 sysfs pwm 背光控制 改写为目标侧 dtc 反编译检查 DSI 节点，重写屏/音频/摄像头初始化与错误恢复（R08-007-rockchip-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `modetest -M <driver> -c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-rockchip-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R08-007-rockchip-porting-display）。

## R08 媒体实作任务单（R08-007）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「面板时序参数获取」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-007-rockchip-porting-display）。
- 任务 B：以 dtc 反编译排查 DSI 节点 作交叉排查，对照 `pwm-backlight 节点` 与 `GPIO0_A0–GPIO0_D7（bank0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-rockchip-porting-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本表定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-rockchip-porting-display）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本篇 R08-007-rockchip-porting-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 面板时序参数读取 | 域: 显示接口与图形 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
# 复现向量: sclk=5199kHz addr=0x25 256x64 fps=49 rate=16000Hz arena=256KB tag=DB97B1
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-007 DB97B1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：面板时序参数读取 | 页编号 R08-007-rockchip-porting-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | sysfs pwm 背光控制 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-007-rockchip-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-rockchip-porting-display |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-007 快照 2｜R08-007-rockchip-porting-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-007 快照 3｜R08-007-rockchip-porting-display |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-007 快照 4｜R08-007-rockchip-porting-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-007 快照 5｜R08-007-rockchip-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5199 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 DB97B1-A |
| 显示分辨率/帧率目标 | 256×64 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 DB97B1-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DB97B1-C |
| 摄像头/采集超时 | 684 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DB97B1-D |
| 边缘 AI 张量池 | 256 KB / 标签 DB97B1 | 按模型与输入尺寸估算 | 复现标签 DB97B1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1338d8b2c14f8371b51e985d5c45dc1a986cbc36943e29d77be918812b677d71 | 校验 R08-007-rockchip-porting-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 5e697b660b706eb9109e65019c3dcd9114afc3068cc0e489d5540b70739073c9 | 校验 R08-007-rockchip-porting-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | e1846aebf39bca476e89d7f64ef9c9c8fff2c8661a75d09c457c0c3d0b1b2213 | 校验 R08-007-rockchip-porting-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 94fae29296f45fcd2aeb134829a2fbbd0da72a90572614716d1f336adb87021b | 校验 R08-007-rockchip-porting-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 07a91e6a7a80aeb434f1cde16f26c218db9ccaa056bf2cb1b27a9c6d6a430b35 | 校验 R08-007-rockchip-porting-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-rockchip-porting-display）：适用 RK3588（Rock 5B / Orange Pi 5），主题「面板时序参数读取」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-rockchip-porting-008.md)
- [上一轮同类速查表 R07](./r07-rockchip-porting-007.md)
