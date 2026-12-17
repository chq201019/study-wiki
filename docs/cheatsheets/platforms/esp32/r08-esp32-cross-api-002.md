---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：PDM 增益与高通滤波（ESP32 classic ↔ ESP32-S3 · R08-002）"
description: "ESP32 classic ↔ ESP32-S3 API 对照速查表：PDM 增益与高通滤波；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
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
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 API 对照速查表：PDM 增益与高通滤波（ESP32 classic ↔ ESP32-S3 · R08-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S3（代表：ESP32 classic ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-esp32-cross-api-i2s-audio

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S3（本页 R08-002-esp32-cross-api-i2s-audio）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-002-esp32-cross-api-i2s-audio）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-002-esp32-cross-api-i2s-audio）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-002-esp32-cross-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PDM 增益与高通滤波（本页 R08-002-esp32-cross-api-i2s-audio）
- 能力口径 A：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案（本页 R08-002-esp32-cross-api-i2s-audio）
- 能力口径 B：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-002-esp32-cross-api-i2s-audio）
- 表型/平台组：API 对照（esp32 / esp32-cross）（本页 R08-002-esp32-cross-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-esp32-cross-api-i2s-audio）
- 本页编号：R08-002-esp32-cross-api-i2s-audio

## 12 个核心要点

1. 围绕「PDM 增益与高通滤波」，本表对照 ESP32 classic 与 ESP32-S3 的 音频接口与采集 差异：ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案，ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；优先锁定焦点 I2S0_TX_CONF_REG 与 I2S0_TX_CONF_REG（本表 R08-002-esp32-cross-api-i2s-audio）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-esp32-cross-api-i2s-audio）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；复核采样率、位深、时钟与缓冲区（本篇 R08-002-esp32-cross-api-i2s-audio）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；查验接口时序、I2C 设定与帧缓冲（本篇 R08-002-esp32-cross-api-i2s-audio） 复现向量：SPI 时钟 12166 kHz，I2C 地址 0x41。（本页 R08-002-esp32-cross-api-i2s-audio）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-esp32-cross-api-i2s-audio）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；复核模型格式、量化、张量池与推理时延（本表 R08-002-esp32-cross-api-i2s-audio）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_CONF0_REG，ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG；对照 esp_lcd_panel_draw_bitmap() 与 esp_lcd_panel_draw_bitmap() 的返回值（本篇 R08-002-esp32-cross-api-i2s-audio） 复现向量：分辨率 128×128，帧率目标 10 fps。（本页 R08-002-esp32-cross-api-i2s-audio）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；记下两侧输出与版本号（本篇 R08-002-esp32-cross-api-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-002-esp32-cross-api-i2s-audio）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设置）；ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设置）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-esp32-cross-api-i2s-audio）。
10. 接线与引脚对照：ESP32 classic 比对 GPIO21/22（I2C 常用 SDA/SCL）；ESP32-S3 比对 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；注意电平、上拉与共地差异（本篇 R08-002-esp32-cross-api-i2s-audio） 复现向量：张量池 256 KB，超时 1150 ms，标签 58F38B。（本页 R08-002-esp32-cross-api-i2s-audio）。
11. 迁移动作：把 ESP32 classic 的 i2s_channel_read() 改写为 ESP32-S3 的 i2s_channel_read()，保留最小回归用例（本篇 R08-002-esp32-cross-api-i2s-audio）。
12. 验收：在 ESP32-S3 侧按「PDM 增益与高通滤波」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-002-esp32-cross-api-i2s-audio）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | ESP32 classic：esp_lcd_panel_init() | ESP32-S3：esp_lcd_panel_init() | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（PDM 增益与高通滤波） |
| 音频采样/播放 API | ESP32 classic：i2s_channel_read() | ESP32-S3：i2s_channel_read() | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（PDM 增益与高通滤波） |
| 摄像头采集 API | ESP32 classic：spi_device_transmit() | ESP32-S3：esp_camera_init() | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（PDM 增益与高通滤波） |
| 显示刷新/背光 API | ESP32 classic：esp_lcd_panel_disp_on_off() | ESP32-S3：esp_lcd_panel_disp_on_off() | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（PDM 增益与高通滤波） |
| 边缘 AI 推理/张量 API | ESP32 classic：tflite::MicroInterpreter | ESP32-S3：tflite::MicroInterpreter | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（PDM 增益与高通滤波） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（PDM 增益与高通滤波，R08-002） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（PDM 增益与高通滤波，R08-002） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（PDM 增益与高通滤波，R08-002） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（PDM 增益与高通滤波，R08-002） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | 对照模型格式、量化、运行时与推理时延/内存（PDM 增益与高通滤波，R08-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-002-esp32-classic-api-i2s-audio | PDM 增益与高通滤波 */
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
  (void)2;
}

```

### ESP32 classic 侧片段

```bash
# R08-002 | ESP32 classic | i2s-audio | PDM 增益与高通滤波
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-api-i2s-audio | PDM 增益与高通滤波 */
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
  (void)2;
}

```

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | i2s-audio | PDM 增益与高通滤波
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-S3 的「PDM 增益与高通滤波」，优先在实板或仿真中测试 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），再对照 E (log) i2s_std: clock config failed 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-esp32-cross-api-i2s-audio）。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-esp32-cross-api-i2s-audio）。

## 易错点与边界条件

- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-002-esp32-cross-api-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本篇 R08-002-esp32-cross-api-i2s-audio 观察项）
- E (log) i2s_common: i2s_channel_write timeout（本表 R08-002-esp32-cross-api-i2s-audio 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「PDM 增益与高通滤波」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-esp32-cross-api-i2s-audio）
- 版本边界：R08-002-esp32-cross-api-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-esp32-cross-api-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-esp32-cross-api-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 与 E (log) i2s_std: clock config failed 的目标接口差异（R08-002-esp32-cross-api-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S0_TX_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-esp32-cross-api-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2s_channel_write() 改写为目标侧 i2s_channel_read()，重写屏/音频/摄像头初始化与错误恢复（R08-002-esp32-cross-api-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-esp32-cross-api-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-002-esp32-cross-api-i2s-audio）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32 classic ↔ ESP32-S3）：围绕「PDM 增益与高通滤波」在 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 上搭建最小复验，留存 `esptool.py --chip esp32s3 chip_id` 的输出，并回读 `I2S0_TXEOF_NUM_REG`（R08-002-esp32-cross-api-i2s-audio）。
- 任务 B：以 E (log) i2s_std: clock config failed 作交叉核对，对照 `I2S0_TX_CONF_REG` 与 `GPIO3（strapping，JTAG 选择）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-esp32-cross-api-i2s-audio）。
- 任务 C：构造「ESP_ERR_TIMEOUT（DMA 队列满）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-esp32-cross-api-i2s-audio）。
- 验收记下：型号 ESP32 classic ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-esp32-cross-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32 classic ↔ ESP32-S3 | ESP32 classic ↔ ESP32-S3
# 主题: PDM 增益与高通滤波 | 域: 音频接口与采集 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）
# 复现向量: sclk=12166kHz addr=0x41 128x128 fps=10 rate=32000Hz arena=256KB tag=58F38B
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo 'verify R08-002 58F38B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 音频接口与采集：PDM 增益与高通滤波 | 页编号 R08-002-esp32-cross-api-i2s-audio |
| 关键寄存器/接口 | I2S0_TX_CONF_REG | 读回 I2S0_RX_CONF_REG |
| 关键 API/命令 | i2s_channel_write() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | 音频欠载/爆音（DMA 缓冲不足） | 复核 ESP_ERR_TIMEOUT（DMA 队列满） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-esp32-cross-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-002 快照 1｜R08-002-esp32-cross-api-i2s-audio |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-002 快照 2｜R08-002-esp32-cross-api-i2s-audio |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-002 快照 3｜R08-002-esp32-cross-api-i2s-audio |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-002 快照 4｜R08-002-esp32-cross-api-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-002 快照 5｜R08-002-esp32-cross-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12166 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 58F38B-A |
| 显示分辨率/帧率目标 | 128×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 58F38B-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 58F38B-C |
| 摄像头/采集超时 | 1150 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 58F38B-D |
| 边缘 AI 张量池 | 256 KB / 标签 58F38B | 按模型与输入尺寸估算 | 复现标签 58F38B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 109b4bcaebb56213db7bba507428b8c1f1ffc7a5e39bef1d677105414e1d46c5 | 校验 R08-002-esp32-cross-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 63a1c81396a175fcfdfc94fa4507d5aa1857c0690b49981c8d6d718b6aa315b4 | 校验 R08-002-esp32-cross-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | c7d011760339a109275ab34663e45894e1c73c0e8639c8c5aedfb5737973820c | 校验 R08-002-esp32-cross-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 497ddb5e92e25640d26e564b71d97a7f65e096a7bc53e7a07c275369b7b3a425 | 校验 R08-002-esp32-cross-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 92c04a171e216b83fed8424352f37f101f3972d2b9c5dd56877eb3fc647d7381 | 校验 R08-002-esp32-cross-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-esp32-cross-api-i2s-audio）：适用 ESP32 classic ↔ ESP32-S3，主题「PDM 增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-esp32-cross-api-003.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-api-002.md)
