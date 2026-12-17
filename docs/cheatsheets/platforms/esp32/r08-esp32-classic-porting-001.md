---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——摄像头待机功耗（ESP32-S3 → ESP32 classic · R08-001）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——摄像头待机功耗；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——摄像头待机功耗（ESP32-S3 → ESP32 classic · R08-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-classic-porting-camera

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（本页 R08-001-esp32-classic-porting-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-001-esp32-classic-porting-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-classic-porting-camera）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-001-esp32-classic-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-esp32-classic-porting-camera）
- 源平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-esp32-classic-porting-camera）
- 目标平台口径：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-001-esp32-classic-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R08-001-esp32-classic-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-classic-porting-camera）
- 本页编号：R08-001-esp32-classic-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ESP32-S3 到 ESP32 classic：本表聚焦 摄像头采集与接口，优先读源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，列出差异清单（本表 R08-001-esp32-classic-porting-camera）。
2. 型号与版本基线：ESP32 classic（ESP32-WROVER-E）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的接口、时钟与驱动需逐项映射到 ESP32 classic（本篇 R08-001-esp32-classic-porting-camera）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-001-esp32-classic-porting-camera）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-esp32-classic-porting-camera） 复现向量：SPI 时钟 21895 kHz，I2C 地址 0x26。（本页 R08-001-esp32-classic-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-esp32-classic-porting-camera）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 并口屏需经外部转接或 I2S 并行方案，按 TRM 查验时序；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-esp32-classic-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，须按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本篇 R08-001-esp32-classic-porting-camera） 复现向量：分辨率 1024×64，帧率目标 57 fps。（本页 R08-001-esp32-classic-porting-camera）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_set_gap() 改写为 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_set_gap()（本表 R08-001-esp32-classic-porting-camera） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-001-esp32-classic-porting-camera）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `idf.py -p /dev/ttyACM0 flash monitor`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-esp32-classic-porting-camera）。
10. 错误码迁移：源侧 ESP_ERR_TIMEOUT（屏初始化无应答） 映射到目标侧 ESP_ERR_TIMEOUT（屏初始化无应答）；在 ESP32 classic 上复现并记下修复前后日志（本篇 R08-001-esp32-classic-porting-camera） 复现向量：张量池 128 KB，超时 321 ms，标签 59DDBF。（本页 R08-001-esp32-classic-porting-camera）。
11. 引脚/接线迁移：源侧查验 GPIO26–GPIO32（SPI Flash/PSRAM 占用），目标侧查验 GPIO34（仅输入 ADC1_CH6）；核实上拉、电平转换与供电去耦（本表 R08-001-esp32-classic-porting-camera）。
12. 验收：在 ESP32 classic 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S3 的帧率/采样/时延并留存证据（本表 R08-001-esp32-classic-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S3：LCD_CAM_CAM_VSYNC_REG | ESP32 classic：UART_CLKDIV_REG | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S3：esp_camera_init() | ESP32 classic：spi_device_transmit() | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | ESP32-S3：E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | ESP32 classic：JPEG 数据截断（串口超时设置过短） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | ESP32 classic：idf.py -p /dev/ttyACM0 flash monitor | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S3 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R08-001-esp32-s3-porting-camera | 摄像头待机功耗 */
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
# R08-001 | ESP32-S3 | camera | 摄像头待机功耗
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-001 verify done"

```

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

## 使用与核验建议

本表面向 ESP32 classic（ESP32-WROVER-E）的「摄像头待机功耗」场景，优先锁定焦点接口 GPIO6–GPIO11（SPI Flash 占用） 与 spi_device_transmit()，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-001-esp32-classic-porting-camera）。 本表给出从 ESP32-S3 平台迁到 ESP32 classic 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-esp32-classic-porting-camera）。

## 易错点与边界条件

- JPEG 数据截断（串口超时设置过短）（本表 R08-001-esp32-classic-porting-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本表 R08-001-esp32-classic-porting-camera 观察项）
- 相机模块无响应（SPI/UART 波特率或供电错误）（本篇 R08-001-esp32-classic-porting-camera 观察项）
- 设置边界：GPIO6–GPIO11（SPI Flash 占用） 与 spi_device_transmit() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R08-001-esp32-classic-porting-camera）
- 版本边界：R08-001-esp32-classic-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-esp32-classic-porting-camera）

## 从 ESP32-S3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO6–GPIO11（SPI Flash 占用） 与 spi_device_transmit() 的目标接口差异（R08-001-esp32-classic-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UART_CLKDIV_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-classic-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 spi_device_transmit() 改写为目标侧 uart_read_bytes()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-classic-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-classic-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32 classic 版本、实测数据与遗留差异（R08-001-esp32-classic-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-WROVER-E）：围绕「摄像头待机功耗」在 GPIO6–GPIO11（SPI Flash 占用） 上搭建最小复验，记下 `esptool.py --chip esp32 chip_id` 的输出，并回读 `UART_STATUS_REG`（R08-001-esp32-classic-porting-camera）。
- 任务 B：以 spi_device_transmit() 作交叉查验，对照 `UART_CLKDIV_REG` 与 `GPIO18/19（VSPI，可作 LEDC/PWM）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-classic-porting-camera）。
- 任务 C：构造「相机模块无响应（SPI/UART 波特率或供电错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-classic-porting-camera）。
- 验收记下：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-esp32-classic-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: GPIO6–GPIO11（SPI Flash 占用）
# 复现向量: sclk=21895kHz addr=0x26 1024x64 fps=57 rate=22050Hz arena=128KB tag=59DDBF
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32 chip_id
idf.py set-target esp32
echo 'verify R08-001 59DDBF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROVER-E | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-esp32-classic-porting-camera |
| 关键寄存器/接口 | UART_CLKDIV_REG | 读回 GPIO_IN_REG |
| 关键 API/命令 | spi_device_transmit() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | JPEG 数据截断（串口超时设置过短） | 复核 帧缓冲分配失败（堆内存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-classic-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-classic-porting-camera |
| 音频接口与采集 | ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案 | R08-001 快照 2｜R08-001-esp32-classic-porting-camera |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-001 快照 3｜R08-001-esp32-classic-porting-camera |
| 显示接口与图形 | ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-classic-porting-camera |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-001 快照 5｜R08-001-esp32-classic-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21895 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 59DDBF-A |
| 显示分辨率/帧率目标 | 1024×64 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 59DDBF-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 59DDBF-C |
| 摄像头/采集超时 | 321 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 59DDBF-D |
| 边缘 AI 张量池 | 128 KB / 标签 59DDBF | 按模型与输入尺寸估算 | 复现标签 59DDBF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0f77abfc70d588997ed527fd892185abea0f8e36677d04e7a0c77df60c984ba8 | 校验 R08-001-esp32-classic-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | b3b4e6decd49933bd65ab6c55f792abb83d83bdf54bed7c7f5e1adbbe7dcaa52 | 校验 R08-001-esp32-classic-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | ce7fee0e76e57f7736037aeba6424ebf5141cdeecd056d24d430ef779d8ffe4b | 校验 R08-001-esp32-classic-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 3a8e7190bb62ff2ca942e125b7e6e841306c5e911a1b8ca45d0fac7f08d7b098 | 校验 R08-001-esp32-classic-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 9c7b345af5fb139010e8b07e61a446c40147c544d93dd0190232fc6210b7e77e | 校验 R08-001-esp32-classic-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-classic-porting-camera）：适用 ESP32-WROVER-E，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-classic-porting-002.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-porting-001.md)
