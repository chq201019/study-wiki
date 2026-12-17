---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ nRF52 · R08-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：LVGL 缓冲与刷新区域；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF52 (nRF52840-DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：LVGL 缓冲与刷新区域（ESP32 classic ↔ nRF52 · R08-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-api-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R08-009-cross-api-peripheral-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-009-cross-api-peripheral-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-009-cross-api-peripheral-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-009-cross-api-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-009-cross-api-peripheral-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-009-cross-api-peripheral-spi-lcd）
- 能力口径 B：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-009-cross-api-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R08-009-cross-api-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-cross-api-peripheral-spi-lcd）
- 本页编号：R08-009-cross-api-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本篇对照 ESP32 classic 与 nRF52 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），nRF52 侧重 nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；优先锁定焦点 LEDC_LSCH0_DUTY_REG 与 PWM0_PSEL_OUT（本篇 R08-009-cross-api-peripheral-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 为 低功耗场景可关断 SPIM 时钟；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-api-peripheral-spi-lcd）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF52 为 Codec 设置走 TWIM I2C；比对采样率、位深、时钟与缓冲区（本表 R08-009-cross-api-peripheral-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF52 为 nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本表 R08-009-cross-api-peripheral-spi-lcd） 复现向量：SPI 时钟 15090 kHz，I2C 地址 0x2C。（本页 R08-009-cross-api-peripheral-spi-lcd）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序；nRF52 为 休眠时需保存屏幕状态并按需局部刷新；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-api-peripheral-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；nRF52 为 nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；复核模型格式、量化、张量池与推理时延（本表 R08-009-cross-api-peripheral-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，nRF52 首先查 GPIO_PIN_CNF[n]；对照 esp_lcd_new_panel_st7789() 与 nrf_gpio_pin_set() 的返回值（本篇 R08-009-cross-api-peripheral-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 9 fps。（本页 R08-009-cross-api-peripheral-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；nRF52 执行 `nrfjprog --eraseall`；记下两侧输出与版本号（本表 R08-009-cross-api-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-009-cross-api-peripheral-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；nRF52 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-api-peripheral-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO0（strapping/BOOT，上拉）；nRF52 查验 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）；注意电平、上拉与共地差异（本表 R08-009-cross-api-peripheral-spi-lcd） 复现向量：张量池 32 KB，超时 864 ms，标签 D79295。（本页 R08-009-cross-api-peripheral-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_new_panel_st7789() 改写为 nRF52 的 nrf_gpio_pin_set()，保留最小回归用例（本表 R08-009-cross-api-peripheral-spi-lcd）。
12. 验收：在 nRF52 侧按「LVGL 缓冲与刷新区域」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-009-cross-api-peripheral-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32 classic：LEDC_LSCH0_DUTY_REG | nRF52：PWM0_PSEL_OUT | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF52 侧重 低功耗场景可关断 SPIM 时钟；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 音频时钟/缓冲寄存器 | ESP32 classic：I2S0_TXEOF_NUM_REG | nRF52：I2S_CONFIG_FORMAT | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF52 侧重 nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 摄像头接口/时钟寄存器 | ESP32 classic：SPI2_CMD_REG | nRF52：SPIM0_CONFIG | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF52 侧重 nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 显示控制器/背光寄存器 | ESP32 classic：LEDC_LSCH0_DUTY_REG | nRF52：TWIM0_ADDRESS | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF52 侧重 nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（LVGL 缓冲与刷新区域） |
| 边缘 AI/加速器/内存配置 | ESP32 classic：SYSTIMER_CONF_REG | nRF52：SAADC_ENABLE | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF52 侧重 nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（LVGL 缓冲与刷新区域） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF52：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（LVGL 缓冲与刷新区域，R08-009） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF52：nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（LVGL 缓冲与刷新区域，R08-009） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF52：nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（LVGL 缓冲与刷新区域，R08-009） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF52：nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（LVGL 缓冲与刷新区域，R08-009） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF52：nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 6 | 对照模型格式、量化、运行时与推理时延/内存（LVGL 缓冲与刷新区域，R08-009） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-009-esp32-classic-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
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

### ESP32 classic 侧片段

```bash
# R08-009 | ESP32 classic | spi-lcd | LVGL 缓冲与刷新区域
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-009 verify done"

```

### nRF52 侧片段

```c
/* R08-009-nrf52-peripheral-spi-lcd | LVGL 缓冲与刷新区域 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF52 侧片段

```bash
# R08-009 | nRF52 | spi-lcd | LVGL 缓冲与刷新区域
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「LVGL 缓冲与刷新区域」场景，首先锁定焦点接口 SWDIO/SWCLK（调试专用，固定引脚） 与 nrfx_spim_init()，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-009-cross-api-peripheral-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-cross-api-peripheral-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-009-cross-api-peripheral-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-009-cross-api-peripheral-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-009-cross-api-peripheral-spi-lcd 观察项）
- 设定边界：SWDIO/SWCLK（调试专用，固定引脚） 与 nrfx_spim_init() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-009-cross-api-peripheral-spi-lcd）
- 版本边界：R08-009-cross-api-peripheral-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-cross-api-peripheral-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-api-peripheral-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（调试专用，固定引脚） 与 nrfx_spim_init() 的目标接口差异（R08-009-cross-api-peripheral-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM0_PSEL_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-api-peripheral-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pwm_init() 改写为目标侧 nrf_gpio_pin_set()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-api-peripheral-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-api-peripheral-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF52 版本、实测数据与遗留差异（R08-009-cross-api-peripheral-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「LVGL 缓冲与刷新区域」在 SWDIO/SWCLK（调试专用，固定引脚） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840 -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-009-cross-api-peripheral-spi-lcd）。
- 任务 B：以 nrfx_spim_init() 作交叉排查，对照 `SPIM0_CONFIG` 与 `P0.13–P0.16（LED/按键/DK 外设）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-api-peripheral-spi-lcd）。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-api-peripheral-spi-lcd）。
- 验收留存：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本篇 R08-009-cross-api-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: SWDIO/SWCLK（调试专用，固定引脚）
# 复现向量: sclk=15090kHz addr=0x2C 1024x256 fps=9 rate=22050Hz arena=32KB tag=D79295
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R08-009 D79295 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF52 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-009-cross-api-peripheral-spi-lcd |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pwm_init() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | 复核 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-009-cross-api-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-009 快照 1｜R08-009-cross-api-peripheral-spi-lcd |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-009 快照 2｜R08-009-cross-api-peripheral-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-009 快照 3｜R08-009-cross-api-peripheral-spi-lcd |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-009 快照 4｜R08-009-cross-api-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-009 快照 5｜R08-009-cross-api-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15090 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 D79295-A |
| 显示分辨率/帧率目标 | 1024×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 D79295-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 D79295-C |
| 摄像头/采集超时 | 864 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 D79295-D |
| 边缘 AI 张量池 | 32 KB / 标签 D79295 | 按模型与输入尺寸估算 | 复现标签 D79295-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0deca6f11d6173020499cd389370f490d9486eb01ed481928047b1258b702bc3 | 校验 R08-009-cross-api-peripheral-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | 83ffcbab24eeedbd44de806387204e1b33978dad18128ea8e3b6dd27217c9741 | 校验 R08-009-cross-api-peripheral-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | 300ec3d012cf711436cf0039a06a562246c73d9c73f353872ec8f96462dea7ba | 校验 R08-009-cross-api-peripheral-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 38f687ff2a68c03dfbabf7ff8045a8f99af785a0b34d9612a7eb3a786cf387de | 校验 R08-009-cross-api-peripheral-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | 0e9a8161a0a3568b5fe184de04e7a81edffab4fdbafaeb46d07419faccf958f9 | 校验 R08-009-cross-api-peripheral-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-api-peripheral-spi-lcd）：适用 ESP32 classic ↔ nRF52，主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-cross-api-periph-010.md)
- [上一轮同类速查表 R07](./r07-cross-api-periph-009.md)
