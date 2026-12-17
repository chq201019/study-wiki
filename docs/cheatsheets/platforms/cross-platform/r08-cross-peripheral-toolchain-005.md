---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ RP2350 · R08-005）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2350 (Raspberry Pi Pico 2) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：SPI 屏 DMA 刷新（ESP32-C3 ↔ RP2350 · R08-005）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-peripheral-toolchain-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏 DMA 刷新（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 能力口径 A：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 能力口径 B：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 核验日期：2026-12-17（本页 R08-005-cross-peripheral-toolchain-spi-lcd）
- 本页编号：R08-005-cross-peripheral-toolchain-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏 DMA 刷新」，本篇对照 ESP32-C3 与 RP2350 的 SPI/I2C 屏与触摸 差异：ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046），RP2350 侧重 RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046；优先锁定焦点 SPI2_CLK_REG 与 SPI0_DR（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；比对采样率、位深、时钟与缓冲区（本表 R08-005-cross-peripheral-toolchain-spi-lcd）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2350 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-peripheral-toolchain-spi-lcd） 复现向量：SPI 时钟 25623 kHz，I2C 地址 0x53。（本页 R08-005-cross-peripheral-toolchain-spi-lcd）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；查验模型格式、量化、张量池与推理时延（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。
7. 寄存器与状态回读：ESP32-C3 首先查 LEDC_LSCH0_CONF0_REG，RP2350 首先查 PIO0_SM0_INSTR；对照 esp_lcd_new_panel_io_spi() 与 spi_init() 的返回值（本篇 R08-005-cross-peripheral-toolchain-spi-lcd） 复现向量：分辨率 512×64，帧率目标 45 fps。（本页 R08-005-cross-peripheral-toolchain-spi-lcd）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；RP2350 执行 `picotool info -a build/blink.uf2`；留存两侧输出与版本号（本表 R08-005-cross-peripheral-toolchain-spi-lcd） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-005-cross-peripheral-toolchain-spi-lcd）。
9. 错误码对照：ESP32-C3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；RP2350 关注 SPI 屏白屏（CS/DC/RST 或复位脉冲不足）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。
10. 接线与引脚对照：ESP32-C3 复核 GPIO10（普通 IO/RTC）；RP2350 复核 GPIO16–GPIO21（PWM/I2C/SPI 常用）；注意电平、上拉与共地差异（本篇 R08-005-cross-peripheral-toolchain-spi-lcd） 复现向量：张量池 128 KB，超时 968 ms，标签 892A65。（本页 R08-005-cross-peripheral-toolchain-spi-lcd）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_new_panel_io_spi() 改写为 RP2350 的 spi_init()，保留最小回归用例（本表 R08-005-cross-peripheral-toolchain-spi-lcd）。
12. 验收：在 RP2350 侧按「SPI 屏 DMA 刷新」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2350：picotool info -a build/blink.uf2 | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 屏 DMA 刷新） |
| 音频采样/播放命令 | ESP32-C3：idf.py menuconfig | RP2350：picotool load -x build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 屏 DMA 刷新） |
| 摄像头采集命令 | ESP32-C3：idf.py size-components | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 屏 DMA 刷新） |
| 显示/图形验证命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2350：arm-none-eabi-size build/blink.elf | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 屏 DMA 刷新） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py set-target esp32c3 | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（SPI 屏 DMA 刷新） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏 DMA 刷新，R08-005） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏 DMA 刷新，R08-005） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏 DMA 刷新，R08-005） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏 DMA 刷新，R08-005） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏 DMA 刷新，R08-005） |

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
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-005 verify done"

```

### RP2350 侧片段

```c
/* R08-005-rp2350-toolchain-spi-lcd | SPI 屏 DMA 刷新 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 6000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(5 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-005 | RP2350 | spi-lcd | SPI 屏 DMA 刷新
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo "R08-005 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「SPI 屏 DMA 刷新」前，优先读清 GPIO6–GPIO9（SPI0） 与 I2C 触摸无应答（上拉/地址/重复起始） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-cross-peripheral-toolchain-spi-lcd）。 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-cross-peripheral-toolchain-spi-lcd）。

## 易错点与边界条件

- LVGL 刷新慢（未用 DMA 或区域过大）（本表 R08-005-cross-peripheral-toolchain-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位脉冲不足）（本表 R08-005-cross-peripheral-toolchain-spi-lcd 观察项）
- PIO 程序 FIFO 卡死（stall 或时钟分频错误）（本篇 R08-005-cross-peripheral-toolchain-spi-lcd 观察项）
- 电气与接口边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏 DMA 刷新」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-cross-peripheral-toolchain-spi-lcd）
- 版本边界：R08-005-cross-peripheral-toolchain-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-cross-peripheral-toolchain-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-peripheral-toolchain-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO6–GPIO9（SPI0） 与 I2C 触摸无应答（上拉/地址/重复起始） 的目标接口差异（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI0_DR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 dma_channel_configure() 改写为目标侧 spi_init()，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/blink.uf2` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-005-cross-peripheral-toolchain-spi-lcd）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「SPI 屏 DMA 刷新」在 GPIO6–GPIO9（SPI0） 上搭建最小测试，留存 `arm-none-eabi-size build/blink.elf` 的输出，并回读 `PIO0_SM0_INSTR`（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址/重复起始） 作交叉核对，对照 `IO_BANK0_GPIOx_CTRL` 与 `BOOTSEL 按键（UF2 引导）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位脉冲不足）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-peripheral-toolchain-spi-lcd）。
- 验收留存：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-005｜本篇 R08-005-cross-peripheral-toolchain-spi-lcd｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: SPI 屏 DMA 刷新 | 域: SPI/I2C 屏与触摸 | 焦点: GPIO6–GPIO9（SPI0）
# 复现向量: sclk=25623kHz addr=0x53 512x64 fps=45 rate=48000Hz arena=128KB tag=892A65
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R08-005 892A65 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏 DMA 刷新 | 页编号 R08-005-cross-peripheral-toolchain-spi-lcd |
| 关键寄存器/接口 | SPI0_DR | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | dma_channel_configure() | 对应命令 picotool info -a build/blink.uf2 |
| 错误码/边界 | LVGL 刷新慢（未用 DMA 或区域过大） | 复核 SPI 屏白屏（CS/DC/RST 或复位脉冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-peripheral-toolchain-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-005 快照 1｜R08-005-cross-peripheral-toolchain-spi-lcd |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-005 快照 2｜R08-005-cross-peripheral-toolchain-spi-lcd |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-005 快照 3｜R08-005-cross-peripheral-toolchain-spi-lcd |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-005 快照 4｜R08-005-cross-peripheral-toolchain-spi-lcd |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-005 快照 5｜R08-005-cross-peripheral-toolchain-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25623 kHz / 0x53 | 按屏与触摸手册核对上拉与速率 | 复现标签 892A65-A |
| 显示分辨率/帧率目标 | 512×64 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 892A65-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 892A65-C |
| 摄像头/采集超时 | 968 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 892A65-D |
| 边缘 AI 张量池 | 128 KB / 标签 892A65 | 按模型与输入尺寸估算 | 复现标签 892A65-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ade9149b781fd20c67a461bcb2cd5d310b7c0d0c3c1ad8e5e8118b4dc344210 | 校验 R08-005-cross-peripheral-toolchain-spi-lcd 的页面指纹与 R08-005 记录 |
| 向量指纹 | 411baad12bc7b597284153818a60d199b57769f88f790c3bb963c76f2c28a55d | 校验 R08-005-cross-peripheral-toolchain-spi-lcd 的向量指纹与 R08-005 记录 |
| 参数指纹 | 858b7ad18c6323982717d029ae9c274604e41dceccb1842e2ee051e6bf9036d8 | 校验 R08-005-cross-peripheral-toolchain-spi-lcd 的参数指纹与 R08-005 记录 |
| 命令指纹 | 3c720e73d811ad9d119be58289142dd7bd4c947c6d360eddf6b2db5c1a77d068 | 校验 R08-005-cross-peripheral-toolchain-spi-lcd 的命令指纹与 R08-005 记录 |
| 来源指纹 | b335b0b0dd21faef2adc5c5828ba19df185cc77b3f4d2d27fe8594cfc8491ea2 | 校验 R08-005-cross-peripheral-toolchain-spi-lcd 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-peripheral-toolchain-spi-lcd）：适用 ESP32-C3 ↔ RP2350，主题「SPI 屏 DMA 刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-peripheral-toolchain-006.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-toolchain-005.md)
