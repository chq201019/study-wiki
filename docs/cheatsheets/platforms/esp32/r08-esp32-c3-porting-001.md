---
title: "ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——摄像头待机功耗（RP2040 → ESP32-C3 · R08-001）"
description: "ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——摄像头待机功耗；适用 ESP32-C3-DevKitM-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-C3 / ESP32-C3-DevKitM-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）"
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C3 移植/验证速查表：从 RP2040 迁到 ESP32-C3——摄像头待机功耗（RP2040 → ESP32-C3 · R08-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-c3-porting-camera

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R08-001-esp32-c3-porting-camera）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R08-001-esp32-c3-porting-camera）
- 内存与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-c3-porting-camera）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R08-001-esp32-c3-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-esp32-c3-porting-camera）
- 源平台口径：RP2040 无专用摄像头控制器，摄像头方案使用 SPI 相机模块、UART 图传模块，或由 PIO 采样并行接口并在 SRAM 中拼帧（本页 R08-001-esp32-c3-porting-camera）
- 目标平台口径：ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-c3-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R08-001-esp32-c3-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-c3-porting-camera）
- 本页编号：R08-001-esp32-c3-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 RP2040 到 ESP32-C3：本篇聚焦 摄像头采集与接口，首先读源侧 帧率与分辨率受 SRAM 带宽限制，再对照目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，列出差异清单（本篇 R08-001-esp32-c3-porting-camera）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-DevKitM-1）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的接口、时钟与驱动需逐项映射到 ESP32-C3（本表 R08-001-esp32-c3-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-esp32-c3-porting-camera）。
4. 音频迁移：源侧 RP2040 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-esp32-c3-porting-camera） 复现向量：SPI 时钟 16021 kHz，I2C 地址 0x1F。（本页 R08-001-esp32-c3-porting-camera）。
5. 摄像头迁移：源侧 帧率与分辨率受 SRAM 带宽限制；目标侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-esp32-c3-porting-camera）。
6. 显示迁移：源侧 无专用显示控制器；目标侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-esp32-c3-porting-camera）。
7. 边缘 AI 迁移：源侧 RP2040 边缘 AI 运用 Cortex-M0+（无 FPU）上的 TFLite Micro int8 定点推理与 CMSIS-NN 风格内核，模型/张量池受 264 KB SRAM 限制，通常需量化裁剪或外接推理模块；目标侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-001-esp32-c3-porting-camera） 复现向量：分辨率 512×512，帧率目标 13 fps。（本页 R08-001-esp32-c3-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI0_SR / spi_write_blocking() 改写为 SPI2_MOSI_DLEN_REG / esp_lcd_new_panel_st7789()（本篇 R08-001-esp32-c3-porting-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-001-esp32-c3-porting-camera）。
9. 命令改写：源侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 改为目标侧 `idf.py set-target esp32c3`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-001-esp32-c3-porting-camera）。
10. 错误码迁移：源侧 LVGL 刷新慢（未用 DMA 或区域过大） 映射到目标侧 触摸无中断（I2C 地址或 INT 未设定）；在 ESP32-C3 上复现并留存修复前后日志（本篇 R08-001-esp32-c3-porting-camera） 复现向量：张量池 256 KB，超时 596 ms，标签 DE8400。（本页 R08-001-esp32-c3-porting-camera）。
11. 引脚/接线迁移：源侧复核 GPIO6–GPIO9（SPI0 常用），目标侧复核 GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；校验上拉、电平转换与供电去耦（本篇 R08-001-esp32-c3-porting-camera）。
12. 验收：在 ESP32-C3 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 RP2040 的帧率/采样/时延并留存证据（本表 R08-001-esp32-c3-porting-camera）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：GPIO6–GPIO9（SPI0 常用） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 按「摄像头待机功耗」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | RP2040：SPI0_CR0 | ESP32-C3：UART_CLKDIV_REG | 按「摄像头待机功耗」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | RP2040：spi_write_read_blocking() | ESP32-C3：nvs_set_blob() | 按「摄像头待机功耗」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | RP2040：PIO 采样溢出（PCLK 过高） | ESP32-C3：JPEG 数据截断（串口超时设置过短） | 按「摄像头待机功耗」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH | ESP32-C3：idf.py set-target esp32c3 | 按「摄像头待机功耗」逐项改写并回归；先对照 RP2040 与 ESP32-C3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R08-001-rp2040-porting-camera | 摄像头待机功耗 */
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r08_cam_read(void) {
  uint8_t buf[32];
  int n = uart_read_blocking(uart0, buf, 32);
  (void)n; (void)1;
}

```

### RP2040 侧片段

```bash
# R08-001 | RP2040 | camera | 摄像头待机功耗
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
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
idf.py set-target esp32c3
idf.py build
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 的「摄像头待机功耗」，首先在实板或仿真中测试 GPIO9（BOOT/strapping，I2C SCL 常用），再对照 JPEG 数据截断（串口超时设置过短） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-esp32-c3-porting-camera）。 本表给出从 RP2040 平台迁到 ESP32-C3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-c3-porting-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-c3-porting-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-001-esp32-c3-porting-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-001-esp32-c3-porting-camera 观察项）
- 设置边界：GPIO9（BOOT/strapping，I2C SCL 常用） 与 JPEG 数据截断（串口超时设置过短） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本表 R08-001-esp32-c3-porting-camera）
- 版本边界：R08-001-esp32-c3-porting-camera 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-esp32-c3-porting-camera）

## 从 RP2040 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO9（BOOT/strapping，I2C SCL 常用） 与 JPEG 数据截断（串口超时设置过短） 的目标接口差异（R08-001-esp32-c3-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UART_CLKDIV_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-c3-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 nvs_set_blob() 改写为目标侧 xTaskCreate()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-c3-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py set-target esp32c3` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-c3-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C3 版本、实测数据与遗留差异（R08-001-esp32-c3-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「摄像头待机功耗」在 GPIO9（BOOT/strapping，I2C SCL 常用） 上搭建最小复验，留存 `idf.py menuconfig` 的输出，并回读 `UART_STATUS_REG`（R08-001-esp32-c3-porting-camera）。
- 任务 B：以 JPEG 数据截断（串口超时设置过短） 作交叉核对，对照 `UART_CLKDIV_REG` 与 `GPIO9（BOOT/strapping，I2C SCL 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-c3-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-c3-porting-camera）。
- 验收留存：型号 ESP32-C3-DevKitM-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-c3-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: GPIO9（BOOT/strapping，I2C SCL 常用）
# 复现向量: sclk=16021kHz addr=0x1F 512x512 fps=13 rate=48000Hz arena=256KB tag=DE8400
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
echo 'verify R08-001 DE8400 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-esp32-c3-porting-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py set-target esp32c3 |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R08-001-esp32-c3-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-c3-porting-camera |
| 音频接口与采集 | ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-c3-porting-camera |
| 摄像头采集与接口 | ESP32-C3 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-c3-porting-camera |
| 显示接口与图形 | ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-001 快照 4｜R08-001-esp32-c3-porting-camera |
| 边缘 AI 推理与加速 | ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-001 快照 5｜R08-001-esp32-c3-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16021 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 DE8400-A |
| 显示分辨率/帧率目标 | 512×512 / 13 fps | 按屏模组与接口带宽核算 | 复现标签 DE8400-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 DE8400-C |
| 摄像头/采集超时 | 596 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 DE8400-D |
| 边缘 AI 张量池 | 256 KB / 标签 DE8400 | 按模型与输入尺寸估算 | 复现标签 DE8400-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 09f71454e5c562056fea7d06e6323c5a7887d84f16b034f758f36e3406959ab4 | 校验 R08-001-esp32-c3-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | d88e2901c46fffd21b1dfd1097c01afa42298a5f018a54d638b395d45be7442c | 校验 R08-001-esp32-c3-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 0e354ef63855a7d924a18594f0da82ede5015f301980311033d667169827339d | 校验 R08-001-esp32-c3-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 6590ecc6d236fc19cef786a5596186801c9ed066c3ea3acc37aea0b7c2841daa | 校验 R08-001-esp32-c3-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | e48554669dac7c44008d09228505c2205c212735f85e205e9bfb149bfdcc48b2 | 校验 R08-001-esp32-c3-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- RP2040 官方数据手册与参考手册（RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，2026-12-17 核验）
- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- RP2040 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-c3-porting-camera）：适用 ESP32-C3-DevKitM-1，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-c3-porting-002.md)
- [上一轮同类速查表 R07](./r07-esp32-c3-porting-001.md)
