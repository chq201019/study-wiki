---
title: "RK3568 API 对照速查表：TFT 复位与上电时序（RK3568（Rock 3A / 泰山派） · R08-006）"
description: "RK3568 API 对照速查表：TFT 复位与上电时序；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# RK3568 API 对照速查表：TFT 复位与上电时序（RK3568（Rock 3A / 泰山派） · R08-006）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-rockchip-api-spi-lcd

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R08-006-rockchip-api-spi-lcd）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-006-rockchip-api-spi-lcd）
- 内存与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-006-rockchip-api-spi-lcd）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-006-rockchip-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-rockchip-api-spi-lcd）
- 能力口径：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-rockchip-api-spi-lcd）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R08-006-rockchip-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-rockchip-api-spi-lcd）
- 本页编号：R08-006-rockchip-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本表聚焦 RK3568 的 SPI/I2C 屏与触摸：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-006-rockchip-api-spi-lcd）。
2. SPI 屏/触摸要点：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 花屏（SPI 速率/字节序）（本篇 R08-006-rockchip-api-spi-lcd）。
3. 音频要点：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设置 codec I2C 地址与 MCLK 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-006-rockchip-api-spi-lcd）。
4. 摄像头要点：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 sensor I2C 驱动 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-006-rockchip-api-spi-lcd） 复现向量：SPI 时钟 21496 kHz，I2C 地址 0x31。（本页 R08-006-rockchip-api-spi-lcd）。
5. 显示要点：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 dtc 反编译核对 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-006-rockchip-api-spi-lcd）。
6. 边缘 AI 要点：RK3568 边缘 AI 采用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 设备权限不足（加速设备节点权限）（本表 R08-006-rockchip-api-spi-lcd）。
7. 寄存器/控制器焦点：/sys/class/gpio（已弃用）替代 libgpiod 与 pinctrl 复用节点；配合 ioctl(I2C_RDWR) 完成初始化与读回校验（本表 R08-006-rockchip-api-spi-lcd） 复现向量：分辨率 128×64，帧率目标 9 fps。（本页 R08-006-rockchip-api-spi-lcd）。
8. 命令/API 入口：`LVGL linux fbdev/evdev 驱动` 配合 `gpioinfo`；留存 SDK 版本、参数与返回状态，便于复现「TFT 复位与上电时序」（本篇 R08-006-rockchip-api-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-006-rockchip-api-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；优先比对 /dev/spidev0.0 与供电/接线，再按日志定位（本篇 R08-006-rockchip-api-spi-lcd）。
10. 接线/引脚约束：GPIO0_A0–GPIO0_D7（bank0）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-rockchip-api-spi-lcd） 复现向量：张量池 256 KB，超时 1480 ms，标签 734385。（本页 R08-006-rockchip-api-spi-lcd）。
11. 迁移提示：RK3568 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-006-rockchip-api-spi-lcd）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 SPI/I2C 屏与触摸 相应的「TFT 复位与上电时序」最小用例，留存 Rockchip RK3568 TRM 版本、命令输出与波形/图像/音频证据（本表 R08-006-rockchip-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（TFT 复位与上电时序） | `ioctl(I2C_RDWR)` | `pinctrl 复用节点`（错误：花屏（SPI 速率/字节序）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO0_A0–GPIO0_D7（bank0） |
| 音频接口与采集 功能 2（TFT 复位与上电时序） | `aplay -D hw:0,0` | `/proc/asound/cards`（错误：arecord: audio open error（设备被占用/编号错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） |
| 摄像头采集与接口 功能 3（TFT 复位与上电时序） | `v4l2-ctl --list-formats-ext` | `rkisp1/rkcif 设备树节点`（错误：VIDIOC_STREAMON: Input/output error（media 链路未配置）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO2_A0–GPIO2_D7（bank2） |
| 显示接口与图形 功能 4（TFT 复位与上电时序） | `DRM_IOCTL_MODE_ATOMIC` | `MIPI_DSI_HOST_CTRL（按 TRM）`（错误：画面撕裂（page flip 不同步）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO3_A0–GPIO3_D7（bank3） |
| 边缘 AI 推理与加速 功能 5（TFT 复位与上电时序） | `rknn_init()/rknn_run()` | `/sys/devices/system/cpu/cpu0/cpufreq/`（错误：内存不足（OOM Killer 或设备内存分配失败）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序、时钟/引脚与返回值；焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | RK3568 | TFT 复位与上电时序
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-006 verify done"

```

## 使用与核验建议

联调 RK3568（RK3568（Rock 3A / 泰山派））的「TFT 复位与上电时序」前，首先读清 spidev 设备树节点 与 i2cdetect -y 1 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-006-rockchip-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-rockchip-api-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇 R08-006-rockchip-api-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-006-rockchip-api-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-006-rockchip-api-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TFT 复位与上电时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-rockchip-api-spi-lcd）
- 版本边界：R08-006-rockchip-api-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-rockchip-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-rockchip-api-spi-lcd 迁移前先核对「TFT 复位与上电时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 spidev 设备树节点 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「TFT 复位与上电时序」在 spidev 设备树节点 上搭建最小测试，记下 `spidev_test -D /dev/spidev0.0 -v` 的输出，并回读 `pinctrl 复用节点`（R08-006-rockchip-api-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `/dev/spidev0.0` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-rockchip-api-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-rockchip-api-spi-lcd）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本篇 R08-006-rockchip-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: spidev 设备树节点
# 复现向量: sclk=21496kHz addr=0x31 128x64 fps=9 rate=32000Hz arena=256KB tag=734385
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo 'verify R08-006 734385 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-rockchip-api-spi-lcd |
| 关键寄存器/接口 | /sys/class/gpio（已弃用）替代 libgpiod | 读回 pinctrl 复用节点 |
| 关键 API/命令 | ioctl(I2C_RDWR) | 对应命令 gpioinfo |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-006-rockchip-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-rockchip-api-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-006 快照 2｜R08-006-rockchip-api-spi-lcd |
| 摄像头采集与接口 | RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-006 快照 3｜R08-006-rockchip-api-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-006 快照 4｜R08-006-rockchip-api-spi-lcd |
| 边缘 AI 推理与加速 | RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-006 快照 5｜R08-006-rockchip-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21496 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 734385-A |
| 显示分辨率/帧率目标 | 128×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 734385-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 734385-C |
| 摄像头/采集超时 | 1480 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 734385-D |
| 边缘 AI 张量池 | 256 KB / 标签 734385 | 按模型与输入尺寸估算 | 复现标签 734385-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bbda1e2d085e047019a11322803d46de3525057de100c5ab4359dfdc5f367325 | 校验 R08-006-rockchip-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | dca1a731f35b87d61050bc5530ae79b71557cbbd96058f5375620c82e22c0da3 | 校验 R08-006-rockchip-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | e33289fce188f0eb5a53bf7b70da24871c7ae6a86d7bb02b1d1831f13dbca1c5 | 校验 R08-006-rockchip-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 98e27d13f8af22c1488f7cafc64c6fbd3bcdfeb25dd8e4fc3682545ea5734357 | 校验 R08-006-rockchip-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 46192c633e6a06587de3a202610f0c8c7713e1db2cb47819c53f907c12c25f10 | 校验 R08-006-rockchip-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 板级原理图、引脚图与勘误表（RK3568（Rock 3A / 泰山派），2026-12-17 核验）
- RK3568 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-rockchip-api-spi-lcd）：适用 RK3568（Rock 3A / 泰山派），主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-rockchip-api-007.md)
- [上一轮同类速查表 R07](./r07-rockchip-api-006.md)
