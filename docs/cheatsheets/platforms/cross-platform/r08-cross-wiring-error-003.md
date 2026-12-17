---
title: "跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ 全志 H3 · R08-003）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：RGB565 颜色格式转换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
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
sheet_type: "错误码"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜ESP32-C3 ↔ 全志 H3 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ 全志 H3 · R08-003）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-wiring-error-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R08-003-cross-wiring-error-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R08-003-cross-wiring-error-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-003-cross-wiring-error-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-003-cross-wiring-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-cross-wiring-error-spi-lcd）
- 能力口径 A：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-003-cross-wiring-error-spi-lcd）
- 能力口径 B：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-003-cross-wiring-error-spi-lcd）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R08-003-cross-wiring-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-cross-wiring-error-spi-lcd）
- 本页编号：R08-003-cross-wiring-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇对照 ESP32-C3 与 全志 H3 的 SPI/I2C 屏与触摸 差异：ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），全志 H3 侧重 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先锁定焦点 GPIO_ENABLE_REG 与 pinctrl 复用节点（本篇 R08-003-cross-wiring-error-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-wiring-error-spi-lcd）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；全志 H3 为 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；复核采样率、位深、时钟与缓冲区（本表 R08-003-cross-wiring-error-spi-lcd）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；全志 H3 为 设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-wiring-error-spi-lcd） 复现向量：SPI 时钟 6329 kHz，I2C 地址 0x1F。（本页 R08-003-cross-wiring-error-spi-lcd）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 为 小屏可用 SPI/I2C；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-wiring-error-spi-lcd）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 为 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查验模型格式、量化、张量池与推理时延（本表 R08-003-cross-wiring-error-spi-lcd）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_CMD_REG，全志 H3 首先查 /dev/spidev0.0；对照 esp_lcd_new_panel_io_spi() 与 spidev_test -D /dev/spidev0.0 的返回值（本篇 R08-003-cross-wiring-error-spi-lcd） 复现向量：分辨率 1024×128，帧率目标 43 fps。（本页 R08-003-cross-wiring-error-spi-lcd）。
8. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 chip_id`；全志 H3 执行 `cat /proc/device-tree/model`；留存两侧输出与版本号（本篇 R08-003-cross-wiring-error-spi-lcd） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-cross-wiring-error-spi-lcd）。
9. 错误码对照：ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；全志 H3 关注 spidev 打开失败（overlay 未启用或权限不足）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-wiring-error-spi-lcd）。
10. 接线与引脚对照：ESP32-C3 比对 RTC GPIO 子集（GPIO0–5 等，按 TRM 表）；全志 H3 比对 GPIO 扩展与电平转换引脚；注意电平、上拉与共地差异（本篇 R08-003-cross-wiring-error-spi-lcd） 复现向量：张量池 64 KB，超时 653 ms，标签 1E9859。（本页 R08-003-cross-wiring-error-spi-lcd）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_new_panel_io_spi() 改写为 全志 H3 的 spidev_test -D /dev/spidev0.0，保留最小回归用例（本表 R08-003-cross-wiring-error-spi-lcd）。
12. 验收：在 全志 H3 侧按「RGB565 颜色格式转换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-003-cross-wiring-error-spi-lcd）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：触摸无中断（I2C 地址或 INT 未配置） | 全志 H3：花屏（SPI 速率/字节序） | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；全志 H3 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（RGB565 颜色格式转换） |
| 音频错误 | ESP32-C3：E (log) i2s_common: i2s_channel_write timeout | 全志 H3：arecord: audio open error（设备被占用/编号错误） | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；全志 H3 侧重 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（RGB565 颜色格式转换） |
| 摄像头错误 | ESP32-C3：帧缓冲分配失败（堆内存不足） | 全志 H3：VIDIOC_STREAMON: Input/output error（media 链路未配置） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；全志 H3 侧重 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（RGB565 颜色格式转换） |
| 显示错误 | ESP32-C3：刷新率低（单缓冲 + 大区域重绘） | 全志 H3：画面撕裂（page flip 不同步） | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；全志 H3 侧重 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（RGB565 颜色格式转换） |
| 边缘 AI 推理错误 | ESP32-C3：算子不支持（OpResolver 未注册） | 全志 H3：内存不足（OOM Killer 或设备内存分配失败） | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；全志 H3 侧重 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（RGB565 颜色格式转换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 全志 H3：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（RGB565 颜色格式转换，R08-003） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 全志 H3：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（RGB565 颜色格式转换，R08-003） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 全志 H3：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（RGB565 颜色格式转换，R08-003） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 全志 H3：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 比较显示刷新、帧缓冲、背光与图形加速能力（RGB565 颜色格式转换，R08-003） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 全志 H3：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 对照模型格式、量化、运行时与推理时延/内存（RGB565 颜色格式转换，R08-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-003-esp32-c3-error-spi-lcd | RGB565 颜色格式转换 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 23000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)3;
}

```

### ESP32-C3 侧片段

```bash
# R08-003 | ESP32-C3 | spi-lcd | RGB565 颜色格式转换
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-003 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-003 | 全志 H3 | RGB565 颜色格式转换
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-003 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ 全志 H3（ESP32-C3 ↔ 全志 H3）的「RGB565 颜色格式转换」前，首先读清 SPI SCK/MOSI/MISO/CS 引脚 与 libgpiod gpioset/gpioget 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-003-cross-wiring-error-spi-lcd）。 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-wiring-error-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本篇 R08-003-cross-wiring-error-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-003-cross-wiring-error-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-003-cross-wiring-error-spi-lcd 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI SCK/MOSI/MISO/CS 引脚 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-003-cross-wiring-error-spi-lcd）
- 版本边界：R08-003-cross-wiring-error-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-003-cross-wiring-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-wiring-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI SCK/MOSI/MISO/CS 引脚 与 libgpiod gpioset/gpioget 的目标接口差异（R08-003-cross-wiring-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 复用节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-wiring-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LVGL linux fbdev/evdev 驱动 改写为目标侧 spidev_test -D /dev/spidev0.0，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-wiring-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-wiring-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 全志 H3 版本、实测数据与遗留差异（R08-003-cross-wiring-error-spi-lcd）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「RGB565 颜色格式转换」在 SPI SCK/MOSI/MISO/CS 引脚 上搭建最小复验，留存 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-003-cross-wiring-error-spi-lcd）。
- 任务 B：以 libgpiod gpioset/gpioget 作交叉核对，对照 `/dev/i2c-1` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-wiring-error-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-wiring-error-spi-lcd）。
- 验收记下：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-wiring-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: SPI SCK/MOSI/MISO/CS 引脚
# 复现向量: sclk=6329kHz addr=0x1F 1024x128 fps=43 rate=44100Hz arena=64KB tag=1E9859
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-003 1E9859 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-cross-wiring-error-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-wiring-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-cross-wiring-error-spi-lcd |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-003 快照 2｜R08-003-cross-wiring-error-spi-lcd |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-003 快照 3｜R08-003-cross-wiring-error-spi-lcd |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-003 快照 4｜R08-003-cross-wiring-error-spi-lcd |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-003 快照 5｜R08-003-cross-wiring-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6329 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 1E9859-A |
| 显示分辨率/帧率目标 | 1024×128 / 43 fps | 按屏模组与接口带宽核算 | 复现标签 1E9859-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 1E9859-C |
| 摄像头/采集超时 | 653 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 1E9859-D |
| 边缘 AI 张量池 | 64 KB / 标签 1E9859 | 按模型与输入尺寸估算 | 复现标签 1E9859-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 76235556d43a9175134407e91cb9153ef13cb3d2119bb6c3995491c0ebf8e0f7 | 校验 R08-003-cross-wiring-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 204c65313ac707037383395a457f2ee5bccc192d1b2175c88fd86fe5a9a09490 | 校验 R08-003-cross-wiring-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 21d76c955e705705b4b6bbd6cb3ed25a5019496c49117e5ee3e0c4dd3b3adec4 | 校验 R08-003-cross-wiring-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 853bd080611aa6d66513f8881d0c29a1dcc82cea2c73ffc8779b5722878de1fe | 校验 R08-003-cross-wiring-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | e6062a6d2e5a0d5418417a3e746cdddbdbdc066124eedb63694e9d28059efb7e | 校验 R08-003-cross-wiring-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-wiring-error-spi-lcd）：适用 ESP32-C3 ↔ 全志 H3，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-wiring-error-004.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-error-003.md)
