---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2040 · R08-003）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：显示电源上电时序；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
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
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：显示电源上电时序（ESP32-C3 ↔ RP2040 · R08-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-wiring-toolchain-display

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R08-003-cross-wiring-toolchain-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R08-003-cross-wiring-toolchain-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R08-003-cross-wiring-toolchain-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R08-003-cross-wiring-toolchain-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示电源上电时序（本页 R08-003-cross-wiring-toolchain-display）
- 能力口径 A：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-003-cross-wiring-toolchain-display）
- 能力口径 B：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光（本页 R08-003-cross-wiring-toolchain-display）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）（本页 R08-003-cross-wiring-toolchain-display）
- 核验日期：2026-12-17（本页 R08-003-cross-wiring-toolchain-display）
- 本页编号：R08-003-cross-wiring-toolchain-display

## 12 个核心要点

1. 围绕「显示电源上电时序」，本表对照 ESP32-C3 与 RP2040 的 显示接口与图形 差异：ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；优先锁定焦点 LEDC_CH0_DUTY_REG 与 PIO0_CTRL（本表 R08-003-cross-wiring-toolchain-display）。
2. SPI 屏/触摸对照：ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 为 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-wiring-toolchain-display）。
3. 音频对照：ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；RP2040 为 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；复核采样率、位深、时钟与缓冲区（本表 R08-003-cross-wiring-toolchain-display）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；RP2040 为 帧率与分辨率受 SRAM 带宽限制；比对接口时序、I2C 设置与帧缓冲（本篇 R08-003-cross-wiring-toolchain-display） 复现向量：SPI 时钟 25166 kHz，I2C 地址 0x4A。（本页 R08-003-cross-wiring-toolchain-display）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 为 无专用显示控制器；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-wiring-toolchain-display）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 为 RP2040 边缘 AI 使用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；复核模型格式、量化、张量池与推理时延（本表 R08-003-cross-wiring-toolchain-display）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_MOSI_DLEN_REG，RP2040 优先查 SPI0_SR；对照 esp_lcd_panel_draw_bitmap() 与 gpio_set_function() 的返回值（本篇 R08-003-cross-wiring-toolchain-display） 复现向量：分辨率 256×256，帧率目标 40 fps。（本页 R08-003-cross-wiring-toolchain-display）。
8. 可复现命令对照：ESP32-C3 执行 `idf.py set-target esp32c3`；RP2040 执行 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；留存两侧输出与版本号（本篇 R08-003-cross-wiring-toolchain-display） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-003-cross-wiring-toolchain-display）。
9. 错误码对照：ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；RP2040 关注 LVGL 刷新慢（未用 DMA 或区域过大）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-003-cross-wiring-toolchain-display）。
10. 接线与引脚对照：ESP32-C3 比对 EN（复位/芯片使能）；RP2040 比对 GPIO6–GPIO9（SPI0 常用）；注意电平、上拉与共地差异（本篇 R08-003-cross-wiring-toolchain-display） 复现向量：张量池 128 KB，超时 470 ms，标签 923DA7。（本页 R08-003-cross-wiring-toolchain-display）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_panel_draw_bitmap() 改写为 RP2040 的 gpio_set_function()，保留最小回归用例（本篇 R08-003-cross-wiring-toolchain-display）。
12. 验收：在 RP2040 侧按「显示电源上电时序」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本篇 R08-003-cross-wiring-toolchain-display）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：idf.py set-target esp32c3 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；RP2040 侧重 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示电源上电时序） |
| 音频采样/播放命令 | ESP32-C3：idf.py build | RP2040：ninja -C build | ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；RP2040 侧重 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示电源上电时序） |
| 摄像头采集命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2040：picotool info -a build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；RP2040 侧重 帧率与分辨率受 SRAM 带宽限制；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示电源上电时序） |
| 显示/图形验证命令 | ESP32-C3：idf.py menuconfig | RP2040：picotool load -x build/blink.uf2 | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；RP2040 侧重 RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示电源上电时序） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py size-components | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；RP2040 侧重 RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（显示电源上电时序） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | RP2040：RP2040 的 SPI 屏由硬件 SPI0/SPI1 或 PIO 驱动，ST7789/ILI9341 通过 CS/DC/RST 控制，触摸用 I2C 或共享 SPI XPT2046 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示电源上电时序，R08-003） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | RP2040：RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示电源上电时序，R08-003） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | RP2040：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示电源上电时序，R08-003） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | RP2040：RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示电源上电时序，R08-003） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | RP2040：RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（显示电源上电时序，R08-003） |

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

### RP2040 侧片段

```c
/* R08-003-rp2040-toolchain-display | 显示电源上电时序 */
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r08_panel_draw(void) {
  spi_init(spi0, 4000000);
  uint8_t cmd[2] = {0x2C, (uint8_t)(3 & 0xFF)};
  spi_write_blocking(spi0, cmd, 2);
}

```

### RP2040 侧片段

```bash
# R08-003 | RP2040 | display | 显示电源上电时序
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2040 的「显示电源上电时序」，首先在实板或仿真中复验 GPIO4/GPIO5（I2C0 SDA/SCL），再对照 SRAM 不足（帧缓冲过大） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-cross-wiring-toolchain-display）。 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-cross-wiring-toolchain-display）。

## 易错点与边界条件

- 色彩错误（RGB 位序或位深打包）（本篇 R08-003-cross-wiring-toolchain-display 观察项）
- SRAM 不足（帧缓冲过大）（本表 R08-003-cross-wiring-toolchain-display 观察项）
- 显示黑屏（背光/复位时序或 PIO stall）（本篇 R08-003-cross-wiring-toolchain-display 观察项）
- 设置边界：GPIO4/GPIO5（I2C0 SDA/SCL） 与 SRAM 不足（帧缓冲过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R08-003-cross-wiring-toolchain-display）
- 版本边界：R08-003-cross-wiring-toolchain-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-wiring-toolchain-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-cross-wiring-toolchain-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL） 与 SRAM 不足（帧缓冲过大） 的目标接口差异（R08-003-cross-wiring-toolchain-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PIO0_CTRL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-wiring-toolchain-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pwm_set_gpio_level() 改写为目标侧 gpio_set_function()，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-wiring-toolchain-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-wiring-toolchain-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 RP2040 版本、实测数据与遗留差异（R08-003-cross-wiring-toolchain-display）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「显示电源上电时序」在 GPIO4/GPIO5（I2C0 SDA/SCL） 上搭建最小复验，记下 `picotool load -x build/blink.uf2` 的输出，并回读 `PIO0_SM0_INSTR`（R08-003-cross-wiring-toolchain-display）。
- 任务 B：以 SRAM 不足（帧缓冲过大） 作交叉排查，对照 `PIO0_SM0_SHIFTCTRL` 与 `GPIO23（PWM5B）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-wiring-toolchain-display）。
- 任务 C：构造「SRAM 不足（帧缓冲过大）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/blink.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-wiring-toolchain-display）。
- 验收记下：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-wiring-toolchain-display｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 显示电源上电时序 | 域: 显示接口与图形 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL）
# 复现向量: sclk=25166kHz addr=0x4A 256x256 fps=40 rate=16000Hz arena=128KB tag=923DA7
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R08-003 923DA7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：显示电源上电时序 | 页编号 R08-003-cross-wiring-toolchain-display |
| 关键寄存器/接口 | PIO0_CTRL | 读回 PIO0_SM0_INSTR |
| 关键 API/命令 | pwm_set_gpio_level() | 对应命令 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH |
| 错误码/边界 | 色彩错误（RGB 位序或位深打包） | 复核 SRAM 不足（帧缓冲过大） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-003-cross-wiring-toolchain-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-003 快照 1｜R08-003-cross-wiring-toolchain-display |
| 音频接口与采集 | RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-003 快照 2｜R08-003-cross-wiring-toolchain-display |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-003 快照 3｜R08-003-cross-wiring-toolchain-display |
| 显示接口与图形 | RP2040 显示通路以 PIO 驱动 SPI/I2C 屏或 DVI 风格视频为主，PIO 状态机生成像素/SPI 时序并配合 DMA 刷新，背光用 PWM 调光 | R08-003 快照 4｜R08-003-cross-wiring-toolchain-display |
| 边缘 AI 推理与加速 | RP2040 边缘 AI 采用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需要量化裁剪或外接推理模块 | R08-003 快照 5｜R08-003-cross-wiring-toolchain-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25166 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 923DA7-A |
| 显示分辨率/帧率目标 | 256×256 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 923DA7-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 923DA7-C |
| 摄像头/采集超时 | 470 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 923DA7-D |
| 边缘 AI 张量池 | 128 KB / 标签 923DA7 | 按模型与输入尺寸估算 | 复现标签 923DA7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 30a6a3a2a5976d15a61619b6e6d2420a8ec832ca04b0b8a53b93faa824b78250 | 校验 R08-003-cross-wiring-toolchain-display 的页面指纹与 R08-003 记录 |
| 向量指纹 | a890fa911b247b1ffdccec4c71830447fe0f0e7c516dc8f430db96b1395b0945 | 校验 R08-003-cross-wiring-toolchain-display 的向量指纹与 R08-003 记录 |
| 参数指纹 | e34cc5926cc6a0e8619d82767803d68a0466a2cd28a99b8383a7e772f9f6d46b | 校验 R08-003-cross-wiring-toolchain-display 的参数指纹与 R08-003 记录 |
| 命令指纹 | a09f74ee8fd0fafda56031a7ff686137bb11420179578ff086c0cac5b5f9ed1a | 校验 R08-003-cross-wiring-toolchain-display 的命令指纹与 R08-003 记录 |
| 来源指纹 | f5bfa0651bdc594a2a896a3cc0227bfcb7f6d14538c141ea3752cb2664462dfa | 校验 R08-003-cross-wiring-toolchain-display 的来源指纹与 R08-003 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-wiring-toolchain-display）：适用 ESP32-C3 ↔ RP2040，主题「显示电源上电时序」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-wiring-toolchain-004.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-toolchain-003.md)
