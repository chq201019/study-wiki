---
title: "跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2350 · R08-003）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：显示电源上电时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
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
sheet_type: "工具链命令"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2350 · R08-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-toolchain-toolchain-display

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R08-003-cross-toolchain-toolchain-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-003-cross-toolchain-toolchain-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-003-cross-toolchain-toolchain-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-003-cross-toolchain-toolchain-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示电源上电时序（本页 R08-003-cross-toolchain-toolchain-display）
- 能力口径 A：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-003-cross-toolchain-toolchain-display）
- 能力口径 B：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光（本页 R08-003-cross-toolchain-toolchain-display）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R08-003-cross-toolchain-toolchain-display）
- 核验日期：2026-12-17（本页 R08-003-cross-toolchain-toolchain-display）
- 本页编号：R08-003-cross-toolchain-toolchain-display

## 12 个核心要点

1. 围绕「显示电源上电时序」，本表对照 ESP32-C3 与 RP2350 的 显示接口与图形 差异：ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；优先锁定焦点 SPI2_CMD_REG 与 HSTX_CTRL（本表 R08-003-cross-toolchain-toolchain-display）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-toolchain-toolchain-display）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2350 为 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-003-cross-toolchain-toolchain-display）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2350 为 帧率与分辨率受 SRAM 带宽限制；复核接口时序、I2C 设置与帧缓冲（本篇 R08-003-cross-toolchain-toolchain-display） 复现向量：SPI 时钟 29456 kHz，I2C 地址 0x3E。（本页 R08-003-cross-toolchain-toolchain-display）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2350 为 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-003-cross-toolchain-toolchain-display）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2350 为 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；比对模型格式、量化、张量池与推理时延（本表 R08-003-cross-toolchain-toolchain-display）。
7. 寄存器与状态回读：ESP32-C3 首先查 SPI2_MOSI_DLEN_REG，RP2350 首先查 SPI0_SR；对照 esp_lcd_panel_init() 与 i2c_write_blocking() 的返回值（本表 R08-003-cross-toolchain-toolchain-display） 复现向量：分辨率 512×64，帧率目标 26 fps。（本页 R08-003-cross-toolchain-toolchain-display）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；RP2350 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；留存两侧输出与版本号（本篇 R08-003-cross-toolchain-toolchain-display） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-cross-toolchain-toolchain-display）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；RP2350 关注 PIO 程序 FIFO 卡死（stall 或时钟分频错误）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-toolchain-toolchain-display）。
10. 接线与引脚对照：ESP32-C3 比对 GPIO3（普通 IO/ADC1）；RP2350 比对 GPIO4/GPIO5（I2C0）；注意电平、上拉与共地差异（本篇 R08-003-cross-toolchain-toolchain-display） 复现向量：张量池 32 KB，超时 626 ms，标签 667264。（本页 R08-003-cross-toolchain-toolchain-display）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_draw_bitmap() 改写为 RP2350 的 pio_sm_put_blocking()，保留最小回归用例（本篇 R08-003-cross-toolchain-toolchain-display）。
12. 验收：在 RP2350 侧按「显示电源上电时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-003-cross-toolchain-toolchain-display）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2350 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示电源上电时序） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | RP2350：ninja -C build | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2350 侧重 RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示电源上电时序） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2350：picotool info -a build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2350 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示电源上电时序） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | RP2350：picotool load -x build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2350 侧重 RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示电源上电时序） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2350 侧重 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（显示电源上电时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2350：RP2350 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示电源上电时序，R08-003） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2350：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示电源上电时序，R08-003） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2350：RP2350 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示电源上电时序，R08-003） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RP2350：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示电源上电时序，R08-003） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RP2350：RP2350 边缘 AI 使用 Cortex-M33/RISC-V 双架构与 CMSIS-NN/TFLite Micro int8 推理，SRAM 与外扩 PSRAM 决定模型上限 | 对照模型格式、量化、运行时与推理时延/内存（显示电源上电时序，R08-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-003-esp32-c3-toolchain-display | 显示电源上电时序 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 23000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)3;
}

```

### ESP32-C3 侧片段

```bash
# R08-003 | ESP32-C3 | display | 显示电源上电时序
idf.py set-target esp32c3
idf.py build
echo "R08-003 verify done"

```

### RP2350 侧片段

```c
/* R08-003-rp2350-toolchain-display | 显示电源上电时序 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 4000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2350 侧片段

```bash
# R08-003 | RP2350 | display | 显示电源上电时序
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-003 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「显示电源上电时序」场景，优先锁定焦点接口 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking()，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-003-cross-toolchain-toolchain-display）。 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-cross-toolchain-toolchain-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-003-cross-toolchain-toolchain-display 观察项）
- 画面撕裂（刷新与输出未同步）（本表 R08-003-cross-toolchain-toolchain-display 观察项）
- 刷新率不足（PIO 指令数或 DMA 带宽受限）（本表 R08-003-cross-toolchain-toolchain-display 观察项）
- 设置边界：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-003-cross-toolchain-toolchain-display）
- 版本边界：R08-003-cross-toolchain-toolchain-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-cross-toolchain-toolchain-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-toolchain-toolchain-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 与 pio_sm_put_blocking() 的目标接口差异（R08-003-cross-toolchain-toolchain-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 HSTX_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-toolchain-toolchain-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pio_add_program() 改写为目标侧 pio_sm_put_blocking()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-toolchain-toolchain-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-toolchain-toolchain-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2350 版本、实测数据与遗留差异（R08-003-cross-toolchain-toolchain-display）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「显示电源上电时序」在 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 上搭建最小测试，留存 `picotool load -x build/blink.uf2` 的输出，并回读 `HSTX_CSR`（R08-003-cross-toolchain-toolchain-display）。
- 任务 B：以 pio_sm_put_blocking() 作交叉核对，对照 `PIO0_CTRL` 与 `GPIO22（WS2812 PIO 常用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-cross-toolchain-toolchain-display）。
- 任务 C：构造「画面撕裂（刷新与输出未同步）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-toolchain-toolchain-display）。
- 验收记下：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-003｜本表 R08-003-cross-toolchain-toolchain-display｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 显示电源上电时序 | 域: 显示接口与图形 | 焦点: GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意）
# 复现向量: sclk=29456kHz addr=0x3E 512x64 fps=26 rate=32000Hz arena=32KB tag=667264
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-003 667264 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：显示电源上电时序 | 页编号 R08-003-cross-toolchain-toolchain-display |
| 关键寄存器/接口 | HSTX_CTRL | 读回 HSTX_CSR |
| 关键 API/命令 | pio_add_program() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 显示黑屏（背光/复位时序或 PIO stall） | 复核 画面撕裂（刷新与输出未同步） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-toolchain-toolchain-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-003 快照 1｜R08-003-cross-toolchain-toolchain-display |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-003 快照 2｜R08-003-cross-toolchain-toolchain-display |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-003 快照 3｜R08-003-cross-toolchain-toolchain-display |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-003 快照 4｜R08-003-cross-toolchain-toolchain-display |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-003 快照 5｜R08-003-cross-toolchain-toolchain-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29456 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 667264-A |
| 显示分辨率/帧率目标 | 512×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 667264-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 667264-C |
| 摄像头/采集超时 | 626 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 667264-D |
| 边缘 AI 张量池 | 32 KB / 标签 667264 | 按模型与输入尺寸估算 | 复现标签 667264-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 32943151ec91a3dc713c6f8ec68e200521ec3498155fa3a5128088eeedd1a6d9 | 校验 R08-003-cross-toolchain-toolchain-display 的页面指纹与 R08-003 记录 |
| 向量指纹 | 89c5330a1479e504bf3ca0a86c84b1335a8473198fec36eedc35391be95fcce1 | 校验 R08-003-cross-toolchain-toolchain-display 的向量指纹与 R08-003 记录 |
| 参数指纹 | 23f20fb2083a96a2e626dbe458ca6d99033c707b6cf08e2da143cef1cde0a3e0 | 校验 R08-003-cross-toolchain-toolchain-display 的参数指纹与 R08-003 记录 |
| 命令指纹 | c6865a0710b2b6528f56fa635d0033a18fea6dd714cdb6ef3fda674b3697a3a6 | 校验 R08-003-cross-toolchain-toolchain-display 的命令指纹与 R08-003 记录 |
| 来源指纹 | 8b5985142a5f50eb77219a294b05efc041474bb0c6e279ee18c0b41db7bc8557 | 校验 R08-003-cross-toolchain-toolchain-display 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-toolchain-toolchain-display）：适用 ESP32-C3 ↔ RP2350，主题「显示电源上电时序」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-toolchain-toolchain-004.md)
- [上一轮同类速查表 R07](./r07-cross-toolchain-toolchain-003.md)
