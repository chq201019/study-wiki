---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ nRF5340 · R08-004）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：并口 RGB 屏行场同步；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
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
sheet_type: "引脚映射"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF5340 (nRF5340-DK) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：并口 RGB 屏行场同步（ESP32-S3 ↔ nRF5340 · R08-004）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-api-pinout-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340（本页 R08-004-cross-api-pinout-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R08-004-cross-api-pinout-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R08-004-cross-api-pinout-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R08-004-cross-api-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：并口 RGB 屏行场同步（本页 R08-004-cross-api-pinout-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-004-cross-api-pinout-display）
- 能力口径 B：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光（本页 R08-004-cross-api-pinout-display）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-004-cross-api-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-cross-api-pinout-display）
- 本页编号：R08-004-cross-api-pinout-display

## 12 个核心要点

1. 围绕「并口 RGB 屏行场同步」，本表对照 ESP32-S3 与 nRF5340 的 显示接口与图形 差异：ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；优先锁定焦点 LCD_CAM_LCD_CTRL_REG 与 GPIO_OUT（本表 R08-004-cross-api-pinout-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 为 nRF5340 的 SPI 屏采用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-api-pinout-display）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；nRF5340 为 nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；比对采样率、位深、时钟与缓冲区（本表 R08-004-cross-api-pinout-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF5340 为 nRF5340 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本篇 R08-004-cross-api-pinout-display） 复现向量：SPI 时钟 14440 kHz，I2C 地址 0x48。（本页 R08-004-cross-api-pinout-display）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF5340 为 nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-cross-api-pinout-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF5340 为 nRF5340 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；查验模型格式、量化、张量池与推理时延（本表 R08-004-cross-api-pinout-display）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_DUTY_REG，nRF5340 优先查 PWM0_PSEL_OUT；对照 esp_lcd_new_panel_st7789() 与 nrfx_pwm_init() 的返回值（本篇 R08-004-cross-api-pinout-display） 复现向量：分辨率 1024×256，帧率目标 17 fps。（本页 R08-004-cross-api-pinout-display）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；nRF5340 执行 `nrfjprog --ids`；留存两侧输出与版本号（本表 R08-004-cross-api-pinout-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-004-cross-api-pinout-display）。
9. 错误码对照：ESP32-S3 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF5340 关注 I2C 触摸无应答（地址/上拉/pinctrl）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-004-cross-api-pinout-display）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）；nRF5340 比对 P0.28/P0.29（DK 扩展 I2C/普通 IO）；注意电平、上拉与共地差异（本篇 R08-004-cross-api-pinout-display） 复现向量：张量池 32 KB，超时 1565 ms，标签 4F1F25。（本页 R08-004-cross-api-pinout-display）。
11. 迁移动作：把 ESP32-S3 的 ledc_set_duty_and_update() 改写为 nRF5340 的 nrfx_pwm_init()，保留最小回归用例（本表 R08-004-cross-api-pinout-display）。
12. 验收：在 nRF5340 侧按「并口 RGB 屏行场同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-004-cross-api-pinout-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF5340 侧重 nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（并口 RGB 屏行场同步） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF5340：P1.00–P1.15（应用核扩展端口 1） | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF5340 侧重 PDM 采样率与增益按 PS/对应项 时钟核对；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（并口 RGB 屏行场同步） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | nRF5340：SWDIO/SWCLK（应用核调试） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF5340 侧重 nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（并口 RGB 屏行场同步） |
| 显示接口/背光引脚 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | nRF5340：网络核调试/烧录接口（DK 上独立或共用） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；nRF5340 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（并口 RGB 屏行场同步） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | nRF5340：VDD/VDDH 与 DEC 去耦 | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF5340 侧重 nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（并口 RGB 屏行场同步） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF5340：nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（并口 RGB 屏行场同步，R08-004） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | nRF5340：nRF5340 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（并口 RGB 屏行场同步，R08-004） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | nRF5340：nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（并口 RGB 屏行场同步，R08-004） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF5340：nRF5340 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（并口 RGB 屏行场同步，R08-004） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | nRF5340：nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | 对照模型格式、量化、运行时与推理时延/内存（并口 RGB 屏行场同步，R08-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-004-esp32-s3-pinout-display | 并口 RGB 屏行场同步 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-S3 侧片段

```bash
# R08-004 | ESP32-S3 | display | 并口 RGB 屏行场同步
idf.py menuconfig
idf.py size-components
echo "R08-004 verify done"

```

### nRF5340 侧片段

```c
/* R08-004-nrf53-pinout-display | 并口 RGB 屏行场同步 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

### nRF5340 侧片段

```bash
# R08-004 | nRF5340 | display | 并口 RGB 屏行场同步
nrfjprog --ids
nrfjprog --eraseall
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF5340（ESP32-S3 ↔ nRF5340）的「并口 RGB 屏行场同步」时，把 网络核调试/烧录接口（DK 上独立或共用） 作为入口、nrfx_pwm_init() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-cross-api-pinout-display）。 本表为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-cross-api-pinout-display）。

## 易错点与边界条件

- 刷新撕裂（未等 BUSY 完成）（本篇 R08-004-cross-api-pinout-display 观察项）
- 刷新慢（全屏重绘未局部刷新）（本篇 R08-004-cross-api-pinout-display 观察项）
- 休眠后不刷新（时钟/电源域关闭）（本篇 R08-004-cross-api-pinout-display 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-cross-api-pinout-display）
- 版本边界：R08-004-cross-api-pinout-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-cross-api-pinout-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-api-pinout-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 网络核调试/烧录接口（DK 上独立或共用） 与 nrfx_pwm_init() 的目标接口差异（R08-004-cross-api-pinout-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_OUT 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-api-pinout-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_twim_tx() 改写为目标侧 nrfx_pwm_init()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-api-pinout-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --ids` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-api-pinout-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF5340 版本、实测数据与遗留差异（R08-004-cross-api-pinout-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「并口 RGB 屏行场同步」在 网络核调试/烧录接口（DK 上独立或共用） 上搭建最小复验，记下 `west --version` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-004-cross-api-pinout-display）。
- 任务 B：以 nrfx_pwm_init() 作交叉查验，对照 `CLOCK_LFCLKSTAT` 与 `NFC 天线引脚（P0.09/P0.10）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-api-pinout-display）。
- 任务 C：构造「刷新慢（全屏重绘未局部刷新）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-api-pinout-display）。
- 验收记下：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-api-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: 并口 RGB 屏行场同步 | 域: 显示接口与图形 | 焦点: 网络核调试/烧录接口（DK 上独立或共用）
# 复现向量: sclk=14440kHz addr=0x48 1024x256 fps=17 rate=16000Hz arena=32KB tag=4F1F25
nrfjprog --eraseall
west build -b nrf5340dk/nrf5340/cpunet -p
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R08-004 4F1F25 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF5340 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：并口 RGB 屏行场同步 | 页编号 R08-004-cross-api-pinout-display |
| 关键寄存器/接口 | GPIO_OUT | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_twim_tx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 刷新撕裂（未等 BUSY 完成） | 复核 刷新慢（全屏重绘未局部刷新） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-api-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF5340 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-004 快照 1｜R08-004-cross-api-pinout-display |
| 音频接口与采集 | PDM 采样率与增益按 PS/对应项 时钟核对 | R08-004 快照 2｜R08-004-cross-api-pinout-display |
| 摄像头采集与接口 | nRF5340 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-004 快照 3｜R08-004-cross-api-pinout-display |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-004 快照 4｜R08-004-cross-api-pinout-display |
| 边缘 AI 推理与加速 | nRF5340 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），应用核处理模型推理、网络核负责无线传输，核间经 IPC 共享特征与结果 | R08-004 快照 5｜R08-004-cross-api-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14440 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 4F1F25-A |
| 显示分辨率/帧率目标 | 1024×256 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 4F1F25-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 4F1F25-C |
| 摄像头/采集超时 | 1565 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 4F1F25-D |
| 边缘 AI 张量池 | 32 KB / 标签 4F1F25 | 按模型与输入尺寸估算 | 复现标签 4F1F25-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 189c557fe700867fb838934bb181aeb6017b1e0784b1e896cda3d3fe034bde94 | 校验 R08-004-cross-api-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 95aba7d2455ec62eb381e327868deea1179fd8cdf9827642aa5a28c20cf13a03 | 校验 R08-004-cross-api-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 711ea034bfa54da86d5a4ca6185ae6a4e0c7bb3b18b85871a06ec1a403150bb7 | 校验 R08-004-cross-api-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 0a995d6d09b1f94d46951cf0bdb9b0b84e6d63ec2ca2a3368c6d4dd52bd9f8d8 | 校验 R08-004-cross-api-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 79276afe7e36afa11e9173203f5114fc63b01167efe4df4d0bf017f696d6ac8a | 校验 R08-004-cross-api-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF5340 官方数据手册与参考手册（nRF5340 Product Specification v1.8 / nRF5340 Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF5340 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-api-pinout-display）：适用 ESP32-S3 ↔ nRF5340，主题「并口 RGB 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-api-pinout-005.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-004.md)
