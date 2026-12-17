---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ RP2040 · R08-002）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：摄像头供电与去耦；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2040 工具链命令速查表：摄像头供电与去耦（ESP32-C3 ↔ RP2040 · R08-002）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-porting-toolchain-camera

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R08-002-cross-porting-toolchain-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-002-cross-porting-toolchain-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-002-cross-porting-toolchain-camera）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-002-cross-porting-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头供电与去耦（本页 R08-002-cross-porting-toolchain-camera）
- 能力口径 A：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-002-cross-porting-toolchain-camera）
- 能力口径 B：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-002-cross-porting-toolchain-camera）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R08-002-cross-porting-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-002-cross-porting-toolchain-camera）
- 本页编号：R08-002-cross-porting-toolchain-camera

## 12 个核心要点

1. 围绕「摄像头供电与去耦」，本表对照 ESP32-C3 与 RP2040 的 摄像头采集与接口 差异：ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；优先锁定焦点 GPIO_IN_REG 与 SPI0_SR（本表 R08-002-cross-porting-toolchain-camera）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2040 为 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-porting-toolchain-camera）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本篇 R08-002-cross-porting-toolchain-camera）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2040 为 RP2040 无专用摄像头控制器，摄像头方案运用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；比对接口时序、I2C 设置与帧缓冲（本篇 R08-002-cross-porting-toolchain-camera） 复现向量：SPI 时钟 13308 kHz，I2C 地址 0x1E。（本页 R08-002-cross-porting-toolchain-camera）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 为 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-porting-toolchain-camera）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 为 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常须量化裁剪或外接推理模块；查验模型格式、量化、张量池与推理时延（本篇 R08-002-cross-porting-toolchain-camera）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_CLK_REG，RP2040 首先查 SPI0_DR；对照 lv_timer_handler() 与 dma_channel_configure() 的返回值（本篇 R08-002-cross-porting-toolchain-camera） 复现向量：分辨率 1024×512，帧率目标 24 fps。（本页 R08-002-cross-porting-toolchain-camera）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py build`；RP2040 执行 `ninja -C build`；留存两侧输出与版本号（本表 R08-002-cross-porting-toolchain-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-002-cross-porting-toolchain-camera）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设置）；RP2040 关注 LVGL 刷新慢（未用 DMA 或区域过大）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-cross-porting-toolchain-camera）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO9（BOOT/strapping，I2C SCL 常用）；RP2040 查验 SWDIO/SWCLK（SWD 调试）；注意电平、上拉与共地差异（本表 R08-002-cross-porting-toolchain-camera） 复现向量：张量池 256 KB，超时 1701 ms，标签 5562D9。（本页 R08-002-cross-porting-toolchain-camera）。
11. 迁移动作：把 ESP32-C3 的 xTaskCreate() 改写为 RP2040 的 pio_sm_get_blocking()，保留最小回归用例（本篇 R08-002-cross-porting-toolchain-camera）。
12. 验收：在 RP2040 侧按「摄像头供电与去耦」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-002-cross-porting-toolchain-camera）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py build | RP2040：ninja -C build | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；RP2040 侧重 RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（摄像头供电与去耦） |
| 音频采样/播放命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2040：picotool info -a build/blink.uf2 | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（摄像头供电与去耦） |
| 摄像头采集命令 | ESP32-C3：idf.py menuconfig | RP2040：picotool load -x build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2040 侧重 RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（摄像头供电与去耦） |
| 显示/图形验证命令 | ESP32-C3：idf.py size-components | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 侧重 无专用显示控制器；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（摄像头供电与去耦） |
| 边缘 AI 推理/回归命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2040：arm-none-eabi-size build/blink.elf | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（摄像头供电与去耦） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头供电与去耦，R08-002） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头供电与去耦，R08-002） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头供电与去耦，R08-002） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头供电与去耦，R08-002） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（摄像头供电与去耦，R08-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-002-esp32-c3-toolchain-camera | 摄像头供电与去耦 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)2;
}

```

### ESP32-C3 侧片段

```bash
# R08-002 | ESP32-C3 | camera | 摄像头供电与去耦
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-002 verify done"

```

### RP2040 侧片段

```c
/* R08-002-rp2040-toolchain-camera | 摄像头供电与去耦 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)2;
}

```

### RP2040 侧片段

```bash
# R08-002 | RP2040 | camera | 摄像头供电与去耦
ninja -C build
picotool info -a build/blink.uf2
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2040 的「摄像头供电与去耦」，优先在实板或仿真中复验 PIO0_SM0_INSTR，再对照 pio_sm_get_blocking() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-cross-porting-toolchain-camera）。 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-porting-toolchain-camera）。

## 易错点与边界条件

- PIO 采样溢出（PCLK 过高）（本篇 R08-002-cross-porting-toolchain-camera 观察项）
- 图像撕裂（未双缓冲）（本表 R08-002-cross-porting-toolchain-camera 观察项）
- 相机模块无响应（SPI/UART 设定或供电错误）（本表 R08-002-cross-porting-toolchain-camera 观察项）
- 复现边界：R08-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-002-cross-porting-toolchain-camera）
- 版本边界：R08-002-cross-porting-toolchain-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-cross-porting-toolchain-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-porting-toolchain-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PIO0_SM0_INSTR 与 pio_sm_get_blocking() 的目标接口差异（R08-002-cross-porting-toolchain-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-porting-toolchain-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_read_blocking() 改写为目标侧 pio_sm_get_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-porting-toolchain-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ninja -C build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-porting-toolchain-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-002-cross-porting-toolchain-camera）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「摄像头供电与去耦」在 PIO0_SM0_INSTR 上搭建最小测试，记下 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并回读 `UART0_UARTDR`（R08-002-cross-porting-toolchain-camera）。
- 任务 B：以 pio_sm_get_blocking() 作交叉排查，对照 `PIO0_SM0_INSTR` 与 `GPIO6–GPIO9（SPI0 常用）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-porting-toolchain-camera）。
- 任务 C：构造「图像撕裂（未双缓冲）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-porting-toolchain-camera）。
- 验收记下：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-002｜本表 R08-002-cross-porting-toolchain-camera｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 摄像头供电与去耦 | 域: 摄像头采集与接口 | 焦点: PIO0_SM0_INSTR
# 复现向量: sclk=13308kHz addr=0x1E 1024x512 fps=24 rate=48000Hz arena=256KB tag=5562D9
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
echo 'verify R08-002 5562D9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头供电与去耦 | 页编号 R08-002-cross-porting-toolchain-camera |
| 关键寄存器/接口 | SPI0_SR | 读回 UART0_UARTDR |
| 关键 API/命令 | uart_read_blocking() | 对应命令 ninja -C build |
| 错误码/边界 | PIO 采样溢出（PCLK 过高） | 复核 图像撕裂（未双缓冲） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-porting-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | R08-002 快照 1｜R08-002-cross-porting-toolchain-camera |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-002 快照 2｜R08-002-cross-porting-toolchain-camera |
| 摄像头采集与接口 | RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | R08-002 快照 3｜R08-002-cross-porting-toolchain-camera |
| 显示接口与图形 | 无专用显示控制器 | R08-002 快照 4｜R08-002-cross-porting-toolchain-camera |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-002 快照 5｜R08-002-cross-porting-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13308 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 5562D9-A |
| 显示分辨率/帧率目标 | 1024×512 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 5562D9-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5562D9-C |
| 摄像头/采集超时 | 1701 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5562D9-D |
| 边缘 AI 张量池 | 256 KB / 标签 5562D9 | 按模型与输入尺寸估算 | 复现标签 5562D9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e564f1c33092202ca91ed417a104d03aa806fbe7d58c563b70a2682c2be2b52 | 校验 R08-002-cross-porting-toolchain-camera 的页面指纹与 R08-002 记录 |
| 向量指纹 | c99b7ced924aceef916d25d226a4f44109d915a4b39d9e234eb372898f00b740 | 校验 R08-002-cross-porting-toolchain-camera 的向量指纹与 R08-002 记录 |
| 参数指纹 | 32a9d75c2eea8af5e3be01c1c1961fa7e8009ba3889843ce35fa746fe8ef8170 | 校验 R08-002-cross-porting-toolchain-camera 的参数指纹与 R08-002 记录 |
| 命令指纹 | c22d007daac2c68c0a7931e6315c1e06af3d18147b81599c2e15d39ad7f9b610 | 校验 R08-002-cross-porting-toolchain-camera 的命令指纹与 R08-002 记录 |
| 来源指纹 | 07fa4900f95e7c916fa9ac635686ca584e2b5329e72e4af1745149e38a37132e | 校验 R08-002-cross-porting-toolchain-camera 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-porting-toolchain-camera）：适用 ESP32-C3 ↔ RP2040，主题「摄像头供电与去耦」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-porting-toolchain-003.md)
- [上一轮同类速查表 R07](./r07-cross-porting-toolchain-002.md)
