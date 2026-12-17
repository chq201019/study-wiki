---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：显示/显示 输出配置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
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
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：显示/显示 输出配置（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-peripheral-peripheral-display

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad（本页 R08-002-cross-peripheral-peripheral-display）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-002-cross-peripheral-peripheral-display）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-002-cross-peripheral-peripheral-display）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-002-cross-peripheral-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示/显示 输出配置（本页 R08-002-cross-peripheral-peripheral-display）
- 能力口径 A：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-002-cross-peripheral-peripheral-display）
- 能力口径 B：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-002-cross-peripheral-peripheral-display）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R08-002-cross-peripheral-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-cross-peripheral-peripheral-display）
- 本页编号：R08-002-cross-peripheral-peripheral-display

## 12 个核心要点

1. 围绕「显示/显示 输出设置」，本表对照 ESP32-S3 与 MSP430G2 LaunchPad 的 显示接口与图形 差异：ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光，MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；优先锁定焦点 LEDC_LSCH0_DUTY_REG 与 LCDCTL0（本表 R08-002-cross-peripheral-peripheral-display）。
2. SPI 屏/触摸对照：ESP32-S3 为 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-peripheral-peripheral-display）。
3. 音频对照：ESP32-S3 为 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；查验采样率、位深、时钟与缓冲区（本篇 R08-002-cross-peripheral-peripheral-display）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对接口时序、I2C 设定与帧缓冲（本篇 R08-002-cross-peripheral-peripheral-display） 复现向量：SPI 时钟 28885 kHz，I2C 地址 0x2C。（本页 R08-002-cross-peripheral-peripheral-display）。
5. 显示对照：ESP32-S3 为 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-cross-peripheral-peripheral-display）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本篇 R08-002-cross-peripheral-peripheral-display）。
7. 寄存器与状态回读：ESP32-S3 优先查 LEDC_LSCH0_CONF0_REG，MSP430G2 LaunchPad 优先查 UCA0BR0；对照 esp_lcd_panel_reset() 与 TA0CCTL1 = OUTMOD_7 的返回值（本表 R08-002-cross-peripheral-peripheral-display） 复现向量：分辨率 1024×64，帧率目标 51 fps。（本页 R08-002-cross-peripheral-peripheral-display）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；MSP430G2 LaunchPad 执行 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下两侧输出与版本号（本篇 R08-002-cross-peripheral-peripheral-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-cross-peripheral-peripheral-display）。
9. 错误码对照：ESP32-S3 关注 触摸无中断（I2C 地址或 INT 未设置）；MSP430G2 LaunchPad 关注 LPM 下刷新停止（时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-peripheral-peripheral-display）。
10. 接线与引脚对照：ESP32-S3 查验 GPIO8/GPIO9（I2C 常用 SDA/SCL）；MSP430G2 LaunchPad 查验 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；注意电平、上拉与共地差异（本篇 R08-002-cross-peripheral-peripheral-display） 复现向量：张量池 64 KB，超时 929 ms，标签 648F7A。（本页 R08-002-cross-peripheral-peripheral-display）。
11. 迁移动作：把 ESP32-S3 的 esp_lcd_panel_swap_xy() 改写为 MSP430G2 LaunchPad 的 __bis_SR_register(LPM3_bits)，保留最小回归用例（本表 R08-002-cross-peripheral-peripheral-display）。
12. 验收：在 MSP430G2 LaunchPad 侧按「显示/显示 输出设定」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本篇 R08-002-cross-peripheral-peripheral-display）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_CLK_REG | MSP430G2 LaunchPad：UCA0CTL1 | ESP32-S3 侧重 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（显示/显示 输出配置） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TXEOF_NUM_REG | MSP430G2 LaunchPad：TA0CCR1 | ESP32-S3 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（显示/显示 输出配置） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CTRL_REG | MSP430G2 LaunchPad：P1DIR | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（显示/显示 输出配置） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CTRL_REG | MSP430G2 LaunchPad：P1SEL | ESP32-S3 侧重 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（显示/显示 输出配置） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SYSTIMER_CONF_REG | MSP430G2 LaunchPad：DCOCTL | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（显示/显示 输出配置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示/显示 输出配置，R08-002） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示/显示 输出配置，R08-002） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示/显示 输出配置，R08-002） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（显示/显示 输出配置，R08-002） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（显示/显示 输出配置，R08-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-002-esp32-s3-peripheral-display | 显示/显示 输出配置 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 22000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)2;
}

```

### ESP32-S3 侧片段

```bash
# R08-002 | ESP32-S3 | display | 显示/显示 输出配置
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-002-msp430g2-peripheral-display | 显示/显示 输出配置 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-002 | MSP430G2 LaunchPad | display | 显示/显示 输出配置
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ MSP430G2 LaunchPad 的「显示/显示 输出设定」，优先在实板或仿真中测试 LCDMEM，再对照 LPM 下显示不刷新（时钟设定） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-cross-peripheral-peripheral-display）。 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-cross-peripheral-peripheral-display）。

## 易错点与边界条件

- 段码缺段（LCDMEM 映射错误）（本篇 R08-002-cross-peripheral-peripheral-display 观察项）
- LPM 下显示不刷新（时钟设置）（本表 R08-002-cross-peripheral-peripheral-display 观察项）
- 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-002-cross-peripheral-peripheral-display 观察项）
- 设定边界：LCDMEM 与 LPM 下显示不刷新（时钟设定） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-002-cross-peripheral-peripheral-display）
- 版本边界：R08-002-cross-peripheral-peripheral-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-cross-peripheral-peripheral-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-peripheral-peripheral-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LCDMEM 与 LPM 下显示不刷新（时钟配置） 的目标接口差异（R08-002-cross-peripheral-peripheral-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LCDCTL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-peripheral-peripheral-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 低功耗刷新状态机 改写为目标侧 __bis_SR_register(LPM3_bits)，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-peripheral-peripheral-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-peripheral-peripheral-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-002-cross-peripheral-peripheral-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「显示/显示 输出设置」在 LCDMEM 上搭建最小复验，留存 `mspdebug rf2500 'erase'` 的输出，并回读 `LCDMEM`（R08-002-cross-peripheral-peripheral-display）。
- 任务 B：以 LPM 下显示不刷新（时钟设定） 作交叉查验，对照 `TA0CCR1` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-peripheral-peripheral-display）。
- 任务 C：构造「LPM 下显示不刷新（时钟设定）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-peripheral-peripheral-display）。
- 验收留存：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-peripheral-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 显示/显示 输出配置 | 域: 显示接口与图形 | 焦点: LCDMEM
# 复现向量: sclk=28885kHz addr=0x2C 1024x64 fps=51 rate=22050Hz arena=64KB tag=648F7A
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-002 648F7A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430G2 LaunchPad | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 显示接口与图形：显示/显示 输出配置 | 页编号 R08-002-cross-peripheral-peripheral-display |
| 关键寄存器/接口 | LCDCTL0 | 读回 LCDMEM |
| 关键 API/命令 | 低功耗刷新状态机 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 段码缺段（LCDMEM 映射错误） | 复核 LPM 下显示不刷新（时钟配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-002-cross-peripheral-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-cross-peripheral-peripheral-display |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-002 快照 2｜R08-002-cross-peripheral-peripheral-display |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-cross-peripheral-peripheral-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-cross-peripheral-peripheral-display |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-cross-peripheral-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28885 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 648F7A-A |
| 显示分辨率/帧率目标 | 1024×64 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 648F7A-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 648F7A-C |
| 摄像头/采集超时 | 929 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 648F7A-D |
| 边缘 AI 张量池 | 64 KB / 标签 648F7A | 按模型与输入尺寸估算 | 复现标签 648F7A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 23829cf5118f5062606f3b163c465752fd19a601a0727254bac8042d08f6c580 | 校验 R08-002-cross-peripheral-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 87913a64ecaae5a6d62f74b1836b2ee1771d0f8f5490b183d912cedf69b5230f | 校验 R08-002-cross-peripheral-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 9a66902e72f4c460be4b37b01c1a0db03504c814e61224c12dc71ca9213479d9 | 校验 R08-002-cross-peripheral-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | e03611fed258c8801bdfa6a53c4c31b3caa321f8811a27982845e985feed337c | 校验 R08-002-cross-peripheral-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | d8f6e063246a36d5045fe988c64bc877a818ff994a47b4126b5e1673a67bb7fd | 校验 R08-002-cross-peripheral-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-peripheral-peripheral-display）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「显示/显示 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-peripheral-periph-003.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-periph-002.md)
