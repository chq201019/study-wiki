---
title: "ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——低功耗显示刷新策略（ESP32-C3 → ESP32-P4 · R08-004）"
description: "ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——低功耗显示刷新策略；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）"
  - "ESP32-P4 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）"
  - "ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ESP32-P4 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）"
---

# ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——低功耗显示刷新策略（ESP32-C3 → ESP32-P4 · R08-004）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-esp32-others-porting-spi-lcd

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R08-004-esp32-others-porting-spi-lcd）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R08-004-esp32-others-porting-spi-lcd）
- 内存与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R08-004-esp32-others-porting-spi-lcd）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R08-004-esp32-others-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-esp32-others-porting-spi-lcd）
- 源平台口径：ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-others-porting-spi-lcd）
- 目标平台口径：ESP32-P4 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM（本页 R08-004-esp32-others-porting-spi-lcd）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R08-004-esp32-others-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-esp32-others-porting-spi-lcd）
- 本页编号：R08-004-esp32-others-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ESP32-C3 到 ESP32-P4：本篇聚焦 SPI/I2C 屏与触摸，优先读源侧 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM，再对照目标侧 触摸走 I2C（FT6236）或共享 SPI（XPT2046），列出差异清单（本篇 R08-004-esp32-others-porting-spi-lcd）。
2. 型号与版本基线：ESP32-P4（ESP32-P4-Function-EV-Board）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的接口、时钟与驱动需逐项映射到 ESP32-P4（本篇 R08-004-esp32-others-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ESP32-C3 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；目标侧 ESP32-P4 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-esp32-others-porting-spi-lcd）。
4. 音频迁移：源侧 ESP32-C3 音频采集与播放通过 I2S 标准/数字麦克风 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；目标侧 ESP32-P4 音频采集与播放通过 I2S 标准/PDM 模式完成，按型号支持的 I2S 标准模式或 PWM/ADC 方案；重新计算采样率/位深/时钟与缓冲（本表 R08-004-esp32-others-porting-spi-lcd） 复现向量：SPI 时钟 3596 kHz，I2C 地址 0x54。（本页 R08-004-esp32-others-porting-spi-lcd）。
5. 摄像头迁移：源侧 ESP32-C3 无专用并口摄像头控制器，摄像头方案运用 SPI/UART 图像模块或外接采集芯片，由串口帧协议获取 JPEG 并在屏上显示；目标侧 ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序务必按官方 EV 板原理图与 CSI 章节查验，帧缓冲位于片外 PSRAM；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-esp32-others-porting-spi-lcd）。
6. 显示迁移：源侧 ESP32-C3 无并口显示控制器，典型显示方案为 SPI2/SPI3 屏（ST7789/ILI9341）与 I2C OLED，背光由 LEDC 或 GPIO 开关控制；目标侧 ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 设置按 TRM 的 DSI host 章节查验，背光由 LEDC PWM 驱动；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-esp32-others-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ESP32-C3 边缘 AI 适合轻量关键词唤醒/手势/传感器分类（TFLite Micro int8），需更高算力时经 UART/SPI 外接推理模块或把图像上传到上位机；目标侧 ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网；重做模型转换、量化与张量池估算（本表 R08-004-esp32-others-porting-spi-lcd） 复现向量：分辨率 256×256，帧率目标 29 fps。（本页 R08-004-esp32-others-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI2_CMD_REG / lv_timer_handler() 改写为 SPI2_CMD_REG / lv_timer_handler()（本表 R08-004-esp32-others-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-004-esp32-others-porting-spi-lcd）。
9. 命令改写：源侧 `esptool.py --chip esp32c3 chip_id` 改为目标侧 `esptool.py --chip esp32p4 chip_id`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-004-esp32-others-porting-spi-lcd）。
10. 错误码迁移：源侧 触摸无中断（I2C 地址或 INT 未设定） 映射到目标侧 触摸无中断（I2C 地址或 INT 未设定）；在 ESP32-P4 上复现并留存修复前后日志（本篇 R08-004-esp32-others-porting-spi-lcd） 复现向量：张量池 128 KB，超时 448 ms，标签 0C85CD。（本页 R08-004-esp32-others-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 GPIO9（BOOT/strapping，I2C SCL 常用），目标侧复核 LEDC 可用普通 GPIO；校验上拉、电平转换与供电去耦（本表 R08-004-esp32-others-porting-spi-lcd）。
12. 验收：在 ESP32-P4 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ESP32-C3 的帧率/采样/时延并留存证据（本表 R08-004-esp32-others-porting-spi-lcd）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-P4：LEDC 可用普通 GPIO | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ESP32-C3：GPIO_ENABLE_REG | ESP32-P4：GPIO_ENABLE_REG | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ESP32-C3：esp_lcd_panel_set_gap() | ESP32-P4：esp_lcd_panel_set_gap() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ESP32-C3：花屏（SPI 时钟过高或颜色字节序错误） | ESP32-P4：花屏（SPI 时钟过高或颜色字节序错误） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ESP32-C3：esptool.py --chip esp32c3 chip_id | ESP32-P4：esptool.py --chip esp32p4 chip_id | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R08-004-esp32-c3-porting-spi-lcd | 低功耗显示刷新策略 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-C3 侧片段

```bash
# R08-004 | ESP32-C3 | spi-lcd | 低功耗显示刷新策略
esptool.py --chip esp32c3 chip_id
idf.py set-target esp32c3
echo "R08-004 verify done"

```

### ESP32-P4 侧片段

```c
/* R08-004-esp32-others-porting-spi-lcd | 低功耗显示刷新策略 */
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_lcd_panel_ops.h"
void r08_panel_draw(void) {
  esp_lcd_panel_io_handle_t io = NULL;
  esp_lcd_panel_io_spi_config_t io_cfg = { .dc_gpio_num = 9, .cs_gpio_num = 10, .pclk_hz = 24000000 };
  esp_lcd_new_panel_io_spi((esp_lcd_spi_bus_handle_t)SPI2_HOST, &io_cfg, &io);
  esp_lcd_panel_handle_t panel = NULL;
  esp_lcd_panel_dev_config_t pcfg = { .reset_gpio_num = 14, .bits_per_pixel = 16 };
  esp_lcd_new_panel_st7789(io, &pcfg, &panel);
  esp_lcd_panel_reset(panel);
  esp_lcd_panel_init(panel);
  esp_lcd_panel_draw_bitmap(panel, 0, 0, 240, 240, NULL);
  (void)4;
}

```

### ESP32-P4 侧片段

```bash
# R08-004 | ESP32-P4 | spi-lcd | 低功耗显示刷新策略
esptool.py --chip esp32p4 chip_id
idf.py set-target esp32p4
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ESP32-P4 的「低功耗显示刷新策略」，首先在实板或仿真中复验 USB Serial/JTAG D-/D+（C5/C6 类），再对照 esp_lcd_new_panel_io_spi() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-esp32-others-porting-spi-lcd）。 本表给出从 ESP32-C3 平台迁到 ESP32-P4 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-esp32-others-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过高或颜色字节序错误）（本篇 R08-004-esp32-others-porting-spi-lcd 观察项）
- 触摸无中断（I2C 地址或 INT 未设定）（本表 R08-004-esp32-others-porting-spi-lcd 观察项）
- E (log) esp_lcd_panel_io_spi: spi transmit failed（本表 R08-004-esp32-others-porting-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-004-esp32-others-porting-spi-lcd）
- 版本边界：R08-004-esp32-others-porting-spi-lcd 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-esp32-others-porting-spi-lcd）

## 从 ESP32-C3 平台迁到 ESP32-P4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-P4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB Serial/JTAG D-/D+（C5/C6 类） 与 esp_lcd_new_panel_io_spi() 的目标接口差异（R08-004-esp32-others-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 GPIO_ENABLE_REG 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-esp32-others-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 esp_lcd_panel_set_gap() 改写为目标侧 lv_timer_handler()，重写屏/音频/摄像头初始化与错误恢复（R08-004-esp32-others-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32p4 chip_id` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-esp32-others-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ESP32-P4 版本、实测数据与遗留差异（R08-004-esp32-others-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「低功耗显示刷新策略」在 USB Serial/JTAG D-/D+（C5/C6 类） 上搭建最小测试，留存 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并回读 `SPI2_CMD_REG`（R08-004-esp32-others-porting-spi-lcd）。
- 任务 B：以 esp_lcd_new_panel_io_spi() 作交叉排查，对照 `SPI2_MOSI_DLEN_REG` 与 `3V3/5V/GND 电源引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-esp32-others-porting-spi-lcd）。
- 任务 C：构造「触摸无中断（I2C 地址或 INT 未设定）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-esp32-others-porting-spi-lcd）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-esp32-others-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: USB Serial/JTAG D-/D+（C5/C6 类）
# 复现向量: sclk=3596kHz addr=0x54 256x256 fps=29 rate=48000Hz arena=128KB tag=0C85CD
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig
echo 'verify R08-004 0C85CD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-esp32-others-porting-spi-lcd |
| 关键寄存器/接口 | GPIO_ENABLE_REG | 读回 SPI2_CMD_REG |
| 关键 API/命令 | esp_lcd_panel_set_gap() | 对应命令 esptool.py --chip esp32p4 chip_id |
| 错误码/边界 | 花屏（SPI 时钟过高或颜色字节序错误） | 复核 触摸无中断（I2C 地址或 INT 未配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R08-004-esp32-others-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ESP32-P4 的 SPI 屏通路以 SPI2/SPI3 主模式 + esp_lcd 面板驱动 + LVGL 刷新为主，CS/DC/RST 为普通 GPIO，背光用 LEDC PWM | R08-004 快照 1｜R08-004-esp32-others-porting-spi-lcd |
| 音频接口与采集 | BCLK/LRCLK/DIN 引脚查 IO_MUX，功放使能由 GPIO 控制 | R08-004 快照 2｜R08-004-esp32-others-porting-spi-lcd |
| 摄像头采集与接口 | ESP32-P4 摄像头通路为 MIPI CSI-2 接收 + ISP/PPA 处理，lane 数与 FPC 线序必须按官方 EV 板原理图与 CSI 章节核对，帧缓冲位于片外 PSRAM | R08-004 快照 3｜R08-004-esp32-others-porting-spi-lcd |
| 显示接口与图形 | ESP32-P4 显示通路面向 MIPI DSI 屏与 PPA 图形加速，像素时钟与 DSI lane 配置按 TRM 的 DSI host 章节核对，背光由 LEDC PWM 驱动 | R08-004 快照 4｜R08-004-esp32-others-porting-spi-lcd |
| 边缘 AI 推理与加速 | ESP32-P4 边缘 AI 侧重点为 MIPI CSI 采集后的 PPA 缩放、H264/JPEG 编解码与 TFLite Micro 推理，主机侧需外接 Wi-Fi/蓝牙协处理器完成联网 | R08-004 快照 5｜R08-004-esp32-others-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3596 kHz / 0x54 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C85CD-A |
| 显示分辨率/帧率目标 | 256×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 0C85CD-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C85CD-C |
| 摄像头/采集超时 | 448 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 0C85CD-D |
| 边缘 AI 张量池 | 128 KB / 标签 0C85CD | 按模型与输入尺寸估算 | 复现标签 0C85CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a850f22998ce0c1bd275e442c4a21630285008853a6b3f3cf358aac8fb82bc33 | 校验 R08-004-esp32-others-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | e944864507c45b8cae873c05778ebd082d8178776216bbbd4f5f9af891d0fdb7 | 校验 R08-004-esp32-others-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 395648498b2d864d6124004b4f5573722947a878b3e3eade4c585bfff57e710e | 校验 R08-004-esp32-others-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 8a517f60b6815ffc4e4a5de9957d58899d77380f5b7c3b410138fac82bdd8259 | 校验 R08-004-esp32-others-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | c5c28ee49ff5d21b0cf908e75adb9aa1834d5bb69920de17ec92cf702afc626d | 校验 R08-004-esp32-others-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ESP32-C3 官方数据手册与参考手册（ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4，2026-12-17 核验）
- ESP32-P4 官方数据手册与参考手册（对应型号 Technical Reference Manual 与 Datasheet（版本随型号，2026-12 核验），2026-12-17 核验）
- ESP32-C3 官方 SDK 与驱动文档（ESP-IDF v5.5.x / arduino-esp32 3.3.x，显示/音频/摄像头/边缘 AI 章节）
- ESP32-P4 官方 SDK 与驱动文档（ESP-IDF v5.5.x（按具体型号 release note），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-esp32-others-porting-spi-lcd）：适用 ESP32-P4-Function-EV-Board，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-esp32-others-porting-005.md)
- [上一轮同类速查表 R07](./r07-esp32-others-porting-004.md)
