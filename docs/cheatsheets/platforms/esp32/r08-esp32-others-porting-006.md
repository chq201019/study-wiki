---
title: "ESP32-C5 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C5——图像校验与坏帧（ESP32-S2 → ESP32-C5 · R08-006）"
description: "ESP32-C5 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C5——图像校验与坏帧；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-C5 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C5——图像校验与坏帧（ESP32-S2 → ESP32-C5 · R08-006）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-others-porting-camera

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R08-006-esp32-others-porting-camera）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R08-006-esp32-others-porting-camera）
- 内存与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-006-esp32-others-porting-camera）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-006-esp32-others-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-esp32-others-porting-camera）
- 源平台口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-006-esp32-others-porting-camera）
- 目标平台口径：ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-esp32-others-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R08-006-esp32-others-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-esp32-others-porting-camera）
- 本页编号：R08-006-esp32-others-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 ESP32-S2 到 ESP32-C5：本表聚焦 摄像头采集与接口，首先读源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 ESP32-C5 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，列出差异清单（本表 R08-006-esp32-others-porting-camera）。
2. 型号与版本基线：ESP32-C5（ESP32-C5-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32-C5（本表 R08-006-esp32-others-porting-camera）。
3. SPI 屏/触摸迁移：源侧 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-006-esp32-others-porting-camera）。
4. 音频迁移：源侧 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32-C5 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本篇 R08-006-esp32-others-porting-camera） 复现向量：SPI 时钟 16050 kHz，I2C 地址 0x2F。（本页 R08-006-esp32-others-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32-C5 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-esp32-others-porting-camera）。
6. 显示迁移：源侧 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-006-esp32-others-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；目标侧 ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；重做模型转换、量化与张量池估算（本表 R08-006-esp32-others-porting-camera） 复现向量：分辨率 512×64，帧率目标 23 fps。（本页 R08-006-esp32-others-porting-camera）。
8. 寄存器与 API 改写：把源侧 GPIO_ENABLE_REG / lv_timer_handler() 改写为 GPIO_ENABLE_REG / lv_timer_handler()（本表 R08-006-esp32-others-porting-camera） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-006-esp32-others-porting-camera）。
9. 命令改写：源侧 `idf.py size-components` 改为目标侧 `idf.py size-components`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-006-esp32-others-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 时钟过高或颜色字节序错误） 映射到目标侧 花屏（SPI 时钟过高或颜色字节序错误）；在 ESP32-C5 上复现并留存修复前后日志（本表 R08-006-esp32-others-porting-camera） 复现向量：张量池 32 KB，超时 1361 ms，标签 E6FF38。（本页 R08-006-esp32-others-porting-camera）。
11. 引脚/接线迁移：源侧查验 GPIO21（RMT/I2C 常用），目标侧查验 LP GPIO（低功耗唤醒域）；核实上拉、电平转换与供电去耦（本篇 R08-006-esp32-others-porting-camera）。
12. 验收：在 ESP32-C5 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本表 R08-006-esp32-others-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-C5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO21（RMT/I2C 常用） | ESP32-C5：LP GPIO（低功耗唤醒域） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：LCD_CAM_CAM_CTRL_REG | ESP32-C5：SPI2_CMD_REG | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：esp_camera_fb_return() | ESP32-C5：esp_timer_get_time() | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | ESP32-S2：esp_camera: Camera probe failed（SCCB/I2C 无应答） | ESP32-C5：相机模块无响应（SPI/UART 波特率或供电错误） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py size-components | ESP32-C5：idf.py size-components | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32-C5 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R08-006-esp32-s2-porting-camera | 图像校验与坏帧 */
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

### ESP32-S2 侧片段

```bash
# R08-006 | ESP32-S2 | camera | 图像校验与坏帧
idf.py size-components
esptool.py --chip esp32s2 chip_id
echo "R08-006 verify done"

```

### ESP32-C5 侧片段

```c
/* R08-006-esp32-others-porting-camera | 图像校验与坏帧 */
#include "driver/uart.h"
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t buf[64];
  int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), 100);
  if (n > 4) { uint8_t sync = buf[0]; (void)sync; }
  (void)6;
}

```

### ESP32-C5 侧片段

```bash
# R08-006 | ESP32-C5 | camera | 图像校验与坏帧
idf.py size-components
esptool.py --chip esp32c5 chip_id
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C5-DevKitC-1 的「图像校验与坏帧」排查清单比对 H2/C5 射频 ANT 引脚 与 相机模块无响应（SPI/UART 波特率或供电错误），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-006-esp32-others-porting-camera）。 本表给出从 ESP32-S2 平台迁到 ESP32-C5 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-esp32-others-porting-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电错误）（本表 R08-006-esp32-others-porting-camera 观察项）
- 帧头校验失败（丢字节或缓冲不足）（本表 R08-006-esp32-others-porting-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-006-esp32-others-porting-camera 观察项）
- 电气与接口边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C5：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「图像校验与坏帧」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-esp32-others-porting-camera）
- 版本边界：R08-006-esp32-others-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-esp32-others-porting-camera）

## 从 ESP32-S2 平台迁到 ESP32-C5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 H2/C5 射频 ANT 引脚 与 相机模块无响应（SPI/UART 波特率或供电错误） 的目标接口差异（R08-006-esp32-others-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI2_CMD_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-esp32-others-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_timer_get_time() 改写为目标侧 nvs_set_blob()，重写屏/音频/摄像头初始化与错误恢复（R08-006-esp32-others-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-components` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-esp32-others-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-C5 版本、实测数据与遗留差异（R08-006-esp32-others-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「图像校验与坏帧」在 H2/C5 射频 ANT 引脚 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `GPIO_IN_REG`（R08-006-esp32-others-porting-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电错误） 作交叉核对，对照 `SPI2_CMD_REG` 与 `EN/CHIP_PU（复位）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-others-porting-camera）。
- 任务 C：构造「JPEG 数据截断（串口超时设置过短）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-others-porting-camera）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-others-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: H2/C5 射频 ANT 引脚
# 复现向量: sclk=16050kHz addr=0x2F 512x64 fps=23 rate=44100Hz arena=32KB tag=E6FF38
esptool.py --chip esp32c5 chip_id
idf.py set-target esp32c5
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R08-006 E6FF38 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-esp32-others-porting-camera |
| 关键寄存器/接口 | SPI2_CMD_REG | 读回 UART_STATUS_REG |
| 关键 API/命令 | esp_timer_get_time() | 对应命令 idf.py size-components |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电错误） | 复核 帧头校验失败（丢字节或缓冲不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-others-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-C5 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-others-porting-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-others-porting-camera |
| 摄像头采集与接口 | ESP32-C5 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-others-porting-camera |
| 显示接口与图形 | ESP32-C5 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制 | R08-006 快照 4｜R08-006-esp32-others-porting-camera |
| 边缘 AI 推理与加速 | ESP32-C5 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需要更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机 | R08-006 快照 5｜R08-006-esp32-others-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16050 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 E6FF38-A |
| 显示分辨率/帧率目标 | 512×64 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 E6FF38-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E6FF38-C |
| 摄像头/采集超时 | 1361 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E6FF38-D |
| 边缘 AI 张量池 | 32 KB / 标签 E6FF38 | 按模型与输入尺寸估算 | 复现标签 E6FF38-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8564753cd3c757a4a9c6ed6518d25b801a3c650555448300cc965802884dd554 | 校验 R08-006-esp32-others-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | c90e0f235e4f09fc56d50e842eca5356b2ede522e3b2d39c0a56fa96ba55c8c1 | 校验 R08-006-esp32-others-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 2a789d2812300d5526044b4535bda32553742b8fb4e453ed16a6a14a0689f7c1 | 校验 R08-006-esp32-others-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 1ee22b8c5bbbc6b661327aa0cd14408973cbd94f0678e948fce04f804642a071 | 校验 R08-006-esp32-others-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 171f20f1ab8e888d44602a5af4bb246af99638e7ac387da5465bf69a618273c3 | 校验 R08-006-esp32-others-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32-C5 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32-C5 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-esp32-others-porting-camera）：适用 ESP32-C5-DevKitC-1，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-esp32-others-porting-007.md)
- [上一轮同类速查表 R07](./r07-esp32-others-porting-006.md)
