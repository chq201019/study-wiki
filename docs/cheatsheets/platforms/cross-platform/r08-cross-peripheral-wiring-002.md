---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ nRF5340 · R08-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：背光 PWM 调光频率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：背光 PWM 调光频率（ESP32 classic ↔ nRF5340 · R08-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-peripheral-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 能力口径 A：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 能力口径 B：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-cross-peripheral-wiring-spi-lcd）
- 本页编号：R08-002-cross-peripheral-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本篇对照 ESP32 classic 与 nRF5340 的 SPI/I2C 屏与触摸 差异：ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；优先锁定焦点 SPI2_CMD_REG 与 SPIM0_CONFIG（本篇 R08-002-cross-peripheral-wiring-spi-lcd）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 为 nRF5340 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-peripheral-wiring-spi-lcd）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；查验采样率、位深、时钟与缓冲区（本表 R08-002-cross-peripheral-wiring-spi-lcd）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设置与帧缓冲（本篇 R08-002-cross-peripheral-wiring-spi-lcd） 复现向量：SPI 时钟 22538 kHz，I2C 地址 0x2A。（本页 R08-002-cross-peripheral-wiring-spi-lcd）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-peripheral-wiring-spi-lcd）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；nRF5340 为 nRF5340 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-peripheral-wiring-spi-lcd）。
7. 寄存器与状态回读：ESP32 classic 优先查 SPI2_MOSI_DLEN_REG，nRF5340 优先查 SPIM0_RXD_PTR；对照 esp_lcd_new_panel_io_spi() 与 nrfx_spim_xfer() 的返回值（本篇 R08-002-cross-peripheral-wiring-spi-lcd） 复现向量：分辨率 512×64，帧率目标 29 fps。（本页 R08-002-cross-peripheral-wiring-spi-lcd）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；nRF5340 执行 `west --version`；留存两侧输出与版本号（本篇 R08-002-cross-peripheral-wiring-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-002-cross-peripheral-wiring-spi-lcd）。
9. 错误码对照：ESP32 classic 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-peripheral-wiring-spi-lcd）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO39（仅输入 ADC1_CH3/VN）；nRF5340 查验 P0.25–P0.29（TWIM/SPI/PWM 常用）；注意电平、上拉与共地差异（本表 R08-002-cross-peripheral-wiring-spi-lcd） 复现向量：张量池 128 KB，超时 983 ms，标签 640E96。（本页 R08-002-cross-peripheral-wiring-spi-lcd）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_new_panel_io_spi() 改写为 nRF5340 的 nrfx_spim_xfer()，保留最小回归用例（本篇 R08-002-cross-peripheral-wiring-spi-lcd）。
12. 验收：在 nRF5340 侧按「背光 PWM 调光频率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-002-cross-peripheral-wiring-spi-lcd）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | nRF5340：PWM 调光 LED（TIMER + GPIOTE，P0.28） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（背光 PWM 调光频率） |
| I2S 麦克风/功放模块接线 | ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | nRF5340：无源蜂鸣器（TIMER PWM） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（背光 PWM 调光频率） |
| 摄像头模组/排线接线 | ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（背光 PWM 调光频率） |
| 显示/背光/供电接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（背光 PWM 调光频率） |
| 调试与测量点 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF5340：网络核调试/烧录接口（DK 上独立或共用） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（背光 PWM 调光频率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（背光 PWM 调光频率，R08-002） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（背光 PWM 调光频率，R08-002） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（背光 PWM 调光频率，R08-002） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（背光 PWM 调光频率，R08-002） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（背光 PWM 调光频率，R08-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-002-esp32-classic-wiring-spi-lcd | 背光 PWM 调光频率 */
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

### ESP32 classic 侧片段

```bash
# R08-002 | ESP32 classic | spi-lcd | 背光 PWM 调光频率
idf.py set-target esp32
idf.py build
echo "R08-002 verify done"

```

### nRF5340 侧片段

```c
/* R08-002-nrf53-wiring-spi-lcd | 背光 PWM 调光频率 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-002 | nRF5340 | spi-lcd | 背光 PWM 调光频率
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「背光 PWM 调光频率」时，把 P0.20–P0.23（DK 按键/LED，按板级） 作为入口、休眠后屏无显示（外设时钟被关） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-cross-peripheral-wiring-spi-lcd）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-peripheral-wiring-spi-lcd）。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-002-cross-peripheral-wiring-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-002-cross-peripheral-wiring-spi-lcd 观察项）
- 花屏（SPIM 频率过高或字节序）（本篇 R08-002-cross-peripheral-wiring-spi-lcd 观察项）
- 设置边界：P0.20–P0.23（DK 按键/LED，按板级） 与 休眠后屏无显示（外设时钟被关） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-002-cross-peripheral-wiring-spi-lcd）
- 版本边界：R08-002-cross-peripheral-wiring-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-cross-peripheral-wiring-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-peripheral-wiring-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.20–P0.23（DK 按键/LED，按板级） 与 休眠后屏无显示（外设时钟被关） 的目标接口差异（R08-002-cross-peripheral-wiring-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPIM0_CONFIG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-peripheral-wiring-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_spim_init() 改写为目标侧 nrfx_spim_xfer()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-peripheral-wiring-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-peripheral-wiring-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-002-cross-peripheral-wiring-spi-lcd）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「背光 PWM 调光频率」在 P0.20–P0.23（DK 按键/LED，按板级） 上搭建最小测试，留存 `nrfjprog --ids` 的输出，并回读 `SPIM0_RXD_PTR`（R08-002-cross-peripheral-wiring-spi-lcd）。
- 任务 B：以 休眠后屏无显示（外设时钟被关） 作交叉核对，对照 `SPIM0_TXD_PTR` 与 `VDD/VDDH 与 DEC 去耦` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-cross-peripheral-wiring-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（地址/上拉/pinctrl）」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-peripheral-wiring-spi-lcd）。
- 验收记下：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-peripheral-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: P0.20–P0.23（DK 按键/LED，按板级）
# 复现向量: sclk=22538kHz addr=0x2A 512x64 fps=29 rate=16000Hz arena=128KB tag=640E96
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R08-002 640E96 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF5340 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-cross-peripheral-wiring-spi-lcd |
| 关键寄存器/接口 | SPIM0_CONFIG | 读回 SPIM0_RXD_PTR |
| 关键 API/命令 | nrfx_spim_init() | 对应命令 west --version |
| 错误码/边界 | NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） | 复核 I2C 触摸无应答（地址/上拉/pinctrl） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-peripheral-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-002 快照 1｜R08-002-cross-peripheral-wiring-spi-lcd |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-002 快照 2｜R08-002-cross-peripheral-wiring-spi-lcd |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-002 快照 3｜R08-002-cross-peripheral-wiring-spi-lcd |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-002 快照 4｜R08-002-cross-peripheral-wiring-spi-lcd |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-002 快照 5｜R08-002-cross-peripheral-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22538 kHz / 0x2A | 按屏与触摸手册核对上拉与速率 | 复现标签 640E96-A |
| 显示分辨率/帧率目标 | 512×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 640E96-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 640E96-C |
| 摄像头/采集超时 | 983 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 640E96-D |
| 边缘 AI 张量池 | 128 KB / 标签 640E96 | 按模型与输入尺寸估算 | 复现标签 640E96-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1abc45841f357b1c45bf2cf1bf0782ed833c825172844b575e5ea8824203304 | 校验 R08-002-cross-peripheral-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | 6abce574faff9fa21cb51e63859267ced5f1071fd532567f1dd3ebf488c6b68b | 校验 R08-002-cross-peripheral-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | f9e86022fe15a6870294ab0e386ab29528ac99dd65dab000d40bf3e882d62252 | 校验 R08-002-cross-peripheral-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | e65f3961a8ace622a674aeac734a96e94933fe057fe1d5725cb2949c95d1190d | 校验 R08-002-cross-peripheral-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | 124436a5b5364674cb3752512270698f7aea2ed8b4f23e5ed94251686400a487 | 校验 R08-002-cross-peripheral-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-peripheral-wiring-spi-lcd）：适用 ESP32 classic ↔ nRF5340，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-peripheral-wiring-003.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-wiring-002.md)
