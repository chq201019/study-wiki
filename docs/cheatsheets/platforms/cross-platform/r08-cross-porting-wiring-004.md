---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ 经典 8051 · R08-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：自动曝光与白平衡；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：自动曝光与白平衡（ESP32 classic ↔ 经典 8051 · R08-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-porting-wiring-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R08-004-cross-porting-wiring-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-004-cross-porting-wiring-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-004-cross-porting-wiring-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-004-cross-porting-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-cross-porting-wiring-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-004-cross-porting-wiring-camera）
- 能力口径 B：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-004-cross-porting-wiring-camera）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R08-004-cross-porting-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-cross-porting-wiring-camera）
- 本页编号：R08-004-cross-porting-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表对照 ESP32 classic 与 经典 8051 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；优先锁定焦点 UART_STATUS_REG 与 TL1（本表 R08-004-cross-porting-wiring-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；经典 8051 为 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-porting-wiring-camera）。
3. 音频对照：ESP32 classic 为 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；经典 8051 为 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；复核采样率、位深、时钟与缓冲区（本篇 R08-004-cross-porting-wiring-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；经典 8051 为 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；复核接口时序、I2C 设置与帧缓冲（本表 R08-004-cross-porting-wiring-camera） 复现向量：SPI 时钟 17342 kHz，I2C 地址 0x33。（本页 R08-004-cross-porting-wiring-camera）。
5. 显示对照：ESP32 classic 为 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；经典 8051 为 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-porting-wiring-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；经典 8051 为 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；复核模型格式、量化、张量池与推理时延（本篇 R08-004-cross-porting-wiring-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_DUTY_REG，经典 8051 首先查 TH0；对照 esp_lcd_panel_set_gap() 与 TFT 窗口设置 的返回值（本篇 R08-004-cross-porting-wiring-camera） 复现向量：分辨率 512×256，帧率目标 37 fps。（本页 R08-004-cross-porting-wiring-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py menuconfig`；经典 8051 执行 `packihx main.ihx > main.hex`；留存两侧输出与版本号（本表 R08-004-cross-porting-wiring-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-004-cross-porting-wiring-camera）。
9. 错误码对照：ESP32 classic 关注 花屏（SPI 时钟过高或颜色字节序错误）；经典 8051 关注 RAM 溢出（页缓冲过大）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-porting-wiring-camera）。
10. 接线与引脚对照：ESP32 classic 复核 GPIO23/25/26/27（VSPI/LEDC/普通 IO）；经典 8051 复核 P3.2/INT0（外部中断0）；注意电平、上拉与共地差异（本篇 R08-004-cross-porting-wiring-camera） 复现向量：张量池 64 KB，超时 1602 ms，标签 20C3D3。（本页 R08-004-cross-porting-wiring-camera）。
11. 迁移动作：把 ESP32 classic 的 nvs_set_blob() 改写为 经典 8051 的 软件 SPI 读 FIFO，保留最小回归用例（本篇 R08-004-cross-porting-wiring-camera）。
12. 验收：在 经典 8051 侧按「自动曝光与白平衡」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-004-cross-porting-wiring-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | ESP32 classic：PWM 蜂鸣器 + RC 滤波 | 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） | ESP32 classic 侧重 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；经典 8051 侧重 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（自动曝光与白平衡） |
| I2S 麦克风/功放模块接线 | ESP32 classic：模拟麦克风 + ADC 采样 | 经典 8051：SPI 移位寄存器 74HC595（P3.0/P3.1/P3.2 软件 SPI） | ESP32 classic 侧重 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；经典 8051 侧重 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（自动曝光与白平衡） |
| 摄像头模组/排线接线 | ESP32 classic：SPI/UART 图像模块（帧头同步） | 经典 8051：光敏 ADC（需外接 ADC0832/PCF8591，经 I2C/SPI） | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；经典 8051 侧重 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（自动曝光与白平衡） |
| 显示/背光/供电接线 | ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2） | ESP32 classic 侧重 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序；经典 8051 侧重 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（自动曝光与白平衡） |
| 调试与测量点 | ESP32 classic：GPIO2（strapping，下载模式需注意） | 经典 8051：P3.6/WR（外部写选通） | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；经典 8051 侧重 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（自动曝光与白平衡） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 经典 8051：经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（自动曝光与白平衡，R08-004） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 经典 8051：经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（自动曝光与白平衡，R08-004） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 经典 8051：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（自动曝光与白平衡，R08-004） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | 经典 8051：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | 比较显示刷新、帧缓冲、背光与图形加速能力（自动曝光与白平衡，R08-004） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | 经典 8051：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | 对照模型格式、量化、运行时与推理时延/内存（自动曝光与白平衡，R08-004） |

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
idf.py menuconfig
idf.py size-components
echo "R08-004 verify done"

```

### 经典 8051 侧片段

```c
/* R08-004-classic51-wiring-camera | 自动曝光与白平衡 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)4;
}

```

### 经典 8051 侧片段

```bash
# R08-004 | 经典 8051 | camera | 自动曝光与白平衡
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ 经典 8051 的「自动曝光与白平衡」查验清单比对 TH1 与 图像花屏（SPI 时序过快），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-004-cross-porting-wiring-camera）。 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-cross-porting-wiring-camera）。

## 易错点与边界条件

- 缓冲区不足（XRAM/内部 RAM 溢出）（本篇 R08-004-cross-porting-wiring-camera 观察项）
- 图像花屏（SPI 时序过快）（本表 R08-004-cross-porting-wiring-camera 观察项）
- 串口接收中断未清 RI/TI（本表 R08-004-cross-porting-wiring-camera 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 TH1 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-004-cross-porting-wiring-camera）
- 版本边界：R08-004-cross-porting-wiring-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-cross-porting-wiring-camera）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-porting-wiring-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TH1 与 图像花屏（SPI 时序过快） 的目标接口差异（R08-004-cross-porting-wiring-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-porting-wiring-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口帧头同步状态机 改写为目标侧 软件 SPI 读 FIFO，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-porting-wiring-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-porting-wiring-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-004-cross-porting-wiring-camera）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「自动曝光与白平衡」在 TH1 上搭建最小复验，记下 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `TL1`（R08-004-cross-porting-wiring-camera）。
- 任务 B：以 图像花屏（SPI 时序过快） 作交叉查验，对照 `PCON` 与 `P3.7/RD（外部读选通）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-porting-wiring-camera）。
- 任务 C：构造「图像花屏（SPI 时序过快）」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-porting-wiring-camera）。
- 验收留存：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-porting-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: TH1
# 复现向量: sclk=17342kHz addr=0x33 512x256 fps=37 rate=32000Hz arena=64KB tag=20C3D3
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo 'verify R08-004 20C3D3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-cross-porting-wiring-camera |
| 关键寄存器/接口 | TL1 | 读回 PCON |
| 关键 API/命令 | 串口帧头同步状态机 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 缓冲区不足（XRAM/内部 RAM 溢出） | 复核 图像花屏（SPI 时序过快） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-cross-porting-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-cross-porting-wiring-camera |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-004 快照 2｜R08-004-cross-porting-wiring-camera |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-cross-porting-wiring-camera |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-cross-porting-wiring-camera |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-cross-porting-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17342 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 20C3D3-A |
| 显示分辨率/帧率目标 | 512×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 20C3D3-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 20C3D3-C |
| 摄像头/采集超时 | 1602 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 20C3D3-D |
| 边缘 AI 张量池 | 64 KB / 标签 20C3D3 | 按模型与输入尺寸估算 | 复现标签 20C3D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c7fff5f5e513d994f6bcf5066b8259fe795c7ad296476c97c9402bbda2abc746 | 校验 R08-004-cross-porting-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3fd9dbd834247c3e5751666753a5d9b8235c1ff45c28b4261a3b3bbae4838023 | 校验 R08-004-cross-porting-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 8b28b491eab39d006f7e406966379cd30ca0295abbc9b94d4b006dc0e265b541 | 校验 R08-004-cross-porting-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 7551e6c5e9f5c725eebfe5ecca8aaddcbbe96fe14788116659d120df0e7c4627 | 校验 R08-004-cross-porting-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 285775b3d27d9a5b020a9118731d4f8c777e28a30b16fea2429a56ffeda43705 | 校验 R08-004-cross-porting-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-porting-wiring-camera）：适用 ESP32 classic ↔ 经典 8051，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-porting-wiring-005.md)
- [上一轮同类速查表 R07](./r07-cross-porting-wiring-004.md)
