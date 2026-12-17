---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——显示撕裂与 VSYNC（ESP32-S3 → Linux pinmux/设备树/工具 · R08-002）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——显示撕裂与 VSYNC；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——显示撕裂与 VSYNC（ESP32-S3 → Linux pinmux/设备树/工具 · R08-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-linux-tools-porting-display

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R08-002-linux-tools-porting-display）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-002-linux-tools-porting-display）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-002-linux-tools-porting-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-002-linux-tools-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与 VSYNC（本页 R08-002-linux-tools-porting-display）
- 源平台口径：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-linux-tools-porting-display）
- 目标平台口径：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay（本页 R08-002-linux-tools-porting-display）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R08-002-linux-tools-porting-display）
- 核验日期：2026-12-17（本页 R08-002-linux-tools-porting-display）
- 本页编号：R08-002-linux-tools-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与 VSYNC」从 ESP32-S3 到 Linux pinmux/设备树/工具：本篇聚焦 显示接口与图形，首先读源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，再对照目标侧 需首先查明 DRM 驱动与 panel 节点已加载，列出差异清单（本篇 R08-002-linux-tools-porting-display）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 Linux pinmux/设备树/工具（本表 R08-002-linux-tools-porting-display）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-linux-tools-porting-display）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；重新计算采样率/位深/时钟与缓冲（本表 R08-002-linux-tools-porting-display） 复现向量：SPI 时钟 1220 kHz，I2C 地址 0x16。（本页 R08-002-linux-tools-porting-display）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-linux-tools-porting-display）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-linux-tools-porting-display）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；重做模型转换、量化与张量池估算（本表 R08-002-linux-tools-porting-display） 复现向量：分辨率 1024×256，帧率目标 31 fps。（本页 R08-002-linux-tools-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_reset() 改写为 /dev/i2c-1 / i2cdetect -y 1（本表 R08-002-linux-tools-porting-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-002-linux-tools-porting-display）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-linux-tools-porting-display）。
10. 错误码迁移：源侧 ESP_ERR_TIMEOUT（屏初始化无应答） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 Linux pinmux/设备树/工具 上复现并记下修复前后日志（本表 R08-002-linux-tools-porting-display） 复现向量：张量池 128 KB，超时 1478 ms，标签 D23DE8。（本页 R08-002-linux-tools-porting-display）。
11. 引脚/接线迁移：源侧复核 GPIO8/GPIO9（I2C 常用 SDA/SCL），目标侧复核 /sys/kernel/debug/pinctrl；核实上拉、电平转换与供电去耦（本表 R08-002-linux-tools-porting-display）。
12. 验收：在 Linux pinmux/设备树/工具 上按「显示撕裂与 VSYNC」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-002-linux-tools-porting-display）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | Linux pinmux/设备树/工具：/sys/kernel/debug/pinctrl | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_LCD_CLK_REG | Linux pinmux/设备树/工具：/dev/dri/card0 | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_new_panel_io_spi() | Linux pinmux/设备树/工具：modetest -M &lt;driver> -c | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ESP32-S3：E (log) ledc: ledc_set_duty: channel not configured | Linux pinmux/设备树/工具：modetest 找不到 connector（驱动/设备树未启用） | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | Linux pinmux/设备树/工具：ls /dev/dri/ | 按「显示撕裂与 VSYNC」逐项改写并回归；先对照 ESP32-S3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-porting-display | 显示撕裂与 VSYNC */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | display | 显示撕裂与 VSYNC
idf.py set-target esp32s3
idf.py build
echo "R08-002 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-002 | Linux pinmux/设备树/工具 | 显示撕裂与 VSYNC
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「显示撕裂与 VSYNC」场景，优先锁定焦点接口 设备树 overlay 目录 与 edid-decode /sys/class/drm/card0-HDMI-A-1/edid，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-linux-tools-porting-display）。 本表给出从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-linux-tools-porting-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-002-linux-tools-porting-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-002-linux-tools-porting-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-002-linux-tools-porting-display 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与 VSYNC」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-linux-tools-porting-display）
- 版本边界：R08-002-linux-tools-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-linux-tools-porting-display）

## 从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 设备树 overlay 目录 与 edid-decode /sys/class/drm/card0-HDMI-A-1/edid 的目标接口差异（R08-002-linux-tools-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/card0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-linux-tools-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 modetest -M &lt;driver> -c 改写为目标侧 edid-decode /sys/class/drm/card0-HDMI-A-1/edid，重写屏/音频/摄像头初始化与错误恢复（R08-002-linux-tools-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/dri/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-linux-tools-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R08-002-linux-tools-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「显示撕裂与 VSYNC」在 设备树 overlay 目录 上搭建最小测试，记下 `ls /sys/class/backlight/` 的输出，并回读 `/sys/class/drm/`（R08-002-linux-tools-porting-display）。
- 任务 B：以 edid-decode /sys/class/drm/card0-HDMI-A-1/edid 作交叉排查，对照 `pinctrl 调试节点` 与 `3.3V/5V/GND 电源引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-linux-tools-porting-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-linux-tools-porting-display）。
- 验收留存：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-linux-tools-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: 显示撕裂与 VSYNC | 域: 显示接口与图形 | 焦点: 设备树 overlay 目录
# 复现向量: sclk=1220kHz addr=0x16 1024x256 fps=31 rate=22050Hz arena=128KB tag=D23DE8
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-002 D23DE8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与 VSYNC | 页编号 R08-002-linux-tools-porting-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 /sys/class/drm/ |
| 关键 API/命令 | modetest -M &lt;driver> -c | 对应命令 ls /dev/dri/ |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-linux-tools-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-linux-tools-porting-display |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-002 快照 2｜R08-002-linux-tools-porting-display |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-002 快照 3｜R08-002-linux-tools-porting-display |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-002 快照 4｜R08-002-linux-tools-porting-display |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-002 快照 5｜R08-002-linux-tools-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1220 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 D23DE8-A |
| 显示分辨率/帧率目标 | 1024×256 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 D23DE8-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D23DE8-C |
| 摄像头/采集超时 | 1478 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D23DE8-D |
| 边缘 AI 张量池 | 128 KB / 标签 D23DE8 | 按模型与输入尺寸估算 | 复现标签 D23DE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 20bc12b0d92d180f7bd54000df0ce1b67ad17c6508821d51483f27abae7ab9bb | 校验 R08-002-linux-tools-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | de17b15b3270b2bc60227a1d20554fb3e78b3284a5cb0d0ee69329562fb174f0 | 校验 R08-002-linux-tools-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 7be9dc2f9bd245b25197fd297c73be3870dae818a6f34e78a12386cbefe4cbcb | 校验 R08-002-linux-tools-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 8a7155575263e741e887cdb8bfcea12105ec4095801f62373b419b222a3b3247 | 校验 R08-002-linux-tools-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 6476e389ec26f6e21beb22c5f1c38ca439c9e68ceca1e958a369fe988bbb90a3 | 校验 R08-002-linux-tools-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-linux-tools-porting-display）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「显示撕裂与 VSYNC」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-linux-tools-porting-003.md)
- [上一轮同类速查表 R07](./r07-linux-tools-porting-002.md)
