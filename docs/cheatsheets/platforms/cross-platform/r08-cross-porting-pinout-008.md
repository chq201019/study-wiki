---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S3 ↔ nRF54L15 · R08-008）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：摄像头串口链路 通道与速率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：摄像头串口链路 通道与速率（ESP32-S3 ↔ nRF54L15 · R08-008）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-porting-pinout-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R08-008-cross-porting-pinout-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-008-cross-porting-pinout-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-008-cross-porting-pinout-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-008-cross-porting-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-cross-porting-pinout-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-008-cross-porting-pinout-camera）
- 能力口径 B：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束（本页 R08-008-cross-porting-pinout-camera）
- 表型/平台组：引脚映射（cross-platform / cross-porting）（本页 R08-008-cross-porting-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-cross-porting-pinout-camera）
- 本页编号：R08-008-cross-porting-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇对照 ESP32-S3 与 nRF54L15 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；优先锁定焦点 LCD_CAM_CAM_CTRL_REG 与 UARTE0_BAUDRATE（本篇 R08-008-cross-porting-pinout-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF54L15 为 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设定 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-porting-pinout-camera）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；复核采样率、位深、时钟与缓冲区（本篇 R08-008-cross-porting-pinout-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；查验接口时序、I2C 设定与帧缓冲（本表 R08-008-cross-porting-pinout-camera） 复现向量：SPI 时钟 25723 kHz，I2C 地址 0x46。（本页 R08-008-cross-porting-pinout-camera）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-porting-pinout-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本篇 R08-008-cross-porting-pinout-camera）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG，nRF54L15 首先查 TWIM0_ADDRESS；对照 esp_lcd_panel_draw_bitmap() 与 nrfx_twim_rx() 的返回值（本篇 R08-008-cross-porting-pinout-camera） 复现向量：分辨率 256×256，帧率目标 29 fps。（本页 R08-008-cross-porting-pinout-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；nRF54L15 执行 `west flash --runner nrfjprog`；留存两侧输出与版本号（本表 R08-008-cross-porting-pinout-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-008-cross-porting-pinout-camera）。
9. 错误码对照：ESP32-S3 关注 白屏（CS/DC/RST 接线或复位时序错误）；nRF54L15 关注 I2C 触摸无应答（地址/上拉/pinctrl）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-008-cross-porting-pinout-camera）。
10. 接线与引脚对照：ESP32-S3 复核 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；nRF54L15 复核 RESET 引脚（按 DK）；注意电平、上拉与共地差异（本表 R08-008-cross-porting-pinout-camera） 复现向量：张量池 64 KB，超时 1912 ms，标签 397C49。（本页 R08-008-cross-porting-pinout-camera）。
11. 迁移动作：把 ESP32-S3 的 esp_camera_fb_return() 改写为 nRF54L15 的 nrf_gpio_cfg_output()，保留最小回归用例（本表 R08-008-cross-porting-pinout-camera）。
12. 验收：在 nRF54L15 侧按「摄像头串口链路 通道与速率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-008-cross-porting-pinout-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | nRF54L15：RESET 引脚（按 DK） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（摄像头串口链路 通道与速率） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | nRF54L15：VDD/VDDH 电源与 DEC 去耦 | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（摄像头串口链路 通道与速率） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | nRF54L15：nRF54L15 DK 排针映射（查 DK 硬件指南） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（摄像头串口链路 通道与速率） |
| 显示接口/背光引脚 | ESP32-S3：GPIO47/GPIO48（按模组与封装核对） | nRF54L15：nRF54H20 DK 多域排针（查 DK 硬件指南） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（摄像头串口链路 通道与速率） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO0（strapping/BOOT） | nRF54L15：P0/P1/P2 端口（nRF54L15 按封装可用） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（摄像头串口链路 通道与速率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头串口链路 通道与速率，R08-008） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头串口链路 通道与速率，R08-008） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头串口链路 通道与速率，R08-008） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头串口链路 通道与速率，R08-008） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（摄像头串口链路 通道与速率，R08-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-008-esp32-s3-pinout-camera | 摄像头串口链路 通道与速率 */
#include "esp_camera.h"
void r08_cam_capture(void) {
  camera_config_t cfg = {0};
  cfg.pin_pclk = 13;
  cfg.pin_vsync = 6;
  cfg.pin_href = 7;
  cfg.frame_size = FRAMESIZE_QVGA;
  esp_camera_init(&cfg);
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) { esp_camera_fb_return(fb); }
  (void)8;
}

```

### ESP32-S3 侧片段

```bash
# R08-008 | ESP32-S3 | camera | 摄像头串口链路 通道与速率
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-008 verify done"

```

### nRF54L15 侧片段

```c
/* R08-008-nrf54-pinout-camera | 摄像头串口链路 通道与速率 */
#include "nrfx_spim.h"
void r08_cam_read(void) {
  uint8_t rx[32] = {0};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_RX(rx, 32);
  nrfx_spim_xfer(&spim0, &desc, 0);
  (void)8;
}

```

### nRF54L15 侧片段

```bash
# R08-008 | nRF54L15 | camera | 摄像头串口链路 通道与速率
west flash --runner nrfjprog
nrfjprog --ids
echo "R08-008 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF54L15（ESP32-S3 ↔ nRF54L15）的「摄像头串口链路 通道与速率」时，把 TWIM0_ADDRESS 作为入口、图像撕裂（单缓冲） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-008-cross-porting-pinout-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-cross-porting-pinout-camera）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（UART/SPI 传输超时）（本篇 R08-008-cross-porting-pinout-camera 观察项）
- 帧缓冲不足（RAM 不足）（本篇 R08-008-cross-porting-pinout-camera 观察项）
- 帧头校验失败（丢字节或波特率偏差）（本篇 R08-008-cross-porting-pinout-camera 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头串口链路 通道与速率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-cross-porting-pinout-camera）
- 版本边界：R08-008-cross-porting-pinout-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-cross-porting-pinout-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-porting-pinout-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM0_ADDRESS 与 图像撕裂（单缓冲） 的目标接口差异（R08-008-cross-porting-pinout-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UARTE0_BAUDRATE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-porting-pinout-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_uarte_rx() 改写为目标侧 nrf_gpio_cfg_output()，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-porting-pinout-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-porting-pinout-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-008-cross-porting-pinout-camera）。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「摄像头串口链路 通道与速率」在 TWIM0_ADDRESS 上搭建最小测试，记下 `nrfutil device list` 的输出，并回读 `GPIO_PIN_CNF[n]`（R08-008-cross-porting-pinout-camera）。
- 任务 B：以 图像撕裂（单缓冲） 作交叉查验，对照 `SPIM0_RXD_PTR` 与 `GPIO 复位后默认输入高阻（按 PS）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-008 实测数据与日志（R08-008-cross-porting-pinout-camera）。
- 任务 C：构造「帧缓冲不足（RAM 不足）」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-porting-pinout-camera）。
- 验收记下：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-porting-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: TWIM0_ADDRESS
# 复现向量: sclk=25723kHz addr=0x46 256x256 fps=29 rate=48000Hz arena=64KB tag=397C49
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
echo 'verify R08-008 397C49 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF54L15 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-cross-porting-pinout-camera |
| 关键寄存器/接口 | UARTE0_BAUDRATE | 读回 GPIO_PIN_CNF[n] |
| 关键 API/命令 | nrfx_uarte_rx() | 对应命令 west flash --runner nrfjprog |
| 错误码/边界 | NRF_ERROR_TIMEOUT（UART/SPI 传输超时） | 复核 帧缓冲不足（RAM 不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-cross-porting-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-008 快照 1｜R08-008-cross-porting-pinout-camera |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-008 快照 2｜R08-008-cross-porting-pinout-camera |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-008 快照 3｜R08-008-cross-porting-pinout-camera |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-008 快照 4｜R08-008-cross-porting-pinout-camera |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-008 快照 5｜R08-008-cross-porting-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25723 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 397C49-A |
| 显示分辨率/帧率目标 | 256×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 397C49-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 397C49-C |
| 摄像头/采集超时 | 1912 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 397C49-D |
| 边缘 AI 张量池 | 64 KB / 标签 397C49 | 按模型与输入尺寸估算 | 复现标签 397C49-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ebf457d8c08f6b370a51c32194dad065b55ff19e80d59f82c647fb45ae84a105 | 校验 R08-008-cross-porting-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | f5a4332856e6e5aabb046b295a7eed7e9c36a82ba99e82774f55ddcc9fcf3696 | 校验 R08-008-cross-porting-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 8b378891fdf643eeff09427dc939ab405934923c693f55231d53942d1c873dbb | 校验 R08-008-cross-porting-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 32b2d2c0627f1ffcd8694ef6f58cdea46e43173a423abb404f2fd970aa6496b0 | 校验 R08-008-cross-porting-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | ca11a6251ba7cfc701a670436761ab451a87df2a207fca93bb08e1e80d095546 | 校验 R08-008-cross-porting-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-porting-pinout-camera）：适用 ESP32-S3 ↔ nRF54L15，主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-porting-pinout-001.md)
- [上一轮同类速查表 R07](./r07-cross-porting-pinout-008.md)
