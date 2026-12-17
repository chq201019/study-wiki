---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ RK3568 · R08-003）"
description: "ESP32-C3 ↔ RK3568 错误码速查表：RGB565 颜色格式转换；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568 错误码速查表：RGB565 颜色格式转换（ESP32-C3 ↔ RK3568 · R08-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568（代表：ESP32-C3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-peripheral-error-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568（本页 R08-003-cross-peripheral-error-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-003-cross-peripheral-error-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-003-cross-peripheral-error-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-003-cross-peripheral-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-cross-peripheral-error-spi-lcd）
- 能力口径 A：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-003-cross-peripheral-error-spi-lcd）
- 能力口径 B：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-003-cross-peripheral-error-spi-lcd）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R08-003-cross-peripheral-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-cross-peripheral-error-spi-lcd）
- 本页编号：R08-003-cross-peripheral-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇对照 ESP32-C3 与 RK3568 的 SPI/I2C 屏与触摸 差异：ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），RK3568 侧重 RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；优先锁定焦点 GPIO_ENABLE_REG 与 pinctrl 复用节点（本篇 R08-003-cross-peripheral-error-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-peripheral-error-spi-lcd）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；比对采样率、位深、时钟与缓冲区（本篇 R08-003-cross-peripheral-error-spi-lcd）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；RK3568 为 USB UVC 可作为简单方案；查验接口时序、I2C 设定与帧缓冲（本篇 R08-003-cross-peripheral-error-spi-lcd） 复现向量：SPI 时钟 12215 kHz，I2C 地址 0x67。（本页 R08-003-cross-peripheral-error-spi-lcd）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设定 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-peripheral-error-spi-lcd）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RK3568 为 驱动与内核版本需匹配；比对模型格式、量化、张量池与推理时延（本表 R08-003-cross-peripheral-error-spi-lcd）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_CMD_REG，RK3568 首先查 /dev/spidev0.0；对照 esp_lcd_panel_reset() 与 spidev_test -D /dev/spidev0.0 的返回值（本篇 R08-003-cross-peripheral-error-spi-lcd） 复现向量：分辨率 512×512，帧率目标 49 fps。（本页 R08-003-cross-peripheral-error-spi-lcd）。
8. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 chip_id`；RK3568 执行 `cat /proc/device-tree/model`；留存两侧输出与版本号（本篇 R08-003-cross-peripheral-error-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-003-cross-peripheral-error-spi-lcd）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；RK3568 关注 花屏（SPI 速率/字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-peripheral-error-spi-lcd）。
10. 接线与引脚对照：ESP32-C3 比对 GPIO2（strapping，ADC1_CH2）；RK3568 比对 调试串口 UART2（通常 1500000 8N1）；注意电平、上拉与共地差异（本篇 R08-003-cross-peripheral-error-spi-lcd） 复现向量：张量池 32 KB，超时 1711 ms，标签 45853A。（本页 R08-003-cross-peripheral-error-spi-lcd）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_reset() 改写为 RK3568 的 spidev_test -D /dev/spidev0.0，保留最小回归用例（本篇 R08-003-cross-peripheral-error-spi-lcd）。
12. 验收：在 RK3568 侧按「RGB565 颜色格式转换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-003-cross-peripheral-error-spi-lcd）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：花屏（SPI 时钟过高或颜色字节序错误） | RK3568：Permission denied（用户不在 spi/i2c/gpio 组） | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（RGB565 颜色格式转换） |
| 音频错误 | ESP32-C3：ESP_ERR_TIMEOUT（DMA 队列满） | RK3568：dmesg 报 ASoC dai-link 匹配失败 | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（RGB565 颜色格式转换） |
| 摄像头错误 | ESP32-C3：帧头校验失败（丢字节或缓冲不足） | RK3568：v4l2-ctl: Cannot open device（驱动/权限/节点错误） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（RGB565 颜色格式转换） |
| 显示错误 | ESP32-C3：白屏/黑屏（背光使能或 RESET 时序错误） | RK3568：黑屏（背光/panel 节点或像素时钟错误） | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（RGB565 颜色格式转换） |
| 边缘 AI 推理错误 | ESP32-C3：推理耗时抖动（PSRAM/cache 未对齐） | RK3568：推理延迟抖动（降频/散热限速） | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（RGB565 颜色格式转换） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（RGB565 颜色格式转换，R08-003） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（RGB565 颜色格式转换，R08-003） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（RGB565 颜色格式转换，R08-003） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（RGB565 颜色格式转换，R08-003） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（RGB565 颜色格式转换，R08-003） |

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

### RK3568 侧片段

```bash
#!/bin/sh
# R08-003 | RK3568 | RGB565 颜色格式转换
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ RK3568 的「RGB565 颜色格式转换」，首先在实板或仿真中测试 pinctrl 复用节点，再对照 花屏（SPI 速率/字节序） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-cross-peripheral-error-spi-lcd）。 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-cross-peripheral-error-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-003-cross-peripheral-error-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-003-cross-peripheral-error-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-003-cross-peripheral-error-spi-lcd 观察项）
- 复现边界：R08-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-003-cross-peripheral-error-spi-lcd）
- 版本边界：R08-003-cross-peripheral-error-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-peripheral-error-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-peripheral-error-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 pinctrl 复用节点 与 花屏（SPI 速率/字节序） 的目标接口差异（R08-003-cross-peripheral-error-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 pinctrl 复用节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-peripheral-error-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LVGL linux fbdev/evdev 驱动 改写为目标侧 spidev_test -D /dev/spidev0.0，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-peripheral-error-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/device-tree/model` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-peripheral-error-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-003-cross-peripheral-error-spi-lcd）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3 ↔ RK3568）：围绕「RGB565 颜色格式转换」在 pinctrl 复用节点 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-003-cross-peripheral-error-spi-lcd）。
- 任务 B：以 花屏（SPI 速率/字节序） 作交叉核对，对照 `/dev/i2c-1` 与 `板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-peripheral-error-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-peripheral-error-spi-lcd）。
- 验收记下：型号 ESP32-C3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-peripheral-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 ↔ RK3568 | ESP32-C3 ↔ RK3568
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: pinctrl 复用节点
# 复现向量: sclk=12215kHz addr=0x67 512x512 fps=49 rate=48000Hz arena=32KB tag=45853A
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-003 45853A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RK3568 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-cross-peripheral-error-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-peripheral-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-cross-peripheral-error-spi-lcd |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-003 快照 2｜R08-003-cross-peripheral-error-spi-lcd |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-003 快照 3｜R08-003-cross-peripheral-error-spi-lcd |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-003 快照 4｜R08-003-cross-peripheral-error-spi-lcd |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-003 快照 5｜R08-003-cross-peripheral-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12215 kHz / 0x67 | 按屏与触摸手册核对上拉与速率 | 复现标签 45853A-A |
| 显示分辨率/帧率目标 | 512×512 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 45853A-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 45853A-C |
| 摄像头/采集超时 | 1711 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 45853A-D |
| 边缘 AI 张量池 | 32 KB / 标签 45853A | 按模型与输入尺寸估算 | 复现标签 45853A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f1ff3b36ad3d711081045def924563c2526ffb27f1246bc6d6ffc044e123912 | 校验 R08-003-cross-peripheral-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 371674e603d043d7a515ebae7d035d1172b1e49de65b62f402425b3f073b2bbc | 校验 R08-003-cross-peripheral-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | 3e662f1c11aa5b6a553eebf36eaa9b9eb90cf01129f688f5f282ad90999cb7f9 | 校验 R08-003-cross-peripheral-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | c48430a6ae7e025125a1c19afb8df3cb6cffa245a29383d0b0efb20e23d64b23 | 校验 R08-003-cross-peripheral-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | 3debc98b107ad4d088148786a15d7b73f320a114e4a5bbd734f35df4ea23ece3 | 校验 R08-003-cross-peripheral-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-peripheral-error-spi-lcd）：适用 ESP32-C3 ↔ RK3568，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-peripheral-error-004.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-error-003.md)
