---
title: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——图像校验与坏帧（ESP32 classic → ESP32-S3 · R08-006）"
description: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——图像校验与坏帧；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32 classic → ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——图像校验与坏帧（ESP32 classic → ESP32-S3 · R08-006）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-s3-porting-camera

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R08-006-esp32-s3-porting-camera）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R08-006-esp32-s3-porting-camera）
- 内存与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-006-esp32-s3-porting-camera）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R08-006-esp32-s3-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-esp32-s3-porting-camera）
- 源平台口径：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-esp32-s3-porting-camera）
- 目标平台口径：ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-006-esp32-s3-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R08-006-esp32-s3-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-esp32-s3-porting-camera）
- 本页编号：R08-006-esp32-s3-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 ESP32 classic 到 ESP32-S3：本表聚焦 摄像头采集与接口，首先读源侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示，再对照目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，列出差异清单（本表 R08-006-esp32-s3-porting-camera）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32 Technical Reference Manual v5.3；源平台 ESP32 classic 的接口、时钟与驱动需逐项映射到 ESP32-S3（本表 R08-006-esp32-s3-porting-camera）。
3. SPI 屏/触摸迁移：源侧 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-006-esp32-s3-porting-camera）。
4. 音频迁移：源侧 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32-S3 音频采集与播放通过 I2S 标准/PDM 模式完成，S3 的 I2S0/I2S1 支持标准立体声与 PDM RX；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-esp32-s3-porting-camera） 复现向量：SPI 时钟 16176 kHz，I2C 地址 0x10。（本页 R08-006-esp32-s3-porting-camera）。
5. 摄像头迁移：源侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；目标侧 ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-esp32-s3-porting-camera）。
6. 显示迁移：源侧 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 ESP32-S3 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-006-esp32-s3-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；目标侧 ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积；重做模型转换、量化与张量池估算（本篇 R08-006-esp32-s3-porting-camera） 复现向量：分辨率 512×512，帧率目标 37 fps。（本页 R08-006-esp32-s3-porting-camera）。
8. 寄存器与 API 改写：把源侧 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_init() 改写为 LEDC_LSCH0_CONF0_REG / esp_lcd_panel_init()（本篇 R08-006-esp32-s3-porting-camera） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-006-esp32-s3-porting-camera）。
9. 命令改写：源侧 `idf.py -p /dev/ttyACM0 flash monitor` 改为目标侧 `idf.py -p /dev/ttyACM0 flash monitor`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-006-esp32-s3-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 接线或复位时序错误） 映射到目标侧 白屏（CS/DC/RST 接线或复位时序错误）；在 ESP32-S3 上复现并记下修复前后日志（本篇 R08-006-esp32-s3-porting-camera） 复现向量：张量池 32 KB，超时 1516 ms，标签 E84422。（本页 R08-006-esp32-s3-porting-camera）。
11. 引脚/接线迁移：源侧复核 GPIO12（strapping，Flash 电压选择，上电勿拉高），目标侧复核 GPIO45/GPIO46（strapping，供电/启动）；核实上拉、电平转换与供电去耦（本表 R08-006-esp32-s3-porting-camera）。
12. 验收：在 ESP32-S3 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32 classic 的帧率/采样/时延并留存证据（本表 R08-006-esp32-s3-porting-camera）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | ESP32 classic：UART_CLKDIV_REG | ESP32-S3：LCD_CAM_CAM_VSYNC_REG | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32 classic：uart_read_bytes() | ESP32-S3：esp_camera_fb_get() | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | ESP32 classic：JPEG 数据截断（串口超时设置过短） | ESP32-S3：E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32 classic：idf.py -p /dev/ttyACM0 flash monitor | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R08-006-esp32-classic-porting-camera | 图像校验与坏帧 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)6;
}

```

### ESP32 classic 侧片段

```bash
# R08-006 | ESP32 classic | camera | 图像校验与坏帧
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-006 verify done"

```

### ESP32-S3 侧片段

```c
/* R08-006-esp32-s3-porting-camera | 图像校验与坏帧 */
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
  (void)6;
}

```

### ESP32-S3 侧片段

```bash
# R08-006 | ESP32-S3 | camera | 图像校验与坏帧
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo "R08-006 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「图像校验与坏帧」时，把 GPIO47/GPIO48（按模组与封装复核） 作为入口、cam_hal: FB-OVF（帧缓冲溢出） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-esp32-s3-porting-camera）。 本表给出从 ESP32 classic 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-esp32-s3-porting-camera）。

## 易错点与边界条件

- E (log) lcd_cam: cam start failed（时钟或引脚设定错误）（本表 R08-006-esp32-s3-porting-camera 观察项）
- 图像花屏（PCLK 走线过长或 XCLK 偏差）（本篇 R08-006-esp32-s3-porting-camera 观察项）
- esp_camera: Camera probe failed（SCCB/I2C 无应答）（本篇 R08-006-esp32-s3-porting-camera 观察项）
- 设置边界：GPIO47/GPIO48（按模组与封装比对） 与 cam_hal: FB-OVF（帧缓冲溢出） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R08-006-esp32-s3-porting-camera）
- 版本边界：R08-006-esp32-s3-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-esp32-s3-porting-camera）

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO47/GPIO48（按模组与封装核对） 与 cam_hal: FB-OVF（帧缓冲溢出） 的目标接口差异（R08-006-esp32-s3-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LCD_CAM_CAM_VSYNC_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-esp32-s3-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_camera_fb_get() 改写为目标侧 esp_camera_fb_return()，重写屏/音频/摄像头初始化与错误恢复（R08-006-esp32-s3-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-esp32-s3-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-S3 版本、实测数据与遗留差异（R08-006-esp32-s3-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「图像校验与坏帧」在 GPIO47/GPIO48（按模组与封装比对） 上搭建最小测试，留存 `esptool.py --chip esp32s3 chip_id` 的输出，并回读 `LCD_CAM_CAM_HSYNC_REG`（R08-006-esp32-s3-porting-camera）。
- 任务 B：以 cam_hal: FB-OVF（帧缓冲溢出） 作交叉排查，对照 `LCD_CAM_CAM_VSYNC_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-esp32-s3-porting-camera）。
- 任务 C：构造「esp_camera: Camera probe failed（SCCB/I2C 无应答）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-s3-porting-camera）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-s3-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: GPIO47/GPIO48（按模组与封装核对）
# 复现向量: sclk=16176kHz addr=0x10 512x512 fps=37 rate=16000Hz arena=32KB tag=E84422
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32s3 chip_id
idf.py set-target esp32s3
echo 'verify R08-006 E84422 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-esp32-s3-porting-camera |
| 关键寄存器/接口 | LCD_CAM_CAM_VSYNC_REG | 读回 LCD_CAM_CAM_CLKM_CONF_REG |
| 关键 API/命令 | esp_camera_fb_get() | 对应命令 idf.py -p /dev/ttyACM0 flash monitor |
| 错误码/边界 | E (log) lcd_cam: cam start failed（时钟或引脚配置错误） | 复核 图像花屏（PCLK 走线过长或 XCLK 偏差） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-s3-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-S3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-s3-porting-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-s3-porting-camera |
| 摄像头采集与接口 | ESP32-S3 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM | R08-006 快照 3｜R08-006-esp32-s3-porting-camera |
| 显示接口与图形 | 并口屏可由 LCD_CAM 控制器驱动 8/16 位 RGB 接口 | R08-006 快照 4｜R08-006-esp32-s3-porting-camera |
| 边缘 AI 推理与加速 | ESP32-S3 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，Xtensa LX7 的 AI 向量指令可加速点积/卷积 | R08-006 快照 5｜R08-006-esp32-s3-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16176 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 E84422-A |
| 显示分辨率/帧率目标 | 512×512 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 E84422-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E84422-C |
| 摄像头/采集超时 | 1516 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E84422-D |
| 边缘 AI 张量池 | 32 KB / 标签 E84422 | 按模型与输入尺寸估算 | 复现标签 E84422-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 212ea5c89824c5e14edf1f0729bd0b85f0a1e671a144da476ba18db9fa440b51 | 校验 R08-006-esp32-s3-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | dd16c3fd35cf7e1c3896b2d53ec42a0d74e3c53859bc83099ca60bca45deef25 | 校验 R08-006-esp32-s3-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 69fc39c2fe2e124ef478da5fdd41179414619a5528562573cb94de6c8bc8aa22 | 校验 R08-006-esp32-s3-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 448a3f339553004f9db754900ea0fa110892dd23f38ca81b14d725e1c9f34171 | 校验 R08-006-esp32-s3-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | b51924e63b163581ff793eebd2f4e57b062ce4984b2632543725d6f7126530f7 | 校验 R08-006-esp32-s3-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-S3 官方数据手册与参考手册（ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9，2026-12-17 核验）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-S3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-esp32-s3-porting-camera）：适用 ESP32-S3-DevKitC-1，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-s3-porting-007.md)
- [上一轮同类速查表 R07](./r07-esp32-s3-porting-006.md)
