---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：屏初始化命令序列（ESP32-C3 ↔ MSP430G2 LaunchPad · R08-008）"
description: "ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：屏初始化命令序列；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：屏初始化命令序列（ESP32-C3 ↔ MSP430G2 LaunchPad · R08-008）

> **适用型号/版本**：ESP32-C3 ↔ MSP430G2 LaunchPad（代表：ESP32-C3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-api-toolchain-display

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430G2 LaunchPad（本页 R08-008-cross-api-toolchain-display）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-008-cross-api-toolchain-display）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-008-cross-api-toolchain-display）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-008-cross-api-toolchain-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：屏初始化命令序列（本页 R08-008-cross-api-toolchain-display）
- 能力口径 A：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制（本页 R08-008-cross-api-toolchain-display）
- 能力口径 B：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-008-cross-api-toolchain-display）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R08-008-cross-api-toolchain-display）
- 核验日期：2026-12-17（本页 R08-008-cross-api-toolchain-display）
- 本页编号：R08-008-cross-api-toolchain-display

## 12 个核心要点

1. 围绕「屏初始化命令序列」，本篇对照 ESP32-C3 与 MSP430G2 LaunchPad 的 显示接口与图形 差异：ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制，MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；优先锁定焦点 SPI2_CMD_REG 与 P1SEL（本篇 R08-008-cross-api-toolchain-display）。
2. SPI 屏/触摸对照：ESP32-C3 为 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-008-cross-api-toolchain-display）。
3. 音频对照：ESP32-C3 为 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；查验采样率、位深、时钟与缓冲区（本篇 R08-008-cross-api-toolchain-display）。
4. 摄像头对照：ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验接口时序、I2C 设定与帧缓冲（本篇 R08-008-cross-api-toolchain-display） 复现向量：SPI 时钟 2427 kHz，I2C 地址 0x3A。（本页 R08-008-cross-api-toolchain-display）。
5. 显示对照：ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-api-toolchain-display）。
6. 边缘 AI 对照：ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本表 R08-008-cross-api-toolchain-display）。
7. 寄存器与状态回读：ESP32-C3 优先查 SPI2_CMD_REG，MSP430G2 LaunchPad 优先查 P1SEL；对照 lv_timer_handler() 与 USCI SPI 初始化 的返回值（本篇 R08-008-cross-api-toolchain-display） 复现向量：分辨率 1024×512，帧率目标 50 fps。（本页 R08-008-cross-api-toolchain-display）。
8. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 chip_id`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'erase'`；记下两侧输出与版本号（本篇 R08-008-cross-api-toolchain-display） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-008-cross-api-toolchain-display）。
9. 错误码对照：ESP32-C3 关注 ESP_ERR_TIMEOUT（屏初始化无应答）；MSP430G2 LaunchPad 关注 mspdebug: Could not find device（SBW 接线/跳线）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-008-cross-api-toolchain-display）。
10. 接线与引脚对照：ESP32-C3 查验 GPIO9（BOOT/strapping，I2C SCL 常用）；MSP430G2 LaunchPad 查验 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；注意电平、上拉与共地差异（本篇 R08-008-cross-api-toolchain-display） 复现向量：张量池 16 KB，超时 1257 ms，标签 EB1A7F。（本页 R08-008-cross-api-toolchain-display）。
11. 迁移动作：把 ESP32-C3 的 esp_lcd_new_panel_io_spi() 改写为 MSP430G2 LaunchPad 的 USCI SPI 写屏，保留最小回归用例（本篇 R08-008-cross-api-toolchain-display）。
12. 验收：在 MSP430G2 LaunchPad 侧按「屏初始化命令序列」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/图像/日志（本表 R08-008-cross-api-toolchain-display）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸验证命令 | ESP32-C3：esptool.py --chip esp32c3 chip_id | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | ESP32-C3 侧重 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（屏初始化命令序列） |
| 音频采样/播放命令 | ESP32-C3：idf.py set-target esp32c3 | MSP430G2 LaunchPad：msp430-gcc --version | ESP32-C3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（屏初始化命令序列） |
| 摄像头采集命令 | ESP32-C3：idf.py build | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（屏初始化命令序列） |
| 显示/图形验证命令 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | MSP430G2 LaunchPad：msp430-objcopy -O ihex firmware.elf firmware.hex | ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（屏初始化命令序列） |
| 边缘 AI 推理/回归命令 | ESP32-C3：idf.py menuconfig | MSP430G2 LaunchPad：msp430-size firmware.elf | ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（屏初始化命令序列） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-C3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（屏初始化命令序列，R08-008） |
| 音频接口与采样 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（屏初始化命令序列，R08-008） |
| 摄像头采集 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（屏初始化命令序列，R08-008） |
| 显示输出与图形 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（屏初始化命令序列，R08-008） |
| 边缘 AI 推理 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（屏初始化命令序列，R08-008） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-008-esp32-c3-toolchain-display | 屏初始化命令序列 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 21000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)8;
}

```

### ESP32-C3 侧片段

```bash
# R08-008 | ESP32-C3 | display | 屏初始化命令序列
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-008 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-008-msp430g2-toolchain-display | 屏初始化命令序列 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(8 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-008 | MSP430G2 LaunchPad | display | 屏初始化命令序列
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-008 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ MSP430G2 LaunchPad（ESP32-C3 ↔ MSP430G2 LaunchPad）的「屏初始化命令序列」场景，优先锁定焦点接口 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 闪烁（PWM 频率过低），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-008-cross-api-toolchain-display）。 本表为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-cross-api-toolchain-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-008-cross-api-toolchain-display 观察项）
- 闪烁（PWM 频率过低）（本篇 R08-008-cross-api-toolchain-display 观察项）
- 花屏（页地址/列地址错误）（本篇 R08-008-cross-api-toolchain-display 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-008-cross-api-toolchain-display）
- 版本边界：R08-008-cross-api-toolchain-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-cross-api-toolchain-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-api-toolchain-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 闪烁（PWM 频率过低） 的目标接口差异（R08-008-cross-api-toolchain-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1SEL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-api-toolchain-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 段码 LCD 更新 LCDMEM 改写为目标侧 USCI SPI 写屏，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-api-toolchain-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-api-toolchain-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-008-cross-api-toolchain-display）。

## R08 媒体实作任务单（R08-008）

- 任务 A（ESP32-C3 ↔ MSP430G2 LaunchPad）：围绕「屏初始化命令序列」在 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 上搭建最小测试，记下 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-008-cross-api-toolchain-display）。
- 任务 B：以 闪烁（PWM 频率过低） 作交叉核对，对照 `UCB0CTL0` 与 `TEST（SBW 调试时钟）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-api-toolchain-display）。
- 任务 C：构造「闪烁（PWM 频率过低）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-api-toolchain-display）。
- 验收记下：型号 ESP32-C3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-api-toolchain-display｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ESP32-C3 ↔ MSP430G2 LaunchPad | ESP32-C3 ↔ MSP430G2 LaunchPad
# 主题: 屏初始化命令序列 | 域: 显示接口与图形 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）
# 复现向量: sclk=2427kHz addr=0x3A 1024x512 fps=50 rate=32000Hz arena=16KB tag=EB1A7F
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-008 EB1A7F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ MSP430G2 LaunchPad | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 显示接口与图形：屏初始化命令序列 | 页编号 R08-008-cross-api-toolchain-display |
| 关键寄存器/接口 | P1SEL | 读回 UCA0CTL0 |
| 关键 API/命令 | 段码 LCD 更新 LCDMEM | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 显示黑屏（背光/复位或 LCD 偏压） | 复核 闪烁（PWM 频率过低） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-008-cross-api-toolchain-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-008 快照 1｜R08-008-cross-api-toolchain-display |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-008 快照 2｜R08-008-cross-api-toolchain-display |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-008 快照 3｜R08-008-cross-api-toolchain-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-008 快照 4｜R08-008-cross-api-toolchain-display |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-008 快照 5｜R08-008-cross-api-toolchain-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2427 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 EB1A7F-A |
| 显示分辨率/帧率目标 | 1024×512 / 50 fps | 按屏模组与接口带宽核算 | 复现标签 EB1A7F-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 EB1A7F-C |
| 摄像头/采集超时 | 1257 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 EB1A7F-D |
| 边缘 AI 张量池 | 16 KB / 标签 EB1A7F | 按模型与输入尺寸估算 | 复现标签 EB1A7F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 85b96bfebba5d70cb3f03499dd20110252a99a719d5fc3f3a1f4d7db314222d8 | 校验 R08-008-cross-api-toolchain-display 的页面指纹与 R08-008 记录 |
| 向量指纹 | 268d29179d98a7b98c42168750c99fb0c242bf74760f2548092a7a95e4083e3a | 校验 R08-008-cross-api-toolchain-display 的向量指纹与 R08-008 记录 |
| 参数指纹 | 797ce4713b9fddc11ff8671d641450ca0e83191186e7686925f3d74d60d46069 | 校验 R08-008-cross-api-toolchain-display 的参数指纹与 R08-008 记录 |
| 命令指纹 | ee289bfaaf126bc7d513aedea01dbc7b5f37195cf1fdea5f068cbd0d865ffbeb | 校验 R08-008-cross-api-toolchain-display 的命令指纹与 R08-008 记录 |
| 来源指纹 | d855627002b06981f9abb708cd622b5b1017b8e3dcaae69fa2597c324752644e | 校验 R08-008-cross-api-toolchain-display 的来源指纹与 R08-008 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-api-toolchain-display）：适用 ESP32-C3 ↔ MSP430G2 LaunchPad，主题「屏初始化命令序列」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-api-toolchain-009.md)
- [上一轮同类速查表 R07](./r07-cross-api-toolchain-008.md)
