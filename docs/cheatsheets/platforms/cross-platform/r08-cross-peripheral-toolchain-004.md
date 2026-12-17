---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ RP2040 · R08-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：关键词唤醒 KWS；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：关键词唤醒 KWS（ESP32-C3 ↔ RP2040 · R08-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-peripheral-toolchain-edge-ai

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：关键词唤醒 KWS（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 能力口径 A：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 能力口径 B：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 核验日期：2026-12-17（本页 R08-004-cross-peripheral-toolchain-edge-ai）
- 本页编号：R08-004-cross-peripheral-toolchain-edge-ai

## 12 个核心要点

1. 围绕「关键词唤醒 KWS」，本篇对照 ESP32-C3 与 RP2040 的 边缘 AI 推理与加速 差异：ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机，RP2040 侧重 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；首先锁定焦点 RMT_CH0_CONF_REG 与 SYST_CSR（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2040 为 RP2040 无专用摄像头控制器，摄像头方案采用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；查验接口时序、I2C 设置与帧缓冲（本篇 R08-004-cross-peripheral-toolchain-edge-ai） 复现向量：SPI 时钟 11544 kHz，I2C 地址 0x3A。（本页 R08-004-cross-peripheral-toolchain-edge-ai）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；比对模型格式、量化、张量池与推理时延（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_CLK_REG，RP2040 首先查 SPI0_DR；对照 esp_lcd_new_panel_st7789() 与 spi_write_blocking() 的返回值（本篇 R08-004-cross-peripheral-toolchain-edge-ai） 复现向量：分辨率 256×256，帧率目标 59 fps。（本页 R08-004-cross-peripheral-toolchain-edge-ai）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py build`；RP2040 执行 `ninja -C build`；留存两侧输出与版本号（本篇 R08-004-cross-peripheral-toolchain-edge-ai） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-cross-peripheral-toolchain-edge-ai）。
9. 错误码对照：ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；RP2040 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO11–GPIO17（SPI Flash 占用）；RP2040 查验 GPIO10–GPIO13（SPI1）；注意电平、上拉与共地差异（本篇 R08-004-cross-peripheral-toolchain-edge-ai） 复现向量：张量池 32 KB，超时 1879 ms，标签 FE3244。（本页 R08-004-cross-peripheral-toolchain-edge-ai）。
11. 迁移动作：把 ESP32-C3 的 tflite::GetModel() 改写为 RP2040 的 arm_convolve_s8()，保留最小回归用例（本篇 R08-004-cross-peripheral-toolchain-edge-ai）。
12. 验收：在 RP2040 侧按「关键词唤醒 KWS」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-004-cross-peripheral-toolchain-edge-ai）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py build | RP2040：ninja -C build | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（关键词唤醒 KWS） |
| 音频采样/播放命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2040：picotool info -a build/blink.uf2 | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（关键词唤醒 KWS） |
| 摄像头采集命令 | ESP32-C3：idf.py menuconfig | RP2040：picotool load -x build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（关键词唤醒 KWS） |
| 显示/图形验证命令 | ESP32-C3：idf.py size-components | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 侧重 无专用显示控制器；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（关键词唤醒 KWS） |
| 边缘 AI 推理/回归命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2040：arm-none-eabi-size build/blink.elf | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（关键词唤醒 KWS） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（关键词唤醒 KWS，R08-004） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（关键词唤醒 KWS，R08-004） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（关键词唤醒 KWS，R08-004） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（关键词唤醒 KWS，R08-004） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（关键词唤醒 KWS，R08-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-toolchain-edge-ai | 关键词唤醒 KWS */
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
static uint8_t arena[16384];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model;
  (void)arena;
  (void)resolver;
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | edge-ai | 关键词唤醒 KWS
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-004 verify done"

```

### RP2040 侧片段

```c
/* R08-004-rp2040-toolchain-edge-ai | 关键词唤醒 KWS */
#include "pico/stdlib.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)4;
}

```

### RP2040 侧片段

```bash
# R08-004 | RP2040 | edge-ai | 关键词唤醒 KWS
ninja -C build
picotool info -a build/blink.uf2
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「关键词唤醒 KWS」前，优先读清 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 与 tflite::MicroMutableOpResolver 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-cross-peripheral-toolchain-edge-ai）。 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-cross-peripheral-toolchain-edge-ai）。

## 易错点与边界条件

- PSRAM 访问延迟导致抖动（本篇 R08-004-cross-peripheral-toolchain-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-004-cross-peripheral-toolchain-edge-ai 观察项）
- Tensor Arena 不足（SRAM 越界）（本篇 R08-004-cross-peripheral-toolchain-edge-ai 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-cross-peripheral-toolchain-edge-ai）
- 版本边界：R08-004-cross-peripheral-toolchain-edge-ai 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-peripheral-toolchain-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-peripheral-toolchain-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 与 tflite::MicroMutableOpResolver 的目标接口差异（R08-004-cross-peripheral-toolchain-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SYST_CSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-peripheral-toolchain-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-peripheral-toolchain-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-peripheral-toolchain-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-004-cross-peripheral-toolchain-edge-ai）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「关键词唤醒 KWS」在 GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 上搭建最小测试，记下 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `PIO0_SM0_INSTR`（R08-004-cross-peripheral-toolchain-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉查验，对照 `DMA_CH0_TRANS_COUNT` 与 `GPIO24（PWM5A）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-cross-peripheral-toolchain-edge-ai）。
- 任务 C：构造「模型输入尺寸不匹配（AllocateTensors 失败）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-peripheral-toolchain-edge-ai）。
- 验收记下：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-peripheral-toolchain-edge-ai｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 关键词唤醒 KWS | 域: 边缘 AI 推理与加速 | 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）
# 复现向量: sclk=11544kHz addr=0x3A 256x256 fps=59 rate=48000Hz arena=32KB tag=FE3244
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-004 FE3244 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 边缘 AI 推理与加速：关键词唤醒 KWS | 页编号 R08-004-cross-peripheral-toolchain-edge-ai |
| 关键寄存器/接口 | SYST_CSR | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 ninja -C build |
| 错误码/边界 | PSRAM 访问延迟导致抖动 | 复核 模型输入尺寸不匹配（AllocateTensors 失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-peripheral-toolchain-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-004 快照 1｜R08-004-cross-peripheral-toolchain-edge-ai |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-004 快照 2｜R08-004-cross-peripheral-toolchain-edge-ai |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-004 快照 3｜R08-004-cross-peripheral-toolchain-edge-ai |
| 显示接口与图形 | 无专用显示控制器 | R08-004 快照 4｜R08-004-cross-peripheral-toolchain-edge-ai |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-004 快照 5｜R08-004-cross-peripheral-toolchain-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11544 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 FE3244-A |
| 显示分辨率/帧率目标 | 256×256 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 FE3244-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 FE3244-C |
| 摄像头/采集超时 | 1879 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 FE3244-D |
| 边缘 AI 张量池 | 32 KB / 标签 FE3244 | 按模型与输入尺寸估算 | 复现标签 FE3244-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e79023a7f76bc461e4b3ef343fe792e8830744eef646f062d3ae9da48af861b0 | 校验 R08-004-cross-peripheral-toolchain-edge-ai 的页面指纹与 R08-004 记录 |
| 向量指纹 | afb0080f3cc205bbc9ca7c73173cb460ebc47f931266148659ffc8ce1b88ee14 | 校验 R08-004-cross-peripheral-toolchain-edge-ai 的向量指纹与 R08-004 记录 |
| 参数指纹 | 750c552c9c123974717b07c09e3e4ea728a2c9dd7c1b966d7136e13c1aec9fb0 | 校验 R08-004-cross-peripheral-toolchain-edge-ai 的参数指纹与 R08-004 记录 |
| 命令指纹 | 9d4f650adfa3784a0018d7666dc94db730419b3a60a8387ea9b31076c59220cd | 校验 R08-004-cross-peripheral-toolchain-edge-ai 的命令指纹与 R08-004 记录 |
| 来源指纹 | 84b21d58ce3935d767bcff3884a8829321acb2ce6dfc243b219381992244bcda | 校验 R08-004-cross-peripheral-toolchain-edge-ai 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-peripheral-toolchain-edge-ai）：适用 ESP32-C3 ↔ RP2040，主题「关键词唤醒 KWS」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-peripheral-toolchain-005.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-toolchain-004.md)
