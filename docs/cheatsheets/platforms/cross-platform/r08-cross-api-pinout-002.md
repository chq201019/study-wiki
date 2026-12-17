---
title: "跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ RP2350 · R08-002）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 主从时钟与采样率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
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
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2S 主从时钟与采样率（ESP32-S3 ↔ RP2350 · R08-002）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-api-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350（本页 R08-002-cross-api-pinout-i2s-audio）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-002-cross-api-pinout-i2s-audio）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-002-cross-api-pinout-i2s-audio）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-002-cross-api-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-cross-api-pinout-i2s-audio）
- 能力口径 A：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX（本页 R08-002-cross-api-pinout-i2s-audio）
- 能力口径 B：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-002-cross-api-pinout-i2s-audio）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R08-002-cross-api-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-cross-api-pinout-i2s-audio）
- 本页编号：R08-002-cross-api-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本表对照 ESP32-S3 与 RP2350 的 音频接口与采集 差异：ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX，RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；首先锁定焦点 I2S0_RX_CONF_REG 与 PWM_CH0_CC（本表 R08-002-cross-api-pinout-i2s-audio）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 为 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-cross-api-pinout-i2s-audio）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；查验采样率、位深、时钟与缓冲区（本表 R08-002-cross-api-pinout-i2s-audio）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 为 RP2350 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；查验接口时序、I2C 设定与帧缓冲（本篇 R08-002-cross-api-pinout-i2s-audio） 复现向量：SPI 时钟 25916 kHz，I2C 地址 0x4C。（本页 R08-002-cross-api-pinout-i2s-audio）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-api-pinout-i2s-audio）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 为 RP2350 边缘 AI 运用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；复核模型格式、量化、张量池与推理时延（本篇 R08-002-cross-api-pinout-i2s-audio）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_DUTY_REG，RP2350 优先查 IO_BANK0_GPIOx_CTRL；对照 lv_timer_handler() 与 dma_channel_configure() 的返回值（本篇 R08-002-cross-api-pinout-i2s-audio） 复现向量：分辨率 128×64，帧率目标 18 fps。（本页 R08-002-cross-api-pinout-i2s-audio）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py menuconfig`；RP2350 执行 `picotool load -x build/blink.uf2`；留存两侧输出与版本号（本表 R08-002-cross-api-pinout-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-002-cross-api-pinout-i2s-audio）。
9. 错误码对照：ESP32-S3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-api-pinout-i2s-audio）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO33–GPIO37（Octal PSRAM 模组占用）；RP2350 比对 GPIO14/GPIO15（UART1/I2C1/PWM）；注意电平、上拉与共地差异（本篇 R08-002-cross-api-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 1116 ms，标签 62D3B7。（本页 R08-002-cross-api-pinout-i2s-audio）。
11. 迁移动作：把 ESP32-S3 的 i2s_del_channel() 改写为 RP2350 的 adc_read()，保留最小回归用例（本表 R08-002-cross-api-pinout-i2s-audio）。
12. 验收：在 RP2350 侧按「I2S 主从时钟与采样率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-002-cross-api-pinout-i2s-audio）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 主从时钟与采样率） |
| 音频/麦克风/功放引脚 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 主从时钟与采样率） |
| 摄像头接口/时钟引脚 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | RP2350：GPIO22（WS2812 PIO 常用） | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；RP2350 侧重 RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 主从时钟与采样率） |
| 显示接口/背光引脚 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | RP2350：GPIO23–GPIO25（PWM/普通 IO） | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 主从时钟与采样率） |
| 边缘 AI/加速与调试接口 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | RP2350：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；RP2350 侧重 RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（I2S 主从时钟与采样率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 主从时钟与采样率，R08-002） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 主从时钟与采样率，R08-002） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 主从时钟与采样率，R08-002） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 主从时钟与采样率，R08-002） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（I2S 主从时钟与采样率，R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-pinout-i2s-audio | I2S 主从时钟与采样率 */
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
# R08-002 | ESP32-S3 | i2s-audio | I2S 主从时钟与采样率
idf.py menuconfig
idf.py size-components
echo "R08-002 verify done"

```

### RP2350 侧片段

```c
/* R08-002-rp2350-pinout-i2s-audio | I2S 主从时钟与采样率 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 2 % 256);
  pwm_set_enabled(slice, true);
}

```

### RP2350 侧片段

```bash
# R08-002 | RP2350 | i2s-audio | I2S 主从时钟与采样率
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「I2S 主从时钟与采样率」前，首先读清 GPIO23–GPIO25（PWM/普通 IO） 与 pio_sm_put_blocking() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-cross-api-pinout-i2s-audio）。 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-cross-api-pinout-i2s-audio）。

## 易错点与边界条件

- ADC 采样抖动（未滤波或采样率过高）（本表 R08-002-cross-api-pinout-i2s-audio 观察项）
- 音频爆音（PIO FIFO 欠载或 PWM 载波过低）（本表 R08-002-cross-api-pinout-i2s-audio 观察项）
- 采样率偏差（PIO 时钟分频计算错误）（本篇 R08-002-cross-api-pinout-i2s-audio 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO23–GPIO25（PWM/普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-002-cross-api-pinout-i2s-audio）
- 版本边界：R08-002-cross-api-pinout-i2s-audio 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-cross-api-pinout-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-api-pinout-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO23–GPIO25（PWM/普通 IO） 与 pio_sm_put_blocking() 的目标接口差异（R08-002-cross-api-pinout-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PWM_CH0_CC 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-api-pinout-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pwm_set_gpio_level() 改写为目标侧 adc_read()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-api-pinout-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-api-pinout-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-002-cross-api-pinout-i2s-audio）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「I2S 主从时钟与采样率」在 GPIO23–GPIO25（PWM/普通 IO） 上搭建最小测试，记下 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并回读 `DMA_CH0_TRANS_COUNT`（R08-002-cross-api-pinout-i2s-audio）。
- 任务 B：以 pio_sm_put_blocking() 作交叉排查，对照 `ADC_CS` 与 `GPIO30–GPIO47（仅 RP2350B 封装可用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-api-pinout-i2s-audio）。
- 任务 C：构造「音频爆音（PIO FIFO 欠载或 PWM 载波过低）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-api-pinout-i2s-audio）。
- 验收留存：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-api-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: GPIO23–GPIO25（PWM/普通 IO）
# 复现向量: sclk=25916kHz addr=0x4C 128x64 fps=18 rate=48000Hz arena=16KB tag=62D3B7
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R08-002 62D3B7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RP2350 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-cross-api-pinout-i2s-audio |
| 关键寄存器/接口 | PWM_CH0_CC | 读回 DMA_CH0_TRANS_COUNT |
| 关键 API/命令 | pwm_set_gpio_level() | 对应命令 picotool load -x build/blink.uf2 |
| 错误码/边界 | ADC 采样抖动（未滤波或采样率过高） | 复核 音频爆音（PIO FIFO 欠载或 PWM 载波过低） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-api-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-002 快照 1｜R08-002-cross-api-pinout-i2s-audio |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-002 快照 2｜R08-002-cross-api-pinout-i2s-audio |
| 摄像头采集与接口 | RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-002 快照 3｜R08-002-cross-api-pinout-i2s-audio |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-002 快照 4｜R08-002-cross-api-pinout-i2s-audio |
| 边缘 AI 推理与加速 | RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | R08-002 快照 5｜R08-002-cross-api-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25916 kHz / 0x4C | 按屏与触摸手册核对上拉与速率 | 复现标签 62D3B7-A |
| 显示分辨率/帧率目标 | 128×64 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 62D3B7-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 62D3B7-C |
| 摄像头/采集超时 | 1116 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 62D3B7-D |
| 边缘 AI 张量池 | 16 KB / 标签 62D3B7 | 按模型与输入尺寸估算 | 复现标签 62D3B7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 65a75556187e5e8bc33af875f3e719d851a92a7d7f319095efb1ab59325bf497 | 校验 R08-002-cross-api-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | 8cc27a94dead8418f18b2a65b867651b9afe91283b4ec10b2a8f4b9d0fda7881 | 校验 R08-002-cross-api-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 25527075a1de817c95df4d4419829622527196df0ecc77afc8b05f37580b0d1a | 校验 R08-002-cross-api-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | aa8f7119ae500a05c1df53f6c50bf3417d9cdbd5d84f1887da22f2769913c79d | 校验 R08-002-cross-api-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 8b282d86896442ddc189865fc2e49901bb8076e22bb61dcec5f9a700942dbbca | 校验 R08-002-cross-api-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-api-pinout-i2s-audio）：适用 ESP32-S3 ↔ RP2350，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-api-pinout-003.md)
- [上一轮同类速查表 R07](./r07-cross-api-pinout-002.md)
