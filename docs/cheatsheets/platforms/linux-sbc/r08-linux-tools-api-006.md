---
title: "Linux pinmux/设备树/工具 API 对照速查表：TFT 复位与上电时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006）"
description: "Linux pinmux/设备树/工具 API 对照速查表：TFT 复位与上电时序；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：TFT 复位与上电时序（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R08-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-linux-tools-api-spi-lcd

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R08-006-linux-tools-api-spi-lcd）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-006-linux-tools-api-spi-lcd）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-006-linux-tools-api-spi-lcd）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-006-linux-tools-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：TFT 复位与上电时序（本页 R08-006-linux-tools-api-spi-lcd）
- 能力口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-linux-tools-api-spi-lcd）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R08-006-linux-tools-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-linux-tools-api-spi-lcd）
- 本页编号：R08-006-linux-tools-api-spi-lcd

## 12 个核心要点

1. 围绕「TFT 复位与上电时序」，本表聚焦 Linux pinmux/设备树/工具 的 SPI/I2C 屏与触摸：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本表 R08-006-linux-tools-api-spi-lcd）。
2. SPI 屏/触摸要点：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-006-linux-tools-api-spi-lcd）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设定 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-006-linux-tools-api-spi-lcd）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；比对 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-006-linux-tools-api-spi-lcd） 复现向量：SPI 时钟 27211 kHz，I2C 地址 0x28。（本页 R08-006-linux-tools-api-spi-lcd）。
5. 显示要点：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；重点 /dev/dri/card0 与 spidev_test -D /dev/spidev0.0，排查 画面撕裂（page flip 不同步）（本篇 R08-006-linux-tools-api-spi-lcd）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本表 R08-006-linux-tools-api-spi-lcd）。
7. 寄存器/控制器焦点：/dev/spidev0.0 与 /dev/i2c-1；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本篇 R08-006-linux-tools-api-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 27 fps。（本页 R08-006-linux-tools-api-spi-lcd）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `ls /dev/spidev* /dev/i2c-*`；记下 SDK 版本、参数与返回状态，便于复现「TFT 复位与上电时序」（本表 R08-006-linux-tools-api-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-006-linux-tools-api-spi-lcd）。
9. 错误码与边界：白屏（CS/DC/RST 或复位时序）、Permission denied（用户不在 spi/i2c/gpio 组）；首先复核 spidev 设备树节点 与供电/接线，再按日志定位（本篇 R08-006-linux-tools-api-spi-lcd）。
10. 接线/引脚约束：/dev/gpiochipN line（offset/name）；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-linux-tools-api-spi-lcd） 复现向量：张量池 16 KB，超时 1501 ms，标签 93B159。（本页 R08-006-linux-tools-api-spi-lcd）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-006-linux-tools-api-spi-lcd）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 SPI/I2C 屏与触摸 相应的「TFT 复位与上电时序」最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本表 R08-006-linux-tools-api-spi-lcd）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（TFT 复位与上电时序） | `spidev_test -D /dev/spidev0.0` | `/dev/i2c-1`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Linux 6.6 LTS；注意初始化顺序、时钟/引脚与返回值；焦点 /dev/gpiochipN line（offset/name） |
| 音频接口与采集 功能 2（TFT 复位与上电时序） | `speaker-test -D hw:0,0 -c 2 -t sine` | `设备树 dai-link 节点`（错误：底噪大（地回路/功放供电）） | SDK: Linux 6.6 LTS；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO line 名称（DT gpio-line-names） |
| 摄像头采集与接口 功能 3（TFT 复位与上电时序） | `ffmpeg -f v4l2 -i /dev/video0` | `v4l2-ctl --list-formats-ext`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Linux 6.6 LTS；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO 输出/输入/上下拉（libgpiod settings） |
| 显示接口与图形 功能 4（TFT 复位与上电时序） | `modetest -M <driver> -c` | `i2c-dev 节点`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Linux 6.6 LTS；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO 边沿事件（rising/falling/both） |
| 边缘 AI 推理与加速 功能 5（TFT 复位与上电时序） | `cv2.dnn.readNetFromONNX()` | `/proc/meminfo`（错误：算子不支持（模型转换失败）） | SDK: Linux 6.6 LTS；注意初始化顺序、时钟/引脚与返回值；焦点 pwmchip/pwmX 通道（period/duty_cycle/enable） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | Linux pinmux/设备树/工具 | TFT 复位与上电时序
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「TFT 复位与上电时序」排查清单比对 RTC /dev/rtc0（wakealarm） 与 花屏（SPI 速率/字节序），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-006-linux-tools-api-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-006-linux-tools-api-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本表 R08-006-linux-tools-api-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-linux-tools-api-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-006-linux-tools-api-spi-lcd 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TFT 复位与上电时序」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-linux-tools-api-spi-lcd）
- 版本边界：R08-006-linux-tools-api-spi-lcd 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-linux-tools-api-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-linux-tools-api-spi-lcd 迁移前先核对「TFT 复位与上电时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC /dev/rtc0（wakealarm） 与 花屏（SPI 速率/字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「TFT 复位与上电时序」在 RTC /dev/rtc0（wakealarm） 上搭建最小测试，留存 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-006-linux-tools-api-spi-lcd）。
- 任务 B：以 花屏（SPI 速率/字节序） 作交叉查验，对照 `spidev 设备树节点` 与 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-linux-tools-api-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-linux-tools-api-spi-lcd）。
- 验收记下：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-linux-tools-api-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: TFT 复位与上电时序 | 域: SPI/I2C 屏与触摸 | 焦点: RTC /dev/rtc0（wakealarm）
# 复现向量: sclk=27211kHz addr=0x28 1024x256 fps=27 rate=48000Hz arena=16KB tag=93B159
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-006 93B159 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：TFT 复位与上电时序 | 页编号 R08-006-linux-tools-api-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-006-linux-tools-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-linux-tools-api-spi-lcd |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-006 快照 2｜R08-006-linux-tools-api-spi-lcd |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-006 快照 3｜R08-006-linux-tools-api-spi-lcd |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-006 快照 4｜R08-006-linux-tools-api-spi-lcd |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-006 快照 5｜R08-006-linux-tools-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27211 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 93B159-A |
| 显示分辨率/帧率目标 | 1024×256 / 27 fps | 按屏模组与接口带宽核算 | 复现标签 93B159-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 93B159-C |
| 摄像头/采集超时 | 1501 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 93B159-D |
| 边缘 AI 张量池 | 16 KB / 标签 93B159 | 按模型与输入尺寸估算 | 复现标签 93B159-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cfc91c88b142b9635c10c28af321c51db5476fe0c71cee9f18202fdf50c2638f | 校验 R08-006-linux-tools-api-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | d3515f460085ca021ee9b6e2ad6d93302b670dca6e920a74f6dc315722b3dcec | 校验 R08-006-linux-tools-api-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | d06714588ff9b68931dfc9000af07488433a72150935c715a2f0b99620c8fc3e | 校验 R08-006-linux-tools-api-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 19e83d3997012ce1a8b7b26023409940b3e3679a4faea30148a6e80c4201b671 | 校验 R08-006-linux-tools-api-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 656b90e714a9fc039acc874c78e91e90a880fe4cea5a6f308215ef508398b801 | 校验 R08-006-linux-tools-api-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-linux-tools-api-spi-lcd）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「TFT 复位与上电时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-linux-tools-api-001.md)
- [上一轮同类速查表 R07](./r07-linux-tools-api-006.md)
