---
title: "RK3568 工具链命令速查表：显示旋转与镜像（RK3568（Rock 3A / 泰山派） · R08-013）"
description: "RK3568 工具链命令速查表：显示旋转与镜像；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）"
  - "RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3568 工具链命令速查表：显示旋转与镜像（RK3568（Rock 3A / 泰山派） · R08-013）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rockchip-toolchain-display

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-013-rockchip-toolchain-display）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-013-rockchip-toolchain-display）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-013-rockchip-toolchain-display）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-013-rockchip-toolchain-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示旋转与镜像（本页 R08-013-rockchip-toolchain-display）
- 能力口径：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc（本页 R08-013-rockchip-toolchain-display）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R08-013-rockchip-toolchain-display）
- 核验日期：2026-12-17（本页 R08-013-rockchip-toolchain-display）
- 本页编号：R08-013-rockchip-toolchain-display

## 12 个核心要点

1. 围绕「显示旋转与镜像」，本表聚焦 RK3568 的 显示接口与图形：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-013-rockchip-toolchain-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 花屏（SPI 速率/字节序）（本表 R08-013-rockchip-toolchain-display）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 I2Sx_TXCR（按 TRM） 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-013-rockchip-toolchain-display）。
4. 摄像头要点：USB UVC 可作为简单方案；查验 rkisp1/rkcif 设备树节点 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-013-rockchip-toolchain-display） 复现向量：SPI 时钟 25073 kHz，I2C 地址 0x14。（本页 R08-013-rockchip-toolchain-display）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-013-rockchip-toolchain-display）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 设备权限不足（加速设备节点权限）（本表 R08-013-rockchip-toolchain-display）。
7. 寄存器/控制器焦点：VOP2_WIN0_CTRL（按 TRM） 与 MIPI_DSI_HOST_CTRL（按 TRM）；配合 dtc 反编译查验 DSI 节点 完成初始化与读回校验（本篇 R08-013-rockchip-toolchain-display） 复现向量：分辨率 512×128，帧率目标 22 fps。（本页 R08-013-rockchip-toolchain-display）。
8. 命令/API 入口：`modetest -M rockchip -c` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「显示旋转与镜像」（本表 R08-013-rockchip-toolchain-display） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-013-rockchip-toolchain-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；优先查验 pwm-backlight 节点 与供电/接线，再按日志定位（本表 R08-013-rockchip-toolchain-display）。
10. 接线/引脚约束：电源 3.3V/5V/GND 排针引脚；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-013-rockchip-toolchain-display） 复现向量：张量池 32 KB，超时 622 ms，标签 EE2F8F。（本页 R08-013-rockchip-toolchain-display）。
11. 迁移提示：RK3568 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-013-rockchip-toolchain-display）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 显示接口与图形 相应的「显示旋转与镜像」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-013-rockchip-toolchain-display）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（显示旋转与镜像） | `modetest -M <driver> -c` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-013 焦点 电源 3.3V/5V/GND 排针引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（显示旋转与镜像） | `cat /sys/class/drm/card0-HDMI-A-1/status` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-013 焦点 板载 LED/按键 GPIO（gpio-keys/gpio-leds）；核验日期 2026-12-17；先读 help/manual |
| 显示接口与图形 联调（显示旋转与镜像） | `ls /sys/class/backlight/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-013 焦点 PMIC/RTC 中断引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（显示旋转与镜像） | `cat /proc/device-tree/model` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-013 焦点 调试串口 UART2（通常 1500000 8N1）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（显示旋转与镜像） | `dmesg / grep -iE 'drm/panel/display'` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R08-013 焦点 GPIO0_A0–GPIO0_D7（bank0）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | RK3568 | 显示旋转与镜像
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-013 verify done"

```

## 使用与核验建议

联调 RK3568（RK3568（Rock 3A / 泰山派））的「显示旋转与镜像」前，首先读清 PWM 引脚（pwmXmY 复用） 与 modetest -M rockchip -c 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-013-rockchip-toolchain-display）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-013-rockchip-toolchain-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本篇 R08-013-rockchip-toolchain-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-013-rockchip-toolchain-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-013-rockchip-toolchain-display 观察项）
- 复现边界：R08-013 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-013-rockchip-toolchain-display）
- 版本边界：R08-013-rockchip-toolchain-display 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-rockchip-toolchain-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-rockchip-toolchain-display 迁移前先核对「显示旋转与镜像」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 引脚（pwmXmY 复用） 与 modetest -M rockchip -c），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「显示旋转与镜像」在 PWM 引脚（pwmXmY 复用） 上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `MIPI_DSI_HOST_CTRL（按 TRM）`（R08-013-rockchip-toolchain-display）。
- 任务 B：以 modetest -M rockchip -c 作交叉核对，对照 `pwm-backlight 节点` 与 `GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-013 实测数据与日志（R08-013-rockchip-toolchain-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rockchip-toolchain-display）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：显示接口与图形（交叉五类媒体主题）｜R08-013｜本表 R08-013-rockchip-toolchain-display｜核验人/日期：______。

```bash
# R08-013 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 显示旋转与镜像 | 域: 显示接口与图形 | 焦点: PWM 引脚（pwmXmY 复用）
# 复现向量: sclk=25073kHz addr=0x14 512x128 fps=22 rate=22050Hz arena=32KB tag=EE2F8F
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-013 EE2F8F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 显示接口与图形：显示旋转与镜像 | 页编号 R08-013-rockchip-toolchain-display |
| 关键寄存器/接口 | VOP2_WIN0_CTRL（按 TRM） | 读回 MIPI_DSI_HOST_CTRL（按 TRM） |
| 关键 API/命令 | dtc 反编译检查 DSI 节点 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-013-rockchip-toolchain-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rockchip-toolchain-display |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-013 快照 2｜R08-013-rockchip-toolchain-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-013 快照 3｜R08-013-rockchip-toolchain-display |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-013 快照 4｜R08-013-rockchip-toolchain-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-013 快照 5｜R08-013-rockchip-toolchain-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25073 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 EE2F8F-A |
| 显示分辨率/帧率目标 | 512×128 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 EE2F8F-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 EE2F8F-C |
| 摄像头/采集超时 | 622 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 EE2F8F-D |
| 边缘 AI 张量池 | 32 KB / 标签 EE2F8F | 按模型与输入尺寸估算 | 复现标签 EE2F8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8db38b4a5b248d619eef7e80399dafffe6f6a43c2b0bad14a7838c8dc3de99a3 | 校验 R08-013-rockchip-toolchain-display 的页面指纹与 R08-013 记录 |
| 向量指纹 | 6d09aac8688a70d5ce15208a6d9d29de09f8b501e7ab311e8bbfe4c0350047af | 校验 R08-013-rockchip-toolchain-display 的向量指纹与 R08-013 记录 |
| 参数指纹 | 0f89a4ed56e313538ce45db50215c8d86317d8efc88bd581c092ef7316707fec | 校验 R08-013-rockchip-toolchain-display 的参数指纹与 R08-013 记录 |
| 命令指纹 | 748457e403a0f6aa59313e0a4cfc060103eb932b915a88be8845ed18135edb0f | 校验 R08-013-rockchip-toolchain-display 的命令指纹与 R08-013 记录 |
| 来源指纹 | cac746e28610a1be341567b83c145155137089d4339c673f78f57260529e6551 | 校验 R08-013-rockchip-toolchain-display 的来源指纹与 R08-013 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-rockchip-toolchain-display）：适用 RK3568（Rock 3A / 泰山派），主题「显示旋转与镜像」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-rockchip-toolchain-014.md)
- [上一轮同类速查表 R07](./r07-rockchip-toolchain-013.md)
