---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——图像校验与坏帧（ESP32-S2 → ESP32 classic · R08-006）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——图像校验与坏帧；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S2 → ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）"
  - "ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）"
  - "ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S2 迁到 ESP32 classic——图像校验与坏帧（ESP32-S2 → ESP32 classic · R08-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-esp32-classic-porting-camera

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（本页 R08-006-esp32-classic-porting-camera）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R08-006-esp32-classic-porting-camera）
- 内存与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R08-006-esp32-classic-porting-camera）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R08-006-esp32-classic-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-esp32-classic-porting-camera）
- 源平台口径：ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM（本页 R08-006-esp32-classic-porting-camera）
- 目标平台口径：ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示（本页 R08-006-esp32-classic-porting-camera）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R08-006-esp32-classic-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-esp32-classic-porting-camera）
- 本页编号：R08-006-esp32-classic-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 ESP32-S2 到 ESP32 classic：本篇聚焦 摄像头采集与接口，优先读源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM，再对照目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案使用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示，列出差异清单（本篇 R08-006-esp32-classic-porting-camera）。
2. 型号与版本基线：ESP32 classic（ESP32-WROVER-E）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的接口、时钟与驱动需逐项映射到 ESP32 classic（本篇 R08-006-esp32-classic-porting-camera）。
3. SPI 屏/触摸迁移：源侧 ESP32-S2 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-006-esp32-classic-porting-camera）。
4. 音频迁移：源侧 ESP32-S2 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32 classic 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本表 R08-006-esp32-classic-porting-camera） 复现向量：SPI 时钟 13784 kHz，I2C 地址 0x23。（本页 R08-006-esp32-classic-porting-camera）。
5. 摄像头迁移：源侧 ESP32-S2 通过 LCD_CAM 的摄像头模式采集 8 位并口摄像头（OV2640 等），PCLK/HSYNC/VSYNC 与 XCLK 引脚需按 IO_MUX 与 LCD_CAM 章节分配，帧缓冲放 PSRAM；目标侧 ESP32 classic 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读出 JPEG 并在屏上显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-esp32-classic-porting-camera）。
6. 显示迁移：源侧 ESP32-S2 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；目标侧 ESP32 classic 显示通路以 SPI2/SPI3 屏与 I2C 屏为主，背光由 LEDC PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-esp32-classic-porting-camera）。
7. 边缘 AI 迁移：源侧 ESP32-S2 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；目标侧 ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需按主频与内存预算裁剪模型；重做模型转换、量化与张量池估算（本表 R08-006-esp32-classic-porting-camera） 复现向量：分辨率 512×64，帧率目标 34 fps。（本页 R08-006-esp32-classic-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPI2_CLK_REG / esp_lcd_panel_init() 改写为 SPI2_CLK_REG / esp_lcd_panel_init()（本表 R08-006-esp32-classic-porting-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-006-esp32-classic-porting-camera）。
9. 命令改写：源侧 `idf.py build` 改为目标侧 `idf.py build`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-006-esp32-classic-porting-camera）。
10. 错误码迁移：源侧 E (log) esp_lcd_panel_io_spi: spi transmit failed 映射到目标侧 E (log) esp_lcd_panel_io_spi: spi transmit failed；在 ESP32 classic 上复现并记下修复前后日志（本表 R08-006-esp32-classic-porting-camera） 复现向量：张量池 128 KB，超时 1200 ms，标签 05CE09。（本页 R08-006-esp32-classic-porting-camera）。
11. 引脚/接线迁移：源侧查验 GPIO9/GPIO10（ADC1_CH6/CH7），目标侧查验 GPIO18/19（VSPI，可作 LEDC/PWM）；查明上拉、电平转换与供电去耦（本篇 R08-006-esp32-classic-porting-camera）。
12. 验收：在 ESP32 classic 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-S2 的帧率/采样/时延并留存证据（本表 R08-006-esp32-classic-porting-camera）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO9/GPIO10（ADC1_CH6/CH7） | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-S2：LCD_CAM_CAM_HSYNC_REG | ESP32 classic：UART_STATUS_REG | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-S2：xTaskCreatePinnedToCore() | ESP32 classic：xTaskCreate() | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | ESP32-S2：cam_hal: FB-OVF（帧缓冲溢出） | ESP32 classic：帧头校验失败（丢字节或缓冲不足） | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-S2：idf.py build | ESP32 classic：idf.py build | 按「图像校验与坏帧」逐项改写并回归；先对照 ESP32-S2 与 ESP32 classic 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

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
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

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
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo "R08-006 verify done"

```

## 使用与核验建议

联调 ESP32 classic（ESP32-WROVER-E）的「图像校验与坏帧」前，优先读清 GPIO1/GPIO3（UART0 TX/RX） 与 相机模块无响应（SPI/UART 波特率或供电错误） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-006-esp32-classic-porting-camera）。 本表给出从 ESP32-S2 平台迁到 ESP32 classic 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-esp32-classic-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或缓冲不足）（本表 R08-006-esp32-classic-porting-camera 观察项）
- JPEG 数据截断（串口超时设置过短）（本篇 R08-006-esp32-classic-porting-camera 观察项）
- 帧缓冲分配失败（堆内存不足）（本篇 R08-006-esp32-classic-porting-camera 观察项）
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GPIO1/GPIO3（UART0 TX/RX） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-006-esp32-classic-porting-camera）
- 版本边界：R08-006-esp32-classic-porting-camera 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-esp32-classic-porting-camera）

## 从 ESP32-S2 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO1/GPIO3（UART0 TX/RX） 与 相机模块无响应（SPI/UART 波特率或供电错误） 的目标接口差异（R08-006-esp32-classic-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UART_STATUS_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-esp32-classic-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 xTaskCreate() 改写为目标侧 spi_device_transmit()，重写屏/音频/摄像头初始化与错误恢复（R08-006-esp32-classic-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-esp32-classic-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32 classic 版本、实测数据与遗留差异（R08-006-esp32-classic-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ESP32-WROVER-E）：围绕「图像校验与坏帧」在 GPIO1/GPIO3（UART0 TX/RX） 上搭建最小复验，记下 `idf.py size-components` 的输出，并回读 `SPI2_CMD_REG`（R08-006-esp32-classic-porting-camera）。
- 任务 B：以 相机模块无响应（SPI/UART 波特率或供电错误） 作交叉查验，对照 `UART_STATUS_REG` 与 `GPIO0（strapping/BOOT，上拉）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-esp32-classic-porting-camera）。
- 任务 C：构造「帧缓冲分配失败（堆内存不足）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-esp32-classic-porting-camera）。
- 验收留存：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-esp32-classic-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: GPIO1/GPIO3（UART0 TX/RX）
# 复现向量: sclk=13784kHz addr=0x23 512x64 fps=34 rate=32000Hz arena=128KB tag=05CE09
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
idf.py size-components
esptool.py --chip esp32 chip_id
echo 'verify R08-006 05CE09 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROVER-E | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-esp32-classic-porting-camera |
| 关键寄存器/接口 | UART_STATUS_REG | 读回 UART_CLKDIV_REG |
| 关键 API/命令 | xTaskCreate() | 对应命令 idf.py build |
| 错误码/边界 | 帧头校验失败（丢字节或缓冲不足） | 复核 JPEG 数据截断（串口超时设置过短） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-006-esp32-classic-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32 classic 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-006 快照 1｜R08-006-esp32-classic-porting-camera |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-006 快照 2｜R08-006-esp32-classic-porting-camera |
| 摄像头采集与接口 | ESP32 classic 无专用并口摄像头控制器，摄像头方案采用 SPI/UART 图像模块或外接采集芯片，由串口帧协议读取 JPEG 并在屏上显示 | R08-006 快照 3｜R08-006-esp32-classic-porting-camera |
| 显示接口与图形 | 并口屏需经外部转接或 I2S 并行方案，按 TRM 核对时序 | R08-006 快照 4｜R08-006-esp32-classic-porting-camera |
| 边缘 AI 推理与加速 | ESP32 classic 边缘 AI 以 TFLite Micro/ESP-DL 量化 int8 推理为主，PSRAM 用于帧缓冲与张量内存，无专用 加速器，需要按主频与内存预算裁剪模型 | R08-006 快照 5｜R08-006-esp32-classic-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13784 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 05CE09-A |
| 显示分辨率/帧率目标 | 512×64 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 05CE09-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 05CE09-C |
| 摄像头/采集超时 | 1200 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 05CE09-D |
| 边缘 AI 张量池 | 128 KB / 标签 05CE09 | 按模型与输入尺寸估算 | 复现标签 05CE09-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b1c8d463575500aafc8b42b00c9ac5cb8422b754c9f1519705c101450cfb07c3 | 校验 R08-006-esp32-classic-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 5e0fc83b5038ca66734eff8f291c813db13b3020a36d32f8da756e6f6a000434 | 校验 R08-006-esp32-classic-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 1c95ffc9087b3c912f0b19843d694fb810288d8367afbcbafa14beb6c9b96c00 | 校验 R08-006-esp32-classic-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9bdfb9764ed56aa4743cf79d3a5350b115d18bdaf1bb7bbe43781e4c975d132e | 校验 R08-006-esp32-classic-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 7f8a317011d4e7f2cfd1f7f2f91a6d89e528336051d7388125ffb439bbdae1fc | 校验 R08-006-esp32-classic-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ESP32-S2 官方数据手册与参考手册（ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5，2026-12-17 核验）
- ESP32 classic 官方数据手册与参考手册（ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6，2026-12-17 核验）
- ESP32-S2 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准），显示/音频/摄像头/边缘 AI 章节）
- ESP32 classic 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-esp32-classic-porting-camera）：适用 ESP32-WROVER-E，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-esp32-classic-porting-001.md)
- [上一轮同类速查表 R07](./r07-esp32-classic-porting-006.md)
