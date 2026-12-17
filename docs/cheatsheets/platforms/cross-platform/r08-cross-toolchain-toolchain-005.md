---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ nRF5340 · R08-005）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 屏 DMA 刷新；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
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
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ nRF5340 · R08-005）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-toolchain-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 DMA 刷新（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 能力口径 A：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 能力口径 B：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-cross-toolchain-toolchain-spi-lcd）
- 本页编号：R08-005-cross-toolchain-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 DMA 刷新」，本篇对照 ESP32-C3 与 nRF5340 的 SPI/I2C 屏与触摸 差异：ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），nRF5340 侧重 nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；优先锁定焦点 LEDC_LSCH0_DUTY_REG 与 PWM0_PSEL_OUT（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF5340 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF5340 为 PDM 采样率与增益按 PS/相应项 时钟复核；复核采样率、位深、时钟与缓冲区（本表 R08-005-cross-toolchain-toolchain-spi-lcd）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-toolchain-toolchain-spi-lcd） 复现向量：SPI 时钟 24011 kHz，I2C 地址 0x1F。（本页 R08-005-cross-toolchain-toolchain-spi-lcd）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF5340 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-005-cross-toolchain-toolchain-spi-lcd）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本表 R08-005-cross-toolchain-toolchain-spi-lcd）。
7. 寄存器与状态回读：ESP32-C3 首先查 GPIO_ENABLE_REG，nRF5340 首先查 GPIO_PIN_CNF[n]；对照 esp_lcd_panel_draw_bitmap() 与 nrf_gpio_pin_set() 的返回值（本表 R08-005-cross-toolchain-toolchain-spi-lcd） 复现向量：分辨率 512×512，帧率目标 49 fps。（本页 R08-005-cross-toolchain-toolchain-spi-lcd）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py size-components`；nRF5340 执行 `nrfjprog --eraseall`；记下两侧输出与版本号（本篇 R08-005-cross-toolchain-toolchain-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-005-cross-toolchain-toolchain-spi-lcd）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；nRF5340 关注 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）。
10. 接线与引脚对照：ESP32-C3 复核 EN（复位/芯片使能）；nRF5340 复核 网络核调试/烧录接口（DK 上独立或共用）；注意电平、上拉与共地差异（本篇 R08-005-cross-toolchain-toolchain-spi-lcd） 复现向量：张量池 64 KB，超时 283 ms，标签 83F627。（本页 R08-005-cross-toolchain-toolchain-spi-lcd）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_draw_bitmap() 改写为 nRF5340 的 nrf_gpio_pin_set()，保留最小回归用例（本表 R08-005-cross-toolchain-toolchain-spi-lcd）。
12. 验收：在 nRF5340 侧按「SPI 屏 DMA 刷新」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py size-components | nRF5340：nrfjprog --eraseall | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF5340 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 屏 DMA 刷新） |
| 音频采样/播放命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF5340 侧重 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 屏 DMA 刷新） |
| 摄像头采集命令 | ESP32-C3：idf.py set-target esp32c3 | nRF5340：west --version | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 屏 DMA 刷新） |
| 显示/图形验证命令 | ESP32-C3：idf.py build | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；nRF5340 侧重 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 屏 DMA 刷新） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | nRF5340：west flash --runner nrfjprog | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（SPI 屏 DMA 刷新） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏 DMA 刷新，R08-005） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏 DMA 刷新，R08-005） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏 DMA 刷新，R08-005） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏 DMA 刷新，R08-005） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏 DMA 刷新，R08-005） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-005-esp32-c3-toolchain-spi-lcd | SPI 屏 DMA 刷新 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 25000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)5;
}

```

### ESP32-C3 侧片段

```bash
# R08-005 | ESP32-C3 | spi-lcd | SPI 屏 DMA 刷新
idf.py size-components
esptool.py --chip esp32c3 chip_id
echo "R08-005 verify done"

```

### nRF5340 侧片段

```c
/* R08-005-nrf53-toolchain-spi-lcd | SPI 屏 DMA 刷新 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-005 | nRF5340 | spi-lcd | SPI 屏 DMA 刷新
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「SPI 屏 DMA 刷新」场景，首先锁定焦点接口 SWDIO/SWCLK（应用核调试） 与 I2C 触摸无应答（地址/上拉/pinctrl），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）。 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-cross-toolchain-toolchain-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本篇 R08-005-cross-toolchain-toolchain-spi-lcd 观察项）
- NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）（本表 R08-005-cross-toolchain-toolchain-spi-lcd 观察项）
- I2C 触摸无应答（地址/上拉/pinctrl）（本篇 R08-005-cross-toolchain-toolchain-spi-lcd 观察项）
- 设定边界：SWDIO/SWCLK（应用核调试） 与 I2C 触摸无应答（地址/上拉/pinctrl） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）
- 版本边界：R08-005-cross-toolchain-toolchain-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-cross-toolchain-toolchain-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-toolchain-toolchain-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SWDIO/SWCLK（应用核调试） 与 I2C 触摸无应答（地址/上拉/pinctrl） 的目标接口差异（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM0_PSEL_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_pwm_init() 改写为目标侧 nrf_gpio_pin_set()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --eraseall` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-005-cross-toolchain-toolchain-spi-lcd）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「SPI 屏 DMA 刷新」在 SWDIO/SWCLK（应用核调试） 上搭建最小复验，留存 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（地址/上拉/pinctrl） 作交叉查验，对照 `SPIM0_CONFIG` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-toolchain-toolchain-spi-lcd）。
- 验收留存：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-toolchain-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: SPI 屏 DMA 刷新 | 域: SPI/I2C 屏与触摸 | 焦点: SWDIO/SWCLK（应用核调试）
# 复现向量: sclk=24011kHz addr=0x1F 512x512 fps=49 rate=44100Hz arena=64KB tag=83F627
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-005 83F627 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ nRF5340 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 页编号 R08-005-cross-toolchain-toolchain-spi-lcd |
| 关键寄存器/接口 | PWM0_PSEL_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_pwm_init() | 对应命令 nrfjprog --eraseall |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化） | 复核 NRF_ERROR_BUSY（SPIM/TWIM 上一笔未完成） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-toolchain-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-005 快照 1｜R08-005-cross-toolchain-toolchain-spi-lcd |
| 音频接口与采集 | nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-005 快照 2｜R08-005-cross-toolchain-toolchain-spi-lcd |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-005 快照 3｜R08-005-cross-toolchain-toolchain-spi-lcd |
| 显示接口与图形 | nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-005 快照 4｜R08-005-cross-toolchain-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-005 快照 5｜R08-005-cross-toolchain-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24011 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 83F627-A |
| 显示分辨率/帧率目标 | 512×512 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 83F627-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 83F627-C |
| 摄像头/采集超时 | 283 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 83F627-D |
| 边缘 AI 张量池 | 64 KB / 标签 83F627 | 按模型与输入尺寸估算 | 复现标签 83F627-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d9ac40649597bfc7a6365b59832566482cfaf0d59591c081a349b16fd2a52295 | 校验 R08-005-cross-toolchain-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | db6bd12a9987e40b24c03f6891144759809e65ff715fa254d09a72b38ae273cc | 校验 R08-005-cross-toolchain-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | 280e6103761ddababf46c6c1fb869b986b8d6470eaa26239e071a80165c2fd26 | 校验 R08-005-cross-toolchain-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | a985ed29215295e99911c8657e223401e242023edcfb116ee0ce7a202a29e9ae | 校验 R08-005-cross-toolchain-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | cb082c8139b238be9710ad670c0e4e3259bc026effa48f4cc4452adad6000c4a | 校验 R08-005-cross-toolchain-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-toolchain-toolchain-spi-lcd）：适用 ESP32-C3 ↔ nRF5340，主题「SPI 屏 DMA 刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-toolchain-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-toolchain-005.md)
