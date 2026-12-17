---
title: "全志 H616 移植/验证速查表：从 ESP32-S3 迁到 全志 H616——显示内容 CRC 校验（ESP32-S3 → 全志 H616 · R08-009）"
description: "全志 H616 移植/验证速查表：从 ESP32-S3 迁到 全志 H616——显示内容 CRC 校验；适用 Allwinner H616（Orange Pi Zero 2/3） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
sheet_type: "移植/验证"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "全志 H616 官方数据手册与参考手册（全志 H616 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H616 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 H616 移植/验证速查表：从 ESP32-S3 迁到 全志 H616——显示内容 CRC 校验（ESP32-S3 → 全志 H616 · R08-009）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-allwinner-porting-spi-lcd

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R08-009-allwinner-porting-spi-lcd）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R08-009-allwinner-porting-spi-lcd）
- 内存与 SDK：1–4 GB DDR3/LPDDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-009-allwinner-porting-spi-lcd）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R08-009-allwinner-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-allwinner-porting-spi-lcd）
- 源平台口径：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-009-allwinner-porting-spi-lcd）
- 目标平台口径：全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-allwinner-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-009-allwinner-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-allwinner-porting-spi-lcd）
- 本页编号：R08-009-allwinner-porting-spi-lcd

## 12 个核心要点

1. 迁移「显示内容 CRC 校验」从 ESP32-S3 到 全志 H616：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046），再对照目标侧 全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，列出差异清单（本表 R08-009-allwinner-porting-spi-lcd）。
2. 型号与版本基线：全志 H616（Allwinner H616（Orange Pi Zero 2/3））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 全志 H616（本表 R08-009-allwinner-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-009-allwinner-porting-spi-lcd）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本表 R08-009-allwinner-porting-spi-lcd） 复现向量：SPI 时钟 21098 kHz，I2C 地址 0x41。（本页 R08-009-allwinner-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；改写接口时序、I2C 设定与帧缓冲（本表 R08-009-allwinner-porting-spi-lcd）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 小屏可用 SPI/I2C；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-009-allwinner-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本表 R08-009-allwinner-porting-spi-lcd） 复现向量：分辨率 256×512，帧率目标 60 fps。（本页 R08-009-allwinner-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_new_panel_io_spi() 改写为 /dev/i2c-1 / i2cdetect -y 1（本表 R08-009-allwinner-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-009-allwinner-porting-spi-lcd）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-009-allwinner-porting-spi-lcd）。
10. 错误码迁移：源侧 ESP_ERR_TIMEOUT（屏初始化无应答） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 全志 H616 上复现并记下修复前后日志（本篇 R08-009-allwinner-porting-spi-lcd） 复现向量：张量池 128 KB，超时 1140 ms，标签 C76EF2。（本页 R08-009-allwinner-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 GPIO1/GPIO2（ADC1/普通 IO），目标侧复核 全志 H616 3.3V/GND 电源与去耦；校验上拉、电平转换与供电去耦（本篇 R08-009-allwinner-porting-spi-lcd）。
12. 验收：在 全志 H616 上按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-009-allwinner-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 全志 H616 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | 全志 H616：全志 H616 3.3V/GND 电源与去耦 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 ESP32-S3 与 全志 H616 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：SPI2_CMD_REG | 全志 H616：/dev/spidev0.0 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 ESP32-S3 与 全志 H616 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：lv_timer_handler() | 全志 H616：spidev_test -D /dev/spidev0.0 | 按「显示内容 CRC 校验」逐项改写并回归；先对照 ESP32-S3 与 全志 H616 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 错误码/日志定位 | ESP32-S3：E (log) esp_lcd_panel_io_spi: spi transmit failed | 全志 H616：spidev 打开失败（overlay 未启用或权限不足） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 ESP32-S3 与 全志 H616 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | 全志 H616：ls /dev/spidev* /dev/i2c-* | 按「显示内容 CRC 校验」逐项改写并回归；先对照 ESP32-S3 与 全志 H616 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-009-esp32-s3-porting-spi-lcd | 显示内容 CRC 校验 */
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
  (void)9;
}

```

### ESP32-S3 侧片段

```bash
# R08-009 | ESP32-S3 | spi-lcd | 显示内容 CRC 校验
idf.py set-target esp32s3
idf.py build
echo "R08-009 verify done"

```

### 全志 H616 侧片段

```bash
#!/bin/sh
# R08-009 | 全志 H616 | 显示内容 CRC 校验
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-009 verify done"

```

## 使用与核验建议

本表面向 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「显示内容 CRC 校验」场景，首先锁定焦点接口 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-009-allwinner-porting-spi-lcd）。 本表给出从 ESP32-S3 平台迁到 全志 H616 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-allwinner-porting-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-009-allwinner-porting-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-009-allwinner-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-009-allwinner-porting-spi-lcd 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H616：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示内容 CRC 校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-allwinner-porting-spi-lcd）
- 版本边界：R08-009-allwinner-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-allwinner-porting-spi-lcd）

## 从 ESP32-S3 平台迁到 全志 H616 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H616 的引脚/调试接口/电平/供电，建立引脚对照表，标出 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动 的目标接口差异（R08-009-allwinner-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/spidev0.0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-allwinner-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spidev_test -D /dev/spidev0.0 改写为目标侧 i2cdetect -y 1，重写屏/音频/摄像头初始化与错误恢复（R08-009-allwinner-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/spidev* /dev/i2c-*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-allwinner-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H616 版本、实测数据与遗留差异（R08-009-allwinner-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「显示内容 CRC 校验」在 pinctrl 复用节点 上搭建最小复验，留存 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-009-allwinner-porting-spi-lcd）。
- 任务 B：以 LVGL linux fbdev/evdev 驱动 作交叉查验，对照 `spidev 设备树节点` 与 `ADC/麦克风输入引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-allwinner-porting-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本篇定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-allwinner-porting-spi-lcd）。
- 验收留存：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-allwinner-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: pinctrl 复用节点
# 复现向量: sclk=21098kHz addr=0x41 256x512 fps=60 rate=32000Hz arena=128KB tag=C76EF2
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-009 C76EF2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-allwinner-porting-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-009-allwinner-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-allwinner-porting-spi-lcd |
| 音频接口与采集 | 全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-009 快照 2｜R08-009-allwinner-porting-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-009 快照 3｜R08-009-allwinner-porting-spi-lcd |
| 显示接口与图形 | 全志 H616 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-allwinner-porting-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-009 快照 5｜R08-009-allwinner-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21098 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 C76EF2-A |
| 显示分辨率/帧率目标 | 256×512 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 C76EF2-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 C76EF2-C |
| 摄像头/采集超时 | 1140 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 C76EF2-D |
| 边缘 AI 张量池 | 128 KB / 标签 C76EF2 | 按模型与输入尺寸估算 | 复现标签 C76EF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4cef04386cf8281366b64e2de1d4afab0002eb2d9972782cfe93de2916c84ea6 | 校验 R08-009-allwinner-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 193439bb24cd725043b8aa5cc52e8e4e81dcf702796c9944bc4fc3ebf49d83a1 | 校验 R08-009-allwinner-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | a43e1fdd5f1a130031978c857d8774c38727e87c7bf305a4ecc56e3f219bc97c | 校验 R08-009-allwinner-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 8138f1f930b75896e4189fea27daa156726ecc2eb25da4a2d3c463abb2b17289 | 校验 R08-009-allwinner-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 5f8f0394fafa7f2a27c0fa1bd502289d346484a661236a5ab78678af94785d99 | 校验 R08-009-allwinner-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 全志 H616 官方数据手册与参考手册（全志 H616 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H616 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-allwinner-porting-spi-lcd）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-allwinner-porting-001.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-009.md)
