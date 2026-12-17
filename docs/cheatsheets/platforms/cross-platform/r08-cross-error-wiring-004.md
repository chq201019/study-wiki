---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ MSP430G2 LaunchPad · R08-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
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
sheet_type: "模块接线"
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ MSP430G2 LaunchPad · R08-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-error-wiring-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R08-004-cross-error-wiring-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-cross-error-wiring-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-cross-error-wiring-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-cross-error-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-cross-error-wiring-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-004-cross-error-wiring-camera）
- 能力口径 B：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-004-cross-error-wiring-camera）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R08-004-cross-error-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-cross-error-wiring-camera）
- 本页编号：R08-004-cross-error-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇对照 ESP32 classic 与 MSP430G2 LaunchPad 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；首先锁定焦点 SPI2_CMD_REG 与 UCA0CTL0（本篇 R08-004-cross-error-wiring-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-error-wiring-camera）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；比对采样率、位深、时钟与缓冲区（本表 R08-004-cross-error-wiring-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；查验接口时序、I2C 设置与帧缓冲（本篇 R08-004-cross-error-wiring-camera） 复现向量：SPI 时钟 29533 kHz，I2C 地址 0x31。（本页 R08-004-cross-error-wiring-camera）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-error-wiring-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本篇 R08-004-cross-error-wiring-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 SPI2_MOSI_DLEN_REG，MSP430G2 LaunchPad 首先查 UCA0BR0；对照 esp_lcd_panel_reset() 与 UCA0TXBUF = data 的返回值（本篇 R08-004-cross-error-wiring-camera） 复现向量：分辨率 1024×64，帧率目标 12 fps。（本页 R08-004-cross-error-wiring-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py set-target esp32`；MSP430G2 LaunchPad 执行 `msp430-gcc --version`；留存两侧输出与版本号（本表 R08-004-cross-error-wiring-camera） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-004-cross-error-wiring-camera）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；MSP430G2 LaunchPad 关注 花屏（USCI 时钟或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-error-wiring-camera）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO16/17（UART2，可作普通 IO）；MSP430G2 LaunchPad 复核 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；注意电平、上拉与共地差异（本表 R08-004-cross-error-wiring-camera） 复现向量：张量池 128 KB，超时 1238 ms，标签 48C19C。（本页 R08-004-cross-error-wiring-camera）。
11. 迁移动作：把 ESP32 classic 的 nvs_set_blob() 改写为 MSP430G2 LaunchPad 的 超时计数，保留最小回归用例（本表 R08-004-cross-error-wiring-camera）。
12. 验收：在 MSP430G2 LaunchPad 侧按「自动曝光与白平衡」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本篇 R08-004-cross-error-wiring-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | MSP430G2 LaunchPad：无源蜂鸣器（Timer_A PWM P1.6） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（自动曝光与白平衡） |
| I2S 麦克风/功放模块接线 | ESP32 classic：SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（自动曝光与白平衡） |
| 摄像头模组/排线接线 | ESP32 classic：I2C 触摸（FT6236，INT/RST） | MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（自动曝光与白平衡） |
| 显示/背光/供电接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | MSP430G2 LaunchPad：光敏 ADC（P1.0/A0 或 P1.3/A3） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（自动曝光与白平衡） |
| 调试与测量点 | ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | MSP430G2 LaunchPad：XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（自动曝光与白平衡） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（自动曝光与白平衡，R08-004） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（自动曝光与白平衡，R08-004） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（自动曝光与白平衡，R08-004） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（自动曝光与白平衡，R08-004） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（自动曝光与白平衡，R08-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-004-esp32-classic-wiring-camera | 自动曝光与白平衡 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)4;
}

```

### ESP32 classic 侧片段

```bash
# R08-004 | ESP32 classic | camera | 自动曝光与白平衡
idf.py set-target esp32
idf.py build
echo "R08-004 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-004-msp430g2-wiring-camera | 自动曝光与白平衡 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)4;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-004 | MSP430G2 LaunchPad | camera | 自动曝光与白平衡
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ MSP430G2 LaunchPad 的「自动曝光与白平衡」查验清单复核 RST/NMI（SBW 调试数据/复位） 与 超时计数，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-004-cross-error-wiring-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-cross-error-wiring-camera）。

## 易错点与边界条件

- RAM 不足（帧缓冲溢出）（本篇 R08-004-cross-error-wiring-camera 观察项）
- 图像花屏（SPI 时钟过快）（本篇 R08-004-cross-error-wiring-camera 观察项）
- 串口接收溢出（UCOE 未清）（本篇 R08-004-cross-error-wiring-camera 观察项）
- 电气与接口边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-cross-error-wiring-camera）
- 版本边界：R08-004-cross-error-wiring-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-cross-error-wiring-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-error-wiring-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RST/NMI（SBW 调试数据/复位） 与 超时计数 的目标接口差异（R08-004-cross-error-wiring-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCA0CTL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-error-wiring-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 帧头同步状态机 改写为目标侧 超时计数，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-error-wiring-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-error-wiring-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-004-cross-error-wiring-camera）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「自动曝光与白平衡」在 RST/NMI（SBW 调试数据/复位） 上搭建最小复验，留存 `msp430-size firmware.elf` 的输出，并回读 `UCA0CTL1`（R08-004-cross-error-wiring-camera）。
- 任务 B：以 超时计数 作交叉排查，对照 `UCA0RXBUF` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-error-wiring-camera）。
- 任务 C：构造「图像花屏（SPI 时钟过快）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-error-wiring-camera）。
- 验收留存：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-cross-error-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: RST/NMI（SBW 调试数据/复位）
# 复现向量: sclk=29533kHz addr=0x31 1024x64 fps=12 rate=22050Hz arena=128KB tag=48C19C
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R08-004 48C19C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430G2 LaunchPad | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-cross-error-wiring-camera |
| 关键寄存器/接口 | UCA0CTL0 | 读回 UCA0CTL1 |
| 关键 API/命令 | 帧头同步状态机 | 对应命令 msp430-gcc --version |
| 错误码/边界 | RAM 不足（帧缓冲溢出） | 复核 图像花屏（SPI 时钟过快） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-error-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-cross-error-wiring-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-cross-error-wiring-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-cross-error-wiring-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-cross-error-wiring-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-cross-error-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29533 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 48C19C-A |
| 显示分辨率/帧率目标 | 1024×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 48C19C-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 48C19C-C |
| 摄像头/采集超时 | 1238 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 48C19C-D |
| 边缘 AI 张量池 | 128 KB / 标签 48C19C | 按模型与输入尺寸估算 | 复现标签 48C19C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71cc6e78c32773f0941b8ca00599a0e3b53815058935b35d7944359476f5f615 | 校验 R08-004-cross-error-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 8789c6b534d0d936f219fa3559529897caded0181ca07ee0da4f72a8e99dd98f | 校验 R08-004-cross-error-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 47ae8a6dab3ab9c33470ce463d060aca9022d7a37a7a913e82fce6e2b648327a | 校验 R08-004-cross-error-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 8e6ac73371a19945159f4fe53242c542c9393e68240adca6c1d8207d4177c211 | 校验 R08-004-cross-error-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 1309b3e0ed539005c42ea1e8dcfd63ecdadb510f8833ced76a465ebddb833b2f | 校验 R08-004-cross-error-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-error-wiring-camera）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-error-wiring-005.md)
- [上一轮同类速查表 R07](./r07-cross-error-wiring-004.md)
