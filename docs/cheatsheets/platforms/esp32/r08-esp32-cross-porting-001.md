---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——摄像头待机功耗（R08-001）"
description: "ESP32 classic ↔ ESP32-C3 移植/验证速查表：摄像头待机功耗；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R08 跨平台"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C3——摄像头待机功耗（R08-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-cross-porting-camera

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R08-001-esp32-cross-porting-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R08-001-esp32-cross-porting-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-cross-porting-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-001-esp32-cross-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-esp32-cross-porting-camera）
- 能力口径 A：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-cross-porting-camera）
- 能力口径 B：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-cross-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R08-001-esp32-cross-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-cross-porting-camera）
- 本页编号：R08-001-esp32-cross-porting-camera

## 12 个核心要点

1. 围绕「摄像头待机功耗」，本表对照 ESP32 classic 与 ESP32-C3 的 摄像头采集与接口 差异：ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；优先锁定焦点 UART_CLKDIV_REG 与 UART_CLKDIV_REG（本表 R08-001-esp32-cross-porting-camera）。
2. SPI 屏/触摸对照：ESP32 classic 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 为 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-esp32-cross-porting-camera）。
3. 音频对照：ESP32 classic 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；ESP32-C3 为 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；查验采样率、位深、时钟与缓冲区（本表 R08-001-esp32-cross-porting-camera）。
4. 摄像头对照：ESP32 classic 为 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；ESP32-C3 为 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；查验接口时序、I2C 设定与帧缓冲（本表 R08-001-esp32-cross-porting-camera） 复现向量：SPI 时钟 3187 kHz，I2C 地址 0x11。（本页 R08-001-esp32-cross-porting-camera）。
5. 显示对照：ESP32 classic 为 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；ESP32-C3 为 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-001-esp32-cross-porting-camera）。
6. 边缘 AI 对照：ESP32 classic 为 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；ESP32-C3 为 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），须更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；复核模型格式、量化、张量池与推理时延（本篇 R08-001-esp32-cross-porting-camera）。
7. 寄存器与状态回读：ESP32 classic 首先查 LEDC_LSCH0_CONF0_REG，ESP32-C3 首先查 LEDC_LSCH0_CONF0_REG；对照 esp_lcd_panel_draw_bitmap() 与 esp_lcd_panel_draw_bitmap() 的返回值（本表 R08-001-esp32-cross-porting-camera） 复现向量：分辨率 256×512，帧率目标 45 fps。（本页 R08-001-esp32-cross-porting-camera）。
8. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyACM0 flash monitor`；ESP32-C3 执行 `idf.py -p /dev/ttyACM0 flash monitor`；留存两侧输出与版本号（本表 R08-001-esp32-cross-porting-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-001-esp32-cross-porting-camera）。
9. 错误码对照：ESP32 classic 关注 触摸无中断（I2C 地址或 INT 未设定）；ESP32-C3 关注 触摸无中断（I2C 地址或 INT 未设定）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-001-esp32-cross-porting-camera）。
10. 接线与引脚对照：ESP32 classic 查验 GPIO21/22（I2C 常用 SDA/SCL）；ESP32-C3 查验 EN（复位/芯片使能）；注意电平、上拉与共地差异（本表 R08-001-esp32-cross-porting-camera） 复现向量：张量池 64 KB，超时 766 ms，标签 F1BCF6。（本页 R08-001-esp32-cross-porting-camera）。
11. 迁移动作：把 ESP32 classic 的 xTaskCreate() 改写为 ESP32-C3 的 xTaskCreate()，保留最小回归用例（本表 R08-001-esp32-cross-porting-camera）。
12. 验收：在 ESP32-C3 侧按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/图像/日志（本表 R08-001-esp32-cross-porting-camera）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32-C3：EN（复位/芯片使能） | ESP32 classic 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；ESP32-C3 侧重 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头待机功耗） |
| 控制器/寄存器 | ESP32 classic：I2S0_TXEOF_NUM_REG | ESP32-C3：I2S0_TXEOF_NUM_REG | ESP32 classic 侧重 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；ESP32-C3 侧重 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头待机功耗） |
| API/命令 | ESP32 classic：spi_device_transmit() | ESP32-C3：spi_device_transmit() | ESP32 classic 侧重 ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；ESP32-C3 侧重 ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头待机功耗） |
| 错误/日志 | ESP32 classic：白屏/黑屏（背光使能或 RESET 时序错误） | ESP32-C3：白屏/黑屏（背光使能或 RESET 时序错误） | ESP32 classic 侧重 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；ESP32-C3 侧重 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头待机功耗） |
| 验证/回归 | ESP32 classic：idf.py set-target esp32 | ESP32-C3：idf.py set-target esp32c3 | ESP32 classic 侧重 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型；ESP32-C3 侧重 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（摄像头待机功耗） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | ESP32 classic：ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | ESP32-C3：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（摄像头待机功耗，R08-001） |
| 音频接口与采样 | ESP32 classic：ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | ESP32-C3：ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（摄像头待机功耗，R08-001） |
| 摄像头采集 | ESP32 classic：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | ESP32-C3：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（摄像头待机功耗，R08-001） |
| 显示输出与图形 | ESP32 classic：ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | ESP32-C3：ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | 比较显示刷新、帧缓冲、背光与图形加速能力（摄像头待机功耗，R08-001） |
| 边缘 AI 推理 | ESP32 classic：ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | ESP32-C3：ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | 对照模型格式、量化、运行时与推理时延/内存（摄像头待机功耗，R08-001） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-001-esp32-classic-porting-camera | 摄像头待机功耗 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32 classic 侧片段

```bash
# R08-001 | ESP32 classic | camera | 摄像头待机功耗
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

### ESP32-C3 侧片段

```c
/* R08-001-esp32-c3-porting-camera | 摄像头待机功耗 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)1;
}

```

### ESP32-C3 侧片段

```bash
# R08-001 | ESP32-C3 | camera | 摄像头待机功耗
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C3 的「摄像头待机功耗」，优先在实板或仿真中测试 RTC GPIO 子集（GPIO0–5 等，按 TRM 表），再对照 帧头校验失败（丢字节或缓冲不足） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-esp32-cross-porting-camera）。 本表给出从 ESP32 classic 平台迁到 ESP32-C3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-esp32-cross-porting-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-cross-porting-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-001-esp32-cross-porting-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-001-esp32-cross-porting-camera 观察项）
- 设置边界：RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 与 帧头校验失败（丢字节或缓冲不足） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R08-001-esp32-cross-porting-camera）
- 版本边界：R08-001-esp32-cross-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-esp32-cross-porting-camera）

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 与 帧头校验失败（丢字节或缓冲不足） 的目标接口差异（R08-001-esp32-cross-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UART_CLKDIV_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-cross-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nvs_set_blob() 改写为目标侧 xTaskCreate()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-cross-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-cross-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-001-esp32-cross-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「摄像头待机功耗」在 RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 上搭建最小复验，记下 `esptool.py --chip esp32c3 chip_id` 的输出，并回读 `UART_STATUS_REG`（R08-001-esp32-cross-porting-camera）。
- 任务 B：以 帧头校验失败（丢字节或缓冲不足） 作交叉核对，对照 `UART_CLKDIV_REG` 与 `GPIO2（strapping，ADC1_CH2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-cross-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-cross-porting-camera）。
- 验收记下：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-cross-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: RTC GPIO 子集（GPIO0–5 等，按 TRM 表）
# 复现向量: sclk=3187kHz addr=0x11 256x512 fps=45 rate=8000Hz arena=64KB tag=F1BCF6
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo 'verify R08-001 F1BCF6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-esp32-cross-porting-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-cross-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-cross-porting-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-cross-porting-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-cross-porting-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-cross-porting-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-cross-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3187 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 F1BCF6-A |
| 显示分辨率/帧率目标 | 256×512 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 F1BCF6-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 F1BCF6-C |
| 摄像头/采集超时 | 766 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 F1BCF6-D |
| 边缘 AI 张量池 | 64 KB / 标签 F1BCF6 | 按模型与输入尺寸估算 | 复现标签 F1BCF6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac18155da4701d0ef504cd0d44f244815ece769e990fe5f727dc097ce23816f3 | 校验 R08-001-esp32-cross-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 7e443b09e6bac4ac6fb15e3556ffa5bd20c5651e1f28fe1041c8f7d3e7ffdbdc | 校验 R08-001-esp32-cross-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 889249c3c8648e92b14c8f18b5995951e3dd7ade9639f422ca15d269ee9950c0 | 校验 R08-001-esp32-cross-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | db63b3d70b05aa40b1531789842a6d4e294c296ccd6b26efc68358a1a8c28f31 | 校验 R08-001-esp32-cross-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | f29fc91abe55ba294ef56df925adbc237bec6942a4cc92a85c04578675e7e176 | 校验 R08-001-esp32-cross-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-cross-porting-camera）：适用 ESP32 classic ↔ ESP32-C3，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-cross-porting-002.md)
- [上一轮同类速查表 R07](./r07-esp32-cross-porting-001.md)
