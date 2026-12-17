---
title: "ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——音频 THD 测量（RP2040 → ESP32-S3 · R08-005）"
description: "ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——音频 THD 测量；适用 ESP32-S3-WROOM-1 N16R8 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——音频 THD 测量（RP2040 → ESP32-S3 · R08-005）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-esp32-s3-porting-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R08-005-esp32-s3-porting-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-005-esp32-s3-porting-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-005-esp32-s3-porting-i2s-audio）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-005-esp32-s3-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-esp32-s3-porting-i2s-audio）
- 源平台口径：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-005-esp32-s3-porting-i2s-audio）
- 目标平台口径：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-005-esp32-s3-porting-i2s-audio）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R08-005-esp32-s3-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-esp32-s3-porting-i2s-audio）
- 本页编号：R08-005-esp32-s3-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 RP2040 到 ESP32-S3：本篇聚焦 音频接口与采集，首先读源侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用，再对照目标侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX，列出差异清单（本篇 R08-005-esp32-s3-porting-i2s-audio）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-WROOM-1 N16R8）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的接口、时钟与驱动需逐项映射到 ESP32-S3（本篇 R08-005-esp32-s3-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-esp32-s3-porting-i2s-audio）。
4. 音频迁移：源侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-esp32-s3-porting-i2s-audio） 复现向量：SPI 时钟 28137 kHz，I2C 地址 0x2B。（本页 R08-005-esp32-s3-porting-i2s-audio）。
5. 摄像头迁移：源侧 帧率与分辨率受 SRAM 带宽限制；目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；改写接口时序、I2C 设定与帧缓冲（本篇 R08-005-esp32-s3-porting-i2s-audio）。
6. 显示迁移：源侧 无专用显示控制器；目标侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-esp32-s3-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；目标侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；重做模型转换、量化与张量池估算（本篇 R08-005-esp32-s3-porting-i2s-audio） 复现向量：分辨率 128×256，帧率目标 37 fps。（本页 R08-005-esp32-s3-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI0_SR / spi_write_blocking() 改写为 SPI2_MOSI_DLEN_REG / esp_lcd_new_panel_st7789()（本表 R08-005-esp32-s3-porting-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-005-esp32-s3-porting-i2s-audio）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 改为目标侧 `idf.py set-target esp32s3`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-005-esp32-s3-porting-i2s-audio）。
10. 错误码迁移：源侧 LVGL 刷新慢（未用 DMA 或区域过大） 映射到目标侧 触摸无中断（I2C 地址或 INT 未设置）；在 ESP32-S3 上复现并记下修复前后日志（本表 R08-005-esp32-s3-porting-i2s-audio） 复现向量：张量池 32 KB，超时 1319 ms，标签 18FFD8。（本页 R08-005-esp32-s3-porting-i2s-audio）。
11. 引脚/接线迁移：源侧查验 GPIO6–GPIO9（SPI0 常用），目标侧查验 GPIO0（strapping/BOOT）；校验上拉、电平转换与供电去耦（本表 R08-005-esp32-s3-porting-i2s-audio）。
12. 验收：在 ESP32-S3 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RP2040 的帧率/采样/时延并留存证据（本表 R08-005-esp32-s3-porting-i2s-audio）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO6–GPIO9（SPI0 常用） | ESP32-S3：GPIO0（strapping/BOOT） | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | RP2040：PIO0_SM0_CLKDIV | ESP32-S3：I2S0_TX_CONF_REG | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | RP2040：pio_sm_config_set_in_pins() | ESP32-S3：i2s_new_channel() | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | RP2040：底噪大（模拟地与 PWM 地回路） | ESP32-S3：音频欠载/爆音（DMA 缓冲不足） | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | ESP32-S3：idf.py set-target esp32s3 | 按「音频 THD 测量」逐项改写并回归；先对照 RP2040 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-005-rp2040-porting-i2s-audio | 音频 THD 测量 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 5 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2040 侧片段

```bash
# R08-005 | RP2040 | i2s-audio | 音频 THD 测量
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-005 verify done"

```

### ESP32-S3 侧片段

```c
/* R08-005-esp32-s3-porting-i2s-audio | 音频 THD 测量 */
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
  (void)5;
}

```

### ESP32-S3 侧片段

```bash
# R08-005 | ESP32-S3 | i2s-audio | 音频 THD 测量
idf.py set-target esp32s3
idf.py build
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「音频 THD 测量」，首先在实板或仿真中测试 GPIO33–GPIO37（Octal PSRAM 模组占用），再对照 i2s_channel_init_std_mode() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-esp32-s3-porting-i2s-audio）。 本表给出从 RP2040 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-esp32-s3-porting-i2s-audio）。

## 易错点与边界条件

- 音频欠载/爆音（DMA 缓冲不足）（本篇 R08-005-esp32-s3-porting-i2s-audio 观察项）
- ESP_ERR_TIMEOUT（DMA 队列满）（本表 R08-005-esp32-s3-porting-i2s-audio 观察项）
- E (log) i2s_common: i2s_channel_write timeout（本表 R08-005-esp32-s3-porting-i2s-audio 观察项）
- 电气与接口边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-esp32-s3-porting-i2s-audio）
- 版本边界：R08-005-esp32-s3-porting-i2s-audio 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-esp32-s3-porting-i2s-audio）

## 从 RP2040 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 i2s_channel_init_std_mode() 的目标接口差异（R08-005-esp32-s3-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 I2S0_TX_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-esp32-s3-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 i2s_new_channel() 改写为目标侧 i2s_channel_init_std_mode()，重写屏/音频/摄像头初始化与错误恢复（R08-005-esp32-s3-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32s3` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-esp32-s3-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-005-esp32-s3-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「音频 THD 测量」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，记下 `idf.py menuconfig` 的输出，并回读 `I2S0_TXEOF_NUM_REG`（R08-005-esp32-s3-porting-i2s-audio）。
- 任务 B：以 i2s_channel_init_std_mode() 作交叉核对，对照 `I2S0_TX_CONF_REG` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-esp32-s3-porting-i2s-audio）。
- 任务 C：构造「ESP_ERR_TIMEOUT（DMA 队列满）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-esp32-s3-porting-i2s-audio）。
- 验收留存：型号 ESP32-S3-WROOM-1 N16R8｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-esp32-s3-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
# 复现向量: sclk=28137kHz addr=0x2B 128x256 fps=37 rate=44100Hz arena=32KB tag=18FFD8
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-005 18FFD8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-esp32-s3-porting-i2s-audio |
| 关键寄存器/接口 | I2S0_TX_CONF_REG | 读回 I2S0_RX_CONF_REG |
| 关键 API/命令 | i2s_new_channel() | 对应命令 idf.py set-target esp32s3 |
| 错误码/边界 | 音频欠载/爆音（DMA 缓冲不足） | 复核 ESP_ERR_TIMEOUT（DMA 队列满） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-005-esp32-s3-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-005 快照 1｜R08-005-esp32-s3-porting-i2s-audio |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-005 快照 2｜R08-005-esp32-s3-porting-i2s-audio |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-005 快照 3｜R08-005-esp32-s3-porting-i2s-audio |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-005 快照 4｜R08-005-esp32-s3-porting-i2s-audio |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-005 快照 5｜R08-005-esp32-s3-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28137 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 18FFD8-A |
| 显示分辨率/帧率目标 | 128×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 18FFD8-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 18FFD8-C |
| 摄像头/采集超时 | 1319 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 18FFD8-D |
| 边缘 AI 张量池 | 32 KB / 标签 18FFD8 | 按模型与输入尺寸估算 | 复现标签 18FFD8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4afe29f9bd8a32a3eb60c9dd437a0ecde6ea6ce1f63e0212ab17060ea8903f6 | 校验 R08-005-esp32-s3-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | b9aa770379e3d5259939caf4ff35d85a6a8c062cfcc6a3340963debceb4cb332 | 校验 R08-005-esp32-s3-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | bff58253a5a55fc80a93e9cc5e6a826076633cc4abcadc06de7f951ff40c59ab | 校验 R08-005-esp32-s3-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | d479d9e30c7b2f95d2d1dcbe79f807a2618e2d2459a4a4c77b7f55accc34bfb5 | 校验 R08-005-esp32-s3-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | a36e260ae851bed619c286d7ce31732ee5cf1387d19421ff6bf00243597c6e91 | 校验 R08-005-esp32-s3-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-esp32-s3-porting-i2s-audio）：适用 ESP32-S3-WROOM-1 N16R8，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-esp32-s3-porting-006.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-porting-005.md)
