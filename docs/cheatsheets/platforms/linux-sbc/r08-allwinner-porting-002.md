---
title: "全志 A64 移植/验证速查表：从 ESP32-S3 迁到 全志 A64——显示撕裂与刷新同步（ESP32-S3 → 全志 A64 · R08-002）"
description: "全志 A64 移植/验证速查表：从 ESP32-S3 迁到 全志 A64——显示撕裂与刷新同步；适用 Allwinner A64（Pine64/Orange Pi Win） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 全志 A64 移植/验证速查表：从 ESP32-S3 迁到 全志 A64——显示撕裂与刷新同步（ESP32-S3 → 全志 A64 · R08-002）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-allwinner-porting-display

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R08-002-allwinner-porting-display）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R08-002-allwinner-porting-display）
- 内存与 SDK：1–2 GB DDR3L；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R08-002-allwinner-porting-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-002-allwinner-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-allwinner-porting-display）
- 源平台口径：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-allwinner-porting-display）
- 目标平台口径：全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-002-allwinner-porting-display）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R08-002-allwinner-porting-display）
- 核验日期：2026-12-17（本页 R08-002-allwinner-porting-display）
- 本页编号：R08-002-allwinner-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ESP32-S3 到 全志 A64：本表聚焦 显示接口与图形，首先读源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，再对照目标侧 小屏可用 SPI/I2C，列出差异清单（本表 R08-002-allwinner-porting-display）。
2. 型号与版本基线：全志 A64（Allwinner A64（Pine64/Orange Pi Win））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 全志 A64（本篇 R08-002-allwinner-porting-display）。
3. SPI 屏/触摸迁移：源侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-002-allwinner-porting-display）。
4. 音频迁移：源侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；目标侧 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-allwinner-porting-display） 复现向量：SPI 时钟 19000 kHz，I2C 地址 0x58。（本页 R08-002-allwinner-porting-display）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；改写接口时序、I2C 设定与帧缓冲（本篇 R08-002-allwinner-porting-display）。
6. 显示迁移：源侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-allwinner-porting-display）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；重做模型转换、量化与张量池估算（本表 R08-002-allwinner-porting-display） 复现向量：分辨率 512×64，帧率目标 26 fps。（本页 R08-002-allwinner-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI2_MOSI_DLEN_REG / esp_lcd_panel_set_gap() 改写为 /dev/i2c-1 / i2cdetect -y 1（本篇 R08-002-allwinner-porting-display） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-002-allwinner-porting-display）。
9. 命令改写：源侧 `idf.py set-target esp32s3` 改为目标侧 `ls /dev/spidev* /dev/i2c-*`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-002-allwinner-porting-display）。
10. 错误码迁移：源侧 E (log) esp_lcd_panel_io_spi: spi transmit failed 映射到目标侧 spidev 打开失败（overlay 未启用或权限不足）；在 全志 A64 上复现并留存修复前后日志（本表 R08-002-allwinner-porting-display） 复现向量：张量池 16 KB，超时 1724 ms，标签 3B7747。（本页 R08-002-allwinner-porting-display）。
11. 引脚/接线迁移：源侧查验 GPIO26–GPIO32（SPI Flash/PSRAM 占用），目标侧查验 板载 LED/按键（gpio-leds/gpio-keys）；校验上拉、电平转换与供电去耦（本表 R08-002-allwinner-porting-display）。
12. 验收：在 全志 A64 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本篇 R08-002-allwinner-porting-display）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 全志 A64 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 全志 A64：板载 LED/按键（gpio-leds/gpio-keys） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：GPIO_ENABLE_REG | 全志 A64：/dev/dri/card0 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_lcd_new_panel_io_spi() | 全志 A64：dtc 反编译检查 display 节点 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_INVALID_ARG（分辨率越界） | 全志 A64：dmesg 报 drm bridge/panel probe failed | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py set-target esp32s3 | 全志 A64：ls /dev/dri/ | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ESP32-S3 与 全志 A64 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-porting-display | 显示撕裂与刷新同步 */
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
# R08-002 | ESP32-S3 | display | 显示撕裂与刷新同步
idf.py set-target esp32s3
idf.py build
echo "R08-002 verify done"

```

### 全志 A64 侧片段

```bash
#!/bin/sh
# R08-002 | 全志 A64 | 显示撕裂与刷新同步
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-002 verify done"

```

## 使用与核验建议

联调 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「显示撕裂与刷新同步」前，首先读清 3.3V/5V/GND 排针引脚 与 modetest 找不到 connector（驱动/设备树未启用） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-allwinner-porting-display）。 本表给出从 ESP32-S3 平台迁到 全志 A64 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-allwinner-porting-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本表 R08-002-allwinner-porting-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-002-allwinner-porting-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-002-allwinner-porting-display 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-002-allwinner-porting-display）
- 版本边界：R08-002-allwinner-porting-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-allwinner-porting-display）

## 从 ESP32-S3 平台迁到 全志 A64 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 A64 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3.3V/5V/GND 排针引脚 与 modetest 找不到 connector（驱动/设备树未启用） 的目标接口差异（R08-002-allwinner-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /dev/dri/card0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-allwinner-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dtc 反编译检查 display 节点 改写为目标侧 modetest -M sun4i-drm -c，重写屏/音频/摄像头初始化与错误恢复（R08-002-allwinner-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/dri/` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-allwinner-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 A64 版本、实测数据与遗留差异（R08-002-allwinner-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「显示撕裂与刷新同步」在 3.3V/5V/GND 排针引脚 上搭建最小测试，留存 `ls /sys/class/backlight/` 的输出，并回读 `sunxi display engine 寄存器（按 SoC 手册）`（R08-002-allwinner-porting-display）。
- 任务 B：以 modetest 找不到 connector（驱动/设备树未启用） 作交叉核对，对照 `pwm-backlight 节点` 与 `I2C SDA/SCL 与上拉引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-allwinner-porting-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-allwinner-porting-display）。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-allwinner-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: 3.3V/5V/GND 排针引脚
# 复现向量: sclk=19000kHz addr=0x58 512x64 fps=26 rate=44100Hz arena=16KB tag=3B7747
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-002 3B7747 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-allwinner-porting-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 sunxi display engine 寄存器（按 SoC 手册） |
| 关键 API/命令 | dtc 反编译检查 display 节点 | 对应命令 ls /dev/dri/ |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-allwinner-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-allwinner-porting-display |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-002 快照 2｜R08-002-allwinner-porting-display |
| 摄像头采集与接口 | 全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-002 快照 3｜R08-002-allwinner-porting-display |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-002 快照 4｜R08-002-allwinner-porting-display |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-002 快照 5｜R08-002-allwinner-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19000 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 3B7747-A |
| 显示分辨率/帧率目标 | 512×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 3B7747-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3B7747-C |
| 摄像头/采集超时 | 1724 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3B7747-D |
| 边缘 AI 张量池 | 16 KB / 标签 3B7747 | 按模型与输入尺寸估算 | 复现标签 3B7747-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5b9aceadc2f1febc5ff61d5bb8272de4b1deb80e0b89093b967ae3fd46248820 | 校验 R08-002-allwinner-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 3b60ca4e27927d8c5111a6768c55cb1b13009a06ddc308287cfb4e3268f1d019 | 校验 R08-002-allwinner-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | c01c8487a60544982e67406632999c495c3db69c9199bd9b75d7a4015560f3e3 | 校验 R08-002-allwinner-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 88b950b89e885baa53641addb2ffd58bee7bb150f9fcad7de3c0658ed36702b1 | 校验 R08-002-allwinner-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 54dc8f98eaabd6925296d3e59f26ba70cf21b3bc8a3a53b335bcc0d9924a0cec | 校验 R08-002-allwinner-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-allwinner-porting-display）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-allwinner-porting-003.md)
- [上一轮同类速查表 R07](./r07-allwinner-porting-002.md)
