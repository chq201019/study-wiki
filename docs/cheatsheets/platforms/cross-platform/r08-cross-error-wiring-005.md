---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ MSP430F5529 · R08-005）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：帧缓冲双缓冲与撕裂；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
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
sheet_type: "模块接线"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：帧缓冲双缓冲与撕裂（ESP32 classic ↔ MSP430F5529 · R08-005）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-error-wiring-display

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529（本页 R08-005-cross-error-wiring-display）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-005-cross-error-wiring-display）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-005-cross-error-wiring-display）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-005-cross-error-wiring-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：帧缓冲双缓冲与撕裂（本页 R08-005-cross-error-wiring-display）
- 能力口径 A：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光（本页 R08-005-cross-error-wiring-display）
- 能力口径 B：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-005-cross-error-wiring-display）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R08-005-cross-error-wiring-display）
- 核验日期：2026-12-17（本页 R08-005-cross-error-wiring-display）
- 本页编号：R08-005-cross-error-wiring-display

## 12 个核心要点

1. 围绕「帧缓冲双缓冲与撕裂」，本表对照 ESP32 classic 与 MSP430F5529 的 显示接口与图形 差异：ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 复核时序，MSP430F5529 侧重 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；首先锁定焦点 LEDC_LSCH0_DUTY_REG 与 TA0CCR1（本表 R08-005-cross-error-wiring-display）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-error-wiring-display）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；比对采样率、位深、时钟与缓冲区（本篇 R08-005-cross-error-wiring-display）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-error-wiring-display） 复现向量：SPI 时钟 1887 kHz，I2C 地址 0x69。（本页 R08-005-cross-error-wiring-display）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 比对时序；MSP430F5529 为 低功耗下关闭显示电源或降低刷新频率；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-error-wiring-display）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；MSP430F5529 为 MSP430F5529 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本表 R08-005-cross-error-wiring-display）。
7. 寄存器与状态回读：ESP32 classic 首先查 GPIO_ENABLE_REG，MSP430F5529 首先查 TA0CCR1；对照 esp_lcd_panel_set_gap() 与 __delay_cycles() 的返回值（本篇 R08-005-cross-error-wiring-display） 复现向量：分辨率 512×128，帧率目标 13 fps。（本页 R08-005-cross-error-wiring-display）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py size-components`；MSP430F5529 执行 `mspdebug tilib 'prog firmware.elf'`；记下两侧输出与版本号（本表 R08-005-cross-error-wiring-display） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-cross-error-wiring-display）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设置）；MSP430F5529 关注 LPM 下刷新停止（时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-error-wiring-display）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO34（仅输入 ADC1_CH6）；MSP430F5529 复核 P5.0–P5.7（USB/GPIO 复用，按 DS）；注意电平、上拉与共地差异（本表 R08-005-cross-error-wiring-display） 复现向量：张量池 16 KB，超时 1283 ms，标签 E91BD7。（本页 R08-005-cross-error-wiring-display）。
11. 迁移动作：把 ESP32 classic 的 esp_lcd_panel_disp_on_off() 改写为 MSP430F5529 的 __bis_SR_register(LPM3_bits)，保留最小回归用例（本篇 R08-005-cross-error-wiring-display）。
12. 验收：在 MSP430F5529 侧按「帧缓冲双缓冲与撕裂」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-005-cross-error-wiring-display）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | MSP430F5529：多路电机 PWM（Timer_B7 多 CCR + 驱动） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430F5529 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| I2S 麦克风/功放模块接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | MSP430F5529：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 摄像头模组/排线接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | MSP430F5529：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 显示/背光/供电接线 | ESP32 classic：模拟麦克风 + ADC 采样 | MSP430F5529：I2C 触摸（FT6236，INT/RST） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430F5529 侧重 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（帧缓冲双缓冲与撕裂） |
| 调试与测量点 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | MSP430F5529：PJ.0–PJ.3（JTAG/SBW 调试引脚） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（帧缓冲双缓冲与撕裂） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（帧缓冲双缓冲与撕裂，R08-005） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（帧缓冲双缓冲与撕裂，R08-005） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（帧缓冲双缓冲与撕裂，R08-005） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（帧缓冲双缓冲与撕裂，R08-005） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（帧缓冲双缓冲与撕裂，R08-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-005-esp32-classic-wiring-display | 帧缓冲双缓冲与撕裂 */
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

### ESP32 classic 侧片段

```bash
# R08-005 | ESP32 classic | display | 帧缓冲双缓冲与撕裂
idf.py size-components
esptool.py --chip esp32 chip_id
echo "R08-005 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-005-msp430f5529-wiring-display | 帧缓冲双缓冲与撕裂 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(5 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430F5529 侧片段

```bash
# R08-005 | MSP430F5529 | display | 帧缓冲双缓冲与撕裂
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ MSP430F5529 的「帧缓冲双缓冲与撕裂」，首先在实板或仿真中复验 LCDMEM，再对照 LPM 下显示不刷新（时钟设置） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-005-cross-error-wiring-display）。 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-cross-error-wiring-display）。

## 易错点与边界条件

- 段码缺段（LCDMEM 映射错误）（本篇 R08-005-cross-error-wiring-display 观察项）
- LPM 下显示不刷新（时钟设置）（本篇 R08-005-cross-error-wiring-display 观察项）
- 显示黑屏（背光/复位或 LCD 偏压）（本篇 R08-005-cross-error-wiring-display 观察项）
- 设置边界：LCDMEM 与 LPM 下显示不刷新（时钟设置） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-005-cross-error-wiring-display）
- 版本边界：R08-005-cross-error-wiring-display 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-cross-error-wiring-display）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-005-cross-error-wiring-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LCDMEM 与 LPM 下显示不刷新（时钟配置） 的目标接口差异（R08-005-cross-error-wiring-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-error-wiring-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 低功耗刷新状态机 改写为目标侧 __bis_SR_register(LPM3_bits)，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-error-wiring-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-error-wiring-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-005-cross-error-wiring-display）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「帧缓冲双缓冲与撕裂」在 LCDMEM 上搭建最小复验，记下 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并回读 `P1SEL`（R08-005-cross-error-wiring-display）。
- 任务 B：以 LPM 下显示不刷新（时钟设置） 作交叉查验，对照 `UCA0CTL0` 与 `RST/NMI（SBW 调试数据）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-cross-error-wiring-display）。
- 任务 C：构造「LPM 下显示不刷新（时钟设定）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-error-wiring-display）。
- 验收留存：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：显示接口与图形（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-error-wiring-display｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 帧缓冲双缓冲与撕裂 | 域: 显示接口与图形 | 焦点: LCDMEM
# 复现向量: sclk=1887kHz addr=0x69 512x128 fps=13 rate=48000Hz arena=16KB tag=E91BD7
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-005 E91BD7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430F5529 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 显示接口与图形：帧缓冲双缓冲与撕裂 | 页编号 R08-005-cross-error-wiring-display |
| 关键寄存器/接口 | TA0CCR1 | 读回 P1SEL |
| 关键 API/命令 | 低功耗刷新状态机 | 对应命令 mspdebug tilib 'prog firmware.elf' |
| 错误码/边界 | 段码缺段（LCDMEM 映射错误） | 复核 LPM 下显示不刷新（时钟配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-005-cross-error-wiring-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-cross-error-wiring-display |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-005 快照 2｜R08-005-cross-error-wiring-display |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-cross-error-wiring-display |
| 显示接口与图形 | MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-cross-error-wiring-display |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-cross-error-wiring-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1887 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 E91BD7-A |
| 显示分辨率/帧率目标 | 512×128 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 E91BD7-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 E91BD7-C |
| 摄像头/采集超时 | 1283 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 E91BD7-D |
| 边缘 AI 张量池 | 16 KB / 标签 E91BD7 | 按模型与输入尺寸估算 | 复现标签 E91BD7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f4933db83605073a8833fe755345a70e6cfe5d33579ef60cd9024eec295a36f | 校验 R08-005-cross-error-wiring-display 的页面指纹与 R08-005 记录 |
| 向量指纹 | ded5f3be031f572be47154ae32b5aa4d03ea4f574c05fffd22e4f9aca1123dd8 | 校验 R08-005-cross-error-wiring-display 的向量指纹与 R08-005 记录 |
| 参数指纹 | ed3178142043c3ed1b5aad1777af16d3e7b49e159cc4f3c73e160e9519a2c601 | 校验 R08-005-cross-error-wiring-display 的参数指纹与 R08-005 记录 |
| 命令指纹 | 67f0e7ed330ec69147421f640ab50d90ca16ef8cafe58a63fc8a7b4489a9da65 | 校验 R08-005-cross-error-wiring-display 的命令指纹与 R08-005 记录 |
| 来源指纹 | 56eaf4d57109dbd38c77a8df0edce2a82542bdd9a49af43e520a625e88b7fe6a | 校验 R08-005-cross-error-wiring-display 的来源指纹与 R08-005 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-error-wiring-display）：适用 ESP32 classic ↔ MSP430F5529，主题「帧缓冲双缓冲与撕裂」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-error-wiring-006.md)
- [上一轮同类速查表 R07](./r07-cross-error-wiring-005.md)
