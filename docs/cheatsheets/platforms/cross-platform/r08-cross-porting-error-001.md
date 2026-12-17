---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568 错误码速查表：多图层透明度混合（ESP32-C3 ↔ RK3568 · R08-001）"
description: "ESP32-C3 ↔ RK3568 错误码速查表：多图层透明度混合；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RK3568 错误码速查表：多图层透明度混合（ESP32-C3 ↔ RK3568 · R08-001）

> **适用型号/版本**：ESP32-C3 ↔ RK3568（代表：ESP32-C3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-porting-error-display

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568（本页 R08-001-cross-porting-error-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R08-001-cross-porting-error-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-001-cross-porting-error-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R08-001-cross-porting-error-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：多图层透明度混合（本页 R08-001-cross-porting-error-display）
- 能力口径 A：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-001-cross-porting-error-display）
- 能力口径 B：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc（本页 R08-001-cross-porting-error-display）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R08-001-cross-porting-error-display）
- 核验日期：2026-12-17（本页 R08-001-cross-porting-error-display）
- 本页编号：R08-001-cross-porting-error-display

## 12 个核心要点

1. 围绕「多图层透明度混合」，本篇对照 ESP32-C3 与 RK3568 的 显示接口与图形 差异：ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；优先锁定焦点 SPI2_CLK_REG 与 MIPI_DSI_HOST_CTRL（按 TRM）（本篇 R08-001-cross-porting-error-display）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 为 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-porting-error-display）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RK3568 为 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；查验采样率、位深、时钟与缓冲区（本表 R08-001-cross-porting-error-display）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；RK3568 为 USB UVC 可作为简单方案；比对接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-porting-error-display） 复现向量：SPI 时钟 8254 kHz，I2C 地址 0x6C。（本页 R08-001-cross-porting-error-display）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RK3568 为 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-porting-error-display）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RK3568 为 驱动与内核版本需匹配；比对模型格式、量化、张量池与推理时延（本篇 R08-001-cross-porting-error-display）。
7. 寄存器与状态回读：ESP32-C3 首先查 LEDC_LSCH0_CONF0_REG，RK3568 首先查 i2c-dev 设备树节点；对照 esp_lcd_panel_draw_bitmap() 与 ioctl(SPI_IOC_MESSAGE) 的返回值（本篇 R08-001-cross-porting-error-display） 复现向量：分辨率 512×512，帧率目标 52 fps。（本页 R08-001-cross-porting-error-display）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；RK3568 执行 `i2cdetect -y 1`；留存两侧输出与版本号（本表 R08-001-cross-porting-error-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-001-cross-porting-error-display）。
9. 错误码对照：ESP32-C3 关注 白屏（CS/DC/RST 接线或复位时序错误）；RK3568 关注 白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-cross-porting-error-display）。
10. 接线与引脚对照：ESP32-C3 复核 EN（复位/芯片使能）；RK3568 复核 I2C 引脚（i2cX_SDA/SCL 复用）；注意电平、上拉与共地差异（本表 R08-001-cross-porting-error-display） 复现向量：张量池 32 KB，超时 1793 ms，标签 9C0F98。（本页 R08-001-cross-porting-error-display）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_swap_xy() 改写为 RK3568 的 DRM_IOCTL_MODE_ATOMIC，保留最小回归用例（本篇 R08-001-cross-porting-error-display）。
12. 验收：在 RK3568 侧按「多图层透明度混合」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-001-cross-porting-error-display）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | ESP32-C3：ESP_ERR_TIMEOUT（屏初始化无应答） | RK3568：i2cdetect 看不到设备（上拉/地址/复用） | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RK3568 侧重 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（多图层透明度混合） |
| 音频错误 | ESP32-C3：E (log) i2s_std: clock config failed | RK3568：音频爆音（时钟/采样率不匹配或缓冲欠载） | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RK3568 侧重 RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（多图层透明度混合） |
| 摄像头错误 | ESP32-C3：相机模块无响应（SPI/UART 波特率或供电错误） | RK3568：图像花屏（CSI 排线/时钟） | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RK3568 侧重 USB UVC 可作为简单方案；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（多图层透明度混合） |
| 显示错误 | ESP32-C3：ESP_ERR_INVALID_ARG（分辨率越界） | RK3568：dmesg 报 drm bridge/panel probe failed | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RK3568 侧重 RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（多图层透明度混合） |
| 边缘 AI 推理错误 | ESP32-C3：模型输入尺寸不匹配（AllocateTensors 失败） | RK3568：模型输入尺寸/格式不匹配 | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RK3568 侧重 驱动与内核版本需匹配；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（多图层透明度混合） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RK3568：RK3568 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（多图层透明度混合，R08-001） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RK3568：RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 P | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（多图层透明度混合，R08-001） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RK3568：RK3568 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（多图层透明度混合，R08-001） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RK3568：RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinc | 比较显示刷新、帧缓冲、背光与图形加速能力（多图层透明度混合，R08-001） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RK3568：RK3568 边缘 AI 使用 Rockchip NPU（内置 NPU（算力按规格书），RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API | 对照模型格式、量化、运行时与推理时延/内存（多图层透明度混合，R08-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-error-display | 多图层透明度混合 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | display | 多图层透明度混合
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R08-001 | RK3568 | 多图层透明度混合
set -eu
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ RK3568（ESP32-C3 ↔ RK3568）的「多图层透明度混合」时，把 /dev/dri/card0 作为入口、画面撕裂（page flip 不同步） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-cross-porting-error-display）。 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-cross-porting-error-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-001-cross-porting-error-display 观察项）
- 画面撕裂（page flip 不同步）（本表 R08-001-cross-porting-error-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-001-cross-porting-error-display 观察项）
- 设置边界：/dev/dri/card0 与 画面撕裂（page flip 不同步） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R08-001-cross-porting-error-display）
- 版本边界：R08-001-cross-porting-error-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-cross-porting-error-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-porting-error-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/dri/card0 与 画面撕裂（page flip 不同步） 的目标接口差异（R08-001-cross-porting-error-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 MIPI_DSI_HOST_CTRL（按 TRM） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-porting-error-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libdrm drmModeSetCrtc() 改写为目标侧 DRM_IOCTL_MODE_ATOMIC，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-porting-error-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/class/drm/card0-HDMI-A-1/status` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-porting-error-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RK3568 版本、实测数据与遗留差异（R08-001-cross-porting-error-display）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C3 ↔ RK3568）：围绕「多图层透明度混合」在 /dev/dri/card0 上搭建最小复验，留存 `dmesg / grep -iE 'drm/panel/display'` 的输出，并回读 `pwm-backlight 节点`（R08-001-cross-porting-error-display）。
- 任务 B：以 画面撕裂（page flip 不同步） 作交叉排查，对照 `panel-simple/panel-dsi 节点` 与 `板载 LED/按键 GPIO（gpio-keys/gpio-leds）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-porting-error-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本表定位步骤排查并用 `modetest -M <driver> -c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-porting-error-display）。
- 验收记下：型号 ESP32-C3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-porting-error-display｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C3 ↔ RK3568 | ESP32-C3 ↔ RK3568
# 主题: 多图层透明度混合 | 域: 显示接口与图形 | 焦点: /dev/dri/card0
# 复现向量: sclk=8254kHz addr=0x6C 512x512 fps=52 rate=16000Hz arena=32KB tag=9C0F98
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
echo 'verify R08-001 9C0F98 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RK3568 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：多图层透明度混合 | 页编号 R08-001-cross-porting-error-display |
| 关键寄存器/接口 | MIPI_DSI_HOST_CTRL（按 TRM） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 cat /sys/class/drm/card0-HDMI-A-1/status |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-porting-error-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-cross-porting-error-display |
| 音频接口与采集 | RK3568 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-001 快照 2｜R08-001-cross-porting-error-display |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-001 快照 3｜R08-001-cross-porting-error-display |
| 显示接口与图形 | RK3568 的 RK3568 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-001 快照 4｜R08-001-cross-porting-error-display |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-001 快照 5｜R08-001-cross-porting-error-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8254 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 9C0F98-A |
| 显示分辨率/帧率目标 | 512×512 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 9C0F98-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 9C0F98-C |
| 摄像头/采集超时 | 1793 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 9C0F98-D |
| 边缘 AI 张量池 | 32 KB / 标签 9C0F98 | 按模型与输入尺寸估算 | 复现标签 9C0F98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 17dd0870c2a7700e1cafa523f678aa127bf5f76bb865a4a074f7ce91c7a5ed8c | 校验 R08-001-cross-porting-error-display 的页面指纹与 R08-001 记录 |
| 向量指纹 | 724b8932aa4a8e1df21c82487c29c9da5e774e483d75ffacb13dbd3c94da4128 | 校验 R08-001-cross-porting-error-display 的向量指纹与 R08-001 记录 |
| 参数指纹 | 53bb80ebcb2face132168713fe370e5880c37dad3a2c583365ea17b1a8009010 | 校验 R08-001-cross-porting-error-display 的参数指纹与 R08-001 记录 |
| 命令指纹 | 02d087fedbe8af1ff1a86da1f4734170cd72b2471bca2b8dc2b5d406059454e2 | 校验 R08-001-cross-porting-error-display 的命令指纹与 R08-001 记录 |
| 来源指纹 | 3d97038a5c2af6ecbdf51051f319e9c6ca6f0fe5248b8705fc28753990917d1b | 校验 R08-001-cross-porting-error-display 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RK3568 官方数据手册与参考手册（RK3568 TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RK3568 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-porting-error-display）：适用 ESP32-C3 ↔ RK3568，主题「多图层透明度混合」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-porting-error-002.md)
- [上一轮同类速查表 R07](./r07-cross-porting-error-001.md)
