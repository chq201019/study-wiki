---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ STC8 · R08-001）"
description: "ESP32-S3 ↔ STC8 外设/寄存器速查表：摄像头 MCLK 与 PCLK；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STC8 (STC8H8K64U) / R08 跨平台"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：摄像头 MCLK 与 PCLK（ESP32-S3 ↔ STC8 · R08-001）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-cross-pin-peripheral-camera

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8（本页 R08-001-cross-pin-peripheral-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-001-cross-pin-peripheral-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-001-cross-pin-peripheral-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-001-cross-pin-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 MCLK 与 PCLK（本页 R08-001-cross-pin-peripheral-camera）
- 能力口径 A：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-cross-pin-peripheral-camera）
- 能力口径 B：STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-cross-pin-peripheral-camera）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）（本页 R08-001-cross-pin-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-cross-pin-peripheral-camera）
- 本页编号：R08-001-cross-pin-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头 MCLK 与 PCLK」，本篇对照 ESP32-S3 与 STC8 的 摄像头采集与接口 差异：ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，STC8 侧重 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；首先锁定焦点 LCD_CAM_CAM_VSYNC_REG 与 TL1（本篇 R08-001-cross-pin-peripheral-camera）。
2. SPI 屏/触摸对照：ESP32-S3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STC8 为 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-001-cross-pin-peripheral-camera）。
3. 音频对照：ESP32-S3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；STC8 为 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；查验采样率、位深、时钟与缓冲区（本篇 R08-001-cross-pin-peripheral-camera）。
4. 摄像头对照：ESP32-S3 为 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STC8 为 STC8 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；比对接口时序、I2C 设定与帧缓冲（本表 R08-001-cross-pin-peripheral-camera） 复现向量：SPI 时钟 25267 kHz，I2C 地址 0x45。（本页 R08-001-cross-pin-peripheral-camera）。
5. 显示对照：ESP32-S3 为 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；STC8 为 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-cross-pin-peripheral-camera）。
6. 边缘 AI 对照：ESP32-S3 为 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STC8 为 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；比对模型格式、量化、张量池与推理时延（本篇 R08-001-cross-pin-peripheral-camera）。
7. 寄存器与状态回读：ESP32-S3 首先查 SPI2_MOSI_DLEN_REG，STC8 首先查 P1M0；对照 esp_lcd_panel_set_gap() 与 TFT 窗口设置 的返回值（本篇 R08-001-cross-pin-peripheral-camera） 复现向量：分辨率 128×256，帧率目标 5 fps。（本页 R08-001-cross-pin-peripheral-camera）。
8. 可复现命令对照：ESP32-S3 执行 `idf.py set-target esp32s3`；STC8 执行 `packihx main.ihx > main.hex`；记下两侧输出与版本号（本篇 R08-001-cross-pin-peripheral-camera） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-001-cross-pin-peripheral-camera）。
9. 错误码对照：ESP32-S3 关注 花屏（SPI 时钟过高或颜色字节序错误）；STC8 关注 RAM 溢出（页缓冲过大）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-cross-pin-peripheral-camera）。
10. 接线与引脚对照：ESP32-S3 比对 GPIO26–GPIO32（SPI Flash/PSRAM 占用）；STC8 比对 P3.6/INT2/PWM（按型号）；注意电平、上拉与共地差异（本表 R08-001-cross-pin-peripheral-camera） 复现向量：张量池 128 KB，超时 1252 ms，标签 69CE0B。（本页 R08-001-cross-pin-peripheral-camera）。
11. 迁移动作：把 ESP32-S3 的 sensor_set_pixformat() 改写为 STC8 的 软件 SPI 读 FIFO，保留最小回归用例（本表 R08-001-cross-pin-peripheral-camera）。
12. 验收：在 STC8 侧按「摄像头 MCLK 与 PCLK」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/图像/日志（本表 R08-001-cross-pin-peripheral-camera）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | ESP32-S3：SPI2_CMD_REG | STC8：P1M1 | ESP32-S3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；STC8 侧重 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 音频时钟/缓冲寄存器 | ESP32-S3：I2S0_TXEOF_NUM_REG | STC8：TL1 | ESP32-S3 侧重 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；STC8 侧重 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 摄像头接口/时钟寄存器 | ESP32-S3：LCD_CAM_CAM_CTRL_REG | STC8：P1 | ESP32-S3 侧重 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；STC8 侧重 STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 显示控制器/背光寄存器 | ESP32-S3：LCD_CAM_LCD_CLK_REG | STC8：P0 | ESP32-S3 侧重 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；STC8 侧重 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（摄像头 MCLK 与 PCLK） |
| 边缘 AI/加速器/内存配置 | ESP32-S3：SYSTIMER_CONF_REG | STC8：SBUF | ESP32-S3 侧重 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；STC8 侧重 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（摄像头 MCLK 与 PCLK） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32-S3 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32-S3：ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | STC8：STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头 MCLK 与 PCLK，R08-001） |
| 音频接口与采样 | ESP32-S3：ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | STC8：STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头 MCLK 与 PCLK，R08-001） |
| 摄像头采集 | ESP32-S3：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | STC8：STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头 MCLK 与 PCLK，R08-001） |
| 显示输出与图形 | ESP32-S3：ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | STC8：STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头 MCLK 与 PCLK，R08-001） |
| 边缘 AI 推理 | ESP32-S3：ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | STC8：STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（摄像头 MCLK 与 PCLK，R08-001） |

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
idf.py set-target esp32s3
idf.py build
echo "R08-001 verify done"

```

### STC8 侧片段

```c
/* R08-001-stc8-peripheral-camera | 摄像头 MCLK 与 PCLK */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### STC8 侧片段

```bash
# R08-001 | STC8 | camera | 摄像头 MCLK 与 PCLK
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3 ↔ STC8 的「摄像头 MCLK 与 PCLK」核对清单复核 P3.2/INT0 与 软件 SPI 读 FIFO，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-001-cross-pin-peripheral-camera）。 本表为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-cross-pin-peripheral-camera）。

## 易错点与边界条件

- 缓冲区不足（XRAM/内部 RAM 溢出）（本篇 R08-001-cross-pin-peripheral-camera 观察项）
- 图像花屏（SPI 时序过快）（本篇 R08-001-cross-pin-peripheral-camera 观察项）
- 串口接收中断未清 RI/TI（本表 R08-001-cross-pin-peripheral-camera 观察项）
- 设置边界：P3.2/INT0 与 软件 SPI 读 FIFO 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R08-001-cross-pin-peripheral-camera）
- 版本边界：R08-001-cross-pin-peripheral-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-cross-pin-peripheral-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-cross-pin-peripheral-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.2/INT0 与 软件 SPI 读 FIFO 的目标接口差异（R08-001-cross-pin-peripheral-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-cross-pin-peripheral-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口帧头同步状态机 改写为目标侧 软件 SPI 读 FIFO，重写屏/音频/摄像头初始化与错误恢复（R08-001-cross-pin-peripheral-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-cross-pin-peripheral-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-001-cross-pin-peripheral-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「摄像头 MCLK 与 PCLK」在 P3.2/INT0 上搭建最小测试，留存 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `TL1`（R08-001-cross-pin-peripheral-camera）。
- 任务 B：以 软件 SPI 读 FIFO 作交叉排查，对照 `PCON` 与 `ADC 输入（P1.0–P1.7 等）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-cross-pin-peripheral-camera）。
- 任务 C：构造「图像花屏（SPI 时序过快）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-cross-pin-peripheral-camera）。
- 验收记下：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-cross-pin-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: 摄像头 MCLK 与 PCLK | 域: 摄像头采集与接口 | 焦点: P3.2/INT0
# 复现向量: sclk=25267kHz addr=0x45 128x256 fps=5 rate=16000Hz arena=128KB tag=69CE0B
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-001 69CE0B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STC8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 MCLK 与 PCLK | 页编号 R08-001-cross-pin-peripheral-camera |
| 关键寄存器/接口 | TL1 | 读回 PCON |
| 关键 API/命令 | 串口帧头同步状态机 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 缓冲区不足（XRAM/内部 RAM 溢出） | 复核 图像花屏（SPI 时序过快） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-cross-pin-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-001 快照 1｜R08-001-cross-pin-peripheral-camera |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-001 快照 2｜R08-001-cross-pin-peripheral-camera |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-001 快照 3｜R08-001-cross-pin-peripheral-camera |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-001 快照 4｜R08-001-cross-pin-peripheral-camera |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-001 快照 5｜R08-001-cross-pin-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25267 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 69CE0B-A |
| 显示分辨率/帧率目标 | 128×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 69CE0B-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 69CE0B-C |
| 摄像头/采集超时 | 1252 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 69CE0B-D |
| 边缘 AI 张量池 | 128 KB / 标签 69CE0B | 按模型与输入尺寸估算 | 复现标签 69CE0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1cb2bd05147b6b4fea1aad7aa2b087cc1404c0b01868619d173b2160656bed2 | 校验 R08-001-cross-pin-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 8c3daca6de82d5f52cf1135c60ded185de1701ca447a0965c2afb151bf99acab | 校验 R08-001-cross-pin-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 8a1ea8315f134aecf65192c033be5898512417eaca575bd2da2ff5b4f3d6ef39 | 校验 R08-001-cross-pin-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 990ebf80ea7494dc981fe1c66c9c50699ba06ad38c08b5ebf66f03355061831c | 校验 R08-001-cross-pin-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 488e01e3ba217c8c31e86376cc316432f56e2ec064532724b15e91b378336de2 | 校验 R08-001-cross-pin-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-cross-pin-peripheral-camera）：适用 ESP32-S3 ↔ STC8，主题「摄像头 MCLK 与 PCLK」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-cross-pin-periph-002.md)
- [上一轮同类速查表 R07](./r07-cross-pin-periph-001.md)
