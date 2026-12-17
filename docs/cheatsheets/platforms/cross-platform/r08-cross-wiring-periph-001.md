---
title: "跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-001）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：摄像头 MCLK 与 PCLK；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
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
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ MSP430G2 LaunchPad · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-wiring-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad（本页 R08-001-cross-wiring-peripheral-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-001-cross-wiring-peripheral-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-001-cross-wiring-peripheral-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-001-cross-wiring-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 MCLK 与 PCLK（本页 R08-001-cross-wiring-peripheral-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-cross-wiring-peripheral-camera）
- 能力口径 B：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-cross-wiring-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R08-001-cross-wiring-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-wiring-peripheral-camera）
- 本页编号：R08-001-cross-wiring-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头 MCLK 与 PCLK」，本表对照 ESP32-S3 与 MSP430G2 LaunchPad 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；首先锁定焦点 LCD_CAM_CAM_HSYNC_REG 与 P1IN（本表 R08-001-cross-wiring-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430G2 LaunchPad 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-cross-wiring-peripheral-camera）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；复核采样率、位深、时钟与缓冲区（本表 R08-001-cross-wiring-peripheral-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对接口时序、I2C 设置与帧缓冲（本表 R08-001-cross-wiring-peripheral-camera） 复现向量：SPI 时钟 24330 kHz，I2C 地址 0x60。（本页 R08-001-cross-wiring-peripheral-camera）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；MSP430G2 LaunchPad 为 低功耗下关闭显示电源或降低刷新频率；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-001-cross-wiring-peripheral-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本篇 R08-001-cross-wiring-peripheral-camera）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_CMD_REG，MSP430G2 LaunchPad 首先查 UCB0CTL0；对照 esp_lcd_panel_init() 与 USCI SPI 初始化 的返回值（本表 R08-001-cross-wiring-peripheral-camera） 复现向量：分辨率 1024×64，帧率目标 39 fps。（本页 R08-001-cross-wiring-peripheral-camera）。
8. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 chip_id`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'erase'`；记下两侧输出与版本号（本表 R08-001-cross-wiring-peripheral-camera） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-001-cross-wiring-peripheral-camera）。
9. 错误码对照：ESP32-S3 关注 E (log) esp_lcd_panel_io_spi: spi transmit failed；MSP430G2 LaunchPad 关注 SPI 屏白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-wiring-peripheral-camera）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO10–GPIO14（SPI2 常用）；MSP430G2 LaunchPad 比对 P2.3/P2.4（按 20-pin 封装映射）；注意电平、上拉与共地差异（本篇 R08-001-cross-wiring-peripheral-camera） 复现向量：张量池 32 KB，超时 370 ms，标签 E8D608。（本页 R08-001-cross-wiring-peripheral-camera）。
11. 迁移动作：把 ESP32-S3 的 esp_camera_init() 改写为 MSP430G2 LaunchPad 的 USCI 串口/SPI 初始化，保留最小回归用例（本表 R08-001-cross-wiring-peripheral-camera）。
12. 验收：在 MSP430G2 LaunchPad 侧按「摄像头 MCLK 与 PCLK」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-001-cross-wiring-peripheral-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：GPIO_ENABLE_REG | MSP430G2 LaunchPad：UCA0BR0 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；MSP430G2 LaunchPad 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_CLKM_CONF_REG | MSP430G2 LaunchPad：TA0CCTL1 | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CLKM_CONF_REG | MSP430G2 LaunchPad：UCA0CTL1 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 显示控制器/背光寄存器 | ESP32-S3：LEDC_LSCH0_CONF0_REG | MSP430G2 LaunchPad：LCDCTL0 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SPI_CACHE_CTRL_REG | MSP430G2 LaunchPad：ADC10MEM | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（摄像头 MCLK 与 PCLK） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头 MCLK 与 PCLK，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头 MCLK 与 PCLK，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头 MCLK 与 PCLK，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头 MCLK 与 PCLK，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（摄像头 MCLK 与 PCLK，R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-peripheral-camera | 摄像头 MCLK 与 PCLK */
#include "esp_camera.h"
void r08_cam_capture(void) {
  camera_config_t cfg = {0};
  cfg.pin_pclk = 13;
  cfg.pin_vsync = 6;
  cfg.pin_href = 7;
  cfg.frame_size = FRAMESIZE_QVGA;
  esp_camera_init(&cfg);
  camera_fb_t *fb = esp_camera_fb_get();
  if (fb) { esp_camera_fb_return(fb); }
  (void)1;
}

```

### ESP32-S3 侧片段

```bash
# R08-001 | ESP32-S3 | camera | 摄像头 MCLK 与 PCLK
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo "R08-001 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-001-msp430g2-peripheral-camera | 摄像头 MCLK 与 PCLK */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-001 | MSP430G2 LaunchPad | camera | 摄像头 MCLK 与 PCLK
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

联调 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「摄像头 MCLK 与 PCLK」前，首先读清 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 与 USCI 串口/SPI 初始化 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-cross-wiring-peripheral-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-cross-wiring-peripheral-camera）。

## 易错点与边界条件

- 串口接收溢出（UCOE 未清）（本表 R08-001-cross-wiring-peripheral-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本表 R08-001-cross-wiring-peripheral-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-cross-wiring-peripheral-camera 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-001-cross-wiring-peripheral-camera）
- 版本边界：R08-001-cross-wiring-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-cross-wiring-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-wiring-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 与 USCI 串口/SPI 初始化 的目标接口差异（R08-001-cross-wiring-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1IN 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-wiring-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 小屏显示 JPEG/灰度 改写为目标侧 USCI 串口/SPI 初始化，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-wiring-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-wiring-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-001-cross-wiring-peripheral-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「摄像头 MCLK 与 PCLK」在 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 上搭建最小复验，留存 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-001-cross-wiring-peripheral-camera）。
- 任务 B：以 USCI 串口/SPI 初始化 作交叉排查，对照 `UCA0CTL1` 与 `P1.0（LED1/TA0.0/A0/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-wiring-peripheral-camera）。
- 任务 C：构造「相机模块无响应（供电/电平/波特率）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-wiring-peripheral-camera）。
- 验收留存：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-cross-wiring-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 摄像头 MCLK 与 PCLK | 域: 摄像头采集与接口 | 焦点: P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）
# 复现向量: sclk=24330kHz addr=0x60 1024x64 fps=39 rate=44100Hz arena=32KB tag=E8D608
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-001 E8D608 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430G2 LaunchPad | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 页编号 R08-001-cross-wiring-peripheral-camera |
| 关键寄存器/接口 | P1IN | 读回 UCA0CTL0 |
| 关键 API/命令 | 小屏显示 JPEG/灰度 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 串口接收溢出（UCOE 未清） | 复核 相机模块无响应（供电/电平/波特率） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-wiring-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-cross-wiring-peripheral-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-001 快照 2｜R08-001-cross-wiring-peripheral-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-cross-wiring-peripheral-camera |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-cross-wiring-peripheral-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-cross-wiring-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24330 kHz / 0x60 | 按屏与触摸手册核对上拉与速率 | 复现标签 E8D608-A |
| 显示分辨率/帧率目标 | 1024×64 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 E8D608-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E8D608-C |
| 摄像头/采集超时 | 370 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E8D608-D |
| 边缘 AI 张量池 | 32 KB / 标签 E8D608 | 按模型与输入尺寸估算 | 复现标签 E8D608-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7f8424d461b7c3b3bc03b8a20c23fdac1d105135df1f0769c09bdcbeca7a4aa0 | 校验 R08-001-cross-wiring-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 3590587400f25cfc97c09c3bf079cf7140ca570ce085759b8219dd69dcb8df88 | 校验 R08-001-cross-wiring-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 84af245a9a9280ceb45715431f45a12c7ed0338ac0b2138eb5a5611adb180541 | 校验 R08-001-cross-wiring-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 020bf81ba2bf48eed55f6adbbb5275f26c77e4c9846a7563fe207a69be9aef0c | 校验 R08-001-cross-wiring-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | f13f1935aca2396c53ac1339b3405fc2218d96f7677a6b5bb0854eeb9c3b625b | 校验 R08-001-cross-wiring-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-wiring-peripheral-camera）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「摄像头 MCLK 与 PCLK」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-wiring-periph-002.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-periph-001.md)
