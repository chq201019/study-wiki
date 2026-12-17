---
title: "RK3568 外设/寄存器速查表：字库与位图存储布局（RK3568 EVB · R08-004）"
description: "RK3568 外设/寄存器速查表：字库与位图存储布局；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# RK3568 外设/寄存器速查表：字库与位图存储布局（RK3568 EVB · R08-004）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rockchip-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R08-004-rockchip-peripheral-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-004-rockchip-peripheral-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-004-rockchip-peripheral-spi-lcd）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-004-rockchip-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-rockchip-peripheral-spi-lcd）
- 能力口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-rockchip-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R08-004-rockchip-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-rockchip-peripheral-spi-lcd）
- 本页编号：R08-004-rockchip-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 RK3568 的 SPI/I2C 屏与触摸：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-004-rockchip-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/i2c-1 与 i2cdetect -y 1，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-004-rockchip-peripheral-spi-lcd）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 I2Sx_TXCR（按 TRM） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-004-rockchip-peripheral-spi-lcd）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 rkisp1/rkcif 设备树节点 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-004-rockchip-peripheral-spi-lcd） 复现向量：SPI 时钟 2414 kHz，I2C 地址 0x1A。（本页 R08-004-rockchip-peripheral-spi-lcd）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 VOP2_WIN0_CTRL（按 TRM） 与 DRM_IOCTL_MODE_ATOMIC，排查 画面撕裂（page flip 不同步）（本篇 R08-004-rockchip-peripheral-spi-lcd）。
6. 边缘 AI 要点：RK3568 边缘 AI 运用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本篇 R08-004-rockchip-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：/dev/i2c-1 与 spidev 设备树节点；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R08-004-rockchip-peripheral-spi-lcd） 复现向量：分辨率 256×64，帧率目标 50 fps。（本页 R08-004-rockchip-peripheral-spi-lcd）。
8. 命令/API 入口：`libgpiod gpioset/gpioget` 配合 `spidev_test -D /dev/spidev0.0 -v`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本表 R08-004-rockchip-peripheral-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-004-rockchip-peripheral-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；优先查验 i2c-dev 设备树节点 与供电/接线，再按日志定位（本篇 R08-004-rockchip-peripheral-spi-lcd）。
10. 接线/引脚约束：PMIC/RTC 中断引脚；模块示例 舵机 SG90（50 Hz PWM，需外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-rockchip-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 156 ms，标签 0B508B。（本页 R08-004-rockchip-peripheral-spi-lcd）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-rockchip-peripheral-spi-lcd）。
12. 验收：在 RK3568 EVB 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-004-rockchip-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/i2c-1 | SPI/I2C 屏与触摸（字库与位图存储布局） | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 先解锁/使能再写；查 spidev 设备树节点 |
| spidev 设备树节点 | SPI 屏/触摸控制器 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| I2S 相关 GRF IOMUX | 音频控制器/时钟/缓冲 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；先确认采样率与位深 |
| V4L2_PIX_FMT_NV12 | 摄像头接口/时钟/缓冲 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；先确认时钟与电源 |
| MIPI_DSI_HOST_CTRL（按 TRM） | 显示控制器/背光/帧缓冲 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | 错误 画面撕裂（page flip 不同步）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | 错误 推理延迟抖动（降频/散热限速）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | RK3568 | 字库与位图存储布局
set -eu
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「字库与位图存储布局」核对清单比对 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 白屏（CS/DC/RST 或复位时序），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-rockchip-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-rockchip-peripheral-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本篇 R08-004-rockchip-peripheral-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-004-rockchip-peripheral-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-004-rockchip-peripheral-spi-lcd 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-004-rockchip-peripheral-spi-lcd）
- 版本边界：R08-004-rockchip-peripheral-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-rockchip-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rockchip-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 与 白屏（CS/DC/RST 或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（RK3568 EVB）：围绕「字库与位图存储布局」在 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 上搭建最小复验，留存 `gpioinfo` 的输出，并回读 `spidev 设备树节点`（R08-004-rockchip-peripheral-spi-lcd）。
- 任务 B：以 白屏（CS/DC/RST 或复位时序） 作交叉核对，对照 `i2c-dev 设备树节点` 与 `GPIO3_A0–GPIO3_D7（bank3）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-rockchip-peripheral-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `ls /dev/spidev* /dev/i2c-*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rockchip-peripheral-spi-lcd）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rockchip-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | RK3568 | RK3568 EVB
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）
# 复现向量: sclk=2414kHz addr=0x1A 256x64 fps=50 rate=44100Hz arena=32KB tag=0B508B
i2cdetect -y 1
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo 'verify R08-004 0B508B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-rockchip-peripheral-spi-lcd |
| 关键寄存器/接口 | /dev/i2c-1 | 读回 spidev 设备树节点 |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 spidev_test -D /dev/spidev0.0 -v |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-004-rockchip-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rockchip-peripheral-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-004 快照 2｜R08-004-rockchip-peripheral-spi-lcd |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-004 快照 3｜R08-004-rockchip-peripheral-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-004 快照 4｜R08-004-rockchip-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-004 快照 5｜R08-004-rockchip-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2414 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 0B508B-A |
| 显示分辨率/帧率目标 | 256×64 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 0B508B-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0B508B-C |
| 摄像头/采集超时 | 156 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0B508B-D |
| 边缘 AI 张量池 | 32 KB / 标签 0B508B | 按模型与输入尺寸估算 | 复现标签 0B508B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d1edc58c5cd8f5a396631fe90007ae5c1960930318f57e7938d3b061e6330fea | 校验 R08-004-rockchip-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 8a520e6b056470aeb9287f0d1c04a9ca00b18a4cd3075c4d457f0829c032838c | 校验 R08-004-rockchip-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 45298fc58a6422826db6e8a8b341584443cd7c8deb6fcec8e89d71faac97b456 | 校验 R08-004-rockchip-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 57addc1154bbd4430cdc15f292c3801b7360c3baea3005b27bb31e6a9b5c18ba | 校验 R08-004-rockchip-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | e5f0b3cee59000c2800d326099bcbee951a836f988bb868f98b5b28ea487dca9 | 校验 R08-004-rockchip-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568 EVB，2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rockchip-peripheral-spi-lcd）：适用 RK3568 EVB，主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rockchip-periph-005.md)
- [上一轮同类速查表 R07](./r07-rockchip-periph-004.md)
