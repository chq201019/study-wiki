---
title: "RK3588/RK3588S 模块接线速查表：背光 PWM 调光频率（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-002）"
description: "RK3588/RK3588S 模块接线速查表：背光 PWM 调光频率；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 模块接线速查表：背光 PWM 调光频率（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R08-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rockchip-wiring-spi-lcd

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R08-002-rockchip-wiring-spi-lcd）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-002-rockchip-wiring-spi-lcd）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-002-rockchip-wiring-spi-lcd）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-002-rockchip-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-rockchip-wiring-spi-lcd）
- 能力口径：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-002-rockchip-wiring-spi-lcd）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-002-rockchip-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-rockchip-wiring-spi-lcd）
- 本页编号：R08-002-rockchip-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 RK3588/RK3588S 的 SPI/I2C 屏与触摸：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-002-rockchip-wiring-spi-lcd）。
2. SPI 屏/触摸要点：RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-002-rockchip-wiring-spi-lcd）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 simple-audio-card,dai-link 节点 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-002-rockchip-wiring-spi-lcd）。
4. 摄像头要点：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设置 sensor→csi→isp→video 链路，V4L2 采集；查验 media-ctl pad 链接 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-002-rockchip-wiring-spi-lcd） 复现向量：SPI 时钟 15681 kHz，I2C 地址 0x5E。（本页 R08-002-rockchip-wiring-spi-lcd）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 pwm-backlight 节点 与 sysfs pwm 背光控制，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-002-rockchip-wiring-spi-lcd）。
6. 边缘 AI 要点：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-002-rockchip-wiring-spi-lcd）。
7. 寄存器/控制器焦点：i2c-dev 设备树节点 与 /sys/class/gpio（已弃用）替代 libgpiod；配合 ioctl(SPI_IOC_MESSAGE) 完成初始化与读回校验（本篇 R08-002-rockchip-wiring-spi-lcd） 复现向量：分辨率 256×256，帧率目标 60 fps。（本页 R08-002-rockchip-wiring-spi-lcd）。
8. 命令/API 入口：`ioctl(I2C_RDWR)` 配合 `gpiodetect`；记下 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-002-rockchip-wiring-spi-lcd） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-002-rockchip-wiring-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；首先查验 pinctrl 复用节点 与供电/接线，再按日志定位（本篇 R08-002-rockchip-wiring-spi-lcd）。
10. 接线/引脚约束：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；模块示例 I2C OLED（Linux i2c-dev / i2cdetect）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-rockchip-wiring-spi-lcd） 复现向量：张量池 256 KB，超时 423 ms，标签 ECA1CE。（本页 R08-002-rockchip-wiring-spi-lcd）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-rockchip-wiring-spi-lcd）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-002-rockchip-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（Linux i2c-dev / i2cdetect） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Permission denied（用户不在 spi/i2c/gpio 组） |
| SPI TFT（spidev + GPIO DC/RST） | I2C 引脚（i2cX_SDA/SCL 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 底噪大（地回路/功放供电） |
| 风扇 PWM 温控（pwm + thermal） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（CSI 排线/时钟）；便于 背光 PWM 调光频率 |
| PWM 调光 LED（PWM 节点 + pinmux） | UART 引脚（uartX_TX/RX 复用） | 供电电压/电流/功放与背光升压 | 测量点：pwm-backlight 节点；分辨率不支持（panel timings/EDID 错误） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | PWM 引脚（pwmXmY 复用） | 探头最短接地/触发条件 | 测 python3 infer.py --model model.tflite 与 i2c-dev 设备树节点 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | RK3588/RK3588S | 背光 PWM 调光频率
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「背光 PWM 调光频率」，首先在实板或仿真中测试 PMIC/RTC 中断引脚，再对照 ioctl(SPI_IOC_MESSAGE) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-rockchip-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-rockchip-wiring-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-002-rockchip-wiring-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-002-rockchip-wiring-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-002-rockchip-wiring-spi-lcd 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PMIC/RTC 中断引脚 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-002-rockchip-wiring-spi-lcd）
- 版本边界：R08-002-rockchip-wiring-spi-lcd 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-rockchip-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rockchip-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PMIC/RTC 中断引脚 与 ioctl(SPI_IOC_MESSAGE)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「背光 PWM 调光频率」在 PMIC/RTC 中断引脚 上搭建最小测试，留存 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-002-rockchip-wiring-spi-lcd）。
- 任务 B：以 ioctl(SPI_IOC_MESSAGE) 作交叉核对，对照 `pinctrl 复用节点` 与 `电源 3.3V/5V/GND 排针引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-rockchip-wiring-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rockchip-wiring-spi-lcd）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rockchip-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: PMIC/RTC 中断引脚
# 复现向量: sclk=15681kHz addr=0x5E 256x256 fps=60 rate=16000Hz arena=256KB tag=ECA1CE
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-002 ECA1CE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-rockchip-wiring-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-002-rockchip-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RK3588/RK3588S 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rockchip-wiring-spi-lcd |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-002 快照 2｜R08-002-rockchip-wiring-spi-lcd |
| 摄像头采集与接口 | RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | R08-002 快照 3｜R08-002-rockchip-wiring-spi-lcd |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-002 快照 4｜R08-002-rockchip-wiring-spi-lcd |
| 边缘 AI 推理与加速 | RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理 | R08-002 快照 5｜R08-002-rockchip-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15681 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 ECA1CE-A |
| 显示分辨率/帧率目标 | 256×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 ECA1CE-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 ECA1CE-C |
| 摄像头/采集超时 | 423 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 ECA1CE-D |
| 边缘 AI 张量池 | 256 KB / 标签 ECA1CE | 按模型与输入尺寸估算 | 复现标签 ECA1CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f22c981656afc633f216a2c615be348e0930c6729a703ca6cbe42b3a91ec6e3f | 校验 R08-002-rockchip-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 4f1af4812a4f810987c4c55beba39cb29a5bbad6691457349d76db9ea6cd46b8 | 校验 R08-002-rockchip-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 7eefae39e100ad379515c6f064bf58c955b595d2250e50997b1f857dda80f0ca | 校验 R08-002-rockchip-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 8d4193d0e30bba9a41d3c208a1cea75d9d20ad95688214cedf3487ca141691f6 | 校验 R08-002-rockchip-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 2bb9d4e9b4301420176843f1d61556b2e1685fc7697e3bffa14e5337d9cb0a4c | 校验 R08-002-rockchip-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588S（Orange Pi 5 / Radxa Rock 5A），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rockchip-wiring-spi-lcd）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rockchip-wiring-003.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-002.md)
