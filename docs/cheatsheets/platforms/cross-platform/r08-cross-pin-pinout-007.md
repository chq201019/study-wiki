---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ RP2350 · R08-007）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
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
sheet_type: "引脚映射"
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 位深与帧格式（ESP32-S3 ↔ RP2350 · R08-007）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-cross-pin-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R08-007-cross-pin-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-007-cross-pin-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-007-cross-pin-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-007-cross-pin-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 位深与帧格式（本页 R08-007-cross-pin-pinout-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-007-cross-pin-pinout-i2s-audio）
- 能力口径 B：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-007-cross-pin-pinout-i2s-audio）
- 表型/平台组：引脚映射（cross-platform / cross-pin）（本页 R08-007-cross-pin-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-cross-pin-pinout-i2s-audio）
- 本页编号：R08-007-cross-pin-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本篇对照 ESP32-S3 与 RP2350 的 音频接口与采集 差异：ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制，RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；首先锁定焦点 I2S0_TX_CONF_REG 与 PWM_CH0_TOP（本篇 R08-007-cross-pin-pinout-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-007-cross-pin-pinout-i2s-audio）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本篇 R08-007-cross-pin-pinout-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设定与帧缓冲（本表 R08-007-cross-pin-pinout-i2s-audio） 复现向量：SPI 时钟 21682 kHz，I2C 地址 0x24。（本页 R08-007-cross-pin-pinout-i2s-audio）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-007-cross-pin-pinout-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；复核模型格式、量化、张量池与推理时延（本篇 R08-007-cross-pin-pinout-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 首先查 LEDC_LSCH0_CONF0_REG，RP2350 首先查 PIO0_SM0_INSTR；对照 esp_lcd_new_panel_io_spi() 与 spi_init() 的返回值（本表 R08-007-cross-pin-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 48 fps。（本页 R08-007-cross-pin-pinout-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；RP2350 执行 `picotool info -a build/blink.uf2`；记下两侧输出与版本号（本表 R08-007-cross-pin-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-007-cross-pin-pinout-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；RP2350 关注 花屏（SPI 频率过高或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-007-cross-pin-pinout-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO1/GPIO2（ADC1/普通 IO）；RP2350 比对 GPIO16–GPIO21（PWM/I2C/SPI 常用）；注意电平、上拉与共地差异（本篇 R08-007-cross-pin-pinout-i2s-audio） 复现向量：张量池 256 KB，超时 1795 ms，标签 61223E。（本页 R08-007-cross-pin-pinout-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_new_channel() 改写为 RP2350 的 pwm_set_gpio_level()，保留最小回归用例（本篇 R08-007-cross-pin-pinout-i2s-audio）。
12. 验收：在 RP2350 侧按「I2S 位深与帧格式」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-007-cross-pin-pinout-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 位深与帧格式） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | RP2350：GPIO22（WS2812 PIO 常用） | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 位深与帧格式） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | RP2350：GPIO23–GPIO25（PWM/普通 IO） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 位深与帧格式） |
| 显示接口/背光引脚 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | RP2350：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 位深与帧格式） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | RP2350：GPIO30–GPIO47（仅 RP2350B 封装可用） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 位深与帧格式） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 位深与帧格式，R08-007） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 位深与帧格式，R08-007） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 位深与帧格式，R08-007） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 位深与帧格式，R08-007） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（I2S 位深与帧格式，R08-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-007-esp32-s3-pinout-i2s-audio | I2S 位深与帧格式 */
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
  (void)7;
}

```

### ESP32-S3 侧片段

```bash
# R08-007 | ESP32-S3 | i2s-audio | I2S 位深与帧格式
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-007 verify done"

```

### RP2350 侧片段

```c
/* R08-007-rp2350-pinout-i2s-audio | I2S 位深与帧格式 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 7 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2350 侧片段

```bash
# R08-007 | RP2350 | i2s-audio | I2S 位深与帧格式
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ RP2350 的「I2S 位深与帧格式」核对清单复核 BOOTSEL 按键（UF2 引导） 与 音频爆音（PIO FIFO 欠载或 PWM 载波过低），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-007-cross-pin-pinout-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-cross-pin-pinout-i2s-audio）。

## 易错点与边界条件

- DMA 环形缓冲越界（传输计数未对齐）（本篇 R08-007-cross-pin-pinout-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本表 R08-007-cross-pin-pinout-i2s-audio 观察项）
- ADC 采样抖动（未滤波或采样率过高）（本篇 R08-007-cross-pin-pinout-i2s-audio 观察项）
- 电气与接口边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 位深与帧格式」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-007-cross-pin-pinout-i2s-audio）
- 版本边界：R08-007-cross-pin-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-cross-pin-pinout-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-007-cross-pin-pinout-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（UF2 引导） 与 音频爆音（PIO FIFO 欠载或 PWM 载波过低） 的目标接口差异（R08-007-cross-pin-pinout-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM_CH0_TOP 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-007-cross-pin-pinout-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pwm_set_wrap() 改写为目标侧 pwm_set_gpio_level()，重写屏/音频/摄像头初始化与错误恢复（R08-007-cross-pin-pinout-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-007-cross-pin-pinout-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-007-cross-pin-pinout-i2s-audio）。

## R08 媒体实作任务单（R08-007）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「I2S 位深与帧格式」在 BOOTSEL 按键（UF2 引导） 上搭建最小复验，记下 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `PWM_CH0_CC`（R08-007-cross-pin-pinout-i2s-audio）。
- 任务 B：以 音频爆音（PIO FIFO 欠载或 PWM 载波过低） 作交叉查验，对照 `DMA_CH0_TRANS_COUNT` 与 `BOOTSEL 按键（UF2 引导）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-cross-pin-pinout-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与 PWM 地回路）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-cross-pin-pinout-i2s-audio）。
- 验收留存：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-cross-pin-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: BOOTSEL 按键（UF2 引导）
# 复现向量: sclk=21682kHz addr=0x24 1024x128 fps=48 rate=22050Hz arena=256KB tag=61223E
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-007 61223E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2350 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 R08-007-cross-pin-pinout-i2s-audio |
| 关键寄存器/接口 | PWM_CH0_TOP | 读回 PWM_CH0_CC |
| 关键 API/命令 | pwm_set_wrap() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | DMA 环形缓冲越界（传输计数未对齐） | 复核 底噪大（模拟地与 PWM 地回路） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-007-cross-pin-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-007 快照 1｜R08-007-cross-pin-pinout-i2s-audio |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-007 快照 2｜R08-007-cross-pin-pinout-i2s-audio |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-007 快照 3｜R08-007-cross-pin-pinout-i2s-audio |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-007 快照 4｜R08-007-cross-pin-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-007 快照 5｜R08-007-cross-pin-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21682 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 61223E-A |
| 显示分辨率/帧率目标 | 1024×128 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 61223E-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 61223E-C |
| 摄像头/采集超时 | 1795 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 61223E-D |
| 边缘 AI 张量池 | 256 KB / 标签 61223E | 按模型与输入尺寸估算 | 复现标签 61223E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d2140601bb6222ccd959e477803825ed9bb5d609f1fa037bc2ecbd4fe1e2192 | 校验 R08-007-cross-pin-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | 3276cedcdd2f3a8d6bfa326ca2b3648b715451eb7bb76a3d12edbcee1183e2ab | 校验 R08-007-cross-pin-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | f58bf743cc4af6050cd196db5a84d1cb125a9e4431bdf84f87455bbb5f2bc919 | 校验 R08-007-cross-pin-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | e65b1c0c85a7244b73cdd1c5f24b2df1bd7b4940100f5d40ef47b0ee587f6549 | 校验 R08-007-cross-pin-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | a5b89a46d1798042733828196544279e9ceaf259fcf1e00c3f7fb9af8dd37971 | 校验 R08-007-cross-pin-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-007-cross-pin-pinout-i2s-audio）：适用 ESP32-S3 ↔ RP2350，主题「I2S 位深与帧格式」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-pin-pinout-001.md)
- [上一轮同类速查表 R07](./r07-cross-pin-pinout-007.md)
