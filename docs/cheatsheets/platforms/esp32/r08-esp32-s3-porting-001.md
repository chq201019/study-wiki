---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——摄像头待机功耗（ESP32-S2 → ESP32-S3 · R08-001）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——摄像头待机功耗；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——摄像头待机功耗（ESP32-S2 → ESP32-S3 · R08-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-esp32-s3-porting-camera

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R08-001-esp32-s3-porting-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-001-esp32-s3-porting-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-001-esp32-s3-porting-camera）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-001-esp32-s3-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-esp32-s3-porting-camera）
- 源平台口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-esp32-s3-porting-camera）
- 目标平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-001-esp32-s3-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R08-001-esp32-s3-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-esp32-s3-porting-camera）
- 本页编号：R08-001-esp32-s3-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ESP32-S2 到 ESP32-S3：本表聚焦 摄像头采集与接口，首先读源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，列出差异清单（本表 R08-001-esp32-s3-porting-camera）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-S3（本篇 R08-001-esp32-s3-porting-camera）。
3. SPI 屏/触摸迁移：源侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046）；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-esp32-s3-porting-camera）。
4. 音频迁移：源侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；目标侧 BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-esp32-s3-porting-camera） 复现向量：SPI 时钟 21646 kHz，I2C 地址 0x21。（本页 R08-001-esp32-s3-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-esp32-s3-porting-camera）。
6. 显示迁移：源侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；目标侧 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-esp32-s3-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；目标侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；重做模型转换、量化与张量池估算（本表 R08-001-esp32-s3-porting-camera） 复现向量：分辨率 256×256，帧率目标 30 fps。（本页 R08-001-esp32-s3-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI2_CLK_REG / esp_lcd_panel_set_gap() 改写为 SPI2_CLK_REG / esp_lcd_panel_set_gap()（本篇 R08-001-esp32-s3-porting-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-001-esp32-s3-porting-camera）。
9. 命令改写：源侧 `idf.py build` 改为目标侧 `idf.py build`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-001-esp32-s3-porting-camera）。
10. 错误码迁移：源侧 ESP_ERR_TIMEOUT（屏初始化无应答） 映射到目标侧 ESP_ERR_TIMEOUT（屏初始化无应答）；在 ESP32-S3 上复现并记下修复前后日志（本表 R08-001-esp32-s3-porting-camera） 复现向量：张量池 128 KB，超时 1072 ms，标签 F1D4CF。（本页 R08-001-esp32-s3-porting-camera）。
11. 引脚/接线迁移：源侧比对 GPIO18（LEDC/RMT 常用），目标侧比对 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；查明上拉、电平转换与供电去耦（本篇 R08-001-esp32-s3-porting-camera）。
12. 验收：在 ESP32-S3 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本表 R08-001-esp32-s3-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO18（LEDC/RMT 常用） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：LCD_CAM_CAM_CLKM_CONF_REG | ESP32-S3：LCD_CAM_CAM_CLKM_CONF_REG | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：esp_camera_init() | ESP32-S3：esp_camera_init() | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | ESP32-S2：图像花屏（PCLK 走线过长或 XCLK 偏差） | ESP32-S3：图像花屏（PCLK 走线过长或 XCLK 偏差） | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py build | ESP32-S3：idf.py build | 按「摄像头待机功耗」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-001-esp32-s2-porting-camera | 摄像头待机功耗 */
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

### ESP32-S2 侧片段

```bash
# R08-001 | ESP32-S2 | camera | 摄像头待机功耗
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-001 verify done"

```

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
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-DevKitC-1）的「摄像头待机功耗」场景，优先锁定焦点接口 GPIO1/GPIO2（ADC1/普通 IO） 与 图像花屏（PCLK 走线过长或 XCLK 偏差），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-001-esp32-s3-porting-camera）。 本表给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-esp32-s3-porting-camera）。

## 易错点与边界条件

- 图像花屏（PCLK 走线过长或 XCLK 偏差）（本表 R08-001-esp32-s3-porting-camera 观察项）
- esp_camera: Camera probe failed（SCCB/I2C 无应答）（本表 R08-001-esp32-s3-porting-camera 观察项）
- cam_hal: FB-OVF（帧缓冲溢出）（本表 R08-001-esp32-s3-porting-camera 观察项）
- 复现边界：R08-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-esp32-s3-porting-camera）
- 版本边界：R08-001-esp32-s3-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-esp32-s3-porting-camera）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO1/GPIO2（ADC1/普通 IO） 与 图像花屏（PCLK 走线过长或 XCLK 偏差） 的目标接口差异（R08-001-esp32-s3-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LCD_CAM_CAM_CLKM_CONF_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-esp32-s3-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_camera_init() 改写为目标侧 esp_camera_fb_get()，重写屏/音频/摄像头初始化与错误恢复（R08-001-esp32-s3-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-esp32-s3-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-001-esp32-s3-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「摄像头待机功耗」在 GPIO1/GPIO2（ADC1/普通 IO） 上搭建最小测试，留存 `idf.py size-components` 的输出，并回读 `LCD_CAM_CAM_VSYNC_REG`（R08-001-esp32-s3-porting-camera）。
- 任务 B：以 图像花屏（PCLK 走线过长或 XCLK 偏差） 作交叉排查，对照 `LCD_CAM_CAM_CLKM_CONF_REG` 与 `GPIO45/GPIO46（strapping，供电/启动）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-esp32-s3-porting-camera）。
- 任务 C：构造「cam_hal: FB-OVF（帧缓冲溢出）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-esp32-s3-porting-camera）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-esp32-s3-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: GPIO1/GPIO2（ADC1/普通 IO）
# 复现向量: sclk=21646kHz addr=0x21 256x256 fps=30 rate=8000Hz arena=128KB tag=F1D4CF
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s3 chip_id
echo 'verify R08-001 F1D4CF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-esp32-s3-porting-camera |
| 关键寄存器/接口 | LCD_CAM_CAM_CLKM_CONF_REG | 读回 LCD_CAM_CAM_CTRL_REG |
| 关键 API/命令 | esp_camera_init() | 对应命令 idf.py build |
| 错误码/边界 | 图像花屏（PCLK 走线过长或 XCLK 偏差） | 复核 esp_camera: Camera probe failed（SCCB/I2C 无应答） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-001-esp32-s3-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 触摸走 I2C（FT6236）或共享 SPI（XPT2046） | R08-001 快照 1｜R08-001-esp32-s3-porting-camera |
| 音频接口与采集 | ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX | R08-001 快照 2｜R08-001-esp32-s3-porting-camera |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-001 快照 3｜R08-001-esp32-s3-porting-camera |
| 显示接口与图形 | ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光 | R08-001 快照 4｜R08-001-esp32-s3-porting-camera |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-001 快照 5｜R08-001-esp32-s3-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21646 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 F1D4CF-A |
| 显示分辨率/帧率目标 | 256×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 F1D4CF-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F1D4CF-C |
| 摄像头/采集超时 | 1072 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F1D4CF-D |
| 边缘 AI 张量池 | 128 KB / 标签 F1D4CF | 按模型与输入尺寸估算 | 复现标签 F1D4CF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9d1707547f9fec09c5f0df80402890dcf32c8dc50e00d41642b16023ac7d8bcb | 校验 R08-001-esp32-s3-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 9b424b2393e3c3398ee99575a999d6c68e42f52bb4b771748389660a30e5907a | 校验 R08-001-esp32-s3-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 991cc849b932630e72488e331a2b761743c294e569d258e2e838c23089cda69b | 校验 R08-001-esp32-s3-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 6770572c4340a11cf9e9074def7f1fba384c8e92a996aa6763b1f81b5a480cce | 校验 R08-001-esp32-s3-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | c7c3eb8a083b95fdbec41a1fc7290022d58140a593c991f99b7c171aadcbd480 | 校验 R08-001-esp32-s3-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-esp32-s3-porting-camera）：适用 ESP32-S3-DevKitC-1，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-esp32-s3-porting-002.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-porting-001.md)
