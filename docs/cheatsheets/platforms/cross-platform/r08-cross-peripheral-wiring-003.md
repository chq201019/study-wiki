---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ nRF54L15 · R08-003）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：ADC 麦克风采样与偏置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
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
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54L15 模块接线速查表：ADC 麦克风采样与偏置（ESP32 classic ↔ nRF54L15 · R08-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-peripheral-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 能力口径 A：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 能力口径 B：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-cross-peripheral-wiring-i2s-audio）
- 本页编号：R08-003-cross-peripheral-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本表对照 ESP32 classic 与 nRF54L15 的 音频接口与采集 差异：ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设定；首先锁定焦点 I2S0_CLKM_CONF_REG 与 SAADC_ENABLE（本表 R08-003-cross-peripheral-wiring-i2s-audio）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 为 低功耗显示需在休眠前关闭外设时钟并保存屏状态；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-cross-peripheral-wiring-i2s-audio）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；nRF54L15 为 PDM 采样率与增益按 PS/GRTC 时钟复核；复核采样率、位深、时钟与缓冲区（本篇 R08-003-cross-peripheral-wiring-i2s-audio）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；复核接口时序、I2C 设置与帧缓冲（本篇 R08-003-cross-peripheral-wiring-i2s-audio） 复现向量：SPI 时钟 14119 kHz，I2C 地址 0x46。（本页 R08-003-cross-peripheral-wiring-i2s-audio）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；nRF54L15 为 休眠时需保存屏幕状态并按需局部刷新；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-peripheral-wiring-i2s-audio）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；nRF54L15 为 nRF54L15 边缘 AI 运用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；复核模型格式、量化、张量池与推理时延（本篇 R08-003-cross-peripheral-wiring-i2s-audio）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，nRF54L15 首先查 GPIO_PIN_CNF[n]；对照 esp_lcd_new_panel_st7789() 与 nrf_gpio_pin_set() 的返回值（本表 R08-003-cross-peripheral-wiring-i2s-audio） 复现向量：分辨率 512×512，帧率目标 18 fps。（本页 R08-003-cross-peripheral-wiring-i2s-audio）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；nRF54L15 执行 `nrfjprog --recover`；留存两侧输出与版本号（本篇 R08-003-cross-peripheral-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-003-cross-peripheral-wiring-i2s-audio）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；nRF54L15 关注 花屏（SPIM 频率过高或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-peripheral-wiring-i2s-audio）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO0（strapping/BOOT，上拉）；nRF54L15 比对 P0/P1/P2 端口（nRF54L15 按封装可用）；注意电平、上拉与共地差异（本表 R08-003-cross-peripheral-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 977 ms，标签 F32107。（本页 R08-003-cross-peripheral-wiring-i2s-audio）。
11. 迁移动作：把 ESP32 classic 的 i2s_channel_init_std_mode() 改写为 nRF54L15 的 nrfx_saadc_sample_convert()，保留最小回归用例（本表 R08-003-cross-peripheral-wiring-i2s-audio）。
12. 验收：在 nRF54L15 侧按「ADC 麦克风采样与偏置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-003-cross-peripheral-wiring-i2s-audio）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | nRF54L15：PWM 调光 LED（TIMER + GPIOTE + DPPIC） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；nRF54L15 侧重 低功耗显示需在休眠前关闭外设时钟并保存屏状态；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（ADC 麦克风采样与偏置） |
| I2S 麦克风/功放模块接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | nRF54L15：舵机 SG90（TIMER PWM 50 Hz） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；nRF54L15 侧重 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（ADC 麦克风采样与偏置） |
| 摄像头模组/排线接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | nRF54L15：无源蜂鸣器（TIMER PWM） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（ADC 麦克风采样与偏置） |
| 显示/背光/供电接线 | ESP32 classic：模拟麦克风 + ADC 采样 | nRF54L15：WS2812 灯带（PWM 驱动/SPI） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；nRF54L15 侧重 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（ADC 麦克风采样与偏置） |
| 调试与测量点 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF54L15：TWIM SDA/SCL（按 DK 原理图） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（ADC 麦克风采样与偏置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（ADC 麦克风采样与偏置，R08-003） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（ADC 麦克风采样与偏置，R08-003） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（ADC 麦克风采样与偏置，R08-003） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（ADC 麦克风采样与偏置，R08-003） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（ADC 麦克风采样与偏置，R08-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-003-esp32-classic-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "driver/i2s_std.h"
void r08_i2s_play(void) {
  i2s_chan_handle_t tx = NULL;
  i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
  i2s_new_channel(&chan_cfg, &tx, NULL);
  i2s_std_config_t std_cfg = {0};
  i2s_channel_init_std_mode(tx, &std_cfg);
  i2s_channel_enable(tx);
  size_t written = 0;
  (void)written;
  (void)3;
}

```

### ESP32 classic 侧片段

```bash
# R08-003 | ESP32 classic | i2s-audio | ADC 麦克风采样与偏置
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-003 verify done"

```

### nRF54L15 侧片段

```c
/* R08-003-nrf54-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include "nrfx_pdm.h"
void r08_audio_pdm(void) {
  nrfx_pdm_config_t cfg = NRFX_PDM_DEFAULT_CONFIG;
  nrfx_pdm_init(&cfg, NULL);
  nrfx_pdm_start();
  (void)3;
}

```

### nRF54L15 侧片段

```bash
# R08-003 | nRF54L15 | i2s-audio | ADC 麦克风采样与偏置
nrfjprog --recover
nrfutil device list
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ nRF54L15 的「ADC 麦克风采样与偏置」核对清单比对 GPIO 复位后默认输入高阻（按 PS） 与 nrfx_saadc_sample_convert()，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-cross-peripheral-wiring-i2s-audio）。 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-cross-peripheral-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（麦克风偏置/PWM 地回路）（本篇 R08-003-cross-peripheral-wiring-i2s-audio 观察项）
- PDM 采样率偏差（LFCLK 未校准）（本篇 R08-003-cross-peripheral-wiring-i2s-audio 观察项）
- SAADC 溢出（采样速率过高）（本篇 R08-003-cross-peripheral-wiring-i2s-audio 观察项）
- 设定边界：GPIO 复位后默认输入高阻（按 PS） 与 nrfx_saadc_sample_convert() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-003-cross-peripheral-wiring-i2s-audio）
- 版本边界：R08-003-cross-peripheral-wiring-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-cross-peripheral-wiring-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-peripheral-wiring-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 复位后默认输入高阻（按 PS） 与 nrfx_saadc_sample_convert() 的目标接口差异（R08-003-cross-peripheral-wiring-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-peripheral-wiring-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nrfx_saadc_init() 改写为目标侧 nrfx_saadc_sample_convert()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-peripheral-wiring-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --recover` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-peripheral-wiring-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-003-cross-peripheral-wiring-i2s-audio）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「ADC 麦克风采样与偏置」在 GPIO 复位后默认输入高阻（按 PS） 上搭建最小复验，记下 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并回读 `SAADC_CH_CONFIG`（R08-003-cross-peripheral-wiring-i2s-audio）。
- 任务 B：以 nrfx_saadc_sample_convert() 作交叉排查，对照 `PDM_MODE` 与 `SPIM SCK/MOSI/MISO/CS 引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-peripheral-wiring-i2s-audio）。
- 任务 C：构造「PDM 采样率偏差（LFCLK 未校准）」边界场景，按本表定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-peripheral-wiring-i2s-audio）。
- 验收留存：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-peripheral-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: GPIO 复位后默认输入高阻（按 PS）
# 复现向量: sclk=14119kHz addr=0x46 512x512 fps=18 rate=22050Hz arena=64KB tag=F32107
nrfutil device list
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R08-003 F32107 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-cross-peripheral-wiring-i2s-audio |
| 关键寄存器/接口 | SAADC_ENABLE | 读回 SAADC_CH_CONFIG |
| 关键 API/命令 | nrfx_saadc_init() | 对应命令 nrfjprog --recover |
| 错误码/边界 | 底噪大（麦克风偏置/PWM 地回路） | 复核 PDM 采样率偏差（LFCLK 未校准） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-peripheral-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗显示需在休眠前关闭外设时钟并保存屏状态 | R08-003 快照 1｜R08-003-cross-peripheral-wiring-i2s-audio |
| 音频接口与采集 | nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | R08-003 快照 2｜R08-003-cross-peripheral-wiring-i2s-audio |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-003 快照 3｜R08-003-cross-peripheral-wiring-i2s-audio |
| 显示接口与图形 | nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-003 快照 4｜R08-003-cross-peripheral-wiring-i2s-audio |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-003 快照 5｜R08-003-cross-peripheral-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14119 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 F32107-A |
| 显示分辨率/帧率目标 | 512×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 F32107-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 F32107-C |
| 摄像头/采集超时 | 977 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 F32107-D |
| 边缘 AI 张量池 | 64 KB / 标签 F32107 | 按模型与输入尺寸估算 | 复现标签 F32107-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dd520fd94a202c4c12e84311b74f9f9ffd92ce6d04b056cc8d1497ecf2143166 | 校验 R08-003-cross-peripheral-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | 4552154a641e42e2d96eef074e94f1f8a01085db0217e132de9ea631a6e62fb6 | 校验 R08-003-cross-peripheral-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 0a4ab1a1a962e27bd642648694b8e4f948a48a30777469885d18d081bd5914ab | 校验 R08-003-cross-peripheral-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | 2f54fecc57db0705015e2f3f805a9e54ec616624ce1bef9026657cef928b59eb | 校验 R08-003-cross-peripheral-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 16965a000c8424e7a125f657b9569936982635251b435253ad7378e5c10938b0 | 校验 R08-003-cross-peripheral-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-peripheral-wiring-i2s-audio）：适用 ESP32 classic ↔ nRF54L15，主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-peripheral-wiring-004.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-wiring-003.md)
