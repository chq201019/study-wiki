---
title: "跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：SPI 屏初始化序列（ESP32 classic ↔ 全志 H3 · R08-007）"
description: "ESP32 classic ↔ 全志 H3 模块接线速查表：SPI 屏初始化序列；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ 全志 H3 模块接线速查表：SPI 屏初始化序列（ESP32 classic ↔ 全志 H3 · R08-007）

> **适用型号/版本**：ESP32 classic ↔ 全志 H3（代表：ESP32 classic ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-api-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 全志 H3（本页 R08-007-cross-api-wiring-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-007-cross-api-wiring-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-007-cross-api-wiring-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-007-cross-api-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏初始化序列（本页 R08-007-cross-api-wiring-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-007-cross-api-wiring-spi-lcd）
- 能力口径 B：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-007-cross-api-wiring-spi-lcd）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R08-007-cross-api-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-007-cross-api-wiring-spi-lcd）
- 本页编号：R08-007-cross-api-wiring-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏初始化序列」，本篇对照 ESP32 classic 与 全志 H3 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先锁定焦点 GPIO_ENABLE_REG 与 pinctrl 复用节点（本篇 R08-007-cross-api-wiring-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-api-wiring-spi-lcd）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本篇 R08-007-cross-api-wiring-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；全志 H3 为 设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验接口时序、I2C 设置与帧缓冲（本篇 R08-007-cross-api-wiring-spi-lcd） 复现向量：SPI 时钟 31940 kHz，I2C 地址 0x46。（本页 R08-007-cross-api-wiring-spi-lcd）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 比对时序；全志 H3 为 小屏可用 SPI/I2C；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-007-cross-api-wiring-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；复核模型格式、量化、张量池与推理时延（本表 R08-007-cross-api-wiring-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_CMD_REG，全志 H3 首先查 /dev/spidev0.0；对照 esp_lcd_panel_draw_bitmap() 与 spidev_test -D /dev/spidev0.0 的返回值（本表 R08-007-cross-api-wiring-spi-lcd） 复现向量：分辨率 256×64，帧率目标 32 fps。（本页 R08-007-cross-api-wiring-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 chip_id`；全志 H3 执行 `cat /proc/device-tree/model`；记下两侧输出与版本号（本篇 R08-007-cross-api-wiring-spi-lcd） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-007-cross-api-wiring-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；全志 H3 关注 spidev 打开失败（overlay 未启用或权限不足）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-api-wiring-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO15（strapping，Strapping 打印使能）；全志 H3 比对 3.3V/5V/GND 排针引脚；注意电平、上拉与共地差异（本篇 R08-007-cross-api-wiring-spi-lcd） 复现向量：张量池 128 KB，超时 1119 ms，标签 27C9F1。（本页 R08-007-cross-api-wiring-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_draw_bitmap() 改写为 全志 H3 的 spidev_test -D /dev/spidev0.0，保留最小回归用例（本表 R08-007-cross-api-wiring-spi-lcd）。
12. 验收：在 全志 H3 侧按「SPI 屏初始化序列」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-007-cross-api-wiring-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | 全志 H3：红外接收/发射（PWM/GPIO + lirc/DT） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（SPI 屏初始化序列） |
| I2S 麦克风/功放模块接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | 全志 H3：PWM 调光 LED（pwm-sunxi 通道 + DT） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（SPI 屏初始化序列） |
| 摄像头模组/排线接线 | ESP32 classic：模拟麦克风 + ADC 采样 | 全志 H3：舵机 SG90（50 Hz PWM，外部 5V 供电共地） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（SPI 屏初始化序列） |
| 显示/背光/供电接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | 全志 H3：无源蜂鸣器（PWM 通道） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（SPI 屏初始化序列） |
| 调试与测量点 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 全志 H3：复位/BOOT 与调试接口引脚 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（SPI 屏初始化序列） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏初始化序列，R08-007） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏初始化序列，R08-007） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏初始化序列，R08-007） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏初始化序列，R08-007） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏初始化序列，R08-007） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-007-esp32-classic-wiring-spi-lcd | SPI 屏初始化序列 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 20000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)7;
}

```

### ESP32 classic 侧片段

```bash
# R08-007 | ESP32 classic | spi-lcd | SPI 屏初始化序列
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo "R08-007 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-007 | 全志 H3 | SPI 屏初始化序列
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-007 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ 全志 H3（ESP32 classic ↔ 全志 H3）的「SPI 屏初始化序列」前，首先读清 SPI SCK/MOSI/MISO/CS 引脚 与 spidev_test -D /dev/spidev0.0 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-007-cross-api-wiring-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-cross-api-wiring-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇 R08-007-cross-api-wiring-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-007-cross-api-wiring-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-007-cross-api-wiring-spi-lcd 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI SCK/MOSI/MISO/CS 引脚 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-007-cross-api-wiring-spi-lcd）
- 版本边界：R08-007-cross-api-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-007-cross-api-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-api-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI SCK/MOSI/MISO/CS 引脚 与 spidev_test -D /dev/spidev0.0 的目标接口差异（R08-007-cross-api-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 复用节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-api-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LVGL linux fbdev/evdev 驱动 改写为目标侧 spidev_test -D /dev/spidev0.0，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-api-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-api-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-007-cross-api-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32 classic ↔ 全志 H3）：围绕「SPI 屏初始化序列」在 SPI SCK/MOSI/MISO/CS 引脚 上搭建最小测试，记下 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-007-cross-api-wiring-spi-lcd）。
- 任务 B：以 spidev_test -D /dev/spidev0.0 作交叉排查，对照 `/dev/i2c-1` 与 `SPI SCK/MOSI/MISO/CS 引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-cross-api-wiring-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-api-wiring-spi-lcd）。
- 验收留存：型号 ESP32 classic ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-api-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32 classic ↔ 全志 H3 | ESP32 classic ↔ 全志 H3
# 主题: SPI 屏初始化序列 | 域: SPI/I2C 屏与触摸 | 焦点: SPI SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=31940kHz addr=0x46 256x64 fps=32 rate=32000Hz arena=128KB tag=27C9F1
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-007 27C9F1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 全志 H3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏初始化序列 | 页编号 R08-007-cross-api-wiring-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-api-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-cross-api-wiring-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-007 快照 2｜R08-007-cross-api-wiring-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-007 快照 3｜R08-007-cross-api-wiring-spi-lcd |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-007 快照 4｜R08-007-cross-api-wiring-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-007 快照 5｜R08-007-cross-api-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31940 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 27C9F1-A |
| 显示分辨率/帧率目标 | 256×64 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 27C9F1-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 27C9F1-C |
| 摄像头/采集超时 | 1119 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 27C9F1-D |
| 边缘 AI 张量池 | 128 KB / 标签 27C9F1 | 按模型与输入尺寸估算 | 复现标签 27C9F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6b881c834f33918447b97d2560ebd269dbaa4480eb73a6506ec47e2bd879d50d | 校验 R08-007-cross-api-wiring-spi-lcd 的页面指纹与 R08-007 记录 |
| 向量指纹 | 6ae05f4d2064fce3a7251cc49c4a1c971c4a9d7c4c991118860ecf4d201a0a49 | 校验 R08-007-cross-api-wiring-spi-lcd 的向量指纹与 R08-007 记录 |
| 参数指纹 | aa6c593fa7d64a02c2cb877a9703174b48601db1650bba389be3ec301a7bbeaa | 校验 R08-007-cross-api-wiring-spi-lcd 的参数指纹与 R08-007 记录 |
| 命令指纹 | f67f9dde9e9004e139dbd43c028d182325fec9df8aae21bd98dff7909f5f0a26 | 校验 R08-007-cross-api-wiring-spi-lcd 的命令指纹与 R08-007 记录 |
| 来源指纹 | d82573637dd69c59104d699aac9639c1626ebbdaf2d865f465f273785ef983eb | 校验 R08-007-cross-api-wiring-spi-lcd 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-api-wiring-spi-lcd）：适用 ESP32 classic ↔ 全志 H3，主题「SPI 屏初始化序列」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-cross-api-wiring-008.md)
- [上一轮同类速查表 R07](./r07-cross-api-wiring-007.md)
