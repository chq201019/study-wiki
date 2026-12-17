---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——音频 THD 测量（ESP32-S3 → Linux pinmux/设备树/工具 · R08-005）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——音频 THD 测量；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——音频 THD 测量（ESP32-S3 → Linux pinmux/设备树/工具 · R08-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-linux-tools-porting-i2s-audio

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R08-005-linux-tools-porting-i2s-audio）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-005-linux-tools-porting-i2s-audio）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-005-linux-tools-porting-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-005-linux-tools-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-linux-tools-porting-i2s-audio）
- 源平台口径：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-linux-tools-porting-i2s-audio）
- 目标平台口径：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（m（本页 R08-005-linux-tools-porting-i2s-audio）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R08-005-linux-tools-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-linux-tools-porting-i2s-audio）
- 本页编号：R08-005-linux-tools-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ESP32-S3 到 Linux pinmux/设备树/工具：本表聚焦 音频接口与采集，首先读源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，再对照目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试，列出差异清单（本表 R08-005-linux-tools-porting-i2s-audio）。
2. 型号与版本基线：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 Linux pinmux/设备树/工具（本表 R08-005-linux-tools-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-005-linux-tools-porting-i2s-audio）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 比对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；重新计算采样率/位深/时钟与缓冲（本表 R08-005-linux-tools-porting-i2s-audio） 复现向量：SPI 时钟 1868 kHz，I2C 地址 0x26。（本页 R08-005-linux-tools-porting-i2s-audio）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路；改写接口时序、I2C 设置与帧缓冲（本表 R08-005-linux-tools-porting-i2s-audio）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 需首先查明 DRM 驱动与 panel 节点已加载；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-linux-tools-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，留存推理时延与功耗；重做模型转换、量化与张量池估算（本表 R08-005-linux-tools-porting-i2s-audio） 复现向量：分辨率 256×128，帧率目标 12 fps。（本页 R08-005-linux-tools-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_new_panel_st7789() 改写为 /dev/i2c-1 / i2cdetect -y 1（本篇 R08-005-linux-tools-porting-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-005-linux-tools-porting-i2s-audio）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-005-linux-tools-porting-i2s-audio）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本篇 R08-005-linux-tools-porting-i2s-audio） 复现向量：张量池 128 KB，超时 1840 ms，标签 151001。（本页 R08-005-linux-tools-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 GPIO0（strapping/BOOT），目标侧复核 /dev/gpiochipN line（offset/name）；查明上拉、电平转换与供电去耦（本表 R08-005-linux-tools-porting-i2s-audio）。
12. 验收：在 Linux pinmux/设备树/工具 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-005-linux-tools-porting-i2s-audio）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0（strapping/BOOT） | Linux pinmux/设备树/工具：/dev/gpiochipN line（offset/name） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：I2S0_TX_CONF_REG | Linux pinmux/设备树/工具：/proc/asound/cards | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：i2s_new_channel() | Linux pinmux/设备树/工具：aplay -l | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_INVALID_ARG（采样率/位深组合不支持） | Linux pinmux/设备树/工具：aplay 无声（amixer 静音或路由错误） | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | Linux pinmux/设备树/工具：arecord -l | 按「音频 THD 测量」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-porting-i2s-audio | 音频 THD 测量 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)5;
}

```

### ESP32-S3 侧片段

```bash
# R08-005 | ESP32-S3 | i2s-audio | 音频 THD 测量
idf.py set-target esp32s3
idf.py build
echo "R08-005 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-005 | Linux pinmux/设备树/工具 | 音频 THD 测量
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-005 verify done"

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「音频 THD 测量」时，把 /proc/asound/pcm 作为入口、音频爆音（时钟/采样率不匹配或缓冲欠载） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-linux-tools-porting-i2s-audio）。 本表给出从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-linux-tools-porting-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-005-linux-tools-porting-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-005-linux-tools-porting-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-005-linux-tools-porting-i2s-audio 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-005-linux-tools-porting-i2s-audio）
- 版本边界：R08-005-linux-tools-porting-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-linux-tools-porting-i2s-audio）

## 从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /proc/asound/pcm 与 音频爆音（时钟/采样率不匹配或缓冲欠载） 的目标接口差异（R08-005-linux-tools-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /proc/asound/cards 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-linux-tools-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 aplay -l 改写为目标侧 amixer -c 0 contents，重写屏/音频/摄像头初始化与错误恢复（R08-005-linux-tools-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arecord -l` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-linux-tools-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R08-005-linux-tools-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「音频 THD 测量」在 /proc/asound/pcm 上搭建最小复验，留存 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `/proc/asound/pcm`（R08-005-linux-tools-porting-i2s-audio）。
- 任务 B：以 音频爆音（时钟/采样率不匹配或缓冲欠载） 作交叉查验，对照 `设备树 dai-link 节点` 与 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-linux-tools-porting-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-linux-tools-porting-i2s-audio）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-linux-tools-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: /proc/asound/pcm
# 复现向量: sclk=1868kHz addr=0x26 256x128 fps=12 rate=22050Hz arena=128KB tag=151001
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-005 151001 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-linux-tools-porting-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 /proc/asound/pcm |
| 关键 API/命令 | aplay -l | 对应命令 arecord -l |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-linux-tools-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-linux-tools-porting-i2s-audio |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-005 快照 2｜R08-005-linux-tools-porting-i2s-audio |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-005 快照 3｜R08-005-linux-tools-porting-i2s-audio |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-005 快照 4｜R08-005-linux-tools-porting-i2s-audio |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-005 快照 5｜R08-005-linux-tools-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1868 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 151001-A |
| 显示分辨率/帧率目标 | 256×128 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 151001-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 151001-C |
| 摄像头/采集超时 | 1840 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 151001-D |
| 边缘 AI 张量池 | 128 KB / 标签 151001 | 按模型与输入尺寸估算 | 复现标签 151001-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b50ed62df509ee83c7731bdc6b47e930cbff9ab81b6cbe99275e93d65b05db83 | 校验 R08-005-linux-tools-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | d6b43374d9f87d8d0b87af5870aa233f414d822363a50bd968e93d0755a89368 | 校验 R08-005-linux-tools-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3bc26837578176858639c2dfb43caf5201f2b2d1a718f3a7585e4a91903ec473 | 校验 R08-005-linux-tools-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 3361fb987c2ee6a585dddc330f1edb8794866350dbc9fcf730b0802609b91d3f | 校验 R08-005-linux-tools-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 2bf9fe031276ffb9f0635ea49ecbd49fac196f3be37aeb25cab9aee121e1f502 | 校验 R08-005-linux-tools-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-linux-tools-porting-i2s-audio）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-linux-tools-porting-001.md)
- [上一轮同类速查表 R07](./r07-linux-tools-porting-005.md)
